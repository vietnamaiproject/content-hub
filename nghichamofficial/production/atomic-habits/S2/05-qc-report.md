# S2 · QC Report (bản thử hình ảnh)

**G4: Not Started.** Đây là **bản thử hình ảnh, chưa có giọng đọc**, chưa phải bản thành phẩm. Kết quả QC không tạo ra G4 hay G5.

## A. Kỹ thuật (`python3 -I nghichamofficial/tools/qc_media.py video <file>`, chạy 07/12/2026)

| Mục | Hook X (TikTok/FB) | Hook Y (Shorts) |
| --- | --- | --- |
| 1080×1920 | PASS | PASS |
| fps 30 | PASS | PASS |
| h264, yuv420p | PASS | PASS |
| Độ dài 3–90 giây | PASS (44,2 s) | PASS (43,7 s) |
| < 300 MB | PASS (4,1 MB) | PASS (4,0 MB) |
| Có rãnh âm thanh | PASS | PASS |
| **Âm thanh không im lặng** | **FAIL (−91 dB)** | **FAIL (−91 dB)** |

FAIL là **đúng và có chủ đích**: rãnh âm thanh là `anullsrc` im lặng vì chưa có TTS. Tên file ghi rõ `VISUAL-PROTOTYPE-no-voice`. **Không dùng hai file này để đăng.**

## B–H. Kiểm tay (chạy bằng mắt trên khung hình và ảnh trích từ MP4)

| Mục | Kết quả |
| --- | --- |
| B. Claim | Không con số; quy tắc 2 phút gắn "mẹo của James Clear"; "gắn vào việc vẫn làm" chưa có dòng sổ claim, video không gán nguồn (chờ G2) |
| C. Hook | 0–3 giây ✔ (X 2,8 s sát mép); chữ ≤ 8 từ ✔; lời = chữ ✔; không chào/logo/tên sách ✔; **chưa đọc thành tiếng** |
| D. Khác biệt | Chưa có nội dung đăng trước để so (S2 là bài đầu) |
| E. Hình ảnh | Màu chính thức ✔; vàng chỉ làm chấm/gạch dưới, một lần (cảnh 06) + chấm trong logo ✔; chữ thân ≥ 48 px, phụ đề 58 px ✔; vùng an toàn quy ước ✔; không app thật ✔. Đã sửa: hook xuống dòng xấu, từ lẻ cuối dòng phụ đề |
| F. Âm thanh | **Chưa có** |
| G. Chính sách | Minh họa phi chân thực, không giọng nhân bản, không watermark ✔ |
| H. Đóng gói | Tiêu đề YouTube, caption: **chưa viết** (sau G2) |
| Thân giống nhau hai bản | ✔ theo cấu trúc: cùng một danh sách khung `s02`–`s13`, chỉ `s01` khác |
