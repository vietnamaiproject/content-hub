# Master prompt vẽ ảnh nền cho ChatGPT

Màu, font, quy tắc hình ảnh: xem `brand-guideline/colors.md` và `strategy/phase-5/01-g0-creative-direction.md` (nguồn chính, không chép lại ở đây). Prompt bên dưới cần dán nguyên vào ChatGPT nên vẫn ghi mã màu.

## Quy trình
1. Sau khi chủ dự án duyệt script (G2/G3), Claude xuất danh sách cảnh: số cảnh, mô tả, tên file `sX_01.png`…
2. Chủ dự án đưa danh sách và prompt này vào ChatGPT (đính kèm 2–3 ảnh nền đã duyệt làm tham chiếu, ví dụ `production/atomic-habits/S5/bg/`), rồi tải ảnh về.
3. Chủ dự án gửi ảnh cho Claude theo tên file; Claude đặt chữ, dựng video, gửi sheet khung hình để duyệt.

## Prompt (thay phần [ ] bằng mô tả cảnh)
"Vẽ một minh họa phẳng, vector sạch, dùng đúng bảng màu: xanh lá #00704A, xanh rừng #1E3932, bạc hà #D4E9E2, kem #F2F0EB, đồng #CBA258 (chỉ một điểm nhấn nhỏ), trắng. Tỷ lệ 9:16, 1080×1920. KHÔNG có chữ, số hay logo trong ảnh. Chừa vùng trống phía trên (~25% chiều cao) và phía dưới (~20%) để đặt chữ sau. Nhân vật không có khuôn mặt chi tiết. Không gradient, không bóng đổ nặng. Cảnh: [mô tả]. Giữ phong cách đồng nhất với ảnh tham chiếu đính kèm."
