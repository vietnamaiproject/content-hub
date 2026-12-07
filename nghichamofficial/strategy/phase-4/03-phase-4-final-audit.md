# Phase 4 · 03 · Tự kiểm tra cuối (audit) · Nghĩ Chậm

**Trạng thái: Pending Owner Approval.** Phase 4 chưa được đánh dấu Approved. Không tự chuyển sang Phase 5 hoặc 6. Tài liệu: [00](00-phase-4-calendar-strategy.md) · [01](01-30-day-content-calendar.md) · [02](02-experiment-and-measurement-schedule.md).

## 1. Tiêu chuẩn nghiệm thu (mục 9 của chỉ đạo)

| Tiêu chuẩn | Kết quả | Căn cứ |
| --- | --- | --- |
| Mọi nội dung truy ngược về angle và pillar đã duyệt | Đạt | [01](01-30-day-content-calendar.md) mục 2: 11 mục đều có angle, pillar, tiêu đề từ [priority-content-concepts.md](../priority-content-concepts.md) |
| Lịch phân bổ hợp lý trong 30 ngày | Đạt, có điều kiện | 10 ngày đăng chắc chắn, cách nhau 2–4 ngày; 7 ngày dữ liệu của mọi bài (trừ L1) nằm trong Day 30 |
| H1a và H6 bố trí đúng, không trùng biến hoặc cặp | Đạt | Mục 2 dưới đây; cặp S2/S5 và S1/S3 tách rời |
| Nền tảng và định dạng tuân thủ Phase 3 | Đạt | A1 (Instagram chỉ carousel), master TikTok cho Facebook Reels, ≤90 giây, không Facebook carousel mặc định |
| Có mốc ghi số liệu và checkpoint rõ ràng | Đạt | [02](02-experiment-and-measurement-schedule.md) mục 7–8: 24 giờ, 7 ngày, Day 14, 21, 30 |
| L1 có điều kiện mở, không mặc định | Đạt | Cổng ngày 14 (bốn điều kiện), kiểm tra mốc 21, NO-GO để trống Day 27 |
| Công suất được đánh giá thực tế | Đạt một phần | Đánh giá "khả thi có điều kiện" và 3 phương án A/B/C ([00](00-phase-4-calendar-strategy.md) mục 5); **chưa có số giờ** vì thời gian dựng chưa đo |
| Không có script, media, carousel thành phẩm, bài đăng | Đạt | Thư mục `phase-4/` chỉ có 4 file Markdown; không `post.json` |
| Phase 1, 2, 3 không bị thay đổi trái phạm vi | Đạt | `git status` trước khi commit: chỉ có thư mục mới `nghichamofficial/strategy/phase-4/` |

## 2. Kiểm tra tự động (đã chạy bằng script trên dữ liệu lịch)

Script đọc cùng một cấu trúc dữ liệu sinh ra các bảng; kết quả **27/27 đạt**. Giới hạn: script kiểm tính nhất quán của lịch với quy tắc đã nêu; **không** kiểm chất lượng nội dung, và các giá trị bảy trục là đề xuất của tôi (G-8), nên mục "khác biệt ≥3 trục" chỉ đúng với giá trị đó.

| Kết quả | Kiểm tra |
| --- | --- |
| PASS | Danh sách nội dung đúng 7 short + 3 carousel + 1 L1 (L1 có điều kiện) |
| PASS | Số lượt phân phối: TikTok 7, Shorts 7, Facebook Reels 7, Instagram 3, YouTube 1 |
| PASS | Không nội dung nào đăng hai lần trên cùng một nền tảng |
| PASS | Mỗi ngày tối đa 1 nội dung |
| PASS | Mọi ngày trong Day 1–30 |
| PASS | H1a: S2 và S5 đăng cùng ngày và cùng giờ trên TikTok và Shorts |
| PASS | H1a: hook hoán đổi (S2: X–Y; S5: Y–X) |
| PASS | H1a: CTA của S2 và S5 giống nhau giữa hai nền tảng (chỉ đổi hook) |
| PASS | H6: S1 và S3 đăng cùng ngày và cùng giờ trên TikTok và Shorts |
| PASS | H6: CTA hoán đổi (S1: nội dung–chung; S3: chung–nội dung) |
| PASS | H1a và H6 không dùng chung video |
| PASS | Facebook Reels khác giờ TikTok (so le, không cùng phút) |
| PASS | Facebook Reels dùng bản TikTok (master), Facebook ngoài phân tích H1a/H6 |
| PASS | Instagram chỉ có carousel; không có Reels |
| PASS | Không có Facebook carousel mặc định |
| PASS | L1 sau Day 14 và chỉ là mục có điều kiện |
| PASS | Không có L3 trong lịch |
| PASS | Mọi bài (trừ L1) có mốc 7 ngày trong Day 30 |
| PASS | L1: mốc 7 ngày nằm sau Day 30 (Day 34), ghi tạm ở Day 30 |
| PASS | Hai short liên tiếp khác ≥3/7 trục, có kiểu kể hoặc loại hook (cả hai dòng nền tảng) |
| PASS | TikTok: không quá 2 short liên tiếp cùng kiểu kể/loại hook/dạng hình ảnh/cách kết |
| PASS | TikTok: không dùng cùng một CTA hai lần liền |
| PASS | YouTube Shorts: không quá 2 short liên tiếp cùng kiểu kể/loại hook/dạng hình ảnh/cách kết |
| PASS | YouTube Shorts: không dùng cùng một CTA hai lần liền |
| PASS | Nhịp tuần: 3,3,3,2 (tuần 4 gồm L1 có điều kiện), tuần 5 không đăng |
| PASS | Khoảng cách giữa hai ngày đăng ≥ 2 ngày |
| PASS | Mọi nội dung có angle và pillar |

Hai điểm **theo thiết kế, không phải kiểm tra độc lập**: H6 chỉ đổi CTA (mỗi video một bản hook duy nhất); lịch không chứa H1b.
Đã chạy thêm: kiểm tra liên kết nội bộ của 4 file (không có liên kết hỏng sau khi file 03 được tạo) và tìm cụm "trung bình 66" (chỉ xuất hiện ở các câu cấm dùng cách nói đó).

## 3. Mâu thuẫn và thiếu sót phát hiện (chưa sửa tài liệu cũ)

| # | Phát hiện | Ảnh hưởng | Xử lý đề xuất |
| --- | --- | --- | --- |
| 1 | **Hook Y của S2 chưa được định nghĩa** ở Phase 3 (chỉ "một hook cảnh"); hook X của S2 (Phase 2) dài **10 từ**, vượt giới hạn 8 từ | Không đủ điều kiện sản xuất cặp H1a (S2 Day 1) | Viết và duyệt ở G1 trước Day 1; Phase 3 không sửa trong nhiệm vụ này |
| 2 | H4 trong testing plan dùng "nội dung P5 thứ hai (A32 hoặc S4)": A32 không nằm trong 30 ngày, S4 (A17) là P3 | H4 chỉ còn T1; quy tắc quyết định "cả hai bài" không kiểm được trong 30 ngày | Chấp nhận H4 yếu hoặc thêm một nội dung P5 (**thay đổi danh sách, cần chủ dự án duyệt**) |
| 3 | Trong 30 ngày không pillar hay kiểu kể nào đạt ≥3 bài trên cùng nền tảng | Loại 3 (H2, H5) chưa đọc được; chỉ tích lũy thẻ | Ghi rõ ở [02](02-experiment-and-measurement-schedule.md) mục 7; xem lại sau Day 30 |
| 4 | **C1 (Day 3) dùng claim Lally**, sổ claim Phase 2 chưa hiệu chỉnh | Chặn sớm: script C1 phải chờ hiệu chỉnh | Hiệu chỉnh trước R0, hoặc hoán C1 và C3 |
| 5 | CTA chung của H6 chưa có ở Phase 2/3 | H6 không chạy được nếu thiếu | Đề xuất ở G-5, duyệt ở G1 |
| 6 | Lời hứa của T1 và T2 chưa có ở Phase 2 | Cột "lời hứa" của hai mục này do Phase 4 diễn đạt | Chủ dự án xác nhận ở G1 |
| 7 | T2 chưa có văn bản CTA (Phase 3 chỉ ghi "một câu hỏi") | Cột CTA ghi "chữ chưa định" | Soạn ở Phase 5 |

## 4. Chưa xác minh (không coi là đã biết)

- Giờ 20:00 và 21:30 là giả định; không có dữ liệu kênh.
- Chỉ số giữ chân 3 giây có hiển thị ở nền tảng nào chưa biết.
- Đường đăng Buffer và Meta chưa chạy; carousel 4:5 qua đường tự động và Reels 90 giây chưa thử.
- Facebook carousel hữu cơ và hiển thị lượt lưu của Facebook chưa xác minh.
- Thời gian dựng thực tế, chi phí TTS, chất lượng chuyển động chưa đo.
- Kênh mới có thể không đạt ngưỡng đọc ở bảng độ nhạy; khi đó mọi kết quả là "ghi nhận, không kết luận".
- Số Lally chỉ dựa vào Crossref và bản CORE (DOI, Wiley không mở được ở Phase 3).

## 5. Quyết định chờ chủ dự án (Pending Owner Approval)

**Nhóm B của Phase 3 giữ nguyên Pending** (TTS, art direction, mã màu, chuyển động, nhạc/footage, quy trình G0/G3/G4/G5). Không quyết định nào ở đây đã được chốt. Danh sách câu hỏi cho chủ dự án:

| # | Câu hỏi | Mặc định nếu chưa trả lời | Cần trước |
| --- | --- | --- | --- |
| Q1 | Giờ đăng: giữ **20:00** (TikTok, Shorts, Instagram, YouTube) và **Facebook Reels 21:30**, hay bạn có giờ khác? | Như đề xuất | R0 |
| Q2 | Ngày bắt đầu và thứ trong tuần của Day 1? Hay đợi R0 rồi mới chọn? | Day 1 = ngày đăng đầu tiên sau R0 | R0 |
| Q3 | Duyệt CTA chung của H6: "Bạn đang kẹt ở đâu? Viết một dòng bên dưới." hay đổi văn bản? | Như đề xuất | G1 của S1, S3 |
| Q4 | Hook Y của S2 chưa có, hook X 10 từ: đồng ý xử lý ở G1 trước Day 1? Hay bạn muốn Phase 3 được bổ sung? | Xử lý ở G1 | Day 1 |
| Q5 | Chọn phương án **A, B hay C** ([00](00-phase-4-calendar-strategy.md) mục 5); bạn có thể dành bao nhiêu giờ mỗi tuần để duyệt/sản xuất? (để đối chiếu với thời gian dựng thực tế của S2) | A, sẵn sàng chuyển B ở Day 7 | R0 |
| Q6 | Facebook Reels dùng **bản TikTok** và nằm **ngoài phân tích H1a/H6** — đồng ý? | Đồng ý | Day 1 |
| Q7 | H4 chỉ có T1 (A32 không có trong danh sách): chấp nhận, hay thêm một nội dung P5 (cần duyệt thay đổi danh sách)? | Chấp nhận | Day 14 |
| Q8 | Cổng L1 (bốn điều kiện a–d, **mọi ngưỡng là giả thuyết**) và vị trí Day 27: đồng ý? Nếu NO-GO, để trống? | Như đề xuất | Day 14 |
| Q9 | Claim Lally: bạn muốn hiệu chỉnh sổ claim Phase 2 trong một nhiệm vụ riêng **trước script C1** hay **hoán C1 và C3**? | Chưa quyết; lịch giữ C1 ở Day 3 | R0 |
| Q10 | Thử đăng một bài nhiều ảnh lên Facebook như **thử kỹ thuật ngoài lịch** (đề xuất trong thứ tự prototype Phase 3)? | Không | Tùy chọn |
| Q11 | Xác nhận rút gọn hook S1–S4 ở G1 và thẻ bảy trục (G-8) là đề xuất lập kế hoạch? | Xác nhận | G1 |

## 6. Kết luận

Bộ tài liệu Phase 4 **đủ điều kiện để chủ dự án review**: lịch Day 1–30, thử nghiệm H1a/H6, mốc đo và checkpoint, đánh giá công suất và phương án giảm tải đều có. Phase 4 **chưa Approved**. Hai việc chặn sản xuất cần quyết sớm nhất: Q4 (hook S2) và Q9 (claim Lally trước C1). Phase 5 chỉ bắt đầu khi có chỉ đạo.
