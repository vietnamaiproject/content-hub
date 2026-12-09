# Learnings sản xuất (Claude và ChatGPT đọc trước khi vẽ ảnh, dựng khung hay dựng video)

Cập nhật lần đầu 09/12/2026 sau khi làm xong short S3. Thêm mục mới ở cuối mỗi nhóm, ghi ngày và nội dung nào rút ra bài học.

## 1. Lề và vùng an toàn (khung 1080×1920)
- Tiêu đề: cách mép trên ít nhất 100 px, cách mép trái và phải ít nhất 100 px. Phụ đề: cách trái và phải ít nhất 100 px. Không để chữ sát mép (S3 cảnh 7, 09/12).
- Vùng dọc: y 0–480 tiêu đề · 480–1100 hình chính · 1100–1480 phụ đề · 1480–1920 giao diện nền tảng (xem `chatgpt-project/00-project-instructions.md`).
- Chữ và hình ảnh trong video luôn xem thử ngay trong trình phát (khung nhỏ), không chỉ xem PNG phóng to; lỗi sát mép chỉ lộ ra ở đó.
- CSS `zoom` nhân cả vị trí: nếu thu nhỏ một phần tử bằng `zoom: 0.58` thì `top/right` cũng bị nhân; chia vị trí cho hệ số để lề ra đúng mong muốn.

## 2. Logo
- Nguồn đúng: `brand-guideline/avatar.png`. Vòng cung trắng bắt đầu ở đỉnh, chạy theo chiều kim đồng hồ rồi dừng ở khoảng 10 giờ 30; chấm đồng nằm ở đầu cung đó; còn một khe hở giữa chấm và đỉnh. Chữ "nghĩ" đậm, "chậm" mảnh, viết thường (Montserrat).
- Không vẽ lại logo bằng viền CSS (khe hở sai vị trí). Dùng SVG: `M300 50 A250 250 0 1 1 117.2 129.5`, nét 54, nét bo tròn, chấm đồng r=54 tại điểm cuối cung (xem `RING` trong `production/atomic-habits/S3/build_s3.py`).
- Logo nhỏ (vòng + chữ nghĩ chậm) ở góc trên bên phải mọi khung hình của short, lề 100 px. Khung cuối có thêm logo lớn ở dưới; khung cuối không cần logo nhỏ phía trên.
- Mỗi lần thêm phần tử cố định (logo, nhãn), kiểm tra lại va chạm với tiêu đề ở TẤT CẢ các cảnh. Lần đầu mình sót cảnh 6 và 8; sửa bằng cách hạ tiêu đề hoặc thu nhỏ cỡ chữ.

## 3. Ảnh nền (ChatGPT, Gemini)
- Ảnh KHÔNG có chữ, không logo. Nền chừa vùng phẳng cho tiêu đề (trên) và phụ đề (giữa-dưới).
- Ảnh từ ChatGPT hay có viền trắng mảnh ở mép và thừa vùng: Claude cắt (S3 dùng cắt 45/80 px mỗi cạnh rồi đổi kích thước về 9:16).
- Ảnh có vật thể rơi vào vùng chữ thì Claude thêm dải màu chuyển dần ở vùng tiêu đề (cảnh 02, 03, 05, 08) hoặc đặt tiêu đề vào trong hình (bong bóng suy nghĩ ở cảnh 04).
- Sơ đồ vòng lặp (cảnh 7): nhờ ảnh vẽ vòng 4 hình tròn để trống; chữ nhãn do Claude đặt vào đúng tâm từng hình; ảnh nhỏ gọn để không lấn vùng tiêu đề và phụ đề.
- Hook nằm giữa màn hình (cảnh 1) thì hình minh họa phải nhỏ và nằm dưới chữ, không để tia sáng chồng lên chữ.
- Gemini (Nano Banana) có watermark ngôi sao ở góc dưới phải; để dưới 23% khung phẳng rồi phủ góc bằng màu nền hoặc cắt (xem `/areas` trong bộ nhớ Claude và master prompt Gemini). Không dùng công cụ xóa watermark.
- Ảnh hay có chữ lạ trên màn hình điện thoại, bóng, viền: tự kiểm từng ảnh trước khi giao.

## 4. Chữ và phụ đề
- Tiêu đề Montserrat 700, cỡ 78–120 px tùy độ dài; không ngắt một chữ cuối lẻ loi ở phụ đề (dùng khoảng trắng không ngắt cho từ cuối).
- Pill phụ đề: nền trắng trên cảnh nền xanh đậm, nền xanh rừng trên cảnh nền sáng; mỗi chunk tối đa hai dòng.
- Tên riêng và thuật ngữ: "khao khát" (không "thèm muốn"); Duhigg là vòng lặp ba bước, Clear trình bày bốn giai đoạn (tín hiệu, khao khát, phản hồi, phần thưởng); không dùng "nghiện", dopamine hay số liệu nghiên cứu.

## 5. Giọng, nhạc, thời gian
- VieNeu Studio: cần đồng ý điều khoản rồi đăng nhập Google (người dùng làm). Dán script bằng cách gán giá trị trực tiếp vào ô văn bản. Giọng Duyên Hà My; nhạc "Poor, But Happy" (CC0) 18%, tự nhỏ nhạc khi có lời, lặp và fade; thanh trượt chỉnh bằng JavaScript (kéo chuột bị lệch).
- File tải về có tên `tts-<mã>-nhac-nen.mp3` và xuất hiện sau khoảng 30 giây; kiểm tra thời gian sửa file vì có thể ghi đè file cùng tên.
- Đo thời gian từng câu: `ffmpeg -af silencedetect=n=-22dB:d=0.4` ngay trên file có nhạc. Khoảng lặng dài từ 0,64 giây là hết câu hoặc hết cảnh; khoảng 0,5 giây là dấu phẩy trong câu.
- Giọng đọc nhanh hơn ước tính: hook S3 chỉ dài 2,4 giây (ước 3,2 giây). Sau khi có giọng thật, đặt thời lượng khung theo giọng, không theo ước tính.
- Short < 60 giây: S3 dài 56,1 giây với 9 cảnh.

## 6. Dựng video
- Khung nền và tiêu đề dựng bằng `nc_render.video()` (zoom ≤ 3%, mờ chéo 0,25 giây); phụ đề là lớp PNG trong suốt phủ theo thời gian (`overlay=enable='between(t,s,e)'`), không dựng lại cả video khi sửa phụ đề.
- Chạy lại hai lệnh khi sửa: `build_s3.py` (khung) rồi `build_s3_video.py <out.mp4>` (video). Mẫu cho short tiếp theo: copy hai file này, đổi biên cảnh `B` và `SUBS`.
- QC: `python3 -I tools/qc_media.py video <file>` (1080×1920, 30 fps, h264, yuv420p, có âm thanh). Luôn xem thêm vài khung ở các giây khác nhau.

## 7. Quy trình
- Từng bước: danh sách cảnh, khung chữ, giọng và nhạc, video; chủ dự án góp ý ở mỗi bước, gom hết góp ý rồi mới dựng lại.
- Chỉ ghi Owner Approved khi chủ dự án nói đã duyệt; chỉ lên lịch khi có lệnh. Kiểm tra số bài đang lên lịch ở Buffer trước (giới hạn 10).
