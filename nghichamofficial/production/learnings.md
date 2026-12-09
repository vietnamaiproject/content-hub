# Quy tắc và learnings sản xuất (FILE DUY NHẤT)

Đây là nơi duy nhất ghi quy tắc làm việc và bài học sản xuất của kênh Nghĩ Chậm. ChatGPT và Claude đọc file này đầu tiên, trước khi vẽ ảnh, đặt chữ, dựng video hay đăng bài. Có quy tắc hay bài học mới thì sửa tại đây, KHÔNG ghi ở file khác (decision-log chỉ ghi quyết định theo ngày; bảng sản xuất chỉ ghi trạng thái). Cập nhật: 09/12/2026.

Nguồn sự thật khác (không phải quy tắc):
- Màu, font, logo, ảnh avatar: `brand-guideline/colors.md`.
- Quyết định theo ngày: `decision-log.md`.
- Trạng thái và lịch từng nội dung: `strategy/phase-5/00-production-board.md`.
- Chiến lược, angle, sổ claim: `strategy/` (claim: `strategy/phase-2-final-audit.md`, mục 2.2c).
- Hồ sơ từng bài: `production/atomic-habits/<mã>/`; thành phẩm đăng: `contents/`.

## 0. Mở chat mới
Dán: "Đọc nghichamofficial/production/learnings.md và strategy/phase-5/00-production-board.md rồi làm <mã bài> từ <cổng>." Rồi đọc decision-log từ ngày gần nhất và thư mục bài đang làm.

## 1. Quy tắc làm việc
- Làm từng cổng G0–G5, mỗi cổng dừng lại đưa sản phẩm và hỏi chủ dự án duyệt. Duyệt từng nội dung một, không dồn nhiều bài. Duyệt script trước khi vẽ ảnh; cho chủ dự án xem khung hình và script giọng trước khi render video.
- Không tự ghi "Owner Approved"; chỉ ghi khi chủ dự án nói đã duyệt, kèm ngày. Không tạo `post.json`, không lên lịch, không đăng khi chưa có lệnh. Không chi phí hay gói trả phí khi chưa được đồng ý; ưu tiên cách miễn phí, ít token.
- Chỉ gửi bản cuối để duyệt (không gửi nhiều bản nháp); gom các góp ý của chủ dự án rồi mới render lại. Trả lời tiếng Việt, ngắn gọn.
- Một hook và một bản video cho mọi nền tảng, không làm hook A/B theo nền tảng. Hook không dựa vào "đọc sách", không dùng "37 lần".
- Short chỉ cần dưới 60 giây. Script giọng nữ nói tự nhiên, đủ chủ ngữ, không cụt.
- Không nhân bản giọng người thật; không dùng nhạc hay footage chưa có giấy phép.
- Claim khoa học đi qua sổ claim (Lally 2010 đã hiệu chỉnh: trung vị 66 ngày, nhóm 39 người). Tách ba lớp: tác giả nói gì, nghiên cứu nói gì, Nghĩ Chậm diễn giải gì. Không dùng "nghiện", dopamine hay số liệu nghiên cứu chưa qua sổ claim.
- Duhigg là vòng lặp ba bước; James Clear trình bày bốn giai đoạn (tín hiệu, khao khát, phản hồi, phần thưởng). Dùng "khao khát", không "thèm muốn".
- Không sửa bản nháp NC01 gốc (`contents/2026-12-08-atomic-habits`).
- Nhịp phân phối từ 09/12/2026: mỗi ngày 1 carousel 11:30 + 1 short 21:30 (GMT+7) trên cả 4 nền tảng; sản xuất nhiều hơn thì đẩy lịch sang các hôm sau.

## 2. Thương hiệu và phong cách (đã duyệt G0, 08/12/2026)
- Giọng: nữ khoảng 28–32 tuổi, miền Nam, TTS VieNeu giọng "Duyên Hà My". Nhạc "Poor, But Happy" (CC0) khoảng 18%, tự nhỏ khi có lời, có fade.
- Phong cách: nền kem cho đời thường và vấn đề, xanh rừng cho cơ chế và nguồn, xanh lá ở khung kết; minh họa nét phẳng; không ảnh người thật, không ảnh AI chân thực, không giao diện app thật.
- Màu (mã trong `brand-guideline/colors.md`): xanh lá, xanh rừng, bạc hà, kem, trắng, vàng đồng. Vàng đồng không làm chữ, chỉ một chấm nhỏ (≤ 2% diện tích): một lần mỗi video ở khoảnh khắc lật niềm tin; carousel đánh dấu đúng một mục quan trọng nhất; ngoài ra chỉ trong logo.
- Màn hình đầu short và slide 1 carousel luôn nền xanh lá, chữ trắng. Không dùng nhãn chữ hoa nhỏ đầu slide.
- Chuyển động: zoom chậm tối đa 3% mỗi cảnh, mờ chéo 0,2–0,25 giây.

## 3. Lề và vùng an toàn (khung 1080×1920)
- Vùng dọc: y 0–480 tiêu đề (chỉ nền, không vật thể) · 480–1100 hình chính · 1100–1480 phụ đề (nền phẳng thoáng) · 1480–1920 giao diện nền tảng (để trống).
- Hình minh họa: toàn bộ vật thể và ý chính nằm trong x 90–990; không vật thể nào chạm hoặc bị cắt ở mép.
- Chữ: tiêu đề cách mép trên ít nhất 100 px, cách mép trái và phải ít nhất 100 px; phụ đề cách trái và phải ít nhất 100 px. Không để chữ sát mép (S3 cảnh 7, 09/12).
- Chữ Montserrat 700, thân ≥ 48 px (video) / ≥ 42 px (carousel), tiêu đề video thường 78–120 px.
- Luôn xem thử vài khung ngay trong video (khung nhỏ), không chỉ xem PNG phóng to; lỗi sát mép chỉ lộ ở đó.
- CSS `zoom` nhân cả vị trí: thu nhỏ bằng `zoom: 0.58` thì `top/right` cũng bị nhân; chia vị trí cho hệ số để lề ra đúng.

## 4. Logo
- Nguồn đúng: `brand-guideline/avatar.png`. Vòng cung trắng bắt đầu ở đỉnh, chạy theo chiều kim đồng hồ rồi dừng ở khoảng 10 giờ 30; chấm đồng nằm ở đầu cung; còn một khe hở giữa chấm và đỉnh. Chữ "nghĩ" đậm, "chậm" mảnh, viết thường (Montserrat).
- Không vẽ lại bằng viền CSS (khe hở sai vị trí). Dùng SVG: `M300 50 A250 250 0 1 1 117.2 129.5`, nét 54, nét bo tròn, chấm đồng r=54 ở điểm cuối cung (xem `RING` trong `production/atomic-habits/S3/build_s3.py`).
- Short: logo nhỏ (vòng + chữ nghĩ chậm) ở góc trên bên phải MỌI khung hình, lề 100 px (chủ dự án quyết 09/12/2026, thay quy tắc cũ "chỉ ở cảnh kết"). Khung cuối có thêm logo lớn ở dưới và không cần logo nhỏ phía trên.
- Mỗi lần thêm phần tử cố định (logo, nhãn) phải kiểm tra va chạm với tiêu đề ở TẤT CẢ các cảnh. Lần đầu mình sót cảnh 6 và 8; sửa bằng cách hạ tiêu đề hoặc thu nhỏ cỡ chữ.

## 5. Ảnh nền (ChatGPT, Gemini)
- Ảnh KHÔNG có chữ, số hay logo. Nền phủ kín khung, chừa vùng phẳng cho tiêu đề (trên) và phụ đề (giữa-dưới). Nhân vật không có khuôn mặt chi tiết. Không gradient, không bóng đổ nặng. Chữ do Claude đặt sau.
- Xuất danh sách cảnh (số, mô tả, tên file) trước khi đưa ảnh. Chủ dự án gửi ảnh cho Claude theo tên file; Claude đặt chữ và dựng. Carousel: duyệt G2 xong đi thẳng G4 (không G3).
- Chuẩn tham chiếu: `production/atomic-habits/C2/slides-v1/`, `S5/bg/`, `S3/bg/`.
- Prompt vẽ (thay [ ] bằng mô tả cảnh): "Vẽ một minh họa phẳng, vector sạch, dùng đúng bảng màu thương hiệu (xanh lá #00704A, xanh rừng #1E3932, bạc hà #D4E9E2, kem #F2F0EB, đồng #CBA258 chỉ một điểm nhấn nhỏ, trắng). Tỷ lệ 9:16, 1080×1920. KHÔNG có chữ, số hay logo trong ảnh. Nền phủ kín khung; vật thể nằm trong x 90–990, y 480–1100, vùng y 0–480 và 1100–1480 chỉ là nền phẳng. Cảnh: [mô tả]. Giữ phong cách đồng nhất với ảnh tham chiếu."
- Tự kiểm từng ảnh trước khi giao, ở mức chi tiết: không chi tiết nào chạm sát mép; icon đủ lớn khi lướt nhưng không lấn chỗ của chữ; một ý chính mỗi ảnh; có khoảng thở; hình dung chữ đặt lên thật (tiêu đề trên, phụ đề dưới) rồi mới kết luận đạt. Không mặc định ảnh tốt chỉ vì đúng yêu cầu.
- Cách Claude xử lý ảnh từ ChatGPT: viền trắng mảnh ở mép (cắt 45/80 px mỗi cạnh rồi đổi về 9:16); vật thể rơi vào vùng chữ thì thêm dải màu chuyển dần ở vùng tiêu đề, hoặc đặt tiêu đề vào trong hình (bong bóng suy nghĩ cảnh 04 S3).
- Sơ đồ vòng lặp (S3 cảnh 7): vẽ vòng 4 hình tròn để trống, chữ nhãn đặt vào tâm từng hình, ảnh nhỏ gọn để không lấn vùng tiêu đề và phụ đề.
- Hook nằm giữa màn hình (S3 cảnh 1): hình minh họa nhỏ và nằm dưới chữ, không để tia sáng chồng lên chữ.
- Gemini (Nano Banana) có watermark ngôi sao ở góc dưới phải: để dưới 23% khung phẳng rồi phủ góc bằng màu nền hoặc cắt. Không dùng công cụ xóa watermark.

## 6. Chữ và phụ đề
- Pill phụ đề: nền trắng trên cảnh nền xanh đậm, nền xanh rừng trên cảnh nền sáng; mỗi chunk tối đa hai dòng; không để một chữ cuối lẻ loi (dùng khoảng trắng không ngắt).
- Phụ đề là lớp PNG trong suốt phủ theo thời gian giọng (`overlay=enable='between(t,s,e)'`); sửa phụ đề không cần dựng lại cả video.

## 7. Giọng, nhạc, thời gian
- VieNeu Studio (https://www.vieneu.io/#/studio): cần đồng ý điều khoản rồi đăng nhập Google bằng tài khoản dự án (chủ dự án tự làm). Dán script bằng cách gán giá trị trực tiếp vào ô văn bản (gõ phím dễ nhân đôi chữ). Thẻ dùng được: [cười] [thở dài] [hắng giọng] [ừm] [shh] và [1] (ngắt nghỉ); dấu "..." tạo quãng ngắt.
- Gói miễn phí khoảng 10.000 token mỗi ngày (một script đầy đủ khoảng 1.900 token); gom hết góp ý rồi mới tạo lại.
- Nhạc: ở dòng bản ghi bấm biểu tượng nốt nhạc, chọn "Poor, But Happy", thanh trượt nhạc chỉnh bằng JavaScript (kéo chuột bị lệch) về ~18%, giữ "Tự động nhỏ nhạc khi có lời", MP3, bấm "Tải xuống".
- File tải về tên `tts-<mã>-nhac-nen.mp3`, xuất hiện sau khoảng 30 giây (có thể 1–2 phút); kiểm tra thời gian sửa file vì có thể ghi đè file cùng tên. Lấy vào workspace: cấp quyền thư mục Downloads (cần mở ứng dụng Claude desktop), rồi chuyển file.
- Đo thời gian từng câu: `ffmpeg -af silencedetect=n=-22dB:d=0.4` ngay trên file có nhạc. Quãng lặng từ 0,64 giây là hết câu hoặc hết cảnh; khoảng 0,5 giây là dấu phẩy trong câu.
- Giọng đọc nhanh hơn ước tính (hook S3 dài 2,4 giây, ước 3,2 giây): đặt thời lượng khung theo giọng thật, không theo ước tính; nếu lệch thì chỉnh timeline phụ đề, không ép giọng. Đo mốc hook (3 giây đầu) và tổng thời lượng (< 60 giây).

## 8. Dựng video
- Khung nền và tiêu đề dựng bằng `tools/nc_render.py` (`render()` HTML sang PNG, `video()` zoom ≤ 3% và mờ chéo). Mẫu: `production/atomic-habits/S3/build_s3.py` (khung) và `build_s3_video.py` (video, biên cảnh `B` và phụ đề `SUBS`). Short mới: copy hai file này, đổi nội dung.
- QC: `python3 -I tools/qc_media.py video <file>` (1080×1920, 30 fps, h264, yuv420p, có âm thanh, < 90 s). Luôn xem thêm vài khung ở các giây khác nhau.

## 9. Caption và đăng
- Dòng đầu caption short là hook IN HOA, ngắn và catchy hơn lời đọc, không dấu hỏi (vd. "MUA 3 KHÓA HỌC, SAO VẪN CHƯA GIỎI"). Mọi caption có tối thiểu #nghicham và #phattrienbanthan. Caption có dòng giới hạn khi nội dung dễ bị hiểu tuyệt đối, và dòng nguồn khi dùng ý của tác giả.
- Thư mục đăng: `contents/YYYY-MM-DD-ten-ngan/` đặt theo NGÀY ĐĂNG, gồm `short_9x16.mp4` (hoặc slide), `caption.md`, `voice-script.txt`, `post.json` (publish_at ISO +07:00, video hoặc images, facebook.caption, instagram.caption). Thư mục không có `post.json` thì không bị đăng.
- Facebook Reels và Instagram Reels qua GitHub: workflow `publish-meta` (mỗi 15 phút, đọc `post.json`, ghi `status.json`). Facebook được lên lịch ở lần chạy kế tiếp; Instagram chỉ đăng khi tới giờ hẹn nên có thể trễ, GitHub chạy cron không đều. Có thể kích hoạt tay bằng REST `POST /repos/.../actions/workflows/<id>/dispatches` (inputs mode=publish); `gh workflow run` không dùng được vì GraphQL bị chặn.
- YouTube Shorts và TikTok qua Buffer: `create_post` với `customScheduled`, `schedulingType: automatic`, `dueAt` có +07:00; video là link raw GitHub `https://raw.githubusercontent.com/vietnamaiproject/content-hub/main/<đường dẫn>.mp4` (repo phải public); gắn assets theo `{video:{id:null,url:<link>}}` (`upload_asset` không có quyền). YouTube: `type: short`, tiêu đề, `categoryId` 27, public, không dành cho trẻ em, thêm #shorts. TikTok: có `title`. Không lên lịch Facebook ở Buffer để tránh đăng trùng.
- Buffer gói miễn phí: 3 kênh, tối đa 10 bài lên lịch. Mỗi nội dung dùng 2 bài (YouTube + TikTok), nên kiểm tra số bài đang chờ trước khi lên lịch.
- Sau khi lên lịch: đẩy repo, cập nhật `strategy/phase-5/board/board_data.py` rồi chạy lại để sinh `board.json` và `00-production-board.md` (Artifact bảng xem cập nhật tay riêng), ghi `decision-log.md`. Kiểm tra sau giờ đăng: `status.json` có chưa, bài Buffer đã chuyển `sent` chưa.
- Chỉ ghi nhận cổng khi chủ dự án nói đã duyệt. Hashtag và độ dài caption chưa kiểm theo giới hạn từng nền tảng; mỗi bài tự kiểm trước khi lên lịch.

## 10. Quy trình một short
1. G1 concept, G2 script (chủ dự án duyệt từng bước).
2. G3: danh sách cảnh cho ChatGPT vẽ, rồi giọng và nhạc (mục 7).
3. G4: khung chữ (mục 3–6) rồi video (mục 8); chủ dự án duyệt.
4. G5: caption, thư mục đăng, đẩy GitHub, lên lịch (mục 9), cập nhật bảng và decision-log.
