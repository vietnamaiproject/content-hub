# .github/scripts · script dùng chung

Mọi script nhận biến môi trường `CHANNEL` (tên thư mục kênh, mặc định `nghichamofficial`) và đọc/ghi trong `<CHANNEL>/3-contents/`. Kênh mới: tạo thư mục kênh cùng cấu trúc, thêm file kích hoạt trong `.github/workflows/` với `CHANNEL: <tên>` và secret riêng.

| Thư mục | Script | Dùng ở |
| --- | --- | --- |
| `publish/` | `publish_meta.py`: đọc `3-contents/*/post.json`, lên lịch Facebook (Reels; video dài hơn 90 giây đặt `"type": "video"` trong khối `facebook` để đăng dạng video thường), đăng Instagram khi tới giờ, ghi `status.json`. `MODE=check` chỉ kiểm, `publish` đăng thật. | `.github/workflows/publish-meta.yml` (mỗi 15 phút), secret `META_LONG_TOKEN` |
| `stats/` | `collect_stats.py` (FB/IG), `collect_buffer.py`, `collect_youtube.py`, `stats_merge.py`, `stats_history.py` → `3-contents/_stats/` và `docs/data/` | `collect-stats.yml`, `daily-stats.yml`, secret `META_STATS_TOKEN` |
| `render/` | `nc_render.py` (HTML→PNG, ghép video), `qc_media.py` (kiểm file), `carousel_to_short.py` (carousel thành Shorts), `fonts/` | Claude chạy khi dựng (gọi từ `2-inputs/<chiến dịch>/<mã>/build_*.py`) |
