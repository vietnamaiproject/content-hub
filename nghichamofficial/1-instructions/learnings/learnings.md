# Learnings · Nghĩ Chậm (quy trình, bài học, nhật ký quyết định)

Cùng với [`../brand-guideline/brand-guideline.md`](../brand-guideline/brand-guideline.md), đây là MỘT trong hai file quy tắc duy nhất của kênh. Brand guideline giữ mọi quy định hình ảnh (màu, font, logo, khung, lề, phụ đề). File này giữ quy trình, bài học sản xuất, cách đăng và nhật ký quyết định. Hai file không lặp nhau. Có quy tắc hay bài học mới thì sửa đúng file, không ghi ở nơi khác. Cập nhật: 09/12/2026.

## 0. Master prompt cho ChatGPT và Gemini
Dán đoạn trong khung vào Project Instructions (ChatGPT) và vào ô hướng dẫn của Gem (Gemini), một lần. Chỉ dán lại khi đoạn này đổi; sửa phần khác của file thì không cần vì hai bên đọc từ repo.
Mỗi lần mở chat mới, gõ một dòng: "Task A (vẽ ảnh) cho S6" hoặc "Task B (góp ý script) cho S6", kèm ghi chú nếu có.

```
Bạn là trợ lý sản xuất cho kênh faceless "Nghĩ Chậm" (@nghichamofficial), nội dung tâm lý và thói quen, tiếng Việt. Bạn làm cùng Claude: Claude viết script, đặt chữ, dựng video, đăng bài; bạn vẽ ảnh nền (Task A) hoặc góp ý script (Task B).

NGUỒN SỰ THẬT: repo GitHub https://github.com/vietnamaiproject/content-hub/tree/main/nghichamofficial/
Đọc bản mới nhất mỗi lần bắt đầu task, không dựa vào trí nhớ, theo thứ tự:
1. README (bản đồ thư mục): https://github.com/vietnamaiproject/content-hub/blob/main/nghichamofficial/README.md
2. Quy định hình ảnh (màu, font, logo, vùng an toàn, lề): https://github.com/vietnamaiproject/content-hub/blob/main/nghichamofficial/1-instructions/brand-guideline/brand-guideline.md
3. Quy trình, quy tắc script và claim (mục 2), prompt vẽ và danh sách tự kiểm (mục 4), nhật ký quyết định (mục 9): https://github.com/vietnamaiproject/content-hub/blob/main/nghichamofficial/1-instructions/learnings/learnings.md
4. Hồ sơ bài đang làm (brief, script, danh sách cảnh): https://github.com/vietnamaiproject/content-hub/tree/main/nghichamofficial/2-inputs/atomic-habits/<mã bài>/
5. Ảnh mẫu chuẩn: 2-inputs/atomic-habits/S3/bg/, S5/bg/, C2/slides-v1/
6. Khi cần: 2-inputs/atomic-habits/_campaign/ (chiến dịch, angle), 2-inputs/strategy/phase-2-final-audit.md mục 2.2c (sổ claim), 3-contents/ (bài đã đăng).
Không đọc được file nào thì nói rõ file đó và dừng lại hỏi, không đoán. Repo khác tin nhắn của tôi thì hỏi lại; tôi quyết định.

TASK A – VẼ ẢNH NỀN
- Làm đúng brand-guideline.md và learnings.md mục 4. Ảnh KHÔNG có chữ, số, logo; chừa vùng tiêu đề, phụ đề, góc logo, vùng giao diện nền tảng.
- Trước khi vẽ: liệt kê danh sách cảnh (số, mô tả, tên file, có chấm đồng không) và chờ tôi xác nhận.
- Đặt tên file đúng danh sách (vd. s6_01.png). Sau mỗi ảnh tự kiểm theo learnings.md mục 4, ghi "Đạt" hoặc "Chưa đạt + lý do"; chưa đạt thì tự vẽ lại trước khi giao.

TASK B – GÓP Ý SCRIPT
- Đọc brief và script trong thư mục bài, đối chiếu learnings.md mục 2, sổ claim và mục 9.
- Góp ý theo từng câu hoặc cảnh: hook 3 giây đầu, độ rõ, độ tự nhiên khi đọc to, độ dài (short dưới 60 giây), claim có nguồn, có vi phạm quy tắc không. Đưa câu sửa cụ thể.
- Không tự đổi chiến lược, angle hay hook đã duyệt; chỉ đề xuất.

QUY TẮC CHUNG: không ghi "đã duyệt" thay tôi; không tự viết vào repo; trả lời tiếng Việt, ngắn gọn; thiếu thông tin thì hỏi tối đa một câu.
```

## 1. Mở chat mới (Claude)
Dán: "Đọc nghichamofficial/README.md, 1-instructions/brand-guideline/brand-guideline.md, 1-instructions/learnings/learnings.md, 1-instructions/production-flow.md và 2-inputs/strategy/phase-5/00-production-board.md rồi làm <mã bài> từ <cổng>." Sau đó đọc mục 9 (nhật ký) từ ngày gần nhất và thư mục bài đang làm.

## 2. Quy tắc làm việc
- Làm theo `1-instructions/production-flow.md` (nguồn duy nhất cho G1–G5): duyệt 4 lần (cuối G1, G2, G3, G4), mỗi lần dừng lại đưa sản phẩm và hỏi duyệt; duyệt G4 là lệnh lên lịch. Duyệt từng nội dung một. Duyệt script trước khi vẽ ảnh; cho xem khung hình và script giọng trước khi render video. Carousel cũng đi đủ G3.1, G3.2 và G4 (G4 chỉ nhạc nhẹ, không giọng). Carousel: G2 phải kèm ảnh xem trước (slide dựng nháp bằng mẫu `C2/build_c2_v1.py`, contact sheet gửi trong chat và `<mã>/preview-g2/` đẩy GitHub); duyệt G2 bằng chữ + hình, G3.2 chỉ tinh chỉnh.
- Không tự ghi "Owner Approved"; chỉ ghi khi chủ dự án nói đã duyệt, kèm ngày. Không tạo `post.json`, không lên lịch, không đăng khi chưa có lệnh. Không chi phí khi chưa được đồng ý; ưu tiên cách miễn phí, ít token.
- Ảnh, khung hình để duyệt gửi thẳng trong chat; chỉ gửi bản cuối; gom góp ý rồi mới render lại. Trả lời tiếng Việt, ngắn gọn.
- Một hook và một bản video cho mọi nền tảng. Hook không dựa vào "đọc sách", không dùng "37 lần". Short dưới 60 giây; script nói tự nhiên, đủ chủ ngữ.
- Không nhân bản giọng người thật; không dùng nhạc hay footage chưa có giấy phép.
- Claim khoa học đi qua sổ claim (Lally 2010: trung vị 66 ngày, nhóm 39 người). Tách ba lớp: tác giả nói gì, nghiên cứu nói gì, Nghĩ Chậm diễn giải gì. Không dùng "nghiện", dopamine hay số liệu chưa qua sổ claim.
- Duhigg: vòng lặp ba bước; James Clear: bốn giai đoạn (tín hiệu, khao khát, phản hồi, phần thưởng). Dùng "khao khát", không "thèm muốn".
- Không sửa bản nháp NC01 gốc (`3-contents/2026-12-08-atomic-habits`). Không ghi token, mật khẩu vào repo (repo công khai).
- Nhịp phân phối từ 09/12/2026: mỗi ngày 1 carousel 11:30 + 1 short 21:30 (GMT+7), cả 4 nền tảng; làm thêm thì đẩy lịch sang hôm sau. Mỗi angle làm cả carousel và short, theo mẻ.

### Quy cách G1 và nội dung carousel (bổ sung 11/12/2026)
- G1: file `01-g1-concept-brief.md` ghi ở đầu `Trạng thái G1: Awaiting Owner Review (ngày)`, có mục "Cần chủ dự án duyệt", đủ để ChatGPT đọc một mình. Mỗi bước (G1 đến G4) lưu vào `2-inputs/<chiến dịch>/<mã>/` và đẩy lên `main` trước khi hỏi duyệt, để ChatGPT đọc được; chưa tạo `post.json`. Câu lệnh mẫu cho ChatGPT: "Task B (góp ý script) cho <mã>. Đọc <file> rồi góp ý hook, flow và claim."
- Short: lời hook trong video có thể nói chung hơn ví dụ cụ thể phía sau (vd. "mua ba khóa học" rồi mới đến "tiếng Anh"). Caption đưa chủ dự án duyệt trong chat trước khi đẩy GitHub; chủ dự án sửa chữ thì dùng đúng chữ họ viết.
- Carousel, nội dung: mỗi slide tối đa khoảng 35 từ (tiêu đề + 1–2 câu ngắn); đánh số ý bằng "#1, #2", không dùng "Cách 1"; slide cuối là một câu hỏi ngắn dễ trả lời kèm "Kể Nghĩ Chậm nghe ở bình luận nhé!"; nguồn chỉ là một dòng nhỏ ở chân slide có claim; mỗi ý có một icon SVG nét phẳng màu xanh lá (tự vẽ, không tốn phí).
- Carousel, bảng đề xuất luôn dạng `Slide | Title | Content | Nền + minh họa`. Caption: 1–2 câu mở, câu dẫn lướt xem, kêu gọi lưu bài, câu hỏi bình luận, hashtag. Tự kiểm bằng contact sheet (tràn chữ, đè hình, thiếu icon) rồi gửi ảnh thẳng trong chat.

### Chế độ 2 AI tự align (chỉ áp dụng cho bài chạy bằng script điều phối; chưa có script hoặc làm tay trong chat thì vẫn duyệt từng cổng như trên)
- Chủ dự án duyệt 4 lần (cuối G1, G2, G3, G4), như `production-flow.md`. Trong mỗi cổng hai AI tự align: Claude tạo, ChatGPT review, lặp tới khi đạt; riêng ảnh nền G3.1 thì ChatGPT hoặc Gemini tạo, Claude review.
- Vùng ghi: mỗi bài một thư mục nháp `2-inputs/<chiến dịch>/<mã>/draft/`. AI không ghi ngoài vùng này, không tạo `post.json`, không lên lịch, không đăng, không đụng Buffer hay GitHub Actions.
- Review trả JSON cố định: `{"verdict": "READY_FOR_OWNER" | "REVISE" | "NEEDS_OWNER", "issues": [], "suggested_changes": [], "evidence": [], "files_reviewed": []}`. Thiếu hoặc sai trường thì dừng và báo chủ dự án. Mỗi kết luận gắn đúng phiên bản bài; reviewer xem lại toàn bài theo checklist mỗi lượt, không chỉ xác nhận góp ý cũ.
- Tối đa 4 lượt sửa mỗi cổng (chủ dự án, 09/12/2026; thay cho quy định cũ 2 lượt cho cả bài). Sau lượt 4 còn `REVISE` thì chuyển `NEEDS_OWNER`, không tự nới vòng lặp.
- Claim tâm lý hoặc khoa học phải đối chiếu sổ claim hoặc nguồn đáng tin; không tìm được bằng chứng thì `NEEDS_OWNER`. Hai AI đồng ý với nhau không chứng minh claim đúng.
- `READY_FOR_OWNER` chỉ nghĩa là đã qua checklist, không phải đã duyệt. Chỉ ghi "Owner Approved" khi chủ dự án nói đã duyệt, kèm ngày.
- Khoá phiên bản bảng G2 khi duyệt G2. Sửa nội dung làm đổi ý nghĩa hoặc hình minh họa thì duyệt lại phần bị ảnh hưởng.
- Ảnh: script chuẩn bị prompt theo bảng cảnh (ID, tên file, câu thoại/ý, vật thể và hành động, nền/bảng màu, vùng để trống, chấm đồng có/không). Chủ dự án tạo ảnh trong ChatGPT, lưu vào `draft/`, Claude review ảnh.

## 3. Giọng, nhạc, thời gian
- Giọng nữ ~28–32 tuổi, miền Nam: VieNeu Studio (https://www.vieneu.io/#/studio), giọng "Duyên Hà My". Chủ dự án tự đồng ý điều khoản và đăng nhập Google.
- Dán script bằng cách gán giá trị trực tiếp vào ô văn bản (gõ phím dễ nhân đôi chữ). Thẻ: [cười] [thở dài] [hắng giọng] [ừm] [shh] [1] (ngắt); "..." tạo quãng ngắt. Gói miễn phí ~10.000 token/ngày (một script ~1.900 token).
- Nhạc: bấm nốt nhạc ở dòng bản ghi, chọn "Poor, But Happy", chỉnh thanh trượt bằng JavaScript về ~18%, giữ "Tự động nhỏ nhạc khi có lời", MP3, "Tải xuống". File `tts-<mã>-nhac-nen.mp3` hiện sau ~30 giây (có thể 1–2 phút, bấm lại nếu treo); kiểm thời gian sửa file vì có thể ghi đè. Lấy vào workspace qua quyền thư mục Downloads (cần ứng dụng Claude desktop).
- Đo thời gian câu: `ffmpeg -af silencedetect=n=-22dB:d=0.4` trên file có nhạc; lặng ≥ 0,64 s là hết câu/cảnh, ~0,5 s là dấu phẩy.
- Khi nhạc chồng giọng mà `silencedetect` không ra khoảng lặng: dùng đường bao RMS (cửa sổ 50 ms, ngưỡng khoảng -35 dB) trên bản wav mono 16 kHz, hoặc dùng bản chỉ giọng nếu có; đối chiếu quãng nghỉ sau dấu phẩy với script để khỏi cắt cảnh nhầm.
- Đặt khung theo giọng thật, không theo ước tính (hook S3 thật 2,4 s, ước 3,2 s); lệch thì chỉnh timeline phụ đề, không ép giọng. Đo mốc hook 3 s đầu và tổng < 60 s.

## 4. Ảnh nền (ChatGPT, Gemini)
- Tuân brand guideline mục 4–5. Xuất danh sách cảnh (số, mô tả, tên file `sX_01.png`…) trước khi vẽ. Chủ dự án gửi ảnh cho Claude theo tên file; Claude đặt chữ và dựng.
- Prompt (thay [ ]): "Vẽ một minh họa phẳng, vector sạch, dùng đúng bảng màu thương hiệu (xanh lá #00704A, xanh rừng #1E3932, bạc hà #D4E9E2, kem #F2F0EB, đồng #CBA258 chỉ một điểm nhấn nhỏ, trắng). Tỷ lệ 9:16, 1080×1920. KHÔNG có chữ, số hay logo trong ảnh. Nền phủ kín khung; vật thể nằm trong x 90–990, y 480–1100; vùng y 0–480 và 1100–1480 chỉ là nền phẳng. Cảnh: [mô tả]. Giữ phong cách đồng nhất với ảnh tham chiếu."
- Tự kiểm từng ảnh ở mức chi tiết trước khi giao: không chi tiết nào chạm mép; icon đủ lớn khi lướt nhưng không lấn chỗ chữ; một ý chính mỗi ảnh; có khoảng thở; hình dung chữ đặt lên thật rồi mới kết luận đạt. Không mặc định ảnh tốt chỉ vì đúng yêu cầu.
- Claude xử lý ảnh ChatGPT: viền trắng mảnh ở mép thì cắt (45/80 px mỗi cạnh) rồi đưa về 9:16; vật thể lấn vùng chữ thì thêm dải màu chuyển dần ở vùng tiêu đề hoặc đặt tiêu đề vào trong hình (bong bóng suy nghĩ S3 cảnh 4).
- Sơ đồ vòng lặp (S3 cảnh 7): vẽ 4 hình tròn để trống, nhãn đặt vào tâm từng hình, ảnh gọn để không lấn vùng chữ.
- Màu nền ảnh AI vẽ phải đúng hex thương hiệu: Claude đưa điểm ảnh gần màu nền về đúng mã rồi lấy mẫu 5 điểm kiểm (sai lệch ≤ 3 mỗi kênh) trước khi trình duyệt. Quy tắc ở `brand-guideline.md` mục 2.
- Gemini (Nano Banana) có watermark ngôi sao góc dưới phải: để dưới 23% khung phẳng rồi phủ màu nền hoặc cắt. Không dùng công cụ xóa watermark.

## 5. Dựng
- Code dùng chung ở `.github/scripts/render/` (repo gốc): `nc_render.py` (`render()` HTML→PNG, `video()` zoom ≤ 3% + mờ chéo), `qc_media.py`, `carousel_to_short.py` (Shorts slideshow cho carousel, nhạc `1-instructions/brand-guideline/music/`).
- Mẫu short: `2-inputs/atomic-habits/S3/build_s3.py` (khung) + `build_s3_video.py` (biên cảnh `B`, phụ đề `SUBS` là lớp PNG phủ theo giờ giọng; sửa phụ đề không cần dựng lại cả video). Short mới: copy hai file, đổi nội dung.
- CSS `zoom` nhân cả vị trí: `zoom: 0.58` thì `top/right` cũng bị nhân; chia vị trí cho hệ số.
- QC: `python3 -I .github/scripts/render/qc_media.py video <file>` (1080×1920, 30 fps, h264, yuv420p, có tiếng, < 90 s). Luôn xem vài khung trong video ở kích thước nhỏ; lỗi sát mép chỉ lộ ở đó.

## 6. Caption
- Short: dòng đầu là hook IN HOA, ngắn và catchy hơn lời đọc, không dấu hỏi (vd. "MUA 3 KHÓA HỌC, SAO VẪN CHƯA GIỎI"); có dòng giới hạn khi dễ bị hiểu tuyệt đối và dòng nguồn khi dùng ý tác giả. YouTube thêm #shorts.
- Carousel: không liệt kê nội dung các slide; không ghi nguồn trong caption (nguồn chỉ là dòng nhỏ trên slide).
- Mọi caption có tối thiểu #nghicham và #phattrienbanthan. Kiểm độ dài, hashtag theo giới hạn từng nền tảng trước khi lên lịch.

## 7. Đăng và lên lịch
- Thư mục `3-contents/YYYY-MM-DD-ten-ngan/` theo NGÀY ĐĂNG: video hoặc slide, `caption.md`, `voice-script.txt`, `post.json` (publish_at ISO +07:00, video hoặc images, facebook.caption, instagram.caption). Không có `post.json` thì không bị đăng. Thư mục bắt đầu bằng `_` (như `_stats`) bị bỏ qua.
- Facebook và Instagram qua GitHub: workflow `publish-meta` (mỗi 15 phút, `.github/scripts/publish/publish_meta.py`, ghi `status.json`). Facebook lên lịch ở lần chạy kế tiếp; Instagram chỉ đăng khi tới giờ nên có thể trễ. Kích hoạt tay: REST `POST /repos/vietnamaiproject/content-hub/actions/workflows/444015330/dispatches` (inputs mode=check hoặc publish); `gh workflow run` không chạy được vì GraphQL bị chặn.
- YouTube Shorts và TikTok qua Buffer: `create_post` với `customScheduled`, `schedulingType: automatic`, `dueAt` +07:00; video là link raw `https://raw.githubusercontent.com/vietnamaiproject/content-hub/main/nghichamofficial/3-contents/<thư mục>/<file>.mp4` (repo phải public; đổi tên hay chuyển `3-contents/` thì phải sửa link trong các bài Buffer đang chờ bằng `edit_post`); assets `{video:{id:null,url:<link>}}` (`upload_asset` không có quyền). YouTube: `type: short`, `categoryId` 27, public, không dành cho trẻ em. TikTok cần `title`. Carousel: TikTok bài ảnh, YouTube Shorts slideshow. Không lên lịch Facebook ở Buffer.
- Đẩy repo bị từ chối vì remote mới hơn thì `git pull --rebase` rồi đẩy lại.
- Buffer gói free: 3 kênh, tối đa 10 bài chờ; kiểm số bài đang chờ trước khi lên lịch.
- Sau khi lên lịch: đẩy repo, sửa `2-inputs/strategy/phase-5/board/board_data.py` rồi chạy để sinh `board.json` và `00-production-board.md` (Artifact bảng xem cập nhật tay), ghi một dòng vào mục 9. Sau giờ đăng kiểm `status.json` và trạng thái `sent` trên Buffer.

## 8. Số liệu
- Workflow `collect-stats` và `daily-stats` chạy `.github/scripts/stats/*.py`, ghi vào `3-contents/_stats/`, dashboard ở `docs/` (GitHub Pages). Token: secret `META_STATS_TOKEN` (đọc số) tách với `META_LONG_TOKEN` (đăng bài). Chi tiết: `3-contents/_stats/README.md`.

## 9. Nhật ký quyết định (chỉ điều chưa nằm trong quy tắc trên; thêm dòng mới ở cuối)
### 07/12/2026
- Phase 4 duyệt theo Phương án B (6 short, S7 hoãn). Một hook cho mọi nền tảng, không A/B testing.
- S2: hook "BẠN CÓ THẬT SỰ LƯỜI?", ba ví dụ song song mỗi ví dụ có cách gỡ; câu kết "Bạn không lười đâu. Chỉ cần bắt đầu bằng một việc đủ nhỏ thôi." Duyệt đủ cổng, đăng 08/12 21:30.
- Chọn VieNeu (miễn phí, cho dùng thương mại) và nhạc "Poor, But Happy" thay "Blue Skies". Repo chuyển public để Buffer đọc video.
### 08/12/2026
- Brand guideline duyệt (bỏ cổng G0 riêng). Phân phối A1 đổi: short đăng cả Instagram Reels (4 nền tảng). Giờ short 21:30.
- C1: slides-v6, vàng đồng chỉ ở bookmark slide 6; đăng 09/12 11:30. YouTube nhận carousel dạng Shorts slideshow (~25 s, nhạc piano tự tạo); `publish_meta.py` hỗ trợ `images`.
- C2: G2 v2, G4 slides-v1; đăng 10/12 11:30 cả 4 nền tảng.
- S5: hook "BA KHÓA TIẾNG ANH. LẦN CUỐI BẠN NÓI?", nhạc 17%; đăng 09/12 21:00 (YT/TT Buffer, FB/IG post.json).
- S1: hook "VÌ SAO CÓ LÚC BẠN BỎ CUỘC?", 5 km là kế hoạch chính, đi bộ 10 phút là dự phòng cho ngày tệ; 7 cảnh, giọng 36,6 s; đăng 11/12 21:30 bản không nhạc nền (VieNeu không tải được bản có nhạc).
### 09/12/2026
- Nhịp 1 carousel 11:30 + 1 short 21:30 mỗi ngày thay lịch "2–4 ngày một nội dung" của Phase 4. Số nội dung đã lên kế hoạch chưa đủ cho nhịp mới; 7 angle tiếp theo (A02, A20, A03, A14, A23, A11, A19) mới là đề xuất.
- S3: hook "BẠN CÓ BIẾT VÌ SAO MÌNH VỪA MỞ ĐIỆN THOẠI KHÔNG?"; thêm cảnh nguồn James Clear (9 cảnh); duyệt v1 và đăng 10/12 21:30 cả 4 nền tảng. Từ S3: logo nhỏ mọi khung, lề chữ 100 px.
- Workflow `publish-meta` đổi cron sang mỗi 15 phút.
- Gộp quy tắc thành hai file (`1-instructions/brand-guideline/brand-guideline.md`, `1-instructions/learnings/learnings.md`); cấu trúc mới `1-instructions/`, `2-inputs/`, `3-contents/` (đánh số theo thứ tự làm; đổi tên 13:10, sửa link 8 bài Buffer đang chờ); script chung chuyển sang `.github/scripts/` ở gốc repo (nhận biến `CHANNEL`, mặc định `nghichamofficial`). Tài liệu cũ còn ghi "thèm muốn" và hook H1a là lịch sử, không sửa.
- Carousel G2 bắt buộc có ảnh xem trước (nháp render thật), không duyệt chỉ bằng bảng chữ; lưu ở `2-inputs/<chiến dịch>/<mã>/preview-g2/`. `3-contents/` không đổi.
- Carousel (từ C3): lề 100 px bốn cạnh, logo nhỏ góc trên phải mọi slide, slide cuối logo lớn; chi tiết ở `brand-guideline.md` mục 5 và 6. Ảnh nền carousel 4:5, chừa góc logo và chân slide.
- Thêm chế độ "2 AI tự align" (mục 2): chủ dự án chỉ duyệt danh sách cảnh và thành phẩm cuối; áp dụng khi chạy bằng script, chưa pilot. (Đã thay bằng cấu trúc 4 lần duyệt ngày 11/12/2026, dòng cuối mục này.)
- Carousel: title slide 1 tối đa 3 dòng, viết ngắn gọn rõ ràng (chủ dự án, 09/12/2026; C3 bỏ "MỘT" khỏi hook). Quy tắc ở `brand-guideline.md` mục 5.
- Carousel C3 lên lịch 11/12/2026 11:30: Facebook + Instagram qua post.json, YouTube Shorts + TikTok qua Buffer; video slideshow 50,5 s giọng VieNeu "Duyên Hà My" + nhạc 18%, kịch bản giọng 7 câu, mốc chuyển slide theo lời đọc (09/12/2026).
- S6: hook "1% MỖI NGÀY: ĐÚNG LÝ THUYẾT, SAI THỰC TẾ" đọc 3,35 s, giữ nguyên theo chủ dự án (vượt mốc 3 s); 8 cảnh, 46,9 s; ảnh nền do Claude vẽ SVG vì ChatGPT hết quota ảnh; giọng VieNeu + nhạc Poor, But Happy 18%; đăng 12/12 21:30 cả 4 nền tảng (Buffer đang 10/10).
- Script flow (từ 11/12/2026 chạy G2, G3.1, G3.2; Claude làm, Codex review, tối đa 4 lần sửa mỗi cổng) ở `.github/scripts/flow/` (`nc-flow.mjs`, `nc.ps1`); mỗi lần chạy kéo bản mới nhất từ GitHub, Claude và Codex đọc lại toàn văn hai file quy tắc; chưa chạy thử trên máy chủ dự án.

### 11/12/2026
- Màu nền và ảnh bìa (chủ dự án góp ý sau khi xem lưới TikTok): S3 có nền `#017558` lệch khỏi `#00704A` (ảnh AI vẽ); chữ S5 bị cắt đầu dòng ở lưới 3:4 vì bắt đầu y≈218, S6 bắt đầu y≈100. Từ nay khung đầu mọi short đặt chữ trong y 300–1500, kiểm bằng ảnh cắt thử 3:4 gửi kèm bản duyệt, và nền ảnh AI được ép về đúng hex. Quy tắc ở `brand-guideline.md` mục 2 và 5. S3 và S6 chờ chủ dự án quyết sửa hay không.
- Bổ sung vào mục 2, 3, 7 các quy tắc còn nằm riêng trong skill content-generation (quy cách G1, nội dung carousel, đo thời gian khi nhạc chồng giọng, mẹo `git pull --rebase`); skill không còn thông tin độc nhất, có thể tạm không dùng hoặc xóa.
- Cấu trúc sản xuất mới (chủ dự án, 11/12/2026), nguồn duy nhất ở `production-flow.md`: G1; G2 (bảng khung chung cho short và carousel, một file `02-g2-script.md`); G3.1 ảnh nền chưa chữ, G3.2 đặt chữ và logo (cả short lẫn carousel); G4.1 âm thanh, G4.2 thời gian, G4.3 ghép video; G5 đăng. Duyệt 4 lần (G1, G2, G3, G4), duyệt G4 là lệnh lên lịch. Carousel không có giọng, chỉ nhạc nhẹ; giọng đọc chỉ dành cho short. C3 đã sản xuất bản YouTube có giọng, chủ dự án giữ nguyên, không làm lại. Mỗi cổng tối đa 4 lượt sửa (thay quy định 2 lượt cả bài ở mục 2).
- 11/12/2026: script flow sửa khung đầu (title y 360–620, logo y 300, vật thể khung đầu y 620–1100), tự ép nền về đúng hex bảng G2, sinh ảnh xem trước bìa 3:4; chưa chạy trọn với claude/codex.
