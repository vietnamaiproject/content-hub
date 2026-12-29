#!/usr/bin/env python3
"""Lấy số TikTok trực tiếp bằng TikTok Display API (chỉ đọc): follower và view/like/bình luận/chia sẻ từng video.

Secrets: TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET. Lần đầu cấp quyền truyền thêm TIKTOK_AUTH_CODE và TIKTOK_CODE_VERIFIER.
Refresh token (TikTok có thể đổi mỗi lần gia hạn) lưu trong repo dưới dạng mã hoá AES, khoá là client secret.
Chưa cấu hình thì bỏ qua, dashboard vẫn dùng số Buffer."""
import datetime as dt
import json, os, subprocess, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
OUT = os.path.join(ROOT, os.environ.get("CHANNEL", "nghichamofficial"), "3-contents", "_stats", "tiktok")
TOKEN = os.path.join(OUT, "token.enc")
API = "https://open.tiktokapis.com/v2"
REDIRECT = "http://127.0.0.1:53690/callback"


def crypt(data, secret, decrypt=False):
    cmd = ["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-a", "-pass", "env:TT_PASS"] + (["-d"] if decrypt else [])
    return subprocess.run(cmd, input=data.encode(), capture_output=True, check=True, env={**os.environ, "TT_PASS": secret}).stdout.decode()


def call(url, token=None, form=None, body=None):
    headers, data = {}, None
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if form is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded"
        data = urllib.parse.urlencode(form).encode()
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=30) as r:
            j = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"TikTok HTTP {e.code}: {e.read().decode()[:300]}")
    err = j.get("error")
    if isinstance(err, dict) and err.get("code") not in (None, "ok"):
        sys.exit(f"TikTok lỗi {err.get('code')}: {err.get('message')}")
    if isinstance(err, str):
        sys.exit(f"TikTok lỗi {err}: {j.get('error_description')}")
    return j


def access_token(key, secret):
    form = {"client_key": key, "client_secret": secret}
    code = os.environ.get("TIKTOK_AUTH_CODE", "").strip()
    if "code=" in code:  # dán cả địa chỉ trang callback cũng được
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(code).query)["code"][0]
    if code:
        form |= {"grant_type": "authorization_code", "code": urllib.parse.unquote(code), "redirect_uri": REDIRECT,
                 "code_verifier": os.environ.get("TIKTOK_CODE_VERIFIER", "").strip()}
    elif os.path.exists(TOKEN):
        form |= {"grant_type": "refresh_token", "refresh_token": json.loads(crypt(open(TOKEN).read(), secret, True))["refresh_token"]}
    else:
        return None
    j = call(f"{API}/oauth/token/", form=form)
    os.makedirs(OUT, exist_ok=True)
    old = json.loads(crypt(open(TOKEN).read(), secret, True)).get("refresh_token") if os.path.exists(TOKEN) and not code else None
    if j["refresh_token"] != old:  # chỉ ghi khi đổi, tránh commit vô ích
        with open(TOKEN, "w") as f:
            f.write(crypt(json.dumps({"refresh_token": j["refresh_token"]}), secret))
    return j["access_token"]


def main():
    key, secret = os.environ.get("TIKTOK_CLIENT_KEY"), os.environ.get("TIKTOK_CLIENT_SECRET")
    token = access_token(key, secret) if key and secret else None
    if not token:
        print("TikTok: chưa cấu hình, bỏ qua")
        return
    user = call(f"{API}/user/info/?fields=follower_count,likes_count,video_count", token)["data"]["user"]
    videos, cursor = [], None
    for _ in range(10):
        body = {"max_count": 20} | ({"cursor": cursor} if cursor else {})
        d = call(f"{API}/video/list/?fields=id,create_time,share_url,title,video_description,view_count,like_count,comment_count,share_count",
                 token, body=body)["data"]
        for v in d.get("videos") or []:
            videos.append({"id": v["id"], "title": v.get("video_description") or v.get("title") or "", "url": v.get("share_url"),
                           "published_at": dt.datetime.fromtimestamp(v["create_time"], dt.timezone.utc).isoformat(),
                           "views": v.get("view_count"), "likes": v.get("like_count"),
                           "comments": v.get("comment_count"), "shares": v.get("share_count")})
        if not d.get("has_more"):
            break
        cursor = d.get("cursor")
    os.makedirs(OUT, exist_ok=True)
    data = {"collected_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "followers": user.get("follower_count"), "videos": videos}
    with open(os.path.join(OUT, "latest.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("TikTok:", len(videos), "video, follower", data["followers"])


if __name__ == "__main__":
    main()
