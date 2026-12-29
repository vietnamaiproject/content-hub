#!/usr/bin/env python3
"""Lấy số YouTube / TikTok từ Buffer (chỉ đọc). Dùng BUFFER_API_KEY (key cá nhân).

Ghi nghichamofficial/3-contents/_stats/buffer/latest.json theo đúng dạng {"edges":[{"node":...}]}
để stats_merge.py đọc được.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://api.buffer.com"
ORG_ID = "6b166aa54955a120a0963dd6"
SERVICES = ("youtube", "tiktok")  # id kênh tra mỗi lần chạy: nối lại kênh trong Buffer là id đổi
OUT_DIR = os.path.join(os.environ.get("CHANNEL", "nghichamofficial"), "3-contents", "_stats", "buffer")

QUERY = """
query Posts($input: PostsInput!) {
  posts(first: 100, input: $input) {
    edges { node {
      id status channelService sentAt dueAt text externalLink metricsUpdatedAt
      assets { source }
      metrics { type value }
    } }
  }
}
"""


CHANNELS_QUERY = "query Channels($input: ChannelsInput!) { channels(input: $input) { id service } }"


def call(key, query, variables):
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps({"query": query, "variables": variables}).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode("utf-8", "replace")[:2000], file=sys.stderr)
        raise


def video_id(n):
    m = re.search(r"(?:video/|shorts/|v=|youtu\.be/)([\w-]{6,})", n.get("externalLink") or "")
    return m.group(1) if m else None


def same_post(a, b):
    if a["id"] == b["id"]:
        return True
    if a["channelService"] != b["channelService"]:
        return False
    if video_id(a) and video_id(b):
        return video_id(a) == video_id(b)
    t = [n.get("sentAt") or n.get("dueAt") for n in (a, b)]
    if not all(t):
        return False
    a_at, b_at = (dt.datetime.fromisoformat(x.replace("Z", "+00:00")) for x in t)
    return abs((a_at - b_at).total_seconds()) < 600


def merge(old_edges, new_edges):
    """Nối lại kênh trong Buffer: bài cũ mang id mới, hoặc biến mất. Giữ bản đã lưu (còn link file để gắn
    đúng tập), lấy số mới nhất từ bản trùng, không đếm một bài hai lần."""
    new, out = [e["node"] for e in new_edges], []
    for old in (e["node"] for e in old_edges):
        if old.get("status") != "sent":
            continue
        for twin in [n for n in new if n.get("status") == "sent" and same_post(old, n)]:
            new.remove(twin)
            for k in ("metrics", "metricsUpdatedAt", "externalLink"):
                if twin.get(k):
                    old[k] = twin[k]
        out.append(old)
    return [{"node": n} for n in out + new]


def main():
    key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not key:
        sys.exit("Thiếu BUFFER_API_KEY (GitHub secret).")
    ch = call(key, CHANNELS_QUERY, {"input": {"organizationId": ORG_ID}})
    ids = [c["id"] for c in (ch.get("data") or {}).get("channels") or [] if c["service"] in SERVICES]
    if not ids:
        sys.exit("Không thấy kênh YouTube/TikTok trong Buffer: " + json.dumps(ch.get("errors"), ensure_ascii=False)[:500])
    variables = {"input": {
        "organizationId": ORG_ID,
        "filter": {"channelIds": ids, "status": ["sent", "scheduled"]},
    }}
    body = call(key, QUERY, variables)
    if body.get("errors"):
        print(json.dumps(body["errors"], ensure_ascii=False)[:2000], file=sys.stderr)
        sys.exit(1)
    data = body.get("data", {}).get("posts") or {}
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "latest.json")
    if os.path.exists(out):
        data["edges"] = merge(json.load(open(out, encoding="utf-8")).get("edges", []), data.get("edges", []))
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("Buffer: ghi", len(data.get("edges", [])), "bài ->", out)


if __name__ == "__main__":
    main()
