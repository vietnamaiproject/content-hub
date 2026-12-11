# Số liệu kênh Nghĩ Chậm

Luồng mỗi sáng:
1. GitHub Actions `collect-stats` (06:15 GMT+7, chỉ đọc) → `.github/scripts/stats/collect_stats.py` đọc FB/IG qua Graph API bằng secret `META_STATS_TOKEN` → `contents/_stats/meta/YYYY-MM-DD.json`, `contents/_stats/meta/latest.json`.
2. Tác vụ định kỳ của Claude: Buffer `list_posts` (YouTube + TikTok, includeMetrics) → `/tmp/buffer.json`; `.github/scripts/stats/stats_merge.py --buffer /tmp/buffer.json` → `contents/_stats/daily/YYYY-MM-DD.json`; `.github/scripts/stats/stats_history.py` → `contents/_stats/history.json`; upload lên dashboard.

FB: ngoài reels (`video_reels`), script còn đọc bài thường của trang (`published_posts`, tức carousel) vào `facebook.feed_posts`; giờ đăng reel lấy từ `publish_at` trong post.json vì `created_time` của reel hẹn giờ là lúc tạo lịch (sửa 11/12/2026).

Tập = thư mục `contents/<folder>` có `post.json`. Bài FB/IG gắn theo id trong `status.json`; bài Buffer gắn theo tên thư mục trong link video.
Token đăng bài (`META_LONG_TOKEN`) tách riêng với token đọc số (`META_STATS_TOKEN`).
