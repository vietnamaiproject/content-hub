# C1 · QC Report

**G4: Awaiting Owner Review** (bộ PNG đã có, chờ chủ dự án xem). QC PASS không có nghĩa là G4 đã qua.

## A. Kỹ thuật
Chạy cả hai cách gọi ngày 07/12/2026, đều exit 0:
- Từ repository root: `python3 -I nghichamofficial/tools/qc_media.py carousel nghichamofficial/production/atomic-habits/C1/slides`
- Từ `nghichamofficial/`: `python3 -I tools/qc_media.py carousel production/atomic-habits/C1/slides`

| Mục | Kết quả |
| --- | --- |
| Số slide 2–10 | PASS (7) |
| Mỗi slide 1080×1350 | PASS (7/7) |
| Dung lượng | 108–169 KB mỗi slide |

## Kiểm bằng mắt (cả 7 slide)

| Mục | Kết quả |
| --- | --- |
| Giá trị độc lập (3 câu, Phase 3 doc 02 §2) | (1) Làm được việc cụ thể chỉ từ carousel ✔ (2) Có thứ chụp màn hình (slide 6) ✔ (3) Slide 1 đọc được ở 1/4 kích thước ✔ (đã xem ở 432×540) |
| Chữ | Thân ≥ 42 px ✔; nguồn ở slide 2 và chú ở slide 5 là 30 px, theo cấp "nhãn" |
| Màu | Không chữ vàng ✔; vàng một lần (slide 6) + logo ✔ |
| Đã sửa sau lần xem đầu | Tiêu đề slide 1 xuống dòng xấu; từ lẻ cuối dòng ở slide 1, 3, 5, 7; lưu ý slide 7 từ 34 px lên 42 px |
| Còn lại | Slide 1, 2, 7 có nhiều khoảng trống ở nửa dưới (chờ ý kiến ở G1); slide 2 khoảng 50 từ (vượt đề xuất ~25 từ) vì phải ghi nguồn và giới hạn |
| Claim | Đúng bảng claim ở [02](02-g2-slide-content.md); không có 66 ngày |
| Đường đăng 4:5 qua Meta API | **Chưa thử** |
