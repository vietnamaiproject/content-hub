#!/usr/bin/env python3
"""Lấy số YouTube / TikTok từ Buffer (chỉ đọc). Dùng BUFFER_API_KEY (key cá nhân).

Ghi nghichamofficial/3-contents/_stats/buffer/latest.json theo đúng dạng {"edges":[{"node":...}]}
để stats_merge.py đọc được.
"""
import json
import os
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://api.buffer.com"
ORG_ID = "6b166aa54955a120a0963dd6"
CHANNEL_IDS = ["6b1683ad5ead0a865d4270a1", "6b1682b45ead0a865d4267eb"]  # YouTube, TikTok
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


def main():
    key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not key:
        sys.exit("Thiếu BUFFER_API_KEY (GitHub secret).")
    variables = {"input": {
        "organizationId": ORG_ID,
        "filter": {"channelIds": CHANNEL_IDS, "status": ["sent", "scheduled"]},
    }}
    body = call(key, QUERY, variables)
    if body.get("errors"):
        print(json.dumps(body["errors"], ensure_ascii=False)[:2000], file=sys.stderr)
        sys.exit(1)
    data = body.get("data", {}).get("posts") or {}
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "latest.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("Buffer: ghi", len(data.get("edges", [])), "bài ->", out)


if __name__ == "__main__":
    main()
