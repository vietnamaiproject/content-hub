# 04 · Nhận diện thị giác và master prompt vẽ ảnh

## Bảng màu (bắt buộc)
- Xanh lá chính: #00704A
- Rừng đậm: #1E3932
- Bạc hà nhạt: #D4E9E2
- Kem nền: #F2F0EB
- Đồng nhấn: #CBA258 (chỉ dùng một lần mỗi slide)
- Trắng: #FFFFFF

## Phong cách
- Minh họa phẳng, đường nét gọn, nhân vật không có khuôn mặt chi tiết (mặt hơi mờ hoặc quay đi).
- Không gradient, không bóng đổ nặng, không chữ trong ảnh.
- Hình ảnh kể một tình huống thói quen cụ thể (bàn học, điện thoại, sổ tay, bậc thang).

## Master prompt (dán vào ChatGPT, thay phần [ ] bằng mô tả cảnh)
"Vẽ một minh họa phẳng, phong cách vector sạch, dùng đúng bảng màu: xanh lá #00704A, rừng #1E3932, bạc hà #D4E9E2, kem #F2F0EB, đồng nhấn #CBA258 (dùng một lần). Tỷ lệ 9:16, kích thước 1080×1920. KHÔNG có bất kỳ chữ, số hay logo nào trong ảnh. Chừa vùng trống phía trên (khoảng 25% chiều cao) và phía dưới (khoảng 20%) để đặt chữ sau. Cảnh: [mô tả]. Giữ phong cách đồng nhất với ảnh tham chiếu đã đính kèm."

## Danh sách cảnh (mẫu, Claude xuất ra trước khi vẽ)
| Số | Mô tả cảnh | Tên file | Lớp chữ dự kiến |
| --- | --- | --- | --- |
| 01 | [mô tả] | s5_01.png | Tiêu đề |
| 02 | [mô tả] | s5_02.png | Phụ đề |

## Quy trình
1. Claude xuất danh sách cảnh sau khi chủ dự án duyệt script.
2. Chủ dự án đưa danh sách và master prompt vào ChatGPT, tải ảnh về.
3. Chủ dự án gửi ảnh lại cho Claude theo tên file. Claude xem sheet, đặt chữ, dựng video.
