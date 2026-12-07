# Phase 4 · 02 · Lịch thử nghiệm và đo lường · Nghĩ Chậm

Nguồn: [content-testing-plan.md](../content-testing-plan.md) (bản sửa sau final audit), [phase-3/07-phase-3-final-audit.md](../phase-3/07-phase-3-final-audit.md) (giới hạn H1a), [phase-3/06-production-workflow-qc.md](../phase-3/06-production-workflow-qc.md). Phase 4 chỉ **lập lịch** thu số liệu; không có kết quả nào ở đây. Ngày theo lịch [01](01-30-day-content-calendar.md).

## 1. Nguyên tắc đọc (nhắc lại, không nới)

- 30 ngày đầu chỉ có khoảng 7 short và 3 carousel: **không giả thuyết nào có thể được chứng minh**; chỉ cho **hướng** (testing plan). Mặc định mức tin cậy **Low**.
- **Không trộn view giữa các nền tảng.** Mỗi nền tảng đọc riêng; chỉ so cùng nền tảng hoặc bằng công thức hoán đổi H1a.
- Ba loại bằng chứng, không trộn tên: **Loại 1** (A/B một biến có hoán đổi nền tảng), **Loại 2** (so sánh concept), **Loại 3** (quan sát, chỉ đọc "mối liên hệ").
- Chỉ đọc theo bảng độ nhạy: giữ chân cần ≳500 view mỗi bản để đọc chênh ≥9 điểm %; chỉ số hiếm (share, save, comment) chỉ đọc nếu chênh ≥2 lần **và mỗi bản ≥20 sự kiện**; dưới mức đó chỉ ghi nhận. Kênh mới có thể không đạt các ngưỡng này; khi đó **ghi nhận mà không kết luận**.
- Một video viral không phải quy luật; chỉ coi là tín hiệu khi lặp ở ≥2 nội dung cùng yếu tố.

## 2. Thử nghiệm và quan sát trong 30 ngày

| Mã | Loại | Nội dung | Biến | Bố trí | Đọc khi | Giới hạn chính |
| --- | --- | --- | --- | --- | --- | --- |
| **H1a** | Loại 1 | S2 (Day 1), S5 (Day 5) | Hook 0–3 giây (lời + chữ) | S2: TikTok X, Shorts Y. S5: TikTok Y, Shorts X. Cùng ngày, cùng 20:00 cho từng video | Day 12 (S5 đủ 7 ngày), xem ở checkpoint ngày 14 | Xem mục 3 |
| **H6** | Loại 1 | S1 (Day 8), S3 (Day 12) | CTA 5 giây cuối | S1: TikTok CTA nội dung, Shorts CTA chung. S3: TikTok CTA chung, Shorts CTA nội dung. Cùng ngày, cùng 20:00 | Day 19 (S3 đủ 7 ngày), xem ở mốc 21 | Xem mục 4 |
| H3 mặc định | Loại 2 | C1 (3), C2 (10), C3 (21) | không | Ba carousel công cụ trên Instagram; so lượt lưu trên reach | Day 28 (C3 đủ 7 ngày), tổng kết Day 30 | n = 1 mỗi carousel; không kết luận "công cụ so với giải thích" |
| H2 → quan sát | Loại 2 (30 ngày) / Loại 3 (sau đó) | S4 so S1 như hai concept | không | Mọi bài gắn thẻ kiểu kể | Day 30 chỉ xếp hạng concept | Mỗi kiểu kể chỉ có 1 bài; chưa đủ ≥3 bài mỗi kiểu mỗi nền tảng |
| H4 | Loại 2 | T1 (Day 16) so với trung bình các short P1–P3 | không | T1 trên ba nền tảng | Day 23 (T1 đủ 7 ngày), tổng kết Day 30 | Xem mục 5: chỉ có T1; "nội dung P5 thứ hai" chưa có trong danh sách 30 ngày |
| H5 → quan sát | Loại 3 | Thẻ pillar mọi bài | không | Không đọc trong 30 ngày | Khi mỗi pillar ≥3 bài trên cùng nền tảng | Xem mục 7: không pillar nào đạt trong 30 ngày |
| P4 | Loại 3 | T2 (Day 23), carousel (nếu có) | không | Một bài P4 | Day 30 (7 ngày đủ ở Day 30) | n = 1 |

**Không chạy:** H1b (hook có tên sách; quyết định A2); mở rộng H3 bản "giải thích" (cần thêm carousel, vượt 3 carousel đã duyệt); L3 (không nằm trong lịch).

## 3. H1a: bố trí và giới hạn

- **Cặp:** S2 (Reframe) và S5 (Thí nghiệm 2 phút). Hai video **khác kiểu kể, chủ đề và CTA**; chỉ đổi 3 giây đầu và chữ đầu; thân video, độ dài, âm thanh, giờ đăng giữ nguyên.
- **Hook đúng bản đã định nghĩa ở Phase 3** ([01](../phase-3/01-short-form-playbook.md) mục 3.5 cho S5; mục 8 cho S2). Không dùng ví dụ hook cũ của Phase 2 thay cho bản đã cập nhật. **Thiếu:** hook Y của S2 chưa có, hook X của S2 (10 từ) chưa rút gọn: hai việc này phải xong ở G1 trước Day 1.
- **Ước lượng (testing plan, giả định hiệu ứng nhân):** k² = [M(S2,X,TikTok) ÷ M(S2,Y,Shorts)] ÷ [M(S5,Y,TikTok) ÷ M(S5,X,Shorts)], k > 1 = hook phủ định cao hơn. M là cùng một chỉ số (ưu tiên giữ chân 3 giây nếu hiển thị, nếu không dùng thời gian xem trung bình %).
- **Đọc được:** hướng chung nếu **cả hai chiều cùng hướng** và đủ ngưỡng ở mục 1. **Không đọc được:** độ lớn; tác động ở Facebook (không thuộc H1a); tương tác hook × chủ đề × kiểu kể × nền tảng.
- **Không viết** "hook phủ định tốt hơn hook cảnh"; chỉ viết "hướng quan sát, mức tin cậy Low" kèm yếu tố ngoài kiểm soát.
- Facebook Reels của S2 và S5 dùng bản TikTok và **không đưa vào H1a**, để không có nhánh thứ ba chen vào phép so sánh.
- **Chưa xác minh:** nền tảng nào hiển thị giữ chân 3 giây. **Việc phải làm trước Day 1:** mở tài khoản thật xem chỉ số có hiển thị không; nếu không, H1a chỉ đọc thời gian xem trung bình %.

## 4. H6: bố trí và giới hạn

- **Cặp:** S1 (Problem–Solution) và S3 (Giải thích hành vi); **không trùng cặp H1a**, hai video khác biệt nhau về kiểu kể và chủ đề (cùng hạn chế như H1a).
- **Biến duy nhất:** 5 giây cuối (lời + chữ). CTA gắn nội dung dùng văn bản đã có ở Phase 3 ([01](../phase-3/01-short-form-playbook.md) mục 3.1 và 3.4): S1 "Bản tối thiểu của bạn là gì?"; S3 "Thời điểm bạn cầm máy nhiều nhất?". **CTA chung là đề xuất của Phase 4, chờ duyệt ở G1:** "Bạn đang kẹt ở đâu? Viết một dòng bên dưới." Đây là một câu hỏi có nội dung, không phải like/share/subscribe và không phải mồi nhử.
- **Chỉ số:** số bình luận **làm theo lời kêu gọi** (đếm tay: bình luận trả lời đúng câu hỏi) trên 1.000 view. Với CTA chung, tiêu chí đếm: bình luận nêu một chỗ kẹt cụ thể; ghi tiêu chí trước khi đọc dữ liệu.
- **Đọc được:** chỉ khi chênh ≥2–3 lần và tổng ≥20 bình luận làm theo; nếu không, chỉ đọc định tính (người xem viết gì). **Không đọc được:** ảnh hưởng đến follow, giữ chân.
- Facebook Reels của S1, S3 dùng bản TikTok, **không đưa vào H6**.

## 5. H4, P4, H3: giới hạn của dữ liệu trong 30 ngày

- **H4:** testing plan so T1 (A31) với **một nội dung P5 thứ hai** ("carousel A32 hoặc S4") và với trung bình các short P1–P3. Danh sách 30 ngày đã duyệt **không có A32**, và S4 (A17) là P3 theo [priority-content-concepts.md](../priority-content-concepts.md). Vì vậy H4 chỉ có **T1 một mình**: so với trung bình các short khác, kèm đọc nội dung bình luận (đồng tình, phản biện, hay chỉ react). Không thể xác nhận quy tắc quyết định "nội dung P5 trên mức trung bình ở cả hai bài" trong 30 ngày (xem [03](03-phase-4-final-audit.md)).
- **H3:** ba carousel khác chủ đề, n = 1 mỗi carousel; chỉ là xếp hạng concept.
- **P4:** T2 là bài P4 duy nhất; chỉ ghi nhận.

## 6. Chỉ số theo format

| Mã | Dùng cho | Chỉ số ghi | Ghi chú |
| --- | --- | --- | --- |
| **M1** | Short (TikTok, Shorts, Facebook Reels) | Số view (theo định nghĩa của từng nền tảng); giữ chân 3 giây (nếu hiển thị, **chưa xác minh**); thời gian xem trung bình % hoặc tỷ lệ xem hết; share; save; comment; follow trên 1.000 view | Không cộng, không quy đổi giữa nền tảng; Facebook ghi đúng tên chỉ số Facebook hiển thị |
| **M1+** | S2, S5 trên TikTok và Shorts | M1, **nhấn mạnh giữ chân 3 giây và thời gian xem trung bình %** | Chỉ số dùng cho công thức k² |
| **M4** | S1, S3 trên TikTok và Shorts | M1 + **bình luận làm theo CTA trên 1.000 view** (đếm tay, tiêu chí ghi trước) | Chỉ số của H6 |
| **M2** | Carousel (Instagram) | Reach; lượt lưu trên reach; share; comment; follow trên 1.000 reach | Chỉ số hiếm: đọc theo quy tắc ≥20 sự kiện. Facebook không phải nền tảng mặc định của carousel (chưa xác minh hiển thị lượt lưu) |
| **M3** | L1 (YouTube) | Theo YouTube Studio nếu hiển thị: lượt xem, thời gian xem trung bình và %, điểm rớt giữ chân, tỷ lệ nhấp thumbnail, nội dung bình luận | Chưa xác minh các chỉ số này hiển thị cho kênh mới; ghi cái hiển thị |
| Tất cả | Mọi bài | Thẻ Loại 3: pillar, angle, kiểu kể, loại hook, module hình ảnh, độ dài, nền tảng, giờ đăng, cặp thử nghiệm, số bản hook | Từ [05](../phase-3/05-repurposing-system.md) mục 5 |

## 7. Lịch ghi số liệu

Mỗi bài ghi ở **24 giờ** và **7 ngày** sau khi đăng (ghi tay, theo [06](../phase-3/06-production-workflow-qc.md) công đoạn 11); thêm ảnh chụp tích lũy ở Day 14, 21, 30 cho mọi bài đã đăng.

| Nội dung | Đăng (Day) | Nền tảng ghi số | 24 giờ (Day) | 7 ngày (Day) | Có trong checkpoint ngày 14 ở mức | Ghi chú |
|---|---|---|---|---|---|---|
| S2 | 1 | TikTok, Shorts, Facebook Reels (ghi riêng từng nền tảng) | 2 | 8 | đủ 7 ngày | H1a |
| C1 | 3 | Instagram | 4 | 10 | đủ 7 ngày | quan sát |
| S5 | 5 | TikTok, Shorts, Facebook Reels (ghi riêng từng nền tảng) | 6 | 12 | đủ 7 ngày | H1a |
| S1 | 8 | TikTok, Shorts, Facebook Reels (ghi riêng từng nền tảng) | 9 | 15 | chỉ 24 giờ hoặc số tạm | H6 |
| C2 | 10 | Instagram | 11 | 17 | chỉ 24 giờ hoặc số tạm | quan sát |
| S3 | 12 | TikTok, Shorts, Facebook Reels (ghi riêng từng nền tảng) | 13 | 19 | chỉ 24 giờ hoặc số tạm | H6 |
| T1 | 16 | TikTok, Shorts, Facebook Reels (ghi riêng từng nền tảng) | 17 | 23 | chưa đăng | quan sát |
| S4 | 19 | TikTok, Shorts, Facebook Reels (ghi riêng từng nền tảng) | 20 | 26 | chưa đăng | quan sát |
| C3 | 21 | Instagram | 22 | 28 | chưa đăng | quan sát |
| T2 | 23 | TikTok, Shorts, Facebook Reels (ghi riêng từng nền tảng) | 24 | 30 | chưa đăng | quan sát |
| L1 | 27 | YouTube | 28 | 34 | chưa đăng | có điều kiện; 7 ngày ở Day 34, ngoài Day 30: ghi ở Phase 6 |

**Nhật ký yếu tố ngoài kiểm soát** (mỗi bài, bắt buộc): ngày lễ, lỗi đăng hoặc đăng muộn, nền tảng đổi tính năng, bài bị phân phối bất thường, thay đổi hồ sơ kênh.

**Kiểm tra Loại 3 có đủ dữ liệu để đọc theo pillar/kiểu kể không:** quy tắc yêu cầu ≥3 bài mỗi pillar (hoặc mỗi kiểu kể) **trên cùng nền tảng**. Trong 30 ngày, short theo pillar: P1 = 2 (S2, S5), P2 = 1 (S3), P3 = 2 (S1, S4), P4 = 1 (T2), P5 = 1 (T1); mỗi kiểu kể = 1 bài. **Không pillar hay kiểu kể nào đạt ngưỡng**, nên dữ liệu 30 ngày chỉ để **gắn thẻ và tích lũy**, chưa đọc Loại 3.

## 8. Checkpoint

### Ngày 14: quyết định có mở L1 hay không (không đổi chiến lược)

- **Dữ liệu có sẵn:** đủ 7 ngày cho S2 (Day 8), C1 (Day 10), S5 (Day 12); 24 giờ hoặc số tạm cho S1, C2, S3.
- **Việc làm:** (1) đọc H1a lần đầu theo mục 3; (2) đọc nội dung bình luận của S2, S5, C1 (câu hỏi người xem hỏi); (3) ghi thời gian dựng thực tế và số bước làm tay của các bài đã làm; (4) kiểm tra lỗi kỹ thuật/đăng, thông báo chính sách; (5) quyết định L1.
- **Cổng L1 (đề xuất, chủ dự án quyết; mọi ngưỡng là giả thuyết):** mở khi **cả bốn** điều kiện: **(a) Sản xuất:** đã có thời gian dựng thực tế của short và carousel, và chủ dự án xác nhận còn công suất cho 15–20 phút nội dung (script, giọng, storyboard); **(b) Chất lượng/kỹ thuật:** ≥4 bài đã đăng không lỗi QC kỹ thuật; không có cảnh báo chính sách hay bản quyền; **(c) Nhu cầu:** bình luận hoặc lượt lưu của nội dung P1 (S2, S5, C1) cho thấy câu hỏi mà dạng dài trả lời được (ví dụ "biết mà không làm", "bắt đầu sao"); không đặt ngưỡng view cố định vì chưa có benchmark; **(d) Claim:** các claim dùng trong L1 có dòng ✔/◐ trong sổ claim. Điều kiện (c) thiếu mà (a), (b), (d) đủ: chủ dự án có thể vẫn mở L1 như **quyết định kinh doanh**, ghi rõ không dựa trên tín hiệu.
- **Kết quả:** **GO** (bắt đầu brief và script L1) · **HOLD** (đọc lại ở mốc 21) · **NO-GO** (L1 chuyển sang sau Day 30; ô Day 27 để trống).

### Mốc 21: đọc H6 và kiểm tra sản xuất L1

- **Dữ liệu:** S1 đủ 7 ngày (Day 15), S3 đủ 7 ngày (Day 19); T1, S4 đang chạy.
- Đọc H6 theo mục 4; cập nhật H1a (S2/S5 đã có tích lũy 20 ngày).
- **Kiểm tra sản xuất L1 (nếu GO/HOLD):** script L1 đã qua G2 và đã thử một đoạn giọng ~20 giây chưa? **Nếu chưa thì L1 không đăng ở Day 27; chuyển sang sau Day 30.** Đây là quy tắc tránh dồn công suất, không phải cổng mới của Phase 3.

### Ngày 30: tổng kết giai đoạn đầu, chuẩn bị Phase 6

- **Dữ liệu:** đủ 7 ngày cho mọi bài (T2 đủ ở Day 30). L1 (nếu đăng ở Day 27) mới có 3 ngày: ghi **số tạm** (7 ngày ở Day 34, ghi ở Phase 6).
- **Việc làm:** (1) bảng tổng cho 11 mục; (2) xếp hạng concept (Loại 2) trong từng nền tảng, kèm cảnh báo cỡ mẫu; (3) H1a, H6: hướng quan sát (nếu đạt ngưỡng) hoặc "không kết luận"; (4) H3 (xếp hạng C1–C3), H4 (T1 một mình); (5) bảng thẻ Loại 3 tích lũy, ghi rõ chưa đạt ngưỡng đọc; (6) nhật ký yếu tố ngoài kiểm soát; (7) danh sách quyết định cho Phase 6 và tồn kho claim (Lally, hook S1–S4).
- **Không làm ở Day 30:** đổi tỷ trọng pillar (cần ≥3 bài mỗi pillar trên cùng nền tảng; xem lại ở ngày 60 hoặc khi đủ bài); ngừng một pillar; kết luận nhân quả.

## 9. Quy tắc quyết định (từ testing plan, giữ nguyên)

| Kết quả | Hành động |
| --- | --- |
| H1a: cả hai lần hoán đổi cùng chiều, vượt ngưỡng | Ưu tiên kiểu hook thắng cho đợt sản xuất tiếp; vẫn thử lại ở chủ đề khác |
| H1a: ngược chiều hoặc không vượt ngưỡng | Giữ cả hai kiểu hook, luân phiên; không kết luận |
| H4: nội dung P5 trên mức trung bình **ở cả hai bài** và bình luận có nội dung | Làm thêm một nội dung P5 trước khi quyết định L3 (**không đủ điều kiện kiểm trong 30 ngày**: chỉ có T1) |
| H4: ít tín hiệu hoặc không đủ bài | Giữ P5 ở mức hiện tại; dùng chủ yếu trong video dài; chưa hạ tỷ trọng |
| Một pillar có vẻ nổi trội | **Chưa đổi tỷ trọng** |
| Một nội dung đơn lẻ vượt trội | Làm thêm một biến thể cùng angle để kiểm tra có lặp không |

## 10. Bảo lưu claim

S4 và C1 dùng claim Lally; **chưa viết script** cho tới khi sổ claim Phase 2 được hiệu chỉnh và nguồn gốc được kiểm tra ([01](01-30-day-content-calendar.md) mục 7). Không sao chép cách nói "trung bình 66 ngày" vào lịch, brief hay caption.
