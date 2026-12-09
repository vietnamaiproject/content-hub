# Phase 4 · 03 · Tự kiểm tra cuối (audit) · Nghĩ Chậm

> **Ghi chú 09/12/2026:** đã bỏ cổng G0 (brand guideline là chuẩn, quy trình còn G1–G5), bỏ A/B testing và các giả thuyết H1a/H1b/H2–H6 (không còn kế hoạch thử nghiệm; hai file testing plan đã xóa), và đổi nhãn T1/T2 thành S6/S7. Phần dưới là hồ sơ lịch sử của giai đoạn lập kế hoạch: các nhắc tới G0, H… chỉ còn giá trị tham khảo. Quy tắc đang dùng nằm ở `1-instructions/`.

**Trạng thái: Approved — Owner Approval, 07/12/2026 (Phương án B).** Chủ dự án đã cho phép bắt đầu Phase 5 — Production (pilot-first; mọi cổng G0–G5 vẫn chờ chủ dự án duyệt). Nội dung lịch dưới đây không đổi.  Tài liệu: [00](00-phase-4-calendar-strategy.md) · [01](01-30-day-content-calendar.md) · 02 (đã bỏ).

## 1. Tiêu chuẩn nghiệm thu (mục 9 của chỉ đạo Phase 4)

| Tiêu chuẩn | Kết quả | Căn cứ |
| --- | --- | --- |
| Mọi nội dung truy ngược về angle và pillar đã duyệt | Đạt | [01](01-30-day-content-calendar.md) mục 2: 10 mục đều có angle, pillar, tiêu đề từ [priority-content-concepts.md](../../atomic-habits/_campaign/priority-content-concepts.md) |
| Lịch phân bổ hợp lý trong 30 ngày | Đạt, có điều kiện | 9 ngày đăng chắc chắn, cách nhau 2–6 ngày; 7 ngày dữ liệu của mọi bài (trừ L1) nằm trong Day 30 |
| H1a và H6 bố trí đúng, không trùng biến hoặc cặp | Đạt (H1a); H6 **hoãn theo quyết định chủ dự án** | H1a: S2, S5 hoán đổi hook; H6 không có trong lịch, không phải đã có kết quả |
| Nền tảng và định dạng tuân thủ Phase 3 | Đạt | A1, master TikTok cho Facebook Reels, ≤90 giây, không Facebook carousel |
| Mốc ghi số liệu và checkpoint rõ ràng | Đạt | 02 (đã bỏ) mục 7–8: 24 giờ, 7 ngày, Day 14, 21, 30 |
| L1 có điều kiện mở, không mặc định | Đạt | GO/HOLD/NO-GO áp dụng nghiêm; NO-GO bỏ slot Day 27, không thay nội dung khác; GO chỉ giữ cơ hội, Phase 5 cần chỉ đạo riêng |
| Công suất được đánh giá thực tế | Đạt một phần | "Khả thi có điều kiện"; phương án B đã chọn; **chưa có số giờ** (chưa đo; chủ dự án chưa cam kết số giờ). Ghi thời gian thực tế ở bản thử S2 và C1 |
| Không có script, media, carousel thành phẩm, bài đăng | Đạt | Chỉ có 4 file Markdown; không `post.json` |
| Phase 1, 2, 3 không bị thay đổi trái phạm vi | Đạt | `git status` trước commit: chỉ thay đổi trong `nghichamofficial/2-inputs/strategy/phase-4/`. **Chưa** thực hiện nhiệm vụ hiệu chỉnh Lally ở Phase 2 |

## 2. Kiểm tra tự động (đã chạy lại sau khi chuyển sang Phương án B)

Script đọc cùng cấu trúc dữ liệu sinh ra các bảng; kết quả **27/27 đạt**. Giới hạn: kiểm tính nhất quán của lịch với quy tắc, **không** kiểm chất lượng nội dung; giá trị bảy trục là đề xuất (G-8), nên mục "khác biệt ≥3 trục" chỉ đúng với các giá trị đó. Đếm từ của hai hook S2 (8 và 7 từ) là kiểm tra cơ học, **không** thay cho đọc thành tiếng.

| Kết quả | Kiểm tra |
| --- | --- |
| PASS | Phương án B: 6 short (S1–S5, S6) + 3 carousel + 1 L1 có điều kiện; S7 không có trong lịch |
| PASS | Số lượt phân phối: TikTok 6, Shorts 6, Facebook Reels 6, Instagram 3, YouTube 1 |
| PASS | Không nội dung nào đăng hai lần trên cùng một nền tảng |
| PASS | Mỗi ngày tối đa 1 nội dung |
| PASS | Mọi ngày trong Day 1–30 |
| PASS | H1a: S2 và S5 đăng cùng ngày và cùng giờ trên TikTok và Shorts |
| PASS | H1a: hook hoán đổi (S2: X–Y; S5: Y–X) |
| PASS | H1a: CTA của S2 và S5 giống nhau giữa hai nền tảng (chỉ đổi hook) |
| PASS | H6 không có trong lịch; S1 và S3 dùng đúng một CTA gắn nội dung trên mọi nền tảng |
| PASS | Không CTA chung (văn bản tham khảo H6) xuất hiện trong lịch |
| PASS | Facebook Reels khác giờ TikTok (so le, không cùng phút) |
| PASS | Facebook Reels dùng bản TikTok (master); Facebook ngoài phân tích H1a |
| PASS | Instagram chỉ có carousel; không có Reels |
| PASS | Không có Facebook carousel mặc định |
| PASS | Hook S2 làm việc: X 8 từ, Y 7 từ (đếm từ) |
| PASS | L1 sau Day 14 và chỉ là mục có điều kiện |
| PASS | Không có L3 trong lịch |
| PASS | Mọi bài (trừ L1) có mốc 7 ngày trong Day 30 |
| PASS | L1: mốc 7 ngày nằm sau Day 30 (Day 34), ghi tạm ở Day 30 |
| PASS | Hai short liên tiếp khác ≥3/7 trục, có kiểu kể hoặc loại hook (cả hai dòng nền tảng) |
| PASS | TikTok: không quá 2 short liên tiếp cùng kiểu kể/loại hook/dạng hình ảnh/cách kết |
| PASS | TikTok: không dùng cùng một CTA hai lần liền |
| PASS | YouTube Shorts: không quá 2 short liên tiếp cùng kiểu kể/loại hook/dạng hình ảnh/cách kết |
| PASS | YouTube Shorts: không dùng cùng một CTA hai lần liền |
| PASS | Nhịp tuần: 3,3,3,1 (tuần 4 chỉ có L1 có điều kiện), tuần 5 không đăng |
| PASS | Khoảng cách giữa hai ngày đăng ≥ 2 ngày |
| PASS | Mọi nội dung có angle và pillar |

Một điểm **theo thiết kế, không phải kiểm tra độc lập**: lịch không chứa H1b. Đã chạy thêm: kiểm tra liên kết nội bộ của 4 file, và tìm các cụm cũ ("S7", "H6", "CTA chung") để chắc chúng chỉ còn trong ngữ cảnh "hoãn/backlog".

## 3. Phản hồi chủ dự án đã áp dụng

| Mục | Quyết định | Áp dụng ở |
| --- | --- | --- |
| Giờ đăng | 20:00 (TikTok, Shorts, Instagram, YouTube dài), 21:30 Facebook Reels; không thử giờ | [00](00-phase-4-calendar-strategy.md) G-2, G-3; [01](01-30-day-content-calendar.md) |
| Ngày bắt đầu | Day 1 sau R0; chưa chốt ngày; không lấy ngày hiện tại | G-1 |
| CTA chung H6 | Không triển khai; chỉ tham khảo cho thử nghiệm sau | G-5; 02 (đã bỏ) mục 4 |
| Hook S2 | Hai phương án chờ G1: X "Bạn không lười. Việc đầu tiên quá lớn." (8 từ), Y "Mở laptop rồi, sao vẫn chưa làm?" (7 từ); H1a giữ nguyên thiết kế | G-11; [01](01-30-day-content-calendar.md) mục 4 (kiểm tra sơ bộ) |
| Sản lượng | **Phương án B**: 5 short chính, S6, 3 carousel, H1a giữ, H6 hoãn, S7 hoãn, L1 có điều kiện; không cam kết số giờ | [00](00-phase-4-calendar-strategy.md) mục 5 |
| Facebook Reels | Master TikTok, 21:30, ngoài H1a | G-4 |
| H4 | Chấp nhận chỉ S6; không thêm A32 | 02 (đã bỏ) mục 5 |
| Cổng L1 | Bốn điều kiện a–d; GO/HOLD/NO-GO nghiêm; Day 21 chưa qua G2 và chưa có bản thử giọng → sau Day 30 | 02 (đã bỏ) mục 8 |
| Lally | Hiệu chỉnh sổ Phase 2 trước script C1 và S4; không hoán C1/C3 | [01](01-30-day-content-calendar.md) mục 7; R0 mục 7. **Chưa thực hiện** |
| Facebook carousel | Không thử trong giai đoạn này | G-9 |
| Bảy trục, hook S1–S4 | Xác nhận là đề xuất; hook rút gọn ở G1; không sửa Phase 2 | G-8; [01](01-30-day-content-calendar.md) mục 7 |

Số liệu Phương án B: **6 short, 3 carousel, L1 có điều kiện; 21 lượt phân phối (+L1); 8 bản dựng short; 22 slide; 36 lượt qua cổng G1–G5 (+4 nếu L1); nhịp 3, 3, 3, 0 (+L1), 0.**

## 4. Mâu thuẫn và thiếu sót còn lại

| # | Phát hiện | Trạng thái |
| --- | --- | --- |
| 1 | Hook S2: Phase 3 thiếu hook Y và hook X dài 10 từ | **Đã có hai phương án làm việc**, chờ G1; chưa đọc thành tiếng, chưa phải hook cuối; Phase 3 không sửa |
| 2 | H4 thiếu nội dung P5 thứ hai | Chủ dự án chấp nhận chỉ S6 |
| 3 | Không pillar hay kiểu kể nào đạt ≥3 bài cùng nền tảng; P4 không có short | Loại 3 chưa đọc được; ghi thẻ và tích lũy |
| 4 | C1 (Day 3) dùng claim Lally | **Chờ nhiệm vụ hiệu chỉnh hẹp** trước script C1 và S4 |
| 5 | CTA chung, lời hứa S6/S7, CTA S7 chưa có | CTA chung hoãn; S7 hoãn; lời hứa S6 do Phase 4 diễn đạt, xác nhận ở G1 |
| 6 | Hook Y của S2 nói "laptop": có thể thu hẹp người xem so với bản X; thân S2 cần có cảnh mở việc rồi dừng và không đổi nội dung chỉ để phục vụ hook | Kiểm ở G1 |

## 5. Chưa xác minh (không coi là đã biết)

- Giờ 20:00 và 21:30 là khung thử nghiệm, không phải giờ tốt nhất.
- Hook S2 và S5-Y chưa được đọc thành tiếng; mới đếm chữ, âm tiết và đối chiếu thân.
- Chỉ số giữ chân 3 giây có hiển thị không; đường đăng Buffer, Meta chưa chạy; carousel 4:5 và Reels 90 giây chưa thử.
- Facebook carousel và lượt lưu Facebook chưa xác minh (không thử).
- Thời gian dựng thực tế, chi phí TTS, chất lượng chuyển động chưa đo.
- Kênh mới có thể không đạt ngưỡng đọc; khi đó chỉ "ghi nhận, không kết luận".
- Số Lally chỉ dựa vào Crossref và bản CORE (DOI, Wiley không mở được ở Phase 3): cần đối chiếu nguồn gốc trong nhiệm vụ hiệu chỉnh.

## 6. Quyết định và việc còn lại

**Nhóm B của Phase 3 vẫn Pending Owner Approval** (TTS, art direction, mã màu, chuyển động, nhạc/footage, quy trình G0/G3/G4/G5). Phase 5 chỉ bắt đầu khi có chỉ đạo riêng.

| # | Việc/câu hỏi | Mặc định |
| --- | --- | --- |
| Q1 | **Nhiệm vụ hiệu chỉnh Lally** (Phase 2: `phase-2-final-audit.md`, `atomic-habits-campaign.md`, `priority-content-concepts.md` và file khác có cùng claim): bạn đã cho phép; có bắt đầu ngay không? (Phạm vi: chỉ cách diễn đạt và thông tin Lally, không đổi pillar/angle/điểm/chiến lược) | Chưa làm cho tới khi bạn yêu cầu bắt đầu |
| Q2 | Duyệt hook S2 ở G1 (Phase 5): tôi cần bạn chọn lại hay xác nhận hai phương án sau khi nghe thử? | Chờ G1 |

## 7. Kết luận

Bộ tài liệu Phase 4 (Phương án B) **đã được chủ dự án duyệt ngày 07/12/2026**. Phase 5 bắt đầu theo chỉ đạo riêng; hiệu chỉnh claim Lally ở Phase 1/2 đã thực hiện trong Phase 5 (ghi tại sổ claim `phase-2-final-audit.md` mục 2.2c; file trạng thái Phase 5 cũ đã gộp và xóa 09/12/2026). Tôi chưa bắt đầu Phase 5, chưa sửa Phase 2 và chưa viết script, media, bài đăng hay `post.json`.
