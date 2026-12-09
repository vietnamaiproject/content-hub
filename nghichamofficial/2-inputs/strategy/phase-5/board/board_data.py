"""Single source for the Production Board: writes board.json (Artifact data) and ../00-production-board.md.
Run: python3 nghichamofficial/2-inputs/strategy/phase-5/board/board_data.py"""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
GH = "https://github.com/vietnamaiproject/content-hub/blob/main/nghichamofficial/"
GT = "https://github.com/vietnamaiproject/content-hub/tree/main/nghichamofficial/"
UPDATED = "2026-12-09"
F = ["g1","g2","claim","storyboard","visual_dir","visual_assets","voice","subtitle","build","tech_qc","content_qc","g4","g5"]
LAB = {"g1":"G1 Concept","g2":"G2 Script","claim":"Research/Claim","storyboard":"Storyboard","visual_dir":"Visual direction","visual_assets":"Visual assets","voice":"Voice/TTS","subtitle":"Subtitle","build":"Edit/Build","tech_qc":"Technical QC","content_qc":"Content QC","g4":"G4 Prototype","g5":"G5 Publish"}
NS = {k: "Not Started" for k in F}
def item(i, pillar, angle, title, promise, fmt, day, plats, style, **kw):
    d = dict(id=i, pillar=pillar, angle=angle, title=title, promise=promise, format=fmt, day=day, platforms=plats, style=style,
             builds=kw.pop("builds", 1 if fmt == "Short" else 0), slides=kw.pop("slides", 0),
             distributions=kw.pop("distributions", 4 if fmt == "Short" else 1), current="Not Started", blockers="", decisions="",
             links="", time="", note="", **NS)
    d.update(kw); return d
SH = "TikTok · YouTube Shorts · Facebook Reels · Instagram Reels"
VD = "Owner Approved"  # brand guideline (08/12/2026) shared visual direction
ITEMS = [
 item("S2","P1","A01","Bạn không lười, bạn chỉ đang bắt đầu quá to","Biết cách bắt đầu một việc trong 2 phút","Short","Day 1",SH,"Reframe",builds=1,
   g1="Owner Approved", g2="Owner Approved", claim="Owner Approved", storyboard="Owner Approved", visual_dir=VD, visual_assets="Owner Approved",
   voice="Owner Approved", subtitle="Owner Approved", build="QC Passed", tech_qc="QC Passed", content_qc="Owner Approved", g4="Owner Approved", g5="Owner Approved", current="Owner Approved",
   blockers="", decisions="Đã duyệt (chủ dự án, 07/12/2026). Đã lên lịch 08/12/2026 21:30 (GMT+7): YouTube Shorts + TikTok qua Buffer; Facebook Reels + Instagram Reels qua post.json",
   links=" · ".join([f"[Thư mục đăng]({GT}3-contents/2026-12-08-s2-quy-tac-2-phut)", f"[Caption]({GH}3-contents/2026-12-08-s2-quy-tac-2-phut/caption.md)",
     f"[Script giọng]({GH}3-contents/2026-12-08-s2-quy-tac-2-phut/voice-script.txt)", f"[Khung hình v4]({GT}2-inputs/atomic-habits/S2/frames-v4)"]),
   time="Chưa đo", note="Pilot short #1 · một hook, một bản video cho mọi nền tảng · giọng Duyên Hà My (VieNeu) + nhạc Poor, But Happy (CC0) · 64,3 s"),
 item("C1","P3","A18","Lỡ quên 1 ngày? Thử 4 cách này","Kế hoạch quay lại sau khi lỡ ngày","Carousel","Day 3","Instagram · Facebook · TikTok · YouTube Shorts (slideshow)","Công cụ/checklist",slides=7,distributions=4,
   g1="Owner Approved", g2="Owner Approved", claim="Owner Approved", storyboard="Owner Approved", visual_dir=VD, visual_assets="Owner Approved",
   voice="N/A", subtitle="N/A", build="Owner Approved", tech_qc="QC Passed", content_qc="Owner Approved", g4="Owner Approved", g5="Owner Approved", current="Owner Approved",
   decisions="Đã duyệt G1–G5 (08/12/2026). Lên lịch 09/12/2026 11:30: Instagram carousel + Facebook nhiều ảnh (post.json), TikTok bài ảnh + YouTube Shorts slideshow (Buffer)",
   links=" · ".join([f"[Brief]({GH}2-inputs/atomic-habits/C1/01-g1-concept-brief.md)", f"[7 slide]({GH}2-inputs/atomic-habits/C1/02-g2-slide-content.md)",
     f"[PNG]({GT}2-inputs/atomic-habits/C1/slides-v6)", f"[Caption]({GH}2-inputs/atomic-habits/C1/03-caption-instagram.md)", f"[QC]({GH}2-inputs/atomic-habits/C1/04-qc-report.md)"]),
   time="~9 phút (Claude, đến bản thử); duyệt chưa đo", note="Pilot carousel #1 · claim Lally đã hiệu chỉnh, không dùng 66 ngày"),
 item("S5","P1","A08","Mua 3 khóa học, sao vẫn chưa giỏi","Phân biệt “chuẩn bị” và “làm”: thực hành tiếng Anh 2 phút","Short","Day 2",SH,"Thí nghiệm 2 phút",builds=1,
   g1="Owner Approved", g2="Owner Approved", claim="Owner Approved", storyboard="Owner Approved", visual_dir=VD, visual_assets="Owner Approved",
   voice="Owner Approved", subtitle="Owner Approved", build="QC Passed", tech_qc="QC Passed", content_qc="Owner Approved", g4="Owner Approved", g5="Owner Approved", current="Owner Approved",
   blockers="", decisions="Đã duyệt video + caption (chủ dự án, 08/12/2026). Lên lịch 09/12/2026 21:00 (GMT+7): YouTube Shorts + TikTok qua Buffer; Facebook Reels + Instagram Reels qua post.json",
   links=" · ".join([f"[Thư mục đăng]({GT}3-contents/2026-12-09-s5-ba-khoa-tieng-anh)", f"[Caption]({GH}3-contents/2026-12-09-s5-ba-khoa-tieng-anh/caption.md)",
     f"[Script giọng]({GH}3-contents/2026-12-09-s5-ba-khoa-tieng-anh/voice-script.txt)", f"[Brief]({GH}2-inputs/atomic-habits/S5/01-g1-concept-brief.md)"]),
   time="Chưa đo", note="Nền minh họa do ChatGPT vẽ + Claude đặt chữ · giọng Duyên Hà My + nhạc Poor, But Happy · 41,5 s · hook caption in hoa, ngắn"),
 item("S1","P3","A16","Vì sao có lúc bạn bỏ cuộc?","Hiểu vì sao kế hoạch vỡ sau vài ngày; có sẵn phương án dự phòng cho ngày tệ mà không bỏ kế hoạch chính","Short","11/12, 21:30",SH,"Problem–Solution",
   g1="Owner Approved", g2="Owner Approved", visual_dir=VD, current="Scheduled",
   decisions="G1 v3 và G2 v2 đã duyệt (08/12/2026); G2 v3 (7 cảnh) chủ dự án chỉ đạo dựng. Chủ dự án ra lệnh lên lịch 11/12 21:30 trên 4 nền tảng (15:26, 08/12/2026); video bản chưa có nhạc nền, thay được trước giờ đăng",
   links=" · ".join([f"[Brief G1]({GH}2-inputs/atomic-habits/S1/01-g1-concept-brief.md)", f"[Script G2 v3]({GH}2-inputs/atomic-habits/S1/02-g2-script.md)", f"[Bài đăng]({GH}3-contents/2026-12-11-s1-vi-sao-bo-cuoc/caption.md)"]),
   note="Cho người đã bắt đầu rồi bỏ (khác S2) · kế hoạch chính 5 km + phương án dự phòng đi bộ 10 phút cho ngày tệ · CTA: Phương án dự phòng cho ngày tệ của bạn là gì?"),
 item("C2","P2","A10+A12","Phòng ngủ ít điện thoại hơn: 6 thay đổi nhỏ","Sắp xếp lại phòng ngủ để ít lướt điện thoại hơn, không cần ý chí","Carousel","Day 10","Instagram · Facebook · TikTok · YouTube Shorts (slideshow)","Công cụ/checklist",slides=8,distributions=4,
   g1="Owner Approved", g2="Owner Approved", claim="Owner Approved", storyboard="Owner Approved", visual_dir=VD, visual_assets="Owner Approved",
   voice="N/A", subtitle="N/A", build="Owner Approved", tech_qc="QC Passed", content_qc="Owner Approved", g4="Owner Approved", g5="Owner Approved", current="Owner Approved",
   decisions="G2 (v2) và G4 (slides-v1) duyệt 08/12/2026. Lên lịch 10/12/2026 11:30: Instagram + Facebook (post.json), TikTok bài ảnh + YouTube Shorts slideshow (Buffer)",
   links=" · ".join([f"[Slide]({GH}2-inputs/atomic-habits/C2/02-g2-slide-content.md)", f"[PNG]({GT}2-inputs/atomic-habits/C2/slides-v1)", f"[Caption]({GH}2-inputs/atomic-habits/C2/03-caption-instagram.md)"]),
   note="Đổi lịch từ Day 10 20:00 sang 10/12 11:30"),
 item("S3","P2","A09","Bạn có biết vì sao mình vừa mở điện thoại không?","Nhận ra vòng lặp khiến bạn cầm máy","Short","10/12 21:30",SH,"Giải thích hành vi",builds=1,
   g1="Owner Approved", g2="Owner Approved", claim="Owner Approved", storyboard="Owner Approved", visual_dir=VD, visual_assets="Owner Approved",
   voice="Owner Approved", subtitle="Owner Approved", build="QC Passed", tech_qc="QC Passed", content_qc="Owner Approved", g4="Owner Approved", g5="Scheduled", current="Scheduled",
   decisions="Chủ dự án duyệt video và ra lệnh lên lịch 09/12/2026 ('tốt! đẩy lên github đi' + schedule 21:30 10/12). 4 nền tảng: Facebook Reels + Instagram Reels qua post.json; TikTok + YouTube Shorts qua Buffer",
   links=" · ".join([f"[Thư mục đăng]({GT}3-contents/2026-12-10-s3-dien-thoai-vong-lap)", f"[Caption]({GH}3-contents/2026-12-10-s3-dien-thoai-vong-lap/caption.md)",
     f"[Script giọng]({GH}3-contents/2026-12-10-s3-dien-thoai-vong-lap/voice-script.txt)", f"[Brief G1 v2]({GH}2-inputs/atomic-habits/S3/01-g1-concept-brief.md)", f"[Script G2]({GH}2-inputs/atomic-habits/S3/02-g2-script.md)"]),
   time="56,1 s", note="Một CTA gắn nội dung · Duhigg 3 bước, Clear 4 giai đoạn · không nghiện/dopamine · giọng Duyên Hà My + nhạc Poor, But Happy 18% · logo nhỏ góc trên phải"),
 item("S6","P5","A31","1% mỗi ngày: đúng lý thuyết, sai thực tế","Hiểu ý “1% mỗi ngày” đúng ở đâu và giới hạn ở đâu","Short","12/12 21:30",SH,"Review công bằng",builds=1,
   g1="Owner Approved", g2="Owner Approved", claim="Owner Approved", storyboard="Owner Approved", visual_dir=VD, visual_assets="Owner Approved",
   voice="Owner Approved", subtitle="Owner Approved", build="QC Passed", tech_qc="QC Passed", content_qc="Owner Approved", g4="Owner Approved", g5="Scheduled", current="Scheduled",
   decisions="G2 duyệt 09/12/2026; chủ dự án duyệt video v1 ('tốt rồi') và ra lệnh lên lịch 12/12 21:30 trên 4 nền tảng: Facebook Reels + Instagram Reels qua post.json; TikTok + YouTube Shorts qua Buffer (21:20, 09/12/2026). Hook 3,35 s giữ nguyên theo chủ dự án",
   links=" · ".join([f"[Thư mục đăng]({GT}3-contents/2026-12-12-s6-1-phan-tram)", f"[Caption]({GH}3-contents/2026-12-12-s6-1-phan-tram/caption.md)",
     f"[Script giọng]({GH}3-contents/2026-12-12-s6-1-phan-tram/voice-script.txt)", f"[Script G2]({GH}2-inputs/atomic-habits/S6/02-g2-script.md)"]),
   time="46,9 s", note="Ảnh nền do Claude vẽ SVG (ChatGPT hết quota ảnh) · giọng Duyên Hà My + nhạc Poor, But Happy 18% · hook 3,35 s vượt mốc 3 s · phản biện 1% là cách nhìn của Nghĩ Chậm, không phải kết luận của sách"),
 item("S4","P3","A17","21 ngày để tạo thói quen? Sai rồi","Biết sự thật về thời gian tạo thói quen","Short","Day 19",SH,"Myth check", claim="Draft", note="Sổ claim Lally đã hiệu chỉnh: trung vị 66 ngày ở nhóm 39 người"),
 item("C3","P1","A04","Một câu biến “để mai” thành kế hoạch thật","Công thức một câu để viết kế hoạch có giờ và địa điểm","Carousel","Day 21","Instagram · Facebook · TikTok · YouTube Shorts (slideshow)","Công cụ/checklist",slides=7,distributions=4,
   g1="Owner Approved", g2="Owner Approved", claim="Owner Approved", storyboard="Owner Approved", visual_dir=VD, visual_assets="Owner Approved",
   voice="Owner Approved", subtitle="N/A", build="QC Passed", tech_qc="QC Passed", content_qc="Owner Approved", g4="Owner Approved", g5="Scheduled", current="Scheduled",
   links=" · ".join([f"[Brief G1]({GH}2-inputs/atomic-habits/C3/01-g1-concept-brief.md)", f"[Slide G2]({GH}2-inputs/atomic-habits/C3/02-g2-slide-content.md)", f"[Bài đăng]({GH}3-contents/2026-12-11-tuan-sau-minh-se-tap/caption.txt)"]),
   note="Không dùng 91%/35% · đăng 11/12 11:30 · video 50,5 s giọng Duyên Hà My + nhạc"),
 item("L1","P1","A02+A08+A01+A04","Vì sao bạn biết hết mà vẫn không làm?","Hiểu 4 lý do thường gặp khiến ta hoãn và có kế hoạch bắt đầu 7 ngày","Long-form","Day 27 (có điều kiện)","YouTube","Dòng thời gian ngôi “bạn”",distributions=0,
   current="Conditional / Not Started", note="Cổng ngày 14 (4 điều kiện) · sản xuất cần chỉ đạo riêng · +1 lượt nếu GO", blockers="Chưa qua cổng Day 14"),
]
BACKLOG = [dict(id="S7", pillar="P4", angle="A26", title="Đổi thói quen, có khi phải đổi nhóm chat", status="Deferred", note="Hoãn sau Day 30 (Phương án B); không tính vào sản lượng"),
]
BLOCKERS = [dict(id="B-BUFFER", item="Lịch đăng", blocker="Buffer gói miễn phí tối đa 10 bài hẹn giờ; đang có 10/10 sau khi lên lịch S6 (YouTube và TikTok, 09/12/2026 21:20)", needs="Đã đủ 10; S3 (10/12 21:30) sẽ giải phóng 2 chỗ")]
if __name__ == "__main__":
    (HERE / "board.json").write_text(json.dumps({"updated": UPDATED, "items": ITEMS, "backlog": BACKLOG, "blockers": BLOCKERS}, ensure_ascii=False, indent=1))
    L = [f"# Phase 5 · 00 · Content Production Board · Atomic Habits",
         "", f"**Nguồn dữ liệu quản lý chính thức.** Cập nhật {UPDATED}. Sinh từ [board/board_data.py](board/board_data.py); Claude Artifact là giao diện xem: https://claude.ai/artifact/9h2cvfLtMiBRRf5fkTomA1 (dữ liệu cập nhật tay từ file này).",
         "", "## Tổng quan", "",
         "| Chỉ số | Giá trị |", "| --- | --- |",
         f"| Nội dung 30 ngày | {sum(i['format']=='Short' for i in ITEMS)} short · {sum(i['format']=='Carousel' for i in ITEMS)} carousel · {sum(i['format']=='Long-form' for i in ITEMS)} long-form có điều kiện |",
         f"| Bản dựng short | {sum(i['builds'] for i in ITEMS)} (một bản cho mọi nền tảng) |",
         f"| Slide carousel | {sum(i['slides'] for i in ITEMS)} |",
         f"| Lượt phân phối mặc định | {sum(i['distributions'] for i in ITEMS)} (+1 L1 nếu GO) |"]
    from collections import Counter
    c = Counter(i["current"] for i in ITEMS)
    L += [f"| Trạng thái hiện tại | " + " · ".join(f"{k}: {v}" for k, v in c.items()) + " |", "", "## Danh mục", "",
          "| ID | Pillar | Angle | Tiêu đề | Lời hứa | Format | Lịch | Nền tảng | Kiểu kể | Hiện tại |", "|---|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {i['id']} | {i['pillar']} | {i['angle']} | {i['title']} | {i['promise']} | {i['format']} | {i['day']} | {i['platforms']} | {i['style']} | {i['current']} |" for i in ITEMS]
    L += ["", "## Trạng thái sản xuất (nội dung tách khỏi hình ảnh)", "", "| ID | " + " | ".join(LAB[k] for k in F) + " |", "|---|" + "---|" * len(F)]
    L += [f"| {i['id']} | " + " | ".join(i[k] for k in F) + " |" for i in ITEMS]
    L += ["", "## Quản lý", "", "| ID | Blockers | Cần chủ dự án quyết | Link | Thời gian thực tế | Ghi chú |", "|---|---|---|---|---|---|"]
    L += [f"| {i['id']} | {i['blockers'] or '—'} | {i['decisions'] or '—'} | {i['links'] or '—'} | {i['time'] or '—'} | {i['note'] or '—'} |" for i in ITEMS]
    L += ["", "## Đang chặn sản xuất", "", "| ID | Ảnh hưởng | Vấn đề | Cần |", "|---|---|---|---|"]
    L += [f"| {b['id']} | {b['item']} | {b['blocker']} | {b['needs']} |" for b in BLOCKERS]
    L += ["", "## Backlog (không tính vào sản lượng 30 ngày)", "", "| ID | Pillar | Angle | Nội dung | Trạng thái | Ghi chú |", "|---|---|---|---|---|---|"]
    L += [f"| {b['id']} | {b['pillar']} | {b['angle']} | {b['title']} | {b['status']} | {b['note']} |" for b in BACKLOG]
    L += ["", "Trạng thái dùng: Not Started · Draft · In Production · Blocked · Awaiting Owner Review · QC Passed · Owner Approved · Deferred (N/A = không áp dụng cho định dạng)."]
    (HERE.parent / "00-production-board.md").write_text("\n".join(L) + "\n")
    print(sum(i['builds'] for i in ITEMS), sum(i['slides'] for i in ITEMS), sum(i['distributions'] for i in ITEMS))
