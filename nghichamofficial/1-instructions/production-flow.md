# Quy trình sản xuất · Nghĩ Chậm (nguồn duy nhất cho G1–G5)

Cập nhật 11/12/2026 theo chỉ đạo của chủ dự án. Áp dụng cho short (S) và carousel (C). Claude và ChatGPT đọc file này cùng `brand-guideline/brand-guideline.md` và `learnings/learnings.md` trước khi làm. Bảng cổng chỉ nằm ở đây; `glossary.md` chỉ trỏ về đây.

## 1. Tổng quan

Chủ dự án duyệt 4 lần (cuối G1, G2, G3, G4). Duyệt xong mới sang cổng kế tiếp. Duyệt xong G4 là lệnh lên lịch, G5 chạy ngay, không duyệt thêm.

| Cổng | Việc | Short | Carousel | Duyệt |
| --- | --- | --- | --- | --- |
| G1 | Concept: ý tưởng, lời hứa, hook, claim | Có | Có | Lần 1 |
| G2 | Script và bảng khung (một bảng chung) | Có lời đọc | Cột lời đọc để trống | Lần 2 |
| G3.1 | Ảnh nền chưa chữ | 9:16 | 4:5 | Không dừng riêng |
| G3.2 | Đặt chữ và logo vào khung | Khung hình | Slide | Lần 3 |
| G4.1 | Âm thanh | Giọng + nhạc nhẹ | Chỉ nhạc nhẹ, không giọng | Không dừng riêng |
| G4.2 | Thời gian | Đo theo giọng | Chia theo lượng chữ | Không dừng riêng |
| G4.3 | Ghép video và QC | Short có giọng và nhạc | Shorts slideshow chỉ nhạc | Lần 4 |
| G5 | Caption, đăng, lên lịch | Có | Có | Không (lệnh là việc duyệt G4) |

Thành phẩm cuối: short = một video có giọng và nhạc nền. Carousel = bộ ảnh slide (JPEG) cho Instagram, Facebook, TikTok, cộng một Shorts slideshow chỉ có nhạc nhẹ cho YouTube. Carousel không bao giờ có giọng đọc (chủ dự án, 11/12/2026).

Quy tắc chung:
- Trong mỗi cổng, hai AI tự align: một bên làm, một bên review, tối đa 4 lượt sửa mỗi cổng. Review trả JSON `READY_FOR_OWNER`, `REVISE` hoặc `NEEDS_OWNER` (xem `learnings.md` mục 2). `READY_FOR_OWNER` chỉ là qua checklist, không phải đã duyệt.
- Mỗi cổng lưu sản phẩm vào `2-inputs/<chiến dịch>/<mã>/` và đẩy lên `main` trước khi hỏi duyệt, để ChatGPT (chỉ đọc repo) góp ý. Đây là bản nháp: chưa tạo `post.json`, chưa đụng `3-contents/`.
- Chỉ ghi "Owner Approved" khi chủ dự án nói đã duyệt, kèm ngày. Không nhảy cổng. Im lặng không phải là đồng ý.
- Ảnh và khung cần duyệt gửi thẳng trong chat, không bắt chủ dự án mở GitHub.
- Không chi phí hay gói trả phí khi chưa được đồng ý; ưu tiên cách miễn phí, ít token.

## 2. Từng cổng

### G1 · Concept
- Làm: Claude viết, ChatGPT góp ý qua repo.
- Đầu ra: `01-g1-concept-brief.md`. Dòng đầu: `Trạng thái G1: Awaiting Owner Review (ngày)`. Nội dung: lời hứa, đối tượng, hook, kiểu kể, CTA, claim cần kiểm, mục "Cần chủ dự án duyệt". Đủ để ChatGPT đọc một mình.
- Quy tắc: hook rõ trong 3 giây đầu, một hook cho mọi nền tảng, không dựa vào "đọc sách", không dùng "37 lần". Claim đi qua sổ claim (`2-inputs/strategy/phase-2-final-audit.md` mục 2.2c). Carousel: title slide 1 tối đa 3 dòng.
- Duyệt lần 1.

### G2 · Script và bảng khung
- Làm: Claude viết, ChatGPT review. Đầu ra một file: `02-g2-script.md`, cùng cấu trúc cho short và carousel. (Các bài cũ dùng tên `02-g2-slide-content.md` cho carousel; bài mới dùng `02-g2-script.md`.)
- Bảng bắt buộc, mỗi dòng một khung (short) hoặc một slide (carousel):

| Khung | Title chính | Phụ đề | Lời đọc | Mô tả ảnh nền | Nền | Claim |
| --- | --- | --- | --- | --- | --- | --- |

  - Title chính: chữ lớn trên màn hình. Phụ đề: chữ nhỏ bên dưới; với carousel là nội dung slide (tối đa khoảng 35 từ). Lời đọc: câu giọng đọc; carousel để trống. Mô tả ảnh nền: vật thể, hành động, vùng để trống, có chấm đồng hay không, không chữ. Nền: một trong năm màu thương hiệu. Claim: ghi nguồn trong sổ claim hoặc "không".
  - Cuối bảng ghi một dòng: `Tổng số khung: N`.
- Short: dưới 60 giây, hook trong 3 giây đầu, giọng nữ tự nhiên đủ chủ ngữ. Đầu ra kèm `voice-script.txt`. Khung đầu: chữ và vật thể chính nằm trong y 300–1500 (ảnh bìa lưới TikTok 3:4, xem `brand-guideline.md` mục 5).
- Carousel: đánh số ý "#1, #2"; slide cuối là một câu hỏi ngắn kèm "Kể Nghĩ Chậm nghe ở bình luận nhé!"; nguồn chỉ là một dòng nhỏ ở chân slide; mỗi ý một icon SVG.
- Carousel kèm ảnh xem trước (contact sheet slide dựng nháp) ở `<mã>/preview-g2/`; short không cần.
- Duyệt lần 2. Sau khi duyệt, khóa phiên bản bảng; sửa nội dung làm đổi ý nghĩa hay hình thì duyệt lại phần bị ảnh hưởng.

### G3 · Hình

**G3.1 Ảnh nền chưa chữ**
- Làm: ChatGPT hoặc Gemini vẽ theo bảng G2 (chủ dự án chọn bản tốt hơn); Claude review. Khi ChatGPT hết quota ảnh, Claude vẽ SVG thay (miễn phí).
- Yêu cầu: không chữ, số, logo; nền phủ kín, đúng bảng màu, flat vector; khung 9:16 (1080×1920) cho short, 4:5 (1080×1350) cho carousel; vật thể trong x 90–990 và đúng vùng dọc (`brand-guideline.md` mục 5); nền đúng mã hex, sai lệch tối đa 3 mỗi kênh (Claude đưa điểm ảnh gần nền về đúng mã rồi lấy mẫu 5 điểm để kiểm); cắt viền trắng; Gemini có watermark góc dưới phải thì phủ màu nền hoặc cắt.
- Đầu ra: `bg/<mã>_NN.png`. Prompt vẽ ảnh: `learnings.md` mục 0 và mục 4.

**G3.2 Đặt chữ và logo**
- Làm: Claude dựng, ChatGPT review ảnh.
- Việc: đặt title chính và phụ đề đúng bảng G2; logo nhỏ góc trên phải mọi khung (khung cuối: logo lớn ở dưới); lề chữ 100 px; chống chữ mồ côi bằng `&nbsp;`. Khung đầu của short: cắt thử 3:4 (y 240–1680) và gửi kèm để kiểm chữ không bị cắt.
- Đầu ra: `frames/` (short) hoặc `slides/` (carousel, JPEG vì Instagram không nhận PNG), kèm contact sheet. Tự kiểm tràn chữ, đè hình, thiếu icon.
- Duyệt lần 3: chủ dự án xem chữ và hình cùng lúc.

### G4 · Âm thanh và video

**G4.1 Âm thanh**
- Short: giọng VieNeu "Duyên Hà My" + nhạc "Poor, But Happy" 18%; đầu ra `voice-music.mp3`, giữ thêm bản chỉ giọng để đo thời gian (`learnings.md` mục 3).
- Carousel: chỉ nhạc nhẹ (piano trong `brand-guideline/music/`), không giọng.

**G4.2 Thời gian**
- Short: đo thời gian từng câu theo giọng thật (`silencedetect`; khi nhạc chồng giọng dùng đường bao RMS), cắt cảnh giữa khoảng lặng; hook không quá 3 giây, tổng dưới 60 giây.
- Carousel: không có giọng để đo; chia thời lượng mỗi slide theo lượng chữ, tổng khoảng 25 giây.

**G4.3 Ghép video và QC**
- Công cụ: `.github/scripts/render/nc_render.py` (`video()`: zoom tối đa 3%, mờ chéo 0,2 giây), `carousel_to_short.py` cho slideshow, QC bằng `qc_media.py` (1080×1920, 30 fps, h264, yuv420p, có tiếng, dưới 90 giây). Short: phụ đề là lớp PNG phủ theo giờ giọng.
- Đầu ra: `short_9x16.mp4` cùng caption nháp, gửi video trong chat.
- Duyệt lần 4. Duyệt xong là lệnh lên lịch.

### G5 · Caption, đăng, lên lịch
- Chỉ làm sau khi chủ dự án duyệt G4. Quy tắc caption: `learnings.md` mục 6. Đăng và lên lịch: `learnings.md` mục 7 (thư mục `3-contents/YYYY-MM-DD-ten-ngan/` theo ngày đăng, `post.json`, Facebook và Instagram qua GitHub, YouTube Shorts và TikTok qua Buffer).
- Sau khi lên lịch: cập nhật bảng sản xuất (`board_data.py`), ghi một dòng vào `learnings.md` mục 9, đẩy repo. Sau giờ đăng kiểm `status.json` và trạng thái `sent` trên Buffer.

## 3. Ai làm, ai review

| Cổng | Làm | Review |
| --- | --- | --- |
| G1, G2 | Claude | ChatGPT |
| G3.1 | ChatGPT hoặc Gemini (Claude vẽ SVG khi hết quota) | Claude |
| G3.2 | Claude | ChatGPT |
| G4.1 đến G4.3 | Claude (VieNeu cần trình duyệt đã đăng nhập) | ChatGPT xem nội dung nếu chủ dự án nhờ |
| G5 | Claude | Không |

## 4. Tình trạng script `nc-flow.mjs` (11/12/2026)

Script chạy G2 → G3.1 → G3.2 (G1, G4, G5 làm trong chat). Chạy từng cổng để duyệt:
- `.\nc.ps1 -Post S7 -Angle A02 -To g2` dừng sau G2 (bảng khung).
- `.\nc.ps1 -Post S7 -From g3 -To g3.1 -Dir out\S7-<giờ>` dừng sau G3.1 (ảnh nền); đây chỉ là chỗ dừng kỹ thuật để chạy tiếp hoặc thay ảnh, chưa phải điểm duyệt.
- `.\nc.ps1 -Post S7 -From g3.2 -Dir out\S7-<giờ>` chạy G3.2 (đặt chữ và logo).

Script đọc `01-g1-concept-brief.md` đã duyệt nếu file có trong repo (nên G1 phải đẩy lên `main` trước), và đọc bảng G2 theo tên cột (cả bảng mới lẫn bảng cũ của S1–S6).

Đã có sẵn trong script (từ 11/12/2026): khung đầu của short đặt title ở y 360–620 và logo ở y 300 (trong vùng an toàn ảnh bìa y 300–1500), vật thể khung đầu phải ở y 620–1100; nền ảnh tự ép về đúng hex của cột "Nền" trong bảng G2 (báo lỗi nếu lệch xa); sinh `cover-3x4-preview.png` (cắt y 240–1680) để chủ dự án xem ảnh bìa lưới TikTok khi duyệt G3.2.

Còn thiếu, cần kiểm tay khi chạy thử:
1. Script mới chỉ kiểm cú pháp và quy tắc vùng bằng ảnh giả, chưa chạy trọn với `claude`, `codex` và Edge; lần chạy thử đầu cần xem kỹ `frames-sheet.png` và `cover-3x4-preview.png`.
2. G3.1 trong script do Claude vẽ SVG; muốn ChatGPT hoặc Gemini vẽ thì chạy tới `-To g2` rồi dùng danh sách cảnh.
3. Bản script trên máy `nc-pilot` là bản sao: sau khi repo đổi, chép lại hai file `nc-flow.mjs` và `nc.ps1` từ `.github/scripts/flow/`.

## 5. Thư mục mỗi bài

```
2-inputs/<chiến dịch>/<mã>/
  01-g1-concept-brief.md
  02-g2-script.md            (bảng khung; short thêm voice-script.txt)
  preview-g2/                (chỉ carousel)
  bg/                        (G3.1)
  frames/ hoặc slides/       (G3.2)
  voice-music.mp3 hoặc music (G4.1)
3-contents/YYYY-MM-DD-ten-ngan/   (chỉ tạo ở G5)
```
