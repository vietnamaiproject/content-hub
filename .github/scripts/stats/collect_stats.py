#!/usr/bin/env python3
"""Thu số liệu Facebook Reels + Instagram của kênh Nghĩ Chậm qua Graph API. CHỈ ĐỌC, không đăng gì.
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


def facebook(tok):
    res = {"page": get(PAGE_ID, tok, fields="id,name,followers_count,fan_count"), "posts": []}
    reels = get(f"{PAGE_ID}/video_reels", tok, fields="id,description,created_time,length,permalink_url", limit=50)
    if "_error" in reels:
        res["error"] = reels["_error"]
        return res
    for v in reels.get("data", []):
        ins = get(f"{v['id']}/video_insights", tok)
        eng = get(v["id"], tok, fields="likes.summary(true).limit(0),comments.summary(true).limit(0)")
        link = v.get("permalink_url") or ""
        res["posts"].append({
            "id": v["id"], "created_time": v.get("created_time"),
            "caption": (v.get("description") or "")[:200],
            "url": "https://www.facebook.com" + link if link.startswith("/") else link,
            "length_s": v.get("length"),
            "insights": flat_insights(ins), "insights_error": ins.get("_error"),
            "likes": (eng.get("likes") or {}).get("summary", {}).get("total_count"),
            "comments": (eng.get("comments") or {}).get("summary", {}).get("total_count"),
        })
    return res


def instagram(tok):
    res = {"account": get(IG_ID, tok, fields="id,username,followers_count,media_count"), "posts": []}
    media = get(f"{IG_ID}/media", tok, fields="id,caption,media_product_type,timestamp,permalink,like_count,comments_count", limit=50)
    if "_error" in media:
        res["error"] = media["_error"]
        return res
    for m in media.get("data", []):
        metric = "views,reach,saved,shares,total_interactions"
        if m.get("media_product_type") == "REELS":
            metric += ",ig_reels_avg_watch_time,ig_reels_video_view_total_time"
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
    print("FB:", fb.get("error") or f"{len(fb['posts'])} reels, followers {fb['page'].get('followers_count')}")
    print("IG:", ig.get("error") or f"{len(ig['posts'])} media, followers {ig['account'].get('followers_count')}")
    for p in fb.get("posts", []) + ig.get("posts", []):
        if p.get("insights_error"):
            print("  insights lỗi", p["id"], p["insights_error"])


if __name__ == "__main__":
    main()
