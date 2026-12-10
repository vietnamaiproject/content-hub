# Brand guideline · Nghĩ Chậm

Mọi quy định về hình ảnh thương hiệu nằm ở đây: màu, font, logo, khung short và carousel, lề, phụ đề. Quy trình và bài học sản xuất nằm ở [`../learnings/learnings.md`](../learnings/learnings.md). Hai file này không lặp nhau; có quy định hình ảnh mới thì sửa tại đây. Đã duyệt G0 ngày 08/12/2026, cập nhật 09/12/2026.

## 1. Thương hiệu
- Tên: Nghĩ Chậm. Handle `nghichamofficial` (YouTube, Facebook, TikTok, Instagram). Slogan: Đọc chậm. Nghĩ sâu. Sống tốt.
- Chủ đề: Tâm lý, Thói quen, Tài chính, Triết lý sống.
- Ý nghĩa logo: vòng tròn hở (quá trình nghĩ chậm) và chấm vàng (khoảnh khắc hiểu ra).

## 2. Màu
| Tên | Mã | Dùng cho |
|---|---|---|
| Xanh lá chủ đạo | `#00704A` | Nền avatar, ảnh bìa, màn hình đầu short, slide 1 carousel, khung kết |
| Xanh rừng thẫm | `#1E3932` | Nền tối (cơ chế, nguồn), chữ trên nền sáng |
| Bạc hà | `#D4E9E2` | Chữ phụ, đường nét nhạt |
| Kem | `#F2F0EB` | Nền sáng (đời thường, vấn đề) |
| Vàng đồng | `#CBA258` | Điểm nhấn duy nhất, không làm chữ |
| Trắng | `#FFFFFF` | Chữ và vòng chính trên nền xanh |

- Màu nền phải đúng mã hex trong bảng. Sai lệch cho phép tối đa 3 đơn vị mỗi kênh RGB (video nén xong thường lệch 1). Ảnh nền do AI vẽ thường lệch màu (S3 ra `#017558` thay vì `#00704A`): Claude đưa các điểm ảnh gần màu nền về đúng mã hex, rồi lấy mẫu 5 điểm (4 góc và giữa mép) để kiểm trước khi trình duyệt.
- Vàng đồng chỉ là một chấm nhỏ (≤ 2% diện tích): một lần mỗi video ở khoảnh khắc lật niềm tin; carousel đánh dấu đúng một mục quan trọng nhất; ngoài ra chỉ trong logo.

## 3. Font và chữ
- Montserrat (file `.github/scripts/render/fonts/Montserrat-VF.ttf`). Chữ nội dung 700; thân ≥ 48 px (video) / ≥ 42 px (carousel); tiêu đề video thường 78–120 px.
- Màn hình đầu short và slide 1 carousel luôn nền xanh lá, chữ trắng. Không dùng nhãn chữ hoa nhỏ đầu slide (kiểu "CHECKLIST · LƯU LẠI").
- Carousel ngắn: tiêu đề + 1–2 câu mỗi ý.

## 4. Phong cách hình
- Minh họa nét phẳng, vector sạch; nền kem cho đời thường và vấn đề, xanh rừng cho cơ chế và nguồn, xanh lá ở khung kết.
- Không ảnh người thật, không ảnh AI chân thực, không giao diện app thật. Nhân vật không có khuôn mặt chi tiết. Không gradient, không bóng đổ nặng.
- Ảnh nền KHÔNG có chữ, số hay logo; chữ và logo do Claude đặt sau.
- Chuyển động video: zoom chậm tối đa 3% mỗi cảnh, mờ chéo 0,2–0,25 giây.

## 5. Khung short 1080×1920: vùng và lề
- Vùng dọc: y 0–480 tiêu đề (chỉ nền, không vật thể) · 480–1100 hình chính · 1100–1480 phụ đề (nền phẳng thoáng) · 1480–1920 giao diện nền tảng (để trống).
- Ảnh bìa (khung đầu của short) hiển thị trên lưới hồ sơ TikTok ở tỷ lệ 3:4, cắt giữa nên chỉ thấy y 240–1680; số lượt xem nằm góc dưới trái. Ở khung đầu, mọi chữ và vật thể chính nằm trong y 300–1500 và x 90–990; khối hook căn giữa (tham chiếu S2), minh họa nhỏ nằm dưới chữ. Vùng y 0–480 "chỉ nền" ở dòng trên áp dụng cho các cảnh sau; riêng khung đầu thì khối chữ bắt đầu từ y ≥ 300. Trước khi trình duyệt, cắt thử khung đầu theo 3:4 (y 240–1680) và gửi kèm bản duyệt để kiểm chữ không bị cắt.
- Vật thể: toàn bộ nằm trong x 90–990; không vật thể nào chạm hoặc bị cắt ở mép.
- Chữ: tiêu đề cách mép trên, trái, phải ít nhất 100 px; phụ đề cách trái và phải ít nhất 100 px.
- Hook ở giữa màn hình: hình minh họa nhỏ và nằm dưới chữ, không có tia sáng chồng lên chữ.
- Carousel 4:5 dùng cùng hệ thống màu, font, lề 100 px cho chữ.

### Carousel 1080×1350 (4:5): lề và vùng (cập nhật 09/12/2026, áp dụng từ C3)
- Lề 100 px ở cả bốn cạnh cho chữ và mọi thành phần (trước đây mẫu C2 dùng 90/70 px; từ C3 theo 100 px).
- Vùng cố định: góc trên bên phải dành cho logo nhỏ (khoảng 340×80 px, cách mép trên và phải 100 px); chân slide (y > 1250) dành cho số trang, dòng nguồn và handle. Ảnh nền hoặc minh họa KHÔNG đặt vật thể vào hai vùng này, và vật thể nằm trọn trong lề 100 px, không chạm hay bị cắt ở mép.
- Tiêu đề bắt đầu dưới hàng logo (không đè lên logo).
- Slide 1 là quan trọng nhất: title phải ngắn gọn, rõ ràng, tối đa 3 dòng (viết gọn trước; nếu cần thì giảm cỡ chữ, không dưới khoảng 76 px).
- Ảnh nền/minh họa do AI vẽ (nếu dùng): tỷ lệ 4:5, không chữ, số, logo, chừa vùng chữ và hai vùng cố định trên; mỗi ý một hình đơn giản, nét phẳng, đúng bảng màu.

## 6. Logo
- Nguồn đúng: `avatar.png`. Vòng cung trắng bắt đầu ở đỉnh, chạy theo chiều kim đồng hồ, dừng ở khoảng 10 giờ 30; chấm đồng ở đầu cung; còn khe hở giữa chấm và đỉnh. Chữ "nghĩ" đậm, "chậm" mảnh, viết thường.
- Vẽ bằng SVG, không dùng viền CSS (khe hở sai vị trí): đường `M300 50 A250 250 0 1 1 117.2 129.5`, nét 54, đầu bo tròn, chấm đồng r=54 ở cuối cung (hằng `RING` trong `2-inputs/atomic-habits/S3/build_s3.py`).
- Short: logo nhỏ (vòng + chữ) ở góc trên bên phải MỌI khung hình, lề 100 px. Khung cuối dùng logo lớn ở dưới, bỏ logo nhỏ phía trên.
- Carousel: logo nhỏ (vòng + chữ) ở góc trên bên phải MỌI slide, lề 100 px (chữ trắng trên nền xanh lá/xanh rừng, xanh rừng trên nền kem). Slide cuối dùng logo lớn ở dưới, bỏ logo nhỏ phía trên. Handle @nghichamofficial chỉ ở slide checklist/mẫu và slide cuối.
- Thêm logo hay phần tử cố định thì kiểm va chạm với tiêu đề ở TẤT CẢ các cảnh; va chạm thì hạ tiêu đề hoặc giảm cỡ chữ.

## 7. Phụ đề
- Dạng pill: nền trắng trên cảnh nền xanh đậm, nền xanh rừng trên cảnh nền sáng. Mỗi chunk tối đa hai dòng; không để một chữ lẻ ở dòng cuối.

## 8. Tài sản trong thư mục này
- `avatar.png` (1024×1024, nền #00704A, vòng và chữ trắng), `cover-facebook.png` (1640×624).
- `music/`: nhạc piano nhẹ tự tạo cho Shorts slideshow từ carousel. Nhạc short: "Poor, But Happy" (CC0, thư viện VieNeu).
- `palette-type-board.png`: bảng màu, cỡ chữ, chấm vàng, logo đã duyệt.
- Mẫu ảnh chuẩn: `2-inputs/atomic-habits/C2/slides-v1/`, `S5/bg/`, `S3/bg/`.
