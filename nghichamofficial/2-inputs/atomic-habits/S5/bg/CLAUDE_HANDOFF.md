# S5 – Ba khóa tiếng Anh | Gói bàn giao cho Claude

## Tệp nền
- `s5_01.png` … `s5_08.png`
- Mỗi file: PNG, 1080 × 1920 px, dọc 9:16.
- Ảnh nền không có typography, logo hoặc watermark.
- Không thêm khung viền, stroke, border hoặc panel frame vào ảnh.

## Quy hoạch vùng chữ (tọa độ pixel trên canvas 1080 × 1920)

- **Vùng hook/title:** x = 80–1000, y = 220–690.
  - Dùng cho hook hoặc headline ngắn.
  - Căn trái hoặc căn giữa nhất quán toàn video.
  - Không để chữ chạm mép; lề an toàn tối thiểu 80 px.
- **Vùng minh họa:** x = 70–1010, y = 760–1320.
  - Giữ artwork ở giữa; không đặt chữ đè lên chủ thể.
  - Có thể dùng chuyển động scale/pan rất nhẹ, nhưng không crop mất chủ thể.
- **Vùng phụ đề:** x = 80–1000, y = 1400–1770.
  - Đặt phụ đề lời đọc tối đa 2 dòng mỗi nhịp.
  - Không đặt phụ đề sát mép dưới vì giao diện TikTok/Shorts.
- **Vùng đáy an toàn:** y = 1780–1920, không đặt chữ quan trọng.

## Chỉ dẫn cho Claude
1. Dùng đúng 8 PNG theo thứ tự cảnh; giữ nguyên tỷ lệ 9:16 và không thêm bất kỳ khung chữ nhật/viền trang trí nào.
2. Thêm typography dưới dạng layer riêng (không sửa trực tiếp pixel nền). Dùng màu chữ trắng trên nền xanh, xanh rừng trên nền kem; ưu tiên tương phản cao.
3. Đặt hook/headline trong vùng y=220–690; đặt phụ đề đồng bộ voice-over trong vùng y=1400–1770.
4. Lấy câu chữ và timing từ **bản G2 script đã được owner duyệt**. Không tự viết lại claim, không tự thêm số liệu, không tự thêm câu quảng cáo.
5. Nếu chưa có G2 script đã duyệt, chỉ tạo preview layout với placeholder; không xuất bản video final và không tự coi G1 là đã duyệt.
6. Không thêm chữ vào vùng minh họa, không che đồng hồ, nhân vật, thiết bị, bậc thang hoặc bong bóng thoại.
7. Dùng cùng một font family, hệ cấp bậc chữ, lề và animation cho cả 8 cảnh. Chuyển cảnh sạch, tránh hiệu ứng gây xao nhãng.
8. Xuất project có thể chỉnh sửa (nếu công cụ hỗ trợ), video preview MP4 1080×1920, và báo cáo QC.

## Nội dung hình theo cảnh
| File | Hình minh họa |
|---|---|
| s5_01.png | Người trẻ băn khoăn bên chồng hộp khóa học |
| s5_02.png | Đối chiếu người đang chuẩn bị/học với người đang nói |
| s5_03.png | Hộp/sách chuyển thành bong bóng thoại |
| s5_04.png | Điện thoại chuyển thành sổ và bút |
| s5_05.png | Tài liệu chuyển thành tai nghe |
| s5_06.png | Đồng hồ bấm giờ, điểm nhấn vàng đồng |
| s5_07.png | Người trẻ bước lên cầu thang hướng tới lá cờ |
| s5_08.png | Bong bóng hội thoại lớn và hai bong bóng nhỏ |

## Lưu ý
Đây là **background pack**, không phải video đã hoàn thiện. Phần chữ, phụ đề, voice-over, nhạc, timing và motion phải được thêm ở bước dựng. Việc dùng script phải tuân theo trạng thái phê duyệt G2/G3/G4/G5 hiện tại.
