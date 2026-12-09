# Content Testing Plan · Atomic Habits / Nghĩ Chậm

Kế hoạch thử nghiệm 30 ngày đầu, **bản sửa sau final audit 07/12/2026** (bản trước: commit 9b71f35). Lý do sửa ở [phase-2-final-audit.md](phase-2-final-audit.md), mục 2.1.

## Nguyên tắc đọc kết quả

Không có benchmark ngành. Kênh mới, 30 ngày đầu chỉ có khoảng 7 short và 3 carousel, mỗi bài vài trăm đến vài nghìn view. Với cỡ mẫu này, **không giả thuyết nào dưới đây có thể được chứng minh**. Thử nghiệm cho **hướng** (nên thử tiếp cái gì), không cho **kết luận**. Mọi quyết định dưới đây là quyết định kinh doanh dựa trên tín hiệu, không phải kết luận khoa học.

Ba loại bằng chứng, không được trộn tên:

| Loại | Định nghĩa | Được rút ra | Không được rút ra |
| --- | --- | --- | --- |
| **Loại 1: A/B một biến** | Cùng nội dung, chỉ đổi một yếu tố; có cơ chế bù nhiễu (hoán đổi nền tảng) | Hướng của ảnh hưởng yếu tố đó trong điều kiện này | Nguyên nhân chắc chắn; hiệu ứng ở chủ đề hoặc nền tảng khác |
| **Loại 2: So sánh concept** | Hai nội dung khác nhau ở nhiều yếu tố (chủ đề, hook, tiêu đề) | "Concept này đang chạy tốt hơn concept kia" | Vì sao; kết luận về pillar hay kiểu nội dung |
| **Loại 3: Quan sát xu hướng** | Gắn thẻ mọi bài, đọc khi đủ số bài | Mối liên hệ (association) | Nhân quả |

Không bài thử nào dưới đây đủ điều kiện gọi là A/B **có đối chứng ngẫu nhiên**: không thể chia ngẫu nhiên người xem, và bài đăng nối tiếp nhau chịu ảnh hưởng của thuật toán.

## Độ nhạy: cần bao nhiêu view

Tính gần đúng (hai tỷ lệ, 95% tin cậy, năng lực 80%). "Chênh nhỏ nhất đọc được" là chênh lệch tuyệt đối tối thiểu phân biệt được với nhiễu.

| Loại chỉ số | Tỷ lệ nền | View mỗi bản | Sự kiện mong đợi | Chênh nhỏ nhất đọc được |
| --- | --- | --- | --- | --- |
| Giữ chân (ví dụ giữ qua 3 giây) | 50% | 300 | 150 | khoảng 11 điểm % |
| | 50% | 1.000 | 500 | khoảng 6 điểm % |
| Sự kiện hiếm (share, save, comment) | 1% | 1.000 | 10 | khoảng 1,2 điểm % (tức gấp đôi trở lên) |
| | 1% | 5.000 | 50 | khoảng 0,6 điểm % |

**Quy tắc đọc:** chỉ số giữ chân cần tối thiểu khoảng 500 view mỗi bản để đọc chênh lệch ≥9 điểm %. Chỉ số hiếm (share, save, comment) chỉ đọc nếu **chênh gấp 2 lần trở lên và mỗi bản có ít nhất 20 sự kiện**; dưới mức đó chỉ ghi nhận. "Vài trăm view" ở bản trước quá thấp cho chỉ số hiếm.

## Chỉ số

| Chỉ số | Dùng cho | Ghi chú |
| --- | --- | --- |
| Giữ chân 3 giây đầu (YouTube "viewed vs swiped away"; TikTok, Reels nếu hiển thị) | H1 | **Chưa xác minh** nền tảng nào hiển thị chỉ số này; kiểm tra trong tài khoản thật trước khi chạy |
| Thời gian xem trung bình (%), tỷ lệ xem hết | H1 | Định nghĩa "view" khác nhau giữa nền tảng; chỉ so cùng nền tảng hoặc theo công thức hoán đổi bên dưới |
| Share, save, comment trên 1.000 view (hoặc trên reach cho Instagram) | H2, H3, H4 | Chỉ số hiếm, xem quy tắc ở trên |
| Số bình luận **làm theo lời kêu gọi** (đếm tay) trên 1.000 view | H6 | Sạch hơn tổng bình luận |
| Follow trên 1.000 view | Tất cả | Chỉ để quan sát |

Ghi số ở mốc 24 giờ và 7 ngày. Không cộng view giữa các nền tảng.

## Giả thuyết đã thiết kế lại

### H1a (thay H1): kiểu hook giữ người xem 0–3 giây

- **Giả thuyết:** trong nhóm hook mở bằng vấn đề, hook **phủ định niềm tin** ("Bạn không lười…") giữ người xem tốt hơn hook **cảnh/câu hỏi** ("Bạn có 7 khóa học trong tài khoản. Đã học xong mấy?").
- **Loại:** Loại 1.
- **Biến duy nhất:** câu hook và chữ trên màn hình trong 3 giây đầu. Thân video, độ dài, nhạc, giờ đăng giữ nguyên.
- **Thiết kế hoán đổi nền tảng (2 video, không đăng trùng trên cùng nền tảng):**

| | TikTok | YouTube Shorts |
| --- | --- | --- |
| Video S2 | hook phủ định (X) | hook cảnh (Y) |
| Video S5 | hook cảnh (Y) | hook phủ định (X) |

  Mỗi video có hai bản hook khác nhau trên hai nền tảng. Hiệu ứng nền tảng triệt tiêu giữa hai video; hiệu ứng video triệt tiêu trong từng video. Ước lượng (giả định hiệu ứng nhân): k² = [M(S2,X,TikTok) ÷ M(S2,Y,Shorts)] ÷ [M(S5,Y,TikTok) ÷ M(S5,X,Shorts)], với k > 1 nghĩa là hook phủ định tốt hơn. Lặp lại một lần với cặp video khác (S1, S3) nếu có dữ liệu.
- **Đọc được:** hướng chung nếu **cả hai lần hoán đổi cùng chiều** và chênh lệch vượt ngưỡng ở bảng độ nhạy.
- **Không đọc được:** độ lớn chính xác; ảnh hưởng ở Reels, Facebook; tương tác hook × nền tảng (giả định cộng dồn có thể sai).
- **Phương án dự phòng:** đăng nối tiếp trên cùng nền tảng, cách ít nhất 7 ngày, đổi thứ tự ở cặp thứ hai. Rủi ro chưa biết: nền tảng có thể giảm phân phối bản trùng thân video; chưa có nguồn xác nhận.

### H1b (tùy chọn, **cần bạn duyệt**): hook có tên sách so với hook problem-first

Giả thuyết gốc của Phase 1 (mức tin cậy Medium). Chạy theo cùng thiết kế hoán đổi với một video. Bạn đã quyết định hook không dựa vào việc đọc sách, nên bản hook có tên sách chỉ là nhánh thử nghiệm, không phải hướng sản xuất. Nếu không chạy, ghi nhận đây là **giả định thương hiệu chưa được kiểm chứng**, không phải kết quả đã chứng minh.

### H2: phá huyền thoại so với hướng dẫn → chuyển thành quan sát (Loại 3)

Thiết kế cũ (S4 so với S1) đổi cùng lúc chủ đề, hook, tiêu đề và độ khó nội dung, nên chỉ là so sánh concept với n = 1 mỗi bên. Cách mới: gắn thẻ kiểu kể cho **mọi** bài (myth check, how-to, reframe, giải thích cơ chế, gương soi), đọc khi có **ít nhất 3 bài mỗi kiểu trên mỗi nền tảng**, thường sau ngày 30. Trong 30 ngày đầu S4 và S1 chỉ được xếp hạng như hai concept (Loại 2).

### H3: carousel công cụ so với carousel giải thích

Thiết kế cũ ghi "chỉ khác slide 6" nhưng so hai carousel khác chủ đề (C1 và một carousel từ S3), tự mâu thuẫn. Cách mới:
- **Mặc định (Loại 2):** so ba carousel công cụ C1–C3 với nhau; đọc save trên reach. Không kết luận về "công cụ so với giải thích".
- **Nếu còn công sức (Loại 1):** làm thêm bản giải thích cho C1 và C2, hoán đổi nền tảng như H1a (Instagram: C1 công cụ, C2 giải thích; Facebook: ngược lại). Số save thường rất thấp, chỉ đọc theo quy tắc sự kiện hiếm. **Chưa xác minh** Facebook hiển thị lượt lưu cho carousel.

### H4: góc phản biện (P5) có người quan tâm → so sánh concept (Loại 2)

- **Nội dung thử:** T1 (A31, short) và một nội dung P5 thứ hai (carousel A32 hoặc S4), so với **trung bình của các short P1–P3**. Bản cũ dùng A31 nhưng A31 không nằm trong S1–S5; đã thêm T1 vào kế hoạch.
- **Đọc được:** "nội dung P5 có thu hút share/bình luận hơn mức trung bình của kênh không", cộng với việc đọc nội dung bình luận (đồng tình, phản biện, hay chỉ react).
- **Không đọc được:** nhu cầu thị trường; vì sao; pillar P5 nói chung (hai bài, khác chủ đề).
- Mức tin cậy giữ **Low**.

### H5: điện thoại (P2) so với duy trì (P3) → quan sát (Loại 3)

Thiết kế cũ (S3 so với S1) khác pillar, hook và tiêu đề; "cùng format, cùng giờ" không xử lý được chênh hook. Không dùng làm giả thuyết trong 30 ngày đầu. Mọi bài gắn thẻ pillar; đọc theo pillar khi mỗi pillar có ≥3 bài trên cùng nền tảng.

### H6: câu kêu gọi (CTA) gắn nội dung so với CTA chung

- **Loại:** Loại 1, hoán đổi nền tảng (S1 và S3, hoặc cặp video khác, không dùng cặp của H1a để tránh hai biến cùng lúc).
- **Biến duy nhất:** 5 giây cuối (lời nói và chữ). Bản cũ cho mỗi video hai CTA "đăng trên 2 nền tảng khác nhau", tức biến CTA hoàn toàn trùng với biến nền tảng; bản này hoán đổi để triệt tiêu.
- **Chỉ số:** bình luận làm theo lời kêu gọi trên 1.000 view.
- **Đọc được:** chỉ khi chênh gấp ≥2–3 lần và tổng ≥20 bình luận làm theo; nếu không, chỉ đọc định tính (người xem viết gì).
- **Không đọc được:** ảnh hưởng đến follow, retention.

## Cách vận hành

1. **Mọi cặp hoán đổi đăng cùng khung giờ** trên hai nền tảng.
2. **Mỗi lần chỉ thay một biến.** Không chạy H1a và H6 trên cùng một cặp video.
3. **Ghi yếu tố ngoài kiểm soát:** ngày lễ, lỗi đăng, nền tảng đổi tính năng, bài bị phân phối bất thường.
4. **Gắn thẻ mọi bài** (cho Loại 3): pillar, ID angle, kiểu kể, kiểu hook, độ dài, nền tảng, giờ đăng.
5. **Một video viral không phải là quy luật.** Chỉ coi là tín hiệu khi lặp lại ở ít nhất 2 nội dung cùng yếu tố.
6. **Ưu tiên chỉ số giữ chân hơn tổng view** (tổng view của kênh mới phụ thuộc vào việc thuật toán thử phân phối).

## Quy tắc quyết định

Ngày 1–14 thu dữ liệu, không đổi chiến lược. Mốc đánh giá ngày 14 và 30 khớp [Checklist 30 ngày](https://claude.ai/artifact/VSEf9FfxdrtHiXk4kuZq7T).

| Kết quả | Hành động |
| --- | --- |
| H1a: cả hai lần hoán đổi cùng chiều, vượt ngưỡng | Ưu tiên kiểu hook thắng cho đợt sản xuất tiếp; vẫn thử lại ở chủ đề khác |
| H1a: ngược chiều hoặc không vượt ngưỡng | Giữ cả hai kiểu hook, luân phiên; không kết luận |
| H4: nội dung P5 trên mức trung bình **ở cả hai bài** và bình luận có nội dung | Làm thêm một nội dung P5 trước khi quyết định sản xuất L3 |
| H4: một bài trên, một bài dưới, hoặc ít tín hiệu | Giữ P5 ở mức hiện tại, dùng chủ yếu trong video dài; chưa hạ tỷ trọng |
| Một pillar có vẻ nổi trội | **Chưa đổi tỷ trọng** trước khi mỗi pillar có ≥3 bài trên cùng nền tảng; xem lại ở ngày 60 hoặc khi đủ bài |
| Một nội dung đơn lẻ vượt trội | Làm thêm một biến thể cùng angle để kiểm tra có lặp lại không |

Không ngừng hẳn một pillar chỉ dựa trên 30 ngày đầu.
