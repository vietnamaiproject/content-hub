> **LỊCH SỬ (Phase 3, đã thay thế).** Quy tắc hiện hành chỉ nằm ở [production/learnings.md](../../production/learnings.md). Nếu khác nhau, theo learnings.md.

# Phase 3 · 06 · Production Workflow & Quality Control · Nghĩ Chậm

Giữ nguyên cổng **G0–G5** và quy tắc **một bản thử mỗi định dạng trước khi mở rộng** (đã chốt trong outline).
Cột "Tự động hóa" dùng ba mức: **✔ đã kiểm chứng** = **tôi đã thực sự chạy trong phiên Phase 3 (07/12/2026) và ghi kết quả bên dưới**; có sẵn trong repo hoặc được tài liệu dự án nói là có thì **không** đủ · **◐ chưa kiểm chứng** = có công cụ nhưng chưa chạy cho việc này · **✘ thủ công hoặc chưa có công cụ**. Một ✔ chỉ nói về *việc kỹ thuật chạy được*, **không** nói chất lượng đầu ra đã được duyệt.

## 1. Năng lực công cụ hiện có (đã kiểm tra 07/12/2026)

| Năng lực | Trạng thái | Căn cứ |
| --- | --- | --- |
| Dựng cảnh HTML → PNG (video 1080×1920, carousel 1080×1350) | ✔ | **Đã chạy lại `build.py` trong thư mục tạm (không sửa repo)**: 14,5 giây, tạo 17 khung video + 8 slide + MP4 38,8 giây, tệp MP4 cùng dung lượng với bản trong repo (518.515 byte). Nội dung của NC01 vẫn là bản cũ "37 lần" |
| Ghép ảnh thành MP4 H.264 30 fps | ✔ | Cùng lần chạy trên; `qc_media.py` xác nhận 1080×1920, 30 fps, h264, yuv420p, aac |
| Chuyển cảnh `xfade`, đẩy chậm `zoompan` | ✔ về kỹ thuật, **chưa duyệt chất lượng** | Đã chạy thử: `xfade` hai khung → video 3,53 giây; `zoompan` một khung → 60 khung 1080×1920 (lần đầu cấu hình sai và ra 3000 khung, đã chạy lại đúng). Chưa xem bằng mắt, chưa dùng trong quy trình dựng |
| `drawtext`, `subtitles` | ◐ | Bộ lọc có trong `ffmpeg` nhưng **chưa chạy** |
| Chuyển động từ HTML động | ✘ | Chưa thử |
| Giọng đọc (TTS) | ✘ | Môi trường dựng không có TTS; NC01 chỉ có rãnh âm im lặng (`anullsrc`) |
| Phụ đề rời (SRT) và canh theo giọng | ✘ | Phụ đề đang vẽ trong ảnh, khoảng thời gian gõ tay |
| QC kỹ thuật (kích thước, fps, codec, độ dài, âm thanh, số slide) | ✔ | `tools/qc_media.py` đã chạy trên NC01 hai lần (bản trong repo và bản dựng lại): **phát hiện đúng lỗi âm thanh im lặng** (−91 dB), các mục kỹ thuật khác PASS |
| Đăng Facebook/Instagram qua GitHub Actions + Meta API | ◐ | Có trong tài liệu dự án; **chưa chạy trong phiên Phase 3**; chưa thử carousel 4:5 hay video 90 giây |
| Đăng YouTube/TikTok qua Buffer | ◐ | Chưa chạy; giới hạn của Buffer chưa xác minh |
| Thu số liệu hiệu suất tự động | ✘ | Chưa dựng; ghi tay ở mốc 24 giờ, 7 ngày, 14, 21, 30 |

## 2. Các công đoạn

| # | Công đoạn | Input | Output | Công cụ/quy trình | Tự động hóa | Con người kiểm tra | Điều kiện sang bước sau | Tiêu chí QC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Research | Angle đã duyệt, sổ claim | Sổ claim cập nhật cho chủ đề | Tìm nguồn, đối chiếu nguồn gốc | ✘ (mô hình hỗ trợ tìm, người xác nhận nguồn gốc cho claim mới) | Chủ dự án khi claim mới ở mức ◐/✘ | Mỗi claim định dùng có trạng thái ✔/◐; ✘ bị loại | Claim có tên nghiên cứu/năm/đo gì; không số từ nguồn thứ cấp một mình |
| 2 | Chọn angle | Danh sách 15 angle, rubric đã hiệu chỉnh | Angle + tiêu đề + hook 0–3 giây | Theo [priority-content-concepts.md](../priority-content-concepts.md) | ✘ | **G1**: chủ dự án duyệt | G1 qua | Tiêu đề không hứa quá; hook không dựa vào "đọc sách"; có kiểu kể |
| 3 | Brief | Angle đã duyệt | Topic spine + `meta.md` | Mẫu ở [05](05-repurposing-system.md) | ◐ (mô hình điền mẫu) | Người duyệt đọc nhanh | Mẫu điền đủ | Ba lớp tách rõ; có việc làm ngay; có giới hạn |
| 4 | Script | Brief | Kịch bản theo beat sheet + bảng "claim → ID sổ" | Beat sheet ở [01](01-short-form-playbook.md)/[03](03-youtube-long-form-playbook.md) | ◐ | **G2**: duyệt script | G2 qua | Mọi con số/nghiên cứu có ID sổ; hedge đủ; hook trung thực; không dòng ✘ |
| 5 | Storyboard | Script | Bảng cảnh: module, ẩn dụ, mảnh minh họa, giây | [04](04-visual-identity-production-system.md) | ◐ | Người duyệt xem lướt | Không trùng 3 nội dung gần nhất (≥3 trục khác) | Kiểm tra "bảy trục khác biệt" |
| 6 | Asset | Storyboard | Hình/cảnh/sơ đồ HTML | Thư viện mảnh minh họa; tạo mới khi cần | ◐ | Kiểm mọi tài sản ngoài trong `assets-log.md` | Mọi tài sản có nguồn + giấy phép | Không giao diện app thật; không ảnh người thật; AI phi chân thực (hoặc đã đánh dấu công bố) |
| 7 | Voice-over | Script đã duyệt + **hướng giọng đã duyệt ở G0** | 2–3 bản thử cùng một đoạn ~20 giây (mỗi công cụ một bản) → **chọn một công cụ ở G3** → bản chính | **Chưa có công cụ nào được chọn** (Pending) | ✘ | **G3**: nghe thử và chọn công cụ | G3 qua (đã chọn công cụ cụ thể) | Dấu thanh đúng; nhịp chậm; khớp hướng giọng đã duyệt ở G0; không nhân bản người thật; điều khoản dùng thương mại cho kênh kiếm tiền đã đọc; chi phí mỗi phút; mức âm lượng chuẩn |
| 8 | Dựng | Ảnh cảnh + giọng + phụ đề | `master.mp4` / `slides/*.png` | `build.py` (đã tách module) + `ffmpeg` | ✔ ghép ảnh→MP4 (đã chạy lại); ✔ về kỹ thuật `xfade`/`zoompan` nhưng chưa là một phần quy trình; ✘ canh phụ đề theo giọng; ✘ trộn giọng (chưa có giọng) | **G4**: xem bản thử trên điện thoại | G4 qua | Xem mục 4 |
| 9 | QC | `master.mp4`/PNG | `qc.md` | `tools/qc_media.py` + checklist tay (mục 4) | ✔ phần kỹ thuật | Chủ dự án hoặc người được ủy quyền cho phần nội dung | 0 FAIL kỹ thuật; checklist tay đạt | Mục 4 |
| 10 | Đăng | Bản đã qua QC | `post.json` (chỉ sau G5), bài đăng | Workflow hiện có; Buffer cho YouTube/TikTok | ◐ | **G5**: chủ dự án duyệt đăng | G5 qua | Tiêu đề, caption, giờ, cặp thử nghiệm đúng; cặp H1a cùng khung giờ |
| 11 | Review hiệu suất | Số liệu nền tảng | Bảng theo mốc 24 giờ, 7 ngày, 14, 21, 30 | Ghi tay vào bảng theo testing plan | ✘ | Chủ dự án đọc | Đã ghi yếu tố ngoài kiểm soát | Chỉ kết luận theo hạn chế ở [content-testing-plan.md](../content-testing-plan.md); Low confidence mặc định |

## 3. Cổng duyệt

| Cổng | Nội dung duyệt | Khi nào | Ai |
| --- | --- | --- | --- |
| **G0** | Duyệt **hướng giọng** (nữ ~28–32, giọng phổ thông, nhịp chậm; *không chọn công cụ TTS*), art direction, mã màu chuẩn, khuôn, ngôn ngữ chuyển động | Một lần, **trước** mọi sản xuất hàng loạt | Chủ dự án |
| **G1** | Concept: angle, tiêu đề, hook 0–3 giây (lời + chữ) | Mỗi nội dung | Chủ dự án |
| **G2** | Script + bảng claim | Mỗi nội dung | Chủ dự án |
| **G3** | **Nghe thử 2–3 công cụ TTS trên cùng một đoạn và chọn công cụ cụ thể**; duyệt storyboard; xem thử vùng an toàn trên tài khoản thật | Một lần trước khi làm hàng loạt (lặp lại nếu đổi công cụ giọng) | Chủ dự án |
| **G4** | Bản thử đã dựng | Mỗi nội dung ở giai đoạn thử; sau đó theo mẫu đã ổn định | Chủ dự án |
| **G5** | Duyệt đăng (tạo `post.json`) | Mỗi nội dung | Chủ dự án |

**Quy tắc bản thử trước:** làm đúng **một bản thử cho mỗi định dạng** (short, carousel, dài) và duyệt xong rồi mới mở rộng. Bản thử short phải đo thêm: thời gian dựng, những bước phải làm tay, và chuyển động có đạt chuẩn không ([04](04-visual-identity-production-system.md) mục 7).

## 4. Danh sách QC

**A. Kỹ thuật** (từ repository root: `python3 -I nghichamofficial/tools/qc_media.py video|carousel <đường_dẫn>`; từ thư mục `nghichamofficial/`: `python3 -I tools/qc_media.py ...`): 1080×1920 hoặc 1080×1350; fps 30–60; H.264, yuv420p; độ dài ≤ 90 giây (video ngắn); < 300 MB; có âm thanh và **không im lặng**; carousel 2–10 slide.
**B. Claim:** mọi con số/nghiên cứu có ID sổ ✔/◐; cách nói đúng cột "cách nói"; không dòng ✘; số khớp giữa định dạng; câu "Clear nói" khác câu "nghiên cứu nói" khác câu "Nghĩ Chậm hiểu".
**C. Hook:** 0–3 giây, lời và chữ trùng; không chào, không logo, không tên sách làm hook; trả lời đúng điều đã hứa; chữ ≤ 8 từ.
**D. Khác biệt:** so với 3 nội dung gần nhất, khác ≥ 3 trục (kiểu kể hoặc loại hook trong số đó); không quá 2 liên tiếp cùng module hình ảnh/cùng CTA.
**E. Hình ảnh:** bảng màu và tỷ lệ; chữ ≥ cỡ tối thiểu; vùng an toàn; vàng không làm chữ trên nền sáng; không giao diện app có thật; nhân vật hư cấu có chú thích.
**F. Âm thanh:** mức âm lượng thống nhất; không nhạc/footage ngoài `assets-log.md`.
**G. Chính sách:** công bố AI nếu có nội dung chân thực; không nhân bản giọng người thật; không đăng lại bản có watermark nền tảng khác; không mồi nhử.
**H. Đóng gói:** tiêu đề (YouTube), caption, CTA một câu hỏi, nhãn "hư cấu" nếu có, nguồn trong mô tả (video dài).
**I. Giá trị độc lập (carousel):** ba câu ở [02](02-carousel-playbook.md) mục 2.
**J. "Không phải tóm tắt sách" (video dài):** năm câu ở [03](03-youtube-long-form-playbook.md) mục 10.

## 5. Thứ tự sản xuất bản thử

**Pending Owner Approval**, thuộc **Nhóm B** (cần trước G0/G3/Phase 5, không chặn Phase 4); đề xuất ở [07](07-phase-3-final-audit.md) mục 5.
