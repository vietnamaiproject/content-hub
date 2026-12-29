#!/usr/bin/env python3
"""Publish Nghi Cham posts to a Facebook Page (Reels) and Instagram (Reels) via the Meta Graph API.

Reads every folder nghichamofficial/3-contents/<folder>/post.json, publishes what is due,
and records the result in <folder>/status.json (the workflow commits it back).

Env:
  META_LONG_TOKEN  user or page token (GitHub secret)
  MODE             "check" (validate token, list posts, publish nothing) or "publish"
"""
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

API = "https://graph.facebook.com/v27.0"
PAGE_ID = "1512567828603978"
IG_ID = "17841411439927116"
CHANNEL = os.environ.get("CHANNEL", "nghichamofficial")
ROOT = Path(__file__).resolve().parents[3] / CHANNEL / "3-contents"
MODE = os.environ.get("MODE", "check")
SECRET = os.environ.get("META_LONG_TOKEN", "").strip()


class PublishError(Exception):
    pass


def die(msg):
    raise PublishError(msg)


RAW = "https://raw.githubusercontent.com/vietnamaiproject/content-hub/main/" + CHANNEL + "/3-contents"


def raw_url(folder, name):
    return f"{RAW}/{folder.name}/{name}"


def graph(method, path, **kw):
    r = requests.request(method, f"{API}/{path}", timeout=120, **kw)
    try:
        data = r.json()
    except ValueError:
        die(f"{path}: non-JSON response ({r.status_code})")
    if "error" in data:
        die(f"{path}: {data['error'].get('message')}")
    return data


def resolve_page_token(secret):
    """Secret may be a user token (derive the Page token) or a Page token already."""
    r = requests.get(f"{API}/me/accounts", params={"fields": "id,access_token", "access_token": secret}, timeout=60).json()
    for p in r.get("data", []):
        if p.get("id") == PAGE_ID:
            return p["access_token"]
    return secret


def describe_token(token):
    r = requests.get(f"{API}/debug_token", params={"input_token": token, "access_token": token}, timeout=60).json()
    d = r.get("data", {})
    exp = d.get("expires_at")
    print(f"token type={d.get('type')} valid={d.get('is_valid')} "
          f"expires={'never' if exp == 0 else exp} scopes={','.join(d.get('scopes', []))}")
    need = {"pages_manage_posts", "instagram_content_publish"}
    missing = need - set(d.get("scopes", []))
    if d.get("scopes") is not None and missing:
        die(f"token is missing permissions: {', '.join(sorted(missing))}")


def load_posts():
    posts = []
    if not ROOT.exists():
        return posts
    for folder in sorted(ROOT.iterdir()):
        spec = folder / "post.json"
        if not folder.is_dir() or folder.name.startswith("_") or not spec.exists():
            continue
        status_file = folder / "status.json"
        status = json.loads(status_file.read_text()) if status_file.exists() else {}
        posts.append((folder, json.loads(spec.read_text()), status, status_file))
    return posts


def upload_binary(url, token, file_path):
    size = file_path.stat().st_size
    with open(file_path, "rb") as f:
        r = requests.post(url, headers={"Authorization": f"OAuth {token}", "offset": "0", "file_size": str(size)},
                          data=f, timeout=900)
    data = r.json()
    if not data.get("success"):
        die(f"upload failed: {data}")


def publish_facebook(token, folder, spec, due):
    fb = spec.get("facebook") or {}
    video = folder / spec["video"]
    if not video.exists():
        die(f"{folder.name}: video file {spec['video']} not found")
    start = graph("POST", f"{PAGE_ID}/video_reels", data={"upload_phase": "start", "access_token": token})
    upload_binary(start["upload_url"], token, video)
    now = datetime.now(timezone.utc)
    schedule = due > now + timedelta(minutes=11) and due < now + timedelta(days=29)
    payload = {"upload_phase": "finish", "video_id": start["video_id"],
               "description": fb.get("caption", ""), "access_token": token,
               "video_state": "SCHEDULED" if schedule else "PUBLISHED"}
    if schedule:
        payload["scheduled_publish_time"] = int(due.timestamp())
    graph("POST", f"{PAGE_ID}/video_reels", data=payload)
    return {"id": start["video_id"], "state": "scheduled" if schedule else "published"}


def publish_facebook_video(token, folder, spec, due):
    """Regular Page video, for post.json with facebook.type = "video" (the Reels API refuses videos over 90 s)."""
    fb = spec["facebook"]
    video = folder / spec["video"]
    if not video.exists():
        die(f"{folder.name}: video file {spec['video']} not found")
    now = datetime.now(timezone.utc)
    schedule = due > now + timedelta(minutes=11) and due < now + timedelta(days=29)
    payload = {"file_url": spec.get("video_url") or raw_url(folder, spec["video"]),
               "description": fb.get("caption", ""), "access_token": token}
    if fb.get("title"):
        payload["title"] = fb["title"]
    if schedule:
        payload["published"] = "false"
        payload["scheduled_publish_time"] = str(int(due.timestamp()))
    res = graph("POST", f"{PAGE_ID}/videos", data=payload)
    return {"id": res["id"], "state": "scheduled" if schedule else "published"}


def publish_instagram(token, folder, spec):
    ig = spec.get("instagram") or {}
    params = {"media_type": "REELS", "caption": ig.get("caption", ""), "access_token": token}
    # Default to the public GitHub raw URL: IG resumable upload often fails with ProcessingFailedError
    video_url = spec.get("video_url") or raw_url(folder, spec["video"])
    if video_url:
        params["video_url"] = video_url
    else:
        params["upload_type"] = "resumable"
    cont = graph("POST", f"{IG_ID}/media", data=params)
    if not video_url:
        video = folder / spec["video"]
        upload_binary(f"https://rupload.facebook.com/ig-api-upload/v27.0/{cont['id']}", token, video)
    for _ in range(60):  # up to ~10 minutes
        st = graph("GET", cont["id"], params={"fields": "status_code", "access_token": token})
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            die(f"{folder.name}: instagram container {st.get('status_code')}")
        time.sleep(10)
    else:
        die(f"{folder.name}: instagram container not ready in time")
    pub = graph("POST", f"{IG_ID}/media_publish", data={"creation_id": cont["id"], "access_token": token})
    return {"id": pub["id"], "state": "published"}


def publish_facebook_album(token, folder, spec, due):
    """Multi-photo Page post from spec['images'] (public GitHub raw URLs), scheduled when possible."""
    fb = spec.get("facebook") or {}
    now = datetime.now(timezone.utc)
    schedule = due > now + timedelta(minutes=11) and due < now + timedelta(days=29)
    ids = []
    for name in spec["images"]:
        if not (folder / name).exists():
            die(f"{folder.name}: image {name} not found")
        data = {"url": raw_url(folder, name), "published": "false", "access_token": token}
        if schedule:
            data["temporary"] = "true"
        ids.append(graph("POST", f"{PAGE_ID}/photos", data=data)["id"])
    payload = {"message": fb.get("caption", ""), "access_token": token}
    for i, mid in enumerate(ids):
        payload[f"attached_media[{i}]"] = json.dumps({"media_fbid": mid})
    if schedule:
        payload["published"] = "false"
        payload["scheduled_publish_time"] = str(int(due.timestamp()))
    post = graph("POST", f"{PAGE_ID}/feed", data=payload)
    return {"id": post["id"], "state": "scheduled" if schedule else "published"}


def publish_instagram_carousel(token, folder, spec):
    """Instagram carousel from spec['images'] (JPEG, public GitHub raw URLs)."""
    ig = spec.get("instagram") or {}
    children = []
    for name in spec["images"]:
        c = graph("POST", f"{IG_ID}/media", data={"image_url": raw_url(folder, name),
                                                  "is_carousel_item": "true", "access_token": token})
        children.append(c["id"])
    cont = graph("POST", f"{IG_ID}/media", data={"media_type": "CAROUSEL", "children": ",".join(children),
                                                 "caption": ig.get("caption", ""), "access_token": token})
    for _ in range(30):
        st = graph("GET", cont["id"], params={"fields": "status_code", "access_token": token})
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            die(f"{folder.name}: instagram carousel {st.get('status_code')}")
        time.sleep(10)
    else:
        die(f"{folder.name}: instagram carousel not ready in time")
    pub = graph("POST", f"{IG_ID}/media_publish", data={"creation_id": cont["id"], "access_token": token})
    return {"id": pub["id"], "state": "published"}


def main():
    if not SECRET:
        die("META_LONG_TOKEN secret is empty")
    token = resolve_page_token(SECRET)
    describe_token(SECRET)
    posts = load_posts()
    print(f"found {len(posts)} post folder(s); mode={MODE}")
    now = datetime.now(timezone.utc)
    for folder, spec, status, status_file in posts:
        # Posts created while the app was in Development mode are only visible to app admins: delete, then re-post
        if MODE == "publish" and "facebook_devmode" in status:
            try:
                graph("DELETE", status["facebook_devmode"]["id"], params={"access_token": token})
                print(f"- {folder.name}: deleted dev-mode facebook post {status['facebook_devmode']['id']}")
            except PublishError as e:
                print(f"- {folder.name}: could not delete dev-mode post ({e})")
            status.pop("facebook_devmode")
            status_file.write_text(json.dumps(status, indent=2, ensure_ascii=False))
        try:
            due = datetime.fromisoformat(spec["publish_at"])
        except (KeyError, ValueError):
            print(f"- {folder.name}: invalid or missing publish_at, skipped")
            continue
        todo = []
        if "facebook" in spec and "facebook" not in status and due < now + timedelta(days=29):
            todo.append("facebook")
        if "instagram" in spec and "instagram" not in status and due <= now:
            todo.append("instagram")
        print(f"- {folder.name}: due {due.isoformat()} todo={todo or 'nothing'}")
        if MODE != "publish":
            continue
        album = bool(spec.get("images"))
        for platform in todo:
            try:
                if platform == "facebook":
                    if album:
                        res = publish_facebook_album(token, folder, spec, due)
                    elif spec["facebook"].get("type") == "video":
                        res = publish_facebook_video(token, folder, spec, due)
                    else:
                        res = publish_facebook(token, folder, spec, due)
                else:
                    res = publish_instagram_carousel(token, folder, spec) if album else publish_instagram(token, folder, spec)
            except PublishError as e:  # one failed post must not block the others or the status commit
                print(f"  ERROR {platform}: {e}")
                continue
            status[platform] = res
            status_file.write_text(json.dumps(status, indent=2, ensure_ascii=False))
            print(f"  {platform}: {status[platform]['state']}")


if __name__ == "__main__":
    try:
        main()
    except PublishError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
