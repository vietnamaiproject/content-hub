#!/usr/bin/env python3
"""Thu số liệu Facebook (Reels, video thường, bài ảnh) + Instagram của kênh Số Liệu Nhà Đất qua Graph API. CHỈ ĐỌC, không đăng gì.
Chạy trong GitHub Actions (workflow collect-stats). Token: secret META_STATS_TOKEN (token user dài hạn
có read_insights + instagram_manage_insights); script đổi ra page token khi chạy.

Ghi: nghichamofficial/3-contents/_stats/meta/YYYY-MM-DD.json và nghichamofficial/3-contents/_stats/meta/latest.json
"""
import json, os, datetime as dt
import urllib.request, urllib.parse, urllib.error

GRAPH = "https://graph.facebook.com/v27.0"
PAGE_ID = "1512567828603978"
IG_ID = "17841411439927116"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CHANNEL = os.environ.get("CHANNEL", "nghichamofficial")

STATS = os.path.join(ROOT, CHANNEL, "3-contents", "_stats")
VN = dt.timezone(dt.timedelta(hours=7))


def get(path, token, **params):
    params["access_token"] = token
    url = f"{GRAPH}/{path}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try:
            err = json.loads(e.read()).get("error", {})
            return {"_error": f"{e.code} {err.get('code','')}: {err.get('message','')[:200]}"}
        except Exception:
            return {"_error": f"HTTP {e.code}"}
    except Exception as e:
        return {"_error": str(e)[:200]}


def flat_insights(resp):
    out = {}
    for m in resp.get("data", []) if isinstance(resp, dict) else []:
        vals = m.get("values") or []
        v = vals[0].get("value") if vals else (m.get("total_value") or {}).get("value")
        out[m.get("name")] = v
    return out


def page_token(user_token):
    r = get(PAGE_ID, user_token, fields="access_token")
    return r.get("access_token") or user_token


def account_day(node, tok, metrics, **extra):
    """Số cấp trang/tài khoản của ngày gần nhất. Lỗi thì để trống, không làm hỏng phần còn lại."""
    r = get(f"{node}/insights", tok, metric=metrics, period="day", **extra)
    if "_error" in r:
        print("  insights tài khoản lỗi:", r["_error"])
        return {}
    out = {}
    for m in r.get("data", []):
        vals = m.get("values") or []
        out[m.get("name")] = vals[-1].get("value") if vals else (m.get("total_value") or {}).get("value")
    return out


def facebook(tok):
    res = {"page": get(PAGE_ID, tok, fields="id,name,followers_count,fan_count"), "posts": [],
           "daily": account_day(PAGE_ID, tok, "page_views_total")}
    reels = get(f"{PAGE_ID}/video_reels", tok, fields="id,description,created_time,length,permalink_url", limit=50)
    if "_error" in reels:
        res["error"] = reels["_error"]
        return res
    items = [(v, "reel") for v in reels.get("data", [])]
    # Video dài hơn 90 giây đăng dạng video thường (facebook.type = "video"), không có trong video_reels.
    seen = {v["id"] for v, _ in items}
    videos = get(f"{PAGE_ID}/videos", tok, fields="id,description,created_time,length,permalink_url,published",
                 type="uploaded", limit=50)
    if "_error" in videos:
        res["videos_error"] = videos["_error"]
    items += [(v, "video") for v in videos.get("data", []) if v["id"] not in seen and v.get("published") is not False]
    for v, kind in items:
        ins = get(f"{v['id']}/video_insights", tok)
        eng = get(v["id"], tok, fields="likes.summary(true).limit(0),comments.summary(true).limit(0)")
        if kind == "video":
            print("  video thường", v["id"], "published =", v.get("published"), "| like/bình luận:", eng.get("_error") or "đọc được")
            if not v.get("description") and not (flat_insights(ins).get("total_video_views") or 0):
                continue  # video nháp / rác không caption, không lượt xem
        link = v.get("permalink_url") or ""
        res["posts"].append({
            "id": v["id"], "kind": kind, "created_time": v.get("created_time"),
            "caption": (v.get("description") or "")[:200],
            "url": "https://www.facebook.com" + link if link.startswith("/") else link,
            "length_s": v.get("length"),
            "insights": flat_insights(ins), "insights_error": ins.get("_error"),
            "likes": (eng.get("likes") or {}).get("summary", {}).get("total_count"),
            "comments": (eng.get("comments") or {}).get("summary", {}).get("total_count"),
        })
    res["feed_posts"], res["feed_error"] = facebook_feed(tok, {p["id"] for p in res["posts"]})
    return res


FEED_METRICS = ("post_media_view", "post_total_media_view_unique", "post_impressions", "post_impressions_unique", "post_clicks")


def feed_ids_from_status():
    """Id bài thường (dạng PAGEID_POSTID) mà publish_meta.py ghi trong 3-contents/<tập>/status.json."""
    import glob
    ids = []
    for f in glob.glob(os.path.join(STATS, "..", "*", "status.json")):
        try:
            i = (json.load(open(f, encoding="utf-8")).get("facebook") or {}).get("id") or ""
        except Exception:
            continue
        if "_" in i:
            ids.append(i)
    return ids


def facebook_feed(tok, reel_ids):
    """Bài thường trên trang (carousel = bài nhiều ảnh), không nằm trong danh sách reels. Mỗi metric gọi riêng,
    metric nào Meta không còn hỗ trợ thì bỏ qua, không làm hỏng cả bài."""
    posts = get(f"{PAGE_ID}/published_posts", tok,
                fields="id,created_time,message,permalink_url,attachments{media_type},shares,"
                       "likes.summary(true).limit(0),comments.summary(true).limit(0)", limit=50)
    if "_error" in posts:
        # /published_posts đòi quyền Page Public Content Access: thử đọc từng bài theo id trong status.json
        items = [get(i, tok, fields="id,created_time,message,permalink_url,attachments{media_type},shares,"
                                    "likes.summary(true).limit(0),comments.summary(true).limit(0)")
                 for i in feed_ids_from_status()]
        for v in items:
            if "_error" in v:
                print("  đọc từng bài lỗi:", v["_error"])
        items = [v for v in items if "_error" not in v]
        if not items:
            return [], posts["_error"]
        posts = {"data": items}
    out = []
    for v in posts.get("data", []):
        if v["id"] in reel_ids:
            continue
        types = {a.get("media_type") for a in ((v.get("attachments") or {}).get("data") or [])}
        if "video" in types:  # reels/video đã có ở danh sách video_reels
            continue
        ins, errs = {}, []
        for m in FEED_METRICS:
            r = get(f"{v['id']}/insights", tok, metric=m)
            if "_error" in r:
                errs.append(f"{m}: {r['_error']}")
            else:
                ins.update(flat_insights(r))
        out.append({
            "id": v["id"], "created_time": v.get("created_time"), "caption": (v.get("message") or "")[:200],
            "url": v.get("permalink_url"), "media_types": sorted(t for t in types if t),
            "insights": ins, "insights_error": "; ".join(errs) if errs and not ins else None,
            "likes": (v.get("likes") or {}).get("summary", {}).get("total_count"),
            "comments": (v.get("comments") or {}).get("summary", {}).get("total_count"),
            "shares": (v.get("shares") or {}).get("count", 0),
        })
    return out, None


def instagram(tok):
    res = {"account": get(IG_ID, tok, fields="id,username,followers_count,media_count"), "posts": [],
           "daily": account_day(IG_ID, tok, "profile_views,profile_links_taps", metric_type="total_value")}
    media = get(f"{IG_ID}/media", tok, fields="id,caption,media_product_type,timestamp,permalink,like_count,comments_count", limit=50)
    if "_error" in media:
        res["error"] = media["_error"]
        return res
    for m in media.get("data", []):
        metric = "views,reach,saved,shares,total_interactions"
        if m.get("media_product_type") == "REELS":
            metric += ",ig_reels_avg_watch_time,ig_reels_video_view_total_time,reels_skip_rate"
        ins = get(f"{m['id']}/insights", tok, metric=metric)
        res["posts"].append({
            "id": m["id"], "created_time": m.get("timestamp"), "type": m.get("media_product_type"),
            "caption": (m.get("caption") or "")[:200], "url": m.get("permalink"),
            "likes": m.get("like_count"), "comments": m.get("comments_count"),
            "insights": flat_insights(ins), "insights_error": ins.get("_error"),
        })
    return res


def main():
    user = (os.environ.get("META_STATS_TOKEN") or os.environ.get("META_LONG_TOKEN") or "").strip()
    if not user:
        raise SystemExit("ERROR: thiếu secret META_STATS_TOKEN")
    dbg = get("debug_token", user, input_token=user).get("data", {})
    print("token scopes:", ",".join(dbg.get("scopes", [])), "| expires:", dbg.get("expires_at"))
    ptok = page_token(user)
    now = dt.datetime.now(VN)
    out = {"collected_at": now.isoformat(timespec="seconds"), "token_scopes": dbg.get("scopes"),
           "facebook": facebook(ptok), "instagram": instagram(ptok)}
    d = os.path.join(STATS, "meta")
    os.makedirs(d, exist_ok=True)
    for name in (now.strftime("%Y-%m-%d") + ".json", "latest.json"):
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
    fb, ig = out["facebook"], out["instagram"]
    print("FB:", fb.get("error") or f"{len(fb['posts'])} reels/video, followers {fb['page'].get('followers_count')}")
    if fb.get("videos_error"):
        print("FB video thường lỗi:", fb["videos_error"])
    print("FB feed (carousel):", fb.get("feed_error") or f"{len(fb.get('feed_posts', []))} bài thường")
    print("IG:", ig.get("error") or f"{len(ig['posts'])} media, followers {ig['account'].get('followers_count')}")
    for p in fb.get("posts", []) + ig.get("posts", []):
        if p.get("insights_error"):
            print("  insights lỗi", p["id"], p["insights_error"])


if __name__ == "__main__":
    main()
