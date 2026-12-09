#!/usr/bin/env python3
"""Lấy số YouTube trực tiếp từ YouTube (gần thời gian thực), không qua Buffer. Chỉ đọc.

- Có YOUTUBE_API_KEY (GitHub secret): dùng YouTube Data API v3 -> views, likes, comments + số subscriber.
- Không có key: dùng RSS công khai của kênh -> chỉ views và like (starRating), không có comment/subscriber.
Ghi nghichamofficial/3-contents/_stats/youtube/latest.json để stats_merge.py ghi đè số YouTube của Buffer.
"""
import json
import os
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import datetime as dt

CHANNEL_ID = "UCxIhWAG5qyda1Kr8OzqBBsQ"
OUT = os.path.join(os.environ.get("CHANNEL", "nghichamofficial"), "3-contents", "_stats", "youtube", "latest.json")
API = "https://www.googleapis.com/youtube/v3/"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "m": "http://search.yahoo.com/mrss/"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "stats-bot"}), timeout=60) as r:
        return r.read()


def api(path, key, **params):
    params["key"] = key
    return json.loads(get(API + path + "?" + urllib.parse.urlencode(params)))


def to_int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def from_api(key):
    ch = api("channels", key, part="statistics,contentDetails", id=CHANNEL_ID)["items"][0]
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids = [i["contentDetails"]["videoId"]
           for i in api("playlistItems", key, part="contentDetails", playlistId=uploads, maxResults=50)["items"]]
    videos = []
    for i in range(0, len(ids), 50):
        for v in api("videos", key, part="snippet,statistics", id=",".join(ids[i:i + 50]))["items"]:
            s, sn = v.get("statistics", {}), v["snippet"]
            videos.append({"id": v["id"], "title": sn.get("title"), "description": sn.get("description"),
                           "published_at": sn.get("publishedAt"), "views": to_int(s.get("viewCount")),
                           "likes": to_int(s.get("likeCount")), "comments": to_int(s.get("commentCount"))})
    subs = None if ch["statistics"].get("hiddenSubscriberCount") else to_int(ch["statistics"].get("subscriberCount"))
    return "youtube-data-api", subs, videos


def from_rss():
    root = ET.fromstring(get(f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"))
    videos = []
    for e in root.findall("a:entry", NS):
        g = e.find("m:group", NS)
        st, rt = g.find("m:community/m:statistics", NS), g.find("m:community/m:starRating", NS)
        videos.append({"id": e.findtext("yt:videoId", namespaces=NS), "title": e.findtext("a:title", namespaces=NS),
                       "description": g.findtext("m:description", namespaces=NS),
                       "published_at": e.findtext("a:published", namespaces=NS),
                       "views": to_int(st.get("views")) if st is not None else None,
                       "likes": to_int(rt.get("count")) if rt is not None else None, "comments": None})
    return "youtube-rss", None, videos


def main():
    key = os.environ.get("YOUTUBE_API_KEY", "").strip()
    try:
        src, subs, videos = from_api(key) if key else from_rss()
    except Exception as ex:  # key sai / hết quota -> thử RSS
        print("Lỗi", "API" if key else "RSS", ":", ex, file=sys.stderr)
        if not key:
            sys.exit(1)
        src, subs, videos = from_rss()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    data = {"collected_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "source": src,
            "subscribers": subs, "videos": videos}
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"YouTube ({src}): {len(videos)} video, subscribers={subs} -> {OUT}")


if __name__ == "__main__":
    main()
