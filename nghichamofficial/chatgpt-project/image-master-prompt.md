# Master prompt vẽ ảnh nền cho ChatGPT

Màu, font, quy tắc hình ảnh: xem `brand-guideline/colors.md` và `strategy/phase-5/01-g0-creative-direction.md` (nguồn chính, không chép lại ở đây). Prompt bên dưới cần dán nguyên vào ChatGPT nên vẫn ghi mã màu.

## Quy trình
1. Sau khi chủ dự án duyệt script (G2/G3), Claude xuất danh sách cảnh: số cảnh, mô tả, tên file `sX_01.png`…
2. Chủ dự án đưa danh sách và prompt này vào ChatGPT (đính kèm 2–3 ảnh nền đã duyệt làm tham chiếu, ví dụ `production/atomic-habits/S5/bg/`), rồi tải ảnh về.
3. Chủ dự án gửi ảnh cho Claude theo tên file; Claude đặt chữ, dựng video, gửi sheet khung hình để duyệt.

## Prompt (thay phần [ ] bằng mô tả cảnh)
"Vẽ một minh họa phẳng, vector sạch, dùng đúng bảng màu: xanh lá #00704A, xanh rừng #1E3932, bạc hà #D4E9E2, kem #F2F0EB, đồng #CBA258 (chỉ một điểm nhấn nhỏ), trắng. Tỷ lệ 9:16, 1080×1920. KHÔNG có chữ, số hay logo trong ảnh. Chừa vùng trống phía trên (~25% chiều cao) và phía dưới (~20%) để đặt chữ sau. Nhân vật không có khuôn mặt chi tiết. Không gradient, không bóng đổ nặng. Cảnh: [mô tả]. Giữ phong cách đồng nhất với ảnh tham chiếu đính kèm."

## Bài học từ lần render trước (ChatGPT tự rút ra, 08/12/2026)
Chuẩn tham chiếu: bộ ảnh C2 (`production/atomic-habits/C2/slides-v1/`) và nền S5 (`production/atomic-habits/S5/bg/`). Làm đúng brief chưa đủ; ảnh phải thực sự dễ đọc khi lướt.

Kiểm tra từng ảnh trước khi đưa cho chủ dự án:
- Viền và khoảng cách: không icon hay chi tiết nào chạm hoặc dính sát mép khung; chừa lề đều.
- Kích thước icon: đủ lớn để hiểu ngay khi lướt, nhưng không chiếm chỗ của chữ và không lấn át chữ.
- Phân cấp: tiêu đề, nội dung, hình minh họa mỗi thứ một vai rõ ràng; một ý chính mỗi ảnh.
- Khoảng trống: chừa sẵn vùng đặt chữ từ đầu; không vẽ kín khung rồi mới tìm chỗ nhét chữ. Có khoảng thở, không cố lấp đầy.
- Nhất quán: cùng một hệ thống thiết kế (màu, nét, kiểu icon), nhưng không cần bố cục giống hệt nhau. Màu nhấn dùng tiết chế.
- Giá trị riêng: ảnh nào đáng lưu thì phải dùng được độc lập, không chỉ là ảnh tổng kết.
- Soát từng ảnh một ở mức chi tiết, không nhận xét chung chung. Chỉ kết luận "đạt" khi đã hình dung chữ đặt lên thật (tiêu đề trên, phụ đề dưới).

Cách làm việc:
- Đọc các file mới nhất trong repo trước khi bắt đầu; không dựa vào trí nhớ.
- Bám từng cổng G0–G5; carousel sau khi duyệt G2 thì đi thẳng G4 (G3 chỉ dành cho video).
- Lập danh sách cảnh/slide và tên file trước khi tạo hình.
- Tự phát hiện lỗi và đánh giá chất lượng trước khi giao, không mặc định ảnh tốt chỉ vì đúng yêu cầu.
