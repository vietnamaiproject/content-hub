# Decision log · Nghĩ Chậm (@nghichamofficial)

Nhật ký các quyết định quan trọng và cách làm. Thêm một dòng mỗi khi có quyết định mới. Không ghi token, mật khẩu hay thông tin nhạy cảm (repo đang công khai).

## 1. Quy tắc cố định (chủ dự án đã dặn)

- Duyệt từng nội dung một, không dồn nhiều bài cùng lúc.
- Phải cho chủ dự án xem khung hình đã sửa và script giọng đọc trước khi render video.
- Màn hình đầu của short và slide 1 của carousel luôn nền xanh lá, chữ trắng (kể cả màn hình nhấn mạnh quy tắc 2 phút của James Clear).
- Script cho giọng nữ: nói tự nhiên, đủ chủ ngữ, không cụt.
- Short chỉ cần dưới 60 giây (không cần ép dưới 45 giây).
- Một hook và một bản video cho mọi nền tảng (TikTok, YouTube Shorts, Facebook Reels); không làm hook A/B theo nền tảng.
- Lề an toàn cho chữ trên khung 1080×1920 (short và carousel): tiêu đề cách mép trên ít nhất 100 px, cách mép trái và phải ít nhất 100 px; phụ đề cách trái/phải ít nhất 100 px. Không để tiêu đề sát mép khung (09/12/2026, từ góp ý chủ dự án sau khi xem S3 cảnh 7).
- Learnings sản xuất (lề, logo, ảnh nền, giọng, dựng video): đọc `production/learnings.md` trước khi vẽ ảnh, đặt chữ hay dựng video; bổ sung mục mới sau mỗi nội dung.
- Hook không dựa vào "đọc sách", không dùng "37 lần".
- Mọi caption có tối thiểu #nghicham và #phattrienbanthan; hashtag còn lại tùy nội dung.
- Không nhân bản giọng người thật; không chi phí hay gói trả phí khi chưa được đồng ý.
- Claim khoa học đi qua sổ claim trong `strategy/phase-2-final-audit.md` (đã hiệu chỉnh Lally 2010).
- Không sửa bản nháp NC01 gốc (`contents/2026-12-08-atomic-habits`).
- Nhịp phân phối mục tiêu từ 09/12/2026: mỗi ngày 1 carousel 11:30 + 1 short 21:30 (GMT+7); chi tiết ở mục quyết định 09/12/2026.

## 2. Quyết định theo ngày

### 07/12/2026
- Phase 4 được duyệt theo Phương án B (6 short, H6 và T2 hoãn). Giờ đăng: TikTok, YouTube Shorts, Instagram 20:00; Facebook Reels 21:30 (Asia/Ho_Chi_Minh).
- Hook S2 viết lại sau góp ý "3 giây đầu bị lãng phí": màn hình đầu là chữ "BẠN CÓ THẬT SỰ LƯỜI?"; ba ví dụ song song (tập thể dục, học kỹ năng mới, dọn nhà), mỗi ví dụ có cách gỡ tương ứng (đi bộ vài bước, nghe một phần bài học, lau một chiếc bàn). Lý do: bản đầu hook yếu, ví dụ rời rạc, các khung hình không nối nhau.
- Script S2 chốt qua nhiều vòng: câu 2 đổi sang khẳng định ("Không hẳn. Đôi khi, bạn chỉ ngại làm việc quá nặng thôi."); phải nói rõ đây là mẹo của James Clear trong Atomic Habits; câu kết "Bạn không lười đâu. Chỉ cần bắt đầu bằng một việc đủ nhỏ thôi."
- Chốt một hook và một bản video cho mọi nền tảng (bỏ H1a). Lý do: giảm công sản xuất; chưa đủ lý do để làm hook khác theo nền tảng.
- Công cụ giọng: VieNeu (miễn phí, giấy phép cho phép dùng thương mại). Giọng chốt: "Duyên Hà My" (nữ, miền Nam), có nhấn nhá bằng dấu câu và thẻ cảm xúc, câu hỏi cuối lên giọng.
- Nhạc nền: "Poor, But Happy" (CC0, thư viện VieNeu), âm lượng nhạc 18%, tự nhỏ khi có giọng, có fade. Chọn thay "Blue Skies" vì chủ dự án thấy hợp hơn.
- S2 được chủ dự án duyệt (G1, G2, G3, G4, G5) và lên lịch 21:30 ngày 08/12/2026 trên cả 4 nền tảng (đổi từ 20:00 theo lệnh của chủ dự án).
- Repo `content-hub` chuyển từ private sang public (chủ dự án tự đổi) để Buffer đọc được video.
- Dọn thư mục `strategy`: xóa outline Phase 3 cũ và 3 file JSON trùng của bảng sản xuất. Giữ các file audit vì có link tới chúng và chứa sổ claim.

### 08/12/2026
- G0 (hướng sáng tạo chung) được chủ dự án duyệt, cập nhật theo S2: màu brand, Montserrat, màn hình đầu xanh lá chữ trắng, zoom 3% + mờ chéo 0,2 giây, giọng VieNeu Duyên Hà My, nhạc Poor, But Happy ~18%. File: `strategy/phase-5/01-g0-creative-direction.md`.
- Quy tắc mới: slide 1 của carousel luôn nền xanh lá, chữ trắng (như màn hình đầu của short). Không dùng nhãn chữ hoa nhỏ kiểu "CHECKLIST · LƯU LẠI" (nhìn giống AI).
- Caption carousel: không liệt kê nội dung các slide (để người xem lướt hết ảnh); không ghi nguồn trong caption. Nguồn nghiên cứu (nếu có) chỉ để dòng nhỏ trên slide.
- Ảnh/khung hình để duyệt luôn gửi thẳng trong chat, không bắt chủ dự án mở GitHub.
- C1: G1 duyệt theo bản v5 chủ dự án tự sửa; G2 duyệt (caption v6). Vàng đồng chỉ dùng ở bookmark slide 6.
- C1 G4 duyệt: bộ `production/atomic-habits/C1/slides-v6` (chữ rút gọn, "#1–#4" thay "Cách", mỗi ý có icon). Carousel nên ngắn: tiêu đề + 1–2 câu mỗi ý.
- C1 G5 duyệt: chủ dự án đổi giờ đăng sang **11:30 ngày 09/12/2026** (thay Day 3 20:00), đăng mọi nền tảng nhận được ảnh: Instagram carousel + Facebook nhiều ảnh (post.json `images`), TikTok bài ảnh (Buffer). YouTube không nhận bài ảnh. Caption v7 có câu "bạn lướt xem 4 cách sau nhé 👉".
- `scripts/publish_meta.py` thêm hỗ trợ carousel (khóa `images`, JPEG); lỗi một bài không chặn bài khác.
- Quy tắc carousel gom vào skill content-generation (`lanes/phase-5-production/carousel-rules.md`).
- YouTube cho carousel: dựng Shorts slideshow (9:16, ~25 s, nhạc `brand-guideline/music/piano-nhe-carousel` tự tạo, không bản quyền) bằng `tools/carousel_to_short.py`, đăng qua Buffer. Áp dụng cho mọi carousel. C1 Shorts lên lịch 09/12/2026 11:30.
- Phân phối 30 ngày đầu (A1): ĐÃ ĐỔI (08/12/2026): short cũng đăng Instagram Reels, tức đăng cả 4 nền tảng (TikTok, YouTube Shorts, Facebook Reels, Instagram Reels) để thử nghiệm phân phối. Trước đó A1 chỉ cho Instagram đăng carousel.
- S5 G1 v2: tập trung học tiếng Anh, hook "BA KHÓA TIẾNG ANH. LẦN CUỐI BẠN NÓI?".
- S5: nền minh họa do ChatGPT vẽ (không chữ), Claude đặt chữ + dựng; giọng VieNeu Duyên Hà My + nhạc Poor, But Happy 17%; voice+nhạc gộp một file `voice-music.mp3`. Phụ đề overlay riêng theo khoảng lặng của giọng (`build_s5_video.py`). Nút Tải xuống của VieNeu có thể treo 1–2 phút, bấm lại là ra file.
- Thứ tự sản xuất tiếp theo: C1 (carousel, Day 3) rồi S5 (short, Day 5).
- Giờ đăng short từ 08/12/2026: **21:30** (chủ dự án đổi từ 20:00; áp dụng cho S1 và các short sau, trừ khi chủ dự án đổi).
- C2: chủ dự án xác nhận phân phối trên cả 4 nền tảng: Instagram carousel, Facebook bài nhiều ảnh, TikTok bài ảnh, YouTube Shorts slideshow (9:16, ~25 s, nhạc piano nhẹ tự tạo).
- C2: G2 duyệt (v2), G4 duyệt (slides-v1, `production/atomic-habits/C2/build_c2_v1.py`), 08/12/2026. G5: chủ dự án đổi giờ đăng sang **11:30 ngày 10/12/2026** (thay Day 10 20:00), cả 4 nền tảng: Instagram + Facebook qua post.json, TikTok bài ảnh + YouTube Shorts slideshow qua Buffer.

### 09/12/2026
- **Nhịp phân phối mục tiêu (dài hạn), áp dụng từ 09/12/2026:** mỗi ngày đăng đúng **1 carousel lúc 11:30** và đúng **1 short lúc 21:30** (GMT+7), tức 2 nội dung mỗi ngày. Không đăng thêm nội dung cùng định dạng trong ngày.
- Áp dụng cả 4 nền tảng (TikTok, YouTube Shorts, Facebook, Instagram), theo cách phân phối riêng của từng định dạng đã thống nhất (carousel: Instagram carousel, Facebook nhiều ảnh, TikTok bài ảnh, YouTube Shorts slideshow; short: TikTok, YouTube Shorts, Facebook Reels, Instagram Reels).
- Thay cho cách hiểu lịch cũ ("mỗi 2–4 ngày một nội dung, không ngày nào đăng hai nội dung" trong Phase 4). Lịch Phase 4 giữ làm tài liệu gốc; các ngày đã duyệt/đã lên lịch không đổi (S2 08/12 21:30; C1 09/12 11:30; S5 09/12 21:00; C2 10/12 11:30; S1 11/12 21:30). S3 chưa chốt ngày (chờ chủ dự án quyết).
- Hệ quả đã ghi nhận: số nội dung đã lên kế hoạch (6 short + 3 carousel) không đủ cho nhịp mới; khoảng trống và đề xuất xử lý chờ chủ dự án quyết, chưa tạo nội dung mới. Buffer gói free (tối đa 10 bài hẹn giờ) chỉ lên lịch trước được khoảng 2–3 ngày ở nhịp này.
- S3 G1 v2 được chủ dự án duyệt 09/12/2026: hook **"BẠN CÓ BIẾT VÌ SAO MÌNH VỪA MỞ ĐIỆN THOẠI KHÔNG?"** (11 từ, giữ nguyên văn; xử lý thời lượng bằng nhịp dựng: giữ cảnh 1 đến giọng dứt + ~0,4 s); cảnh 7 giữ "dừng một nhịp, tự hỏi: mình đang tìm gì?" (không đổi thành đặt máy ra xa vì C2 đã lo môi trường); 8 cảnh; cảnh 8 chỉ là nền CTA, logo thêm khi dựng. Ngày đăng S3 chưa chốt (10/12 21:30 hoặc 12/12 21:30).
- **Thuật ngữ (09/12/2026):** giai đoạn 2 của vòng lặp Clear gọi là **"khao khát"** (thay "thèm muốn"), áp dụng từ S3 trở đi; các tài liệu Phase 1 và playbook cũ vẫn ghi "thèm muốn" (chưa sửa). Nguồn: Duhigg vòng 3 bước; Clear trình bày 4 giai đoạn.
- S3 (09/12/2026, chủ dự án đề xuất): thêm một câu nguồn và ý nghĩa sau 4 giai đoạn: "Đây là cách James Clear, trong Atomic Habits, trình bày việc một thói quen hình thành. Hiểu cơ chế này là một bước đầu để xây thói quen tốt và bỏ thói quen xấu." Thành cảnh 7 mới (vòng lặp đủ 4 nút), S3 thành 9 cảnh (`s3_01` đến `s3_09`). Dùng "trình bày", không nói Clear nghĩ ra vòng lặp. Chờ chủ dự án duyệt G2 v2.
- Cách thêm angle: mỗi angle làm cả carousel lẫn short; làm theo mẻ; nội dung làm thêm thì đẩy lịch sang các ngày sau, giữ nhịp 1 carousel 11:30 + 1 short 21:30. Danh sách 7 angle tiếp theo (A02, A20, A03, A14, A23, A11, A19) mới là đề xuất, chủ dự án sẽ quyết sau.
- S3 (09/12/2026): chủ dự án duyệt video S3 v1 ("tốt!") và ra lệnh đẩy GitHub rồi lên lịch 21:30 ngày 10/12 trên cả 4 nền tảng (Facebook Reels + Instagram Reels qua `post.json`; TikTok + YouTube Shorts qua Buffer). Thư mục: `contents/2026-12-10-s3-dien-thoai-vong-lap/`. G2, G3, G4 coi như đã duyệt theo lệnh này. Góp ý trong lúc duyệt: lề chữ tối thiểu 100 px; logo nhỏ ở góc trên bên phải mọi khung, dùng đúng vòng hở có chấm đồng của avatar. Đã ghi vào `production/learnings.md`. Đã lên lịch Buffer 10/12/2026 21:30 (GMT+7): YouTube Shorts (post 6b18c9049deff8d778e06f48) và TikTok (post 6b18c9129deff8d778e0738e); Facebook Reels và Instagram Reels do workflow `publish-meta` đọc `post.json`. Workflow `publish-meta` đổi cron từ mỗi giờ sang mỗi 15 phút (chủ dự án chọn, 09/12/2026) để Instagram ít trễ hơn, không tốn token. Buffer đang có 10/10 bài lên lịch (mức tối đa) cho tới khi S5/C1 đăng xong hôm nay.

## 3. Cách làm một short, từ đầu đến lúc lên lịch

1. Viết concept và script, chủ dự án duyệt từng bước (G1 concept, G2 script).
2. Dựng khung hình: `tools/nc_render.py` (HTML sang PNG bằng Playwright, bảng màu thương hiệu). Xem ví dụ ở `production/atomic-habits/S2/build_s2_v4.py` và `frames-v4/`.
3. Tạo giọng ở VieNeu Studio (https://www.vieneu.io/#/studio), đăng nhập bằng tài khoản dự án:
   - Chọn giọng ở đầu trang Phòng thu (Duyên Hà My); dán script vào ô văn bản.
   - Thẻ cảm xúc dùng được: [cười] [thở dài] [hắng giọng] [ừm] [shh] và [1] (ngắt nghỉ). Dấu "..." tạo quãng ngắt.
   - Gói miễn phí giới hạn khoảng 10.000 token mỗi ngày (một script đầy đủ khoảng 1.900 token), hết thì chờ ngày hôm sau; nên gom hết góp ý rồi mới render lại.
   - Dán văn bản bằng cách gán giá trị trực tiếp vào ô (gõ phím qua trình duyệt dễ bị nhân đôi chữ).
4. Chèn nhạc: ở mỗi dòng trong "Bản ghi" bấm biểu tượng nốt nhạc, lọc "Video ngắn · Thư giãn · Chậm", chọn bài CC0, đặt âm lượng nhạc khoảng 18%, giữ "Tự động nhỏ nhạc khi có lời", rồi bấm "Tải xuống". Lưu ý: file có thể xuất hiện chậm hoặc ghi đè lên file cũ cùng tên trong Downloads; kiểm tra thời gian sửa file.
5. Lấy file vào workspace: cấp quyền thư mục Downloads (cần mở ứng dụng Claude desktop), rồi chuyển file lên.
6. Dựng video: lấy thời gian từng câu từ khoảng lặng của file giọng (ffmpeg silencedetect), đặt thời lượng khung theo đó, ghép bằng `nc_render.video()` có mờ chéo 0,2 giây. Kiểm tra: `python3 -I tools/qc_media.py video <file>`.
7. Soạn caption (rule hashtag ở mục 1), tạo thư mục `contents/YYYY-MM-DD-ten-ngan/` chứa video, caption, script và `post.json` (publish_at, video, facebook, instagram).
8. Đẩy lên GitHub, rồi lên lịch YouTube Shorts và TikTok bằng Buffer (`customScheduled`, giờ GMT+7).

## 4. Lưu ý kỹ thuật

- Đường đăng: Facebook Reels và Instagram Reels qua GitHub (workflow `publish-meta` chạy mỗi giờ, đọc `post.json`, ghi `status.json`); YouTube Shorts và TikTok qua Buffer. Không lên lịch Facebook ở Buffer để tránh đăng trùng.
- Buffer chỉ nhận link video công khai, nên dùng link raw của GitHub: `https://raw.githubusercontent.com/vietnamaiproject/content-hub/main/<đường dẫn>.mp4`. Vì vậy repo phải để public. Nếu muốn đổi lại private thì phải có chỗ lưu video công khai khác.
- Workflow Meta: Facebook được lên lịch ở lần chạy hằng giờ kế tiếp; Instagram chỉ đăng khi tới giờ hẹn, có thể trễ vài chục phút.
- Buffer: gói miễn phí giới hạn 3 kênh (YouTube, TikTok, Facebook) và 10 bài lên lịch.
- Bảng sản xuất: sửa `strategy/phase-5/board/board_data.py` rồi chạy lại để sinh `board.json` và `00-production-board.md`. Dữ liệu của Claude Artifact (bảng xem) phải cập nhật tay riêng.
- S5 (08/12/2026) đã duyệt video + caption; lên lịch 09/12 21:00: YouTube Shorts + TikTok (Buffer), Facebook Reels (post.json), có thêm Instagram Reels (post.json) theo quyết định đổi A1. Thư mục đặt theo NGÀY ĐĂNG (`2026-12-09-s5-ba-khoa-tieng-anh`).
- Caption short: dòng đầu là hook IN HOA, ngắn và catchy hơn lời đọc (vd. "MUA 3 KHÓA HỌC, SAO VẪN CHƯA GIỎI", không dấu hỏi), rồi mới tới thân caption.
- Còn tồn: tài liệu S2 cũ (`01` đến `06`) vẫn mô tả bản v1; các file Phase 4 vẫn nhắc hook H1a; Artifact bảng sản xuất chưa cập nhật; C1 chờ chủ dự án duyệt.
- ChatGPT Project (08/12/2026): gộp master prompt vẽ ảnh và bài học render vào `chatgpt-project/00-project-instructions.md`, xóa `image-master-prompt.md`; chỉ còn MỘT file cho ChatGPT (đổi thì dán lại tay vào ô Project Instructions).
- S1 G1 v3 được chủ dự án duyệt 08/12/2026: hook "VÌ SAO CÓ LÚC BẠN BỎ CUỘC?"; 5 km là kế hoạch chính, đi bộ 10 phút là phương án dự phòng cho ngày tệ (không thay kế hoạch chính, không phải "thu nhỏ bước bắt đầu" như S2); CTA "Phương án dự phòng cho ngày tệ của bạn là gì?". Phân phối đủ 4 nền tảng, 21:30.
- Vùng an toàn hình ảnh short (từ S1, 1080×1920, lề 90 px): y 0–480 tiêu đề · 480–1100 hình chính · 1100–1480 phụ đề · 1480–1920 giao diện nền tảng. Ghi ở `strategy/phase-5/01-g0-creative-direction.md` và `chatgpt-project/00-project-instructions.md`.
- S1 G2 v2 được chủ dự án duyệt 08/12/2026: cảnh 1 giữ hook trong 3 giây đầu, "Chỉ sau ba ngày?" bắt đầu sau mốc 3 s; cảnh 7 bỏ "hoặc hơn". Quy tắc G3 cho short: đo giọng thật (mốc 3 s, tổng thời lượng < 60 s); nếu lệch dự kiến thì cập nhật timeline phụ đề theo giọng, không ép giọng đọc.
- S1 (08/12/2026, 15:26): G2 v3 (chủ dự án): cảnh 5 bỏ "Kế hoạch chính vẫn giữ nguyên.", bỏ cảnh 7 cũ vì trùng cảnh 6; còn 7 cảnh, CTA là cảnh 7. Giọng tạo lại (36,6 s; "Chỉ sau ba ngày?" bắt đầu giây 3,48). Caption duyệt. Chủ dự án ra lệnh lên lịch 11/12/2026 21:30 (GMT+7) trên 4 nền tảng. Video đăng bản chưa có nhạc nền (VieNeu không tải được bản có nhạc); thư mục `contents/2026-12-11-s1-vi-sao-bo-cuoc`.
