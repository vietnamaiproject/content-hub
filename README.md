# Content hub

Lưu toàn bộ quá trình làm nội dung cho các kênh. Mỗi kênh là một thư mục ngang hàng ở gốc; script dùng chung nằm ở `.github/scripts/`.

| Thư mục | Vai trò |
| --- | --- |
| `nghichamofficial/` | Kênh Nghĩ Chậm. Đọc `nghichamofficial/README.md` trước. |
| `.github/scripts/` | Script dùng lại cho mọi kênh: đăng FB/IG, thu số liệu, dựng khung và video. Xem `.github/scripts/README.md`. |
| `.github/workflows/` | File kích hoạt GitHub Actions (bắt buộc ở đây): `publish-meta`, `collect-stats`, `daily-stats`. |
| `docs/` | Dashboard số liệu, phục vụ bằng GitHub Pages (bắt buộc ở đây). |
| `privacy-policy.md` | Chính sách quyền riêng tư cho Meta app (giữ nguyên chỗ vì link đã khai với Meta). |

Repo công khai: không ghi token hay mật khẩu. Token nằm trong GitHub Secrets.
