#!/usr/bin/env python3
"""Gộp FB/IG (stats/meta/latest.json) + YouTube/TikTok (Buffer list_posts includeMetrics=true, lưu JSON)
thành snapshot ngày nghichamofficial/3-contents/_stats/daily/YYYY-MM-DD.json, rồi stats_history.py gộp thành history.json.

Gắn bài với tập (thư mục 3-contents/<folder>):
- FB/IG: theo id trong 3-contents/<folder>/status.json (do publish_meta.py ghi), dự phòng bằng dòng đầu caption.
- YouTube/TikTok: theo tên thư mục nằm trong link video của bài Buffer, dự phòng bằng dòng đầu caption.

Dùng: stats_merge.py --buffer /tmp/buffer.json [--date YYYY-MM-DD]
"""
import argparse, glob, json, os, re, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CHANNEL = os.environ.get("CHANNEL", "nghichamofficial")

NC = os.path.join(ROOT, CHANNEL)
STATS = os.path.join(NC, "3-contents", "_stats")
VN = dt.timezone(dt.timedelta(hours=7))
CHANNELS = {
    "facebook": "https://www.facebook.com/profile.php?id=1512567828603978",
    "instagram": "https://www.instagram.com/solieunhadat/",
    "youtube": "https://www.youtube.com/channel/UCxIhWAG5qyda1Kr8OzqBBsQ/videos",
    "tiktok": "https://www.tiktok.com/@solieunhadat",
}
BUFFER_SERVICES = ("youtube", "tiktok")


def iso_vn(s):
    if not s:
        return None
    s = s.replace("Z", "+00:00")
    if re.search(r"[+-]\d{4}$", s):
        s = s[:-2] + ":" + s[-2:]
    return dt.datetime.fromisoformat(s).astimezone(VN).isoformat(timespec="minutes")


def num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def first_num(d, *keys):
    """Số đầu tiên có trong d: reels và video thường của Facebook dùng tên chỉ số khác nhau."""
    return next((num(d[k]) for k in keys if num(d.get(k)) is not None), None)


def fb_shares(kind, i):
    """Reels và video thường ghi lượt chia sẻ ở hai chỉ số khác nhau; không có thì để trống, không ghi 0."""
    if not i:
        return None
    if kind == "video":
        return num((i.get("total_video_stories_by_action_type") or {}).get("share"))
    return num((i.get("post_video_social_actions") or {}).get("SHARE", 0))


def per(v, unit):
    return v / unit if v else None


def first_line(t):
    return next((l.strip() for l in (t or "").splitlines() if l.strip()), "")


def load_cases():
    """Mỗi thư mục 3-contents/<folder> có post.json là một tập."""
    cases = []
    for spec in sorted(glob.glob(os.path.join(NC, "3-contents", "*", "post.json"))):
        folder = os.path.basename(os.path.dirname(spec))
        p = json.load(open(spec, encoding="utf-8"))
        st_path = os.path.join(os.path.dirname(spec), "status.json")
        st = json.load(open(st_path, encoding="utf-8")) if os.path.exists(st_path) else {}
        cap = (p.get("facebook") or p.get("instagram") or {}).get("caption", "")
        hook = first_line(cap)[:140]
        cases.append({"case": folder, "label": p.get("title") or (hook[:48] + ("…" if len(hook) > 48 else "")) or folder,
                      "made": (p.get("publish_at") or "")[:10], "hook": hook,
                      # khóa để dashboard gắn bài Buffer trực tiếp: dòng hook (dashboard tách theo dấu phẩy, mọi cụm đều nằm trong caption)
                      "companies": hook,
                      "fb_id": (st.get("facebook") or {}).get("id"), "ig_id": (st.get("instagram") or {}).get("id"),
                      "fb_scheduled": (st.get("facebook") or {}).get("state") == "scheduled",
                      "publish_at": p.get("publish_at"), "spec": p,
                      "type": "S" if p.get("video") else "C" if p.get("images") else None})
    return cases


def match_text(text, cases):
    t = (text or "").upper()
    for c in cases:
        if c["hook"] and c["hook"].upper() in t:
            return c["case"]
    return None


def meta_rows(meta, cases):
    by_fb = {c["fb_id"]: c["case"] for c in cases if c["fb_id"]}
    by_ig = {c["ig_id"]: c["case"] for c in cases if c["ig_id"]}
    by_publish = {c["case"]: c["publish_at"] for c in cases if c["publish_at"]}
    rows = []
    for p in meta.get("facebook", {}).get("posts", []):
        i = p.get("insights") or {}
        case = by_fb.get(p["id"]) or match_text(p.get("caption"), cases)
        # created_time của reel hẹn giờ là lúc tạo lịch, không phải lúc đăng: ưu tiên giờ hẹn trong post.json
        pub = iso_vn(by_publish[case]) if case in by_publish else iso_vn(p.get("created_time"))
        rows.append({"text": p.get("caption"), "platform": "facebook", "case": case,
                     "post_id": p["id"], "published_at": pub, "url": p.get("url"),
                     "views": first_num(i, "fb_reels_total_plays", "blue_reels_play_count", "total_video_views"),
                     "reach": first_num(i, "post_impressions_unique", "total_video_views_unique"),
                     "likes": num(p.get("likes")), "comments": num(p.get("comments")),
                     "shares": fb_shares(p.get("kind"), i), "saves": None,
                     "new_followers": num(i.get("post_video_followers")),
                     "ret3": num((i.get("post_video_retention_graph") or {}).get("3")),
                     "avg_watch_s": per(first_num(i, "post_video_avg_time_watched", "total_video_avg_time_watched"), 1000),
                     "watch_min": per(first_num(i, "post_video_view_time", "total_video_view_total_time"), 60000),
                     "metrics_note": "chưa đọc được insights FB" if p.get("insights_error") else None})
    for p in meta.get("facebook", {}).get("feed_posts", []):
        i = p.get("insights") or {}
        rows.append({"is_carousel": True, "text": p.get("caption"), "platform": "facebook", "case": by_fb.get(p["id"]) or match_text(p.get("caption"), cases),
                     "post_id": p["id"], "published_at": iso_vn(p.get("created_time")), "url": p.get("url"),
                     "views": num(i.get("post_media_view") if i.get("post_media_view") is not None else i.get("post_impressions")),
                     "reach": num(i.get("post_total_media_view_unique") if i.get("post_total_media_view_unique") is not None
                                  else i.get("post_impressions_unique")),
                     "likes": num(p.get("likes")), "comments": num(p.get("comments")),
                     "shares": num(p.get("shares")), "saves": None, "ret3": None,
                     "avg_watch_s": None, "watch_min": None,
                     "metrics_note": "chưa đọc được insights bài thường FB" if p.get("insights_error") else None})
    got = {r["case"] for r in rows}
    for c in cases:  # bài FB đã đăng theo status.json nhưng Meta không cho đọc: vẫn hiện, không ghi nhầm "Chưa đăng"
        if c["fb_id"] and c["case"] not in got and not (c["publish_at"] and dt.datetime.fromisoformat(c["publish_at"]) > dt.datetime.now(VN)):
            rows.append({"platform": "facebook", "case": c["case"], "post_id": c["fb_id"], "published_at": iso_vn(c["publish_at"]),
                         "url": f"https://www.facebook.com/{c['fb_id']}", **dict.fromkeys(
                             ("views", "reach", "likes", "comments", "shares", "saves", "ret3", "avg_watch_s", "watch_min")),
                         "metrics_note": "Meta chưa cho đọc số bài này"})
    for p in meta.get("instagram", {}).get("posts", []):
        i = p.get("insights") or {}
        rows.append({"is_carousel": p.get("type") == "FEED", "text": p.get("caption"), "platform": "instagram", "case": by_ig.get(p["id"]) or match_text(p.get("caption"), cases),
                     "post_id": p["id"], "published_at": iso_vn(p.get("created_time")), "url": p.get("url"),
                     "views": num(i.get("views")), "reach": num(i.get("reach")),
                     "likes": num(p.get("likes")), "comments": num(p.get("comments")),
                     "shares": num(i.get("shares")), "saves": num(i.get("saved")), "ret3": None,
                     "skip_rate": num(i.get("reels_skip_rate")),
                     "avg_watch_s": (i["ig_reels_avg_watch_time"] / 1000) if num(i.get("ig_reels_avg_watch_time")) else None,
                     "watch_min": (i["ig_reels_video_view_total_time"] / 60000) if num(i.get("ig_reels_video_view_total_time")) else None,
                     "metrics_note": "chưa đọc được insights IG (thiếu instagram_manage_insights?)" if p.get("insights_error") else None})
    return rows


def buffer_nodes(buf):
    nodes = buf.get("edges", buf) if isinstance(buf, dict) else buf
    return [n.get("node", n) for n in nodes]


def buffer_case(n, cases):
    srcs = " ".join(a.get("source", "") for a in n.get("assets") or [])
    for c in cases:
        if f"/{c['case']}/" in srcs:
            return c["case"]
    return match_text(n.get("text"), cases)


def buffer_rows(buf, cases):
    lp = os.path.join(STATS, "links.json")
    links = json.load(open(lp, encoding="utf-8")) if os.path.exists(lp) else {}
    rows = []
    for n in buffer_nodes(buf):
        plat = n.get("channelService")
        if plat not in BUFFER_SERVICES or n.get("status") != "sent":
            continue
        m = {x["type"]: x.get("value") for x in n.get("metrics") or []}
        rows.append({"text": n.get("text"), "platform": plat, "case": buffer_case(n, cases), "post_id": n["id"],
                     "published_at": iso_vn(n.get("sentAt") or n.get("dueAt")),
                     "url": n.get("externalLink") or links.get(n["id"]) or CHANNELS[plat],
                     "views": num(m.get("views")), "reach": num(m.get("reach")),
                     "likes": num(m.get("reactions") if m.get("reactions") is not None else m.get("likes")),
                     "comments": num(m.get("comments")), "shares": num(m.get("shares")), "saves": None, "ret3": None,
                     "avg_watch_s": num(m.get("averageTimeWatched")), "watch_min": num(m.get("totalTimeWatched")),
                     "metrics_at": iso_vn(n.get("metricsUpdatedAt")), "metrics_note": None})
    return rows


def sync_status(rows, meta, yt, tt=None):
    """Lần đồng bộ gần nhất của từng nền tảng. pending = có bài đăng sau lần nền tảng trả số (Buffer đồng bộ trễ)."""
    out = {}
    for plat in ("facebook", "instagram"):
        ok = not (meta.get(plat) or {}).get("error")
        out[plat] = {"synced_at": meta.get("collected_at") if ok else None, "pending": 0}
    for plat in BUFFER_SERVICES:
        rs = [r for r in rows if r["platform"] == plat]
        at = [r["metrics_at"] for r in rs if r.get("metrics_at")]
        if plat == "youtube" and yt and yt.get("collected_at"):
            at.append(iso_vn(yt["collected_at"]))
        pending = sum(1 for r in rs if r.get("published_at") and (r.get("metrics_at") or "") < r["published_at"])
        out[plat] = {"synced_at": max(at) if at else None, "pending": pending}
    if tt:
        out["tiktok"] = {"synced_at": iso_vn(tt["collected_at"]), "pending": 0}
    return out


def load_youtube(path):
    if path and os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    return None


def apply_youtube(rows, buf, yt, cases):
    """Ghi đè số YouTube của Buffer (trễ ~1-3 ngày) bằng số trực tiếp từ YouTube. Gắn video theo giờ đăng, dự phòng theo caption.
    Video đăng thẳng trong YouTube Studio (không qua Buffer) được thêm thành dòng mới."""
    if not yt or not yt.get("videos"):
        return
    sent = {n["id"]: n for n in buffer_nodes(buf) if n.get("channelService") == "youtube"}
    used = set()
    for r in rows:
        if r["platform"] != "youtube":
            continue
        n = sent.get(r["post_id"]) or {}
        t0 = n.get("sentAt") or n.get("dueAt")
        hook = first_line(n.get("text")).upper()
        best = None
        for v in yt["videos"]:
            same_text = hook and hook in ((v.get("description") or "") + " " + (v.get("title") or "")).upper()
            close = False
            if t0 and v.get("published_at"):
                a = dt.datetime.fromisoformat(t0.replace("Z", "+00:00"))
                b = dt.datetime.fromisoformat(v["published_at"].replace("Z", "+00:00"))
                close = abs((a - b).total_seconds()) < 1800
            if same_text or close:
                best = v
                break
        if best:
            used.add(best["id"])
            for k in ("views", "likes", "comments"):
                if best.get(k) is not None:
                    r[k] = best[k]
            r["url"] = f"https://www.youtube.com/shorts/{best['id']}"
            r["metrics_at"] = iso_vn(yt.get("collected_at"))
            r["metrics_note"] = "số trực tiếp từ YouTube"
    for v in yt["videos"]:
        if v["id"] in used:
            continue
        text = (v.get("description") or "") + "\n" + (v.get("title") or "")
        rows.append({"text": v.get("title"), "platform": "youtube", "case": match_text(text, cases), "post_id": v["id"],
                     "published_at": iso_vn(v.get("published_at")), "url": f"https://www.youtube.com/watch?v={v['id']}",
                     "views": num(v.get("views")), "reach": None, "likes": num(v.get("likes")),
                     "comments": num(v.get("comments")), "shares": None, "saves": None, "ret3": None,
                     "avg_watch_s": None, "watch_min": None, "metrics_at": iso_vn(yt.get("collected_at")),
                     "metrics_note": "số trực tiếp từ YouTube"})


def apply_tiktok(rows, tt, cases):
    """Số trực tiếp từ TikTok thay số Buffer (Buffer đồng bộ trễ). Gắn theo id video trong link, dự phòng theo giờ đăng."""
    if not tt:
        return
    used = set()
    for r in rows:
        if r["platform"] != "tiktok":
            continue
        v = next((v for v in tt["videos"] if v["id"] in (r.get("url") or "")), None)
        v = v or next((v for v in tt["videos"] if v["id"] not in used and near(iso_vn(v["published_at"]), r["published_at"], 20)), None)
        if not v:
            continue
        used.add(v["id"])
        for k in ("views", "likes", "comments", "shares"):
            if v.get(k) is not None:
                r[k] = v[k]
        r["url"] = v.get("url") or r["url"]
        r["metrics_at"] = iso_vn(tt["collected_at"])
        r["metrics_note"] = "số trực tiếp từ TikTok"
    for v in tt["videos"]:
        if v["id"] in used:
            continue
        rows.append({"text": v["title"], "platform": "tiktok", "case": match_text(v["title"], cases), "post_id": v["id"],
                     "published_at": iso_vn(v["published_at"]), "url": v.get("url"), "views": num(v.get("views")), "reach": None,
                     "likes": num(v.get("likes")), "comments": num(v.get("comments")), "shares": num(v.get("shares")),
                     "saves": None, "ret3": None, "avg_watch_s": None, "watch_min": None,
                     "metrics_at": iso_vn(tt["collected_at"]), "metrics_note": "số trực tiếp từ TikTok"})


def near(a, b, minutes=45):
    return bool(a and b) and abs((dt.datetime.fromisoformat(a) - dt.datetime.fromisoformat(b)).total_seconds()) <= minutes * 60


def adopt_orphans(rows, cases):
    """Bài đã đăng mà chưa gắn được với thư mục nào vẫn phải hiện trên dashboard: gắn theo giờ hẹn trong post.json,
    không có thì tự tạo một tập mới, gộp các nền tảng có cùng dòng đầu hoặc đăng cách nhau dưới 45 phút."""
    auto = []
    for r in sorted((r for r in rows if not r["case"]), key=lambda r: r["published_at"] or ""):
        line, at = first_line(r.get("text")), r["published_at"]
        taken = {x["case"] for x in rows if x["platform"] == r["platform"] and x["case"]}
        c = next((c for c in cases if c["case"] not in taken and near(iso_vn(c["publish_at"]), at)), None)
        c = c or next((c for c in auto if c["case"] not in taken
                       and ((line and line.upper() == c["hook"].upper()) or near(c["publish_at"], at))), None)
        if not c:
            c = {"case": f"{(at or '')[:10]}-auto-{r['post_id']}", "label": line[:80] or "Bài chưa có tiêu đề",
                 "made": (at or "")[:10], "hook": line[:140], "companies": line[:140], "publish_at": at, "type": None}
            auto.append(c)
        r["case"] = c["case"]
        if c in auto:  # thẻ is_carousel chỉ có ở FB/IG; carousel lên YT/TT dưới dạng short video
            c["type"] = "C" if r.get("is_carousel") else c["type"] or "S"
    for c in auto:  # video FB hẹn giờ trả created_time là lúc tạo lịch: lấy giờ đăng của nền tảng khác
        rs = [r for r in rows if r["case"] == c["case"] and r["published_at"]]
        others = [r["published_at"] for r in rs if r["platform"] != "facebook"]
        for r in rs:
            if others and r["platform"] == "facebook" and r["published_at"] < min(others) and not near(r["published_at"], min(others), 5):
                r["published_at"] = min(others)
                c["publish_at"], c["made"] = min(others), min(others)[:10]
    return auto


def schedules(buf, cases, now):
    out, alerts = [], []
    for n in buffer_nodes(buf):
        if n.get("status") == "scheduled" and n.get("channelService") in BUFFER_SERVICES:
            out.append({"case": buffer_case(n, cases), "platform": n["channelService"], "due": iso_vn(n.get("dueAt")), "via": "Buffer"})
    for c in cases:
        if not c["publish_at"]:
            continue
        due = dt.datetime.fromisoformat(c["publish_at"])
        st_ids = {"facebook": c["fb_id"], "instagram": c["ig_id"]}
        for plat in ("facebook", "instagram"):
            if plat not in c["spec"]:
                continue
            if st_ids[plat] and not (plat == "facebook" and c["fb_scheduled"] and due > now):
                continue
            if due < now - dt.timedelta(hours=2) and not st_ids[plat]:
                alerts.append(f"{c['label']}: hẹn {plat} lúc {due.astimezone(VN):%H:%M %d/%m} nhưng workflow publish-meta chưa đăng")
            else:
                out.append({"case": c["case"], "platform": plat, "due": iso_vn(c["publish_at"]), "via": "API (GitHub)"})
    return sorted(out, key=lambda r: r["due"] or ""), alerts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buffer", required=True)
    ap.add_argument("--meta", default=os.path.join(STATS, "meta", "latest.json"))
    ap.add_argument("--youtube", default=os.path.join(STATS, "youtube", "latest.json"))
    ap.add_argument("--tiktok", default=os.path.join(STATS, "tiktok", "latest.json"))
    ap.add_argument("--date")
    a = ap.parse_args()
    now = dt.datetime.now(VN)
    date = a.date or now.strftime("%Y-%m-%d")
    cases = load_cases()
    meta = json.load(open(a.meta, encoding="utf-8")) if os.path.exists(a.meta) else {}
    buf = json.load(open(a.buffer, encoding="utf-8"))
    rows = meta_rows(meta, cases) + buffer_rows(buf, cases)
    yt = load_youtube(a.youtube)
    apply_youtube(rows, buf, yt, cases)
    tt = load_youtube(a.tiktok)
    apply_tiktok(rows, tt, cases)
    sched, alerts = schedules(buf, cases, now)
    cases += adopt_orphans(rows, cases)
    for r in rows:
        r.pop("text", None)
        r.pop("is_carousel", None)
    rows.sort(key=lambda r: (r["case"] or "zz", r["platform"]))
    fb, ig = meta.get("facebook", {}), meta.get("instagram", {})
    for k, v in (("facebook", fb), ("instagram", ig)):
        if v.get("error"):
            alerts.append(f"Lỗi đọc {k}: {v['error']}")
    if fb.get("feed_error"):
        print("feed_error:", fb["feed_error"])
        alerts.append("Chưa đọc được số của carousel trên Facebook: Meta chưa cấp quyền đọc bài ảnh của trang cho app. Video và Reels không bị ảnh hưởng.")
    if fb.get("videos_error"):
        alerts.append(f"Lỗi đọc video thường facebook: {fb['videos_error']}")
    if meta.get("collected_at", "")[:10] != date:
        alerts.append(f"Số FB/IG là của lần chụp {meta.get('collected_at', 'chưa có')}, không phải hôm nay")
    ig_user = (ig.get("account") or {}).get("username")
    snap = {
        "date": date, "collected_at": now.isoformat(timespec="minutes"), "meta_collected_at": meta.get("collected_at"),
        "channels": {
            "facebook": {"followers": num((fb.get("page") or {}).get("followers_count")), "url": CHANNELS["facebook"],
                         "profile_views": num((fb.get("daily") or {}).get("page_views_total"))},
            "instagram": {"followers": num((ig.get("account") or {}).get("followers_count")),
                          "profile_views": num((ig.get("daily") or {}).get("profile_views")),
                          "link_taps": num((ig.get("daily") or {}).get("profile_links_taps")),
                          "url": f"https://www.instagram.com/{ig_user}/" if ig_user else CHANNELS["instagram"]},
            "youtube": {"followers": (yt or {}).get("subscribers"), "url": CHANNELS["youtube"]},
            "tiktok": {"followers": (tt or {}).get("followers"), "url": CHANNELS["tiktok"]},
        },
        "cases": [{k: c[k] for k in ("case", "label", "made", "hook", "companies", "type")} for c in cases],
        "posts": rows, "alerts": alerts, "schedule": sched,
    }
    for plat, s in sync_status(rows, meta, yt, tt).items():
        snap["channels"][plat].update(s)
    d = os.path.join(STATS, "daily")
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, f"{date}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(snap, f, ensure_ascii=False, indent=1)
    print(path)
    for r in rows:
        print(r["case"], r["platform"], r["published_at"], "views", r["views"], "likes", r["likes"], r["metrics_note"] or "")
    for x in alerts:
        print("ALERT", x)


if __name__ == "__main__":
    main()
