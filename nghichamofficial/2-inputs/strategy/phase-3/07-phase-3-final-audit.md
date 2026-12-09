# Phase 3 · 07 · Final Audit · Nghĩ Chậm

> **Ghi chú 09/12/2026:** đã bỏ cổng G0 (brand guideline là chuẩn, quy trình còn G1–G5), bỏ A/B testing và các giả thuyết H1a/H1b/H2–H6 (không còn kế hoạch thử nghiệm; hai file testing plan đã xóa), và đổi nhãn T1/T2 thành S6/S7. Phần dưới là hồ sơ lịch sử của giai đoạn lập kế hoạch: các nhắc tới G0, H… chỉ còn giá trị tham khảo. Quy tắc đang dùng nằm ở `1-instructions/`.

**Trạng thái: Pending Owner Approval. Phase 3 chưa được duyệt** (đã qua hai vòng chỉnh sửa theo review, xem mục 8 và 9). Tài liệu này trình bày kết quả tự kiểm; không có nội dung nào ở đây thay thế quyết định của chủ dự án. Không đổi quyết định chiến lược, pillar hay điểm của Phase 2; không ghi đè tài liệu Phase 1 và Phase 2.

## Bộ tài liệu Phase 3

| # | File | Nội dung |
| --- | --- | --- |
| 00 | [00-platform-specifications.md](00-platform-specifications.md) | Thông số 5 nền tảng, nguồn, ngày truy cập 07/12/2026, trạng thái |
| 01 | [01-short-form-playbook.md](01-short-form-playbook.md) | 7 kiểu kể (beat sheet), thư viện hook, quy tắc khác biệt |
| 02 | [02-carousel-playbook.md](02-carousel-playbook.md) | 3 kiểu carousel, quy tắc giá trị độc lập |
| 03 | [03-youtube-long-form-playbook.md](03-youtube-long-form-playbook.md) | 15–25 phút: mở đầu, vòng mở, chương, khung riêng, chương giới hạn |
| 04 | [04-visual-identity-production-system.md](../../../1-instructions/brand-guideline/brand-guideline.md) | Màu, chữ, lưới, logo, chấm vàng, chuyển động, tài sản; tách ĐÃ CÓ / ĐỀ XUẤT |
| 05 | [05-repurposing-system.md](05-repurposing-system.md) | Topic spine, quy tắc chuyển định dạng, đóng gói, thẻ |
| 06 | [06-production-workflow-qc.md](../../../1-instructions/learnings/learnings.md) | 11 công đoạn, cổng G0–G5, QC, năng lực công cụ |
| — | [../../tools/qc_media.py](../../../../.github/scripts/render/qc_media.py) | Script QC kỹ thuật (đã chạy thử trên NC01) |

## 1. Mỗi định dạng đã đủ chi tiết để triển khai chưa?

| Định dạng | Đánh giá | Còn thiếu để triển khai |
| --- | --- | --- |
| Short | **Đủ để viết script** (7 kiểu có mục đích, điều kiện, beat, ví dụ, nhịp, CTA, lỗi; thư viện hook; quy tắc khác biệt). **Chưa đủ để sản xuất**: chưa có giọng đọc, chưa có chuyển động trong quy trình, vùng an toàn chưa xác minh | G0, G3; bản thử đo chuyển động |
| Carousel | **Đủ nhất.** Quy trình HTML→PNG đã chạy; có script QC. Còn: Facebook hữu cơ chưa xác minh; chưa thử đăng 4:5 qua đường tự động | Thử một bài; quyết định C2 theo kiểu Khung |
| Video dài | **Đủ về cấu trúc** (5 kiểu mở, vòng mở, bốn lớp, khung riêng, chương giới hạn). **Chưa đủ về vận hành**: chi phí dựng 15–25 phút bằng ảnh tĩnh, giọng 15–25 phút, chương/mid-roll chưa xác minh | Sau cổng ngày 14; bản thử đầu tiên là phép thử khả thi |
| Hệ nhận diện | Đủ để duyệt; **mọi phần ĐỀ XUẤT chưa được áp dụng** | G0 |
| Repurposing | Đủ | |
| Workflow/QC | Đủ; ba năng lực chưa có: TTS, phụ đề rời, thu số liệu tự động | |

Kết luận: **các playbook đủ làm tiêu chuẩn viết script (Phase 5) và duyệt nội dung; chưa đủ để chạy sản xuất hàng loạt.** Điều này đúng với quy tắc bản thử trước.

## 2. Có mâu thuẫn với Phase 1 hoặc Phase 2 không?

**Không có mâu thuẫn làm thay đổi chiến lược, pillar, điểm hay quyết định Phase 2.** Phát hiện khi viết (đều đã ghi trong tài liệu liên quan, không sửa tài liệu cũ):

| # | Phát hiện | Xử lý |
| --- | --- | --- |
| 1 | **Mã màu lệch:** `brand-guideline` (kem `#F2F0EB`, vàng `#CBA258`) khác NC01 (`#F6F1E7`, `#D4A72C`) | Đề xuất lấy brand-guideline làm chuẩn: **Pending (G0)** |
| 2 | Vàng làm chữ không đạt tương phản (2,08 trên kem; 2,59 trên xanh `#00704A`); NC01 dùng chữ vàng lớn trên xanh | Quy tắc: vàng chỉ là chấm/gạch, chữ vàng chỉ trên rừng thẫm, ≤ 3 từ |
| 3 | Gợi ý kiểu kể S5 của Phase 2 ("gương soi, tự giễu") **không thuộc 7 kiểu** | Gán S5 = Thí nghiệm 2 phút; giữ giọng tự giễu làm biến thể giọng. Đây là *gợi ý*, không phải quyết định đã chốt; Phase 2 ghi "Phase 3 chốt" |
| 4 | S6 và S7 chưa có kiểu kể | Gán S6 = Review công bằng, S7 = Vi mô truyện |
| 5 | **C1–C3 cùng kiểu công cụ/checklist**, trong khi Phase 3 yêu cầu ba kiểu | Đề xuất C2 theo kiểu Khung: **Pending** (không đổi angle) |
| 6 | NC01 hiện có (video và carousel) vẫn dùng "37 lần", không có âm thanh thật | Đã biết ở Phase 2 (Video #01 làm lại); script QC xác nhận âm thanh im lặng (−91 dB) |
| 7 | Outline Phase 3 nói "bộ âm chuyển cảnh cố định" và "ngôn ngữ chuyển động": **chưa có trong quy trình** | Ghi là đề xuất chưa kiểm chứng ([04](../../../1-instructions/brand-guideline/brand-guideline.md) mục 7) |
| 8 | Thông số nền tảng mâu thuẫn nội bộ: Facebook Reels API 90 giây so với "không giới hạn"; Instagram carousel 10 (API) so với 20; ảnh Instagram 3:4 so với 4:5; thumbnail YouTube giới hạn dung lượng điện thoại | Giữ giá trị chặt nhất trong thiết kế (≤ 90 giây, ≤ 10 slide, 4:5, < 2 MB): [00](00-platform-specifications.md) |

## 3. Điểm đang dựa trên giả định chưa xác minh

1. **Vùng an toàn** (220 px trên, 420 px dưới, lề 90 px) là quy ước nội bộ; chưa có nguồn nền tảng.
2. **Nhịp đọc 3,6 âm tiết/giây** (từ `build.py`) và mọi mốc giây của beat sheet.
3. **Cỡ chữ tối thiểu 42 px, ≤ 36 ký tự mỗi dòng phụ đề, ≤ 6 từ thumbnail, ≤ 8 từ hook:** chưa thử đọc trên điện thoại.
4. **Nhịp thị giác 8–15 giây** cho video dài: giả thuyết.
5. Chuyển động (`xfade`, `zoompan`): đã chạy thử kỹ thuật (07/12/2026) nhưng **chưa xem chất lượng, chưa dùng trong quy trình**; `drawtext`/`subtitles` chưa chạy.
6. Đăng carousel 4:5 và video 90 giây qua GitHub Actions/Meta API và Buffer: **chưa chạy** (có trong tài liệu dự án, không đủ để coi là đã kiểm chứng).
7. Facebook hữu cơ: carousel, lượt lưu hiển thị; Buffer: giới hạn; TikTok: vùng an toàn, caption, 3-second retention: **chưa xác minh**.
8. Giọng AI/TTS trong kênh kiếm tiền: chỉ có một câu trả lời cộng đồng, **không phải tài liệu chính sách**; điều khoản công cụ cụ thể chưa đọc.
9. Giấy phép nhạc/footage/công cụ AI: chưa chọn, chưa đọc điều khoản.
10. **Quy tắc "khác ≥ 3 trục" là biện pháp thận trọng**; không có cách đo cách YouTube phân loại "sản xuất hàng loạt".
11. Ngưỡng chuyển short → carousel/dài ("vượt trung vị kênh") là giả thuyết.
12. Các ứng viên khung L1–L3 (bảng chẩn đoán, bản đồ 3 vùng, phiếu kiểm tra con số) là **ý tưởng chưa đánh giá**, chưa phải khung đã duyệt.
13. Giả định từ Phase 2 vẫn nguyên: điểm reach/engagement là dự đoán; "khoảng trống" nội dung Việt chưa tìm riêng; dopamine, danh tính, 91%/35% chưa đối chiếu nguồn gốc (✘/◐ trong sổ claim).

### H1a: giới hạn của thiết kế hoán đổi nền tảng

Giữ nguyên nguyên tắc: **dữ liệu 30 ngày đầu chỉ là tín hiệu định hướng.** S2 và S5 **khác kiểu kể, chủ đề, CTA và có thể khác độ khó**. Hoán đổi chỉ triệt tiêu hiệu ứng nền tảng và chủ đề *nếu* hiệu ứng nhân; **không triệt tiêu** tương tác hook × chủ đề × kiểu kể × nền tảng. Mẫu rất nhỏ (bốn bản đăng cho một lần hoán đổi) và ước lượng dựa trên tỷ số chỉ số có phương sai lớn. Vì vậy:
- Không viết "hook phủ định tốt hơn hook cảnh", kể cả khi hai chiều trùng nhau.
- Chỉ ghi "hướng quan sát, mức tin cậy Low", kèm danh sách yếu tố ngoài kiểm soát.
- Để nâng bằng chứng cần nhiều cặp hơn, cùng chủ đề hoặc cùng kiểu kể (ngoài phạm vi 30 ngày).

## 4. Rủi ro lặp lại, chất lượng, chính sách kiếm tiền

| Rủi ro | Mức | Biện pháp trong Phase 3 | Còn lại |
| --- | --- | --- | --- |
| Lặp lại (kênh faceless, cùng khuôn) | **Cao** | 7 kiểu kể; thư viện hook theo loại; bảy trục; "≥ 3 trục khác"; ngân sách khác biệt; mảnh minh họa luân phiên | Không đo được cách YouTube phân loại; cần xem lại sau 10–15 nội dung |
| Chính sách "nội dung không xác thực" (YouTube) | **Cao** nếu thất bại | Mỗi video có góc nhìn/khung riêng; chương giới hạn; không đọc lại sách; giá trị độc lập | Không có đảm bảo; theo dõi thông báo chính sách |
| Công bố AI | Trung bình | Minh họa phi chân thực, giọng không nhân bản; checklist G | Công cụ tạo ảnh/giọng chưa chọn |
| Chất lượng nội dung/claim | Trung bình | Sổ claim bắt buộc; ✘ bị cấm; ba lớp nguồn | Sổ có dòng ✘/◐ chưa đối chiếu nguồn gốc |
| Công suất vận hành | **Cao** | Bản thử trước; QC tự động phần kỹ thuật | 7 short + 3 carousel + 1 dài trong 30 ngày với phụ đề/giọng làm tay là nhiều; chi phí/độ khó chưa đo |
| Chi phí | Trung bình | Quy trình HTML+ffmpeg; không nhạc/footage trả phí ở bản thử | TTS và công cụ hình ảnh chưa chọn (giữ chi phí thấp là ưu tiên của chủ dự án) |
| Kết luận quá mức từ dữ liệu nhỏ | Trung bình | Low confidence mặc định; quy tắc ≥3 bài mỗi pillar; không đổi chiến lược trước ngày 14 | Cám dỗ đọc quá nhiều khi có một video viral |

## 5. Quyết định chờ chủ dự án duyệt (tất cả **Pending Owner Approval**)

Chia theo **thời điểm cần quyết**. Nhóm A ảnh hưởng việc đặt nội dung vào lịch nên cần trước Phase 4. Nhóm B là công cụ và vận hành sản xuất: **không chặn Phase 4**, quyết ở G0/G3/Phase 5. Không có quyết định nào đã bị khóa; cột cuối là **giả định tạm** để làm tiếp mà không bị chặn.

### Nhóm A: cần trước Phase 4 (Content Calendar)

| # | Quyết định | Đề xuất | Lập luận | Phương án khác | Giả định tạm |
| --- | --- | --- | --- | --- | --- |
| A1 | **Instagram Reels** | **Hoãn** đến sau cổng ngày 30; Instagram chỉ carousel | Giữ Instagram là phép thử sạch cho carousel; về kỹ thuật master đăng được ([00](00-platform-specifications.md)) nên chi phí thêm thấp, lý do hoãn là tránh pha loãng phân tích và thêm biến khi công suất đã căng | Làm ngay với cùng master | Instagram chỉ carousel; lịch không có ô Reels |
| A2 | **H1b (hook có tên sách)** | **Không chạy** trong 30 ngày đầu | Cần thêm ít nhất hai video, làm loãng H1a vốn đã yếu về cỡ mẫu; "problem-first" vẫn được ghi là giả định thương hiệu | Chạy sau cổng ngày 30 với một cặp riêng | Không chạy; lịch không có cặp H1b |
| A3 | **Gán kiểu kể** cho 7 nội dung đầu ([01](01-short-form-playbook.md) mục 3) | S1 Problem–Solution · S2 Reframe · S3 Giải thích hành vi · S4 Myth check · S5 Thí nghiệm 2 phút · S6 Review công bằng · S7 Vi mô truyện | Phủ đủ 7 kiểu; S5 "gương soi" của Phase 2 không thuộc 7 kiểu nên đưa về kiểu gần nhất | Gán lại | Như đề xuất |
| A4 | **Kiểu carousel của C2** | Kiểu *Khung/sơ đồ* (angle A10+A12 giữ nguyên) | Ba carousel Phase 2 đều là checklist, hai kiểu còn lại chưa được thử | Giữ checklist | Giữ checklist cho đến khi duyệt |
| A5 | **Nguyên tắc bố trí trong lịch** (chỉ là nguyên tắc, chưa phải lịch) | (i) cặp H1a = S2 và S5, đăng **cùng khung giờ trên TikTok và Shorts**, hoán đổi bản hook; (ii) H6 dùng cặp khác (ví dụ S1 và S3), không trùng cặp H1a; (iii) video dài L1 **không sớm hơn cổng ngày 14**, L3 chỉ sau S6 và S4; (iv) hai nội dung liên tiếp đạt quy tắc khác biệt ≥ 3 trục; (v) Facebook Reels dùng master TikTok, đăng so le không cùng phút; (vi) tổng 30 ngày theo Phase 2: 5 short + 2 short thử, 3 carousel, tối đa 1 video dài | Khớp content-testing-plan.md (đã bỏ) và quy tắc cổng; số bài mỗi tuần và ngày cụ thể do Phase 4 đề xuất | Cho phép đăng cặp H1a lệch giờ (làm yếu thêm H1a) | Áp dụng (i)–(vi) khi lập lịch |

**Điều kiện sang Phase 4:** chủ dự án duyệt Phase 3 và quyết A1–A5 (hoặc xác nhận dùng giả định tạm). Nhóm B **không** là điều kiện.

### Nhóm B: cần trước G0, G3 và Phase 5 (không chặn Phase 4)

| # | Quyết định | Quyết ở | Đề xuất | Lập luận | Giả định tạm |
| --- | --- | --- | --- | --- | --- |
| B1 | **Hướng giọng đọc** (không phải công cụ) | **G0** | Nữ ~28–32 (đã chọn), giọng phổ thông ít phương ngữ, nhịp chậm | Khớp quyết định đã chốt; vùng miền cụ thể là chi tiết thương hiệu | Kịch bản viết trung tính vùng miền |
| B2 | **Công cụ TTS** | **G3** | Nghe thử **2–3 công cụ** trên cùng một đoạn ~20 giây rồi chọn **một công cụ cụ thể** theo: dấu thanh, nhịp, chi phí mỗi phút, điều khoản dùng thương mại cho kênh kiếm tiền (chưa công cụ nào được đọc điều khoản) | Chi phí thấp nhất là ưu tiên của chủ dự án; chính sách giọng AI mới có một câu trả lời cộng đồng, chưa có tài liệu chính sách | **Chưa chọn công cụ nào**; mốc giây tính lại ở G3 |
| B3 | **Art direction** | G0 | "Giấy kem, mực xanh, một chấm vàng" | Tương phản đã đo ([04](../../../1-instructions/brand-guideline/brand-guideline.md)); chấm vàng làm dấu ấn thay vì chữ | Dùng đề xuất cho bản thử |
| B4 | **Mã màu chuẩn** | G0 | `brand-guideline` (kem `#F2F0EB`, vàng `#CBA258`) thay vì NC01 | Là tài liệu thương hiệu; NC01 chưa đăng | `brand-guideline` |
| B5 | **Âm thanh: nhạc và footage** | G0/G3 | Bản thử **không** dùng nhạc/footage; chỉ giọng và âm chuyển cảnh tự tạo | Không rủi ro giấy phép, chi phí bằng 0; chưa đọc điều khoản của nguồn nào | Không nhạc, không footage |
| B6 | **Thứ tự prototype** | G0 | Mục 6 | Khớp quy tắc một bản thử mỗi định dạng | Mục 6 |
| B7 | **Cách làm chuyển động** (`xfade`/`zoompan` hay cách khác) | Prototype | Thử `xfade` + `zoompan` trên S2 rồi duyệt bằng mắt | Đã chạy kỹ thuật, chưa xem chất lượng | Chưa chọn |
| B8 | **Vận hành sản xuất**: ai duyệt thay ở các cổng nếu vắng; cách ghi số liệu mốc 24 giờ/7 ngày/14/21/30 | Trước Phase 5 | Chủ dự án duyệt G1, G2, G5; phần QC kỹ thuật chạy bằng script; số liệu ghi tay | Công suất chưa đo | Chủ dự án tự duyệt mọi cổng |

Nếu Nhóm B đổi, chỉ điều chỉnh ngày sản xuất và duyệt ở Phase 5, **không đổi cấu trúc lịch** của Phase 4.

## 6. Đề xuất thứ tự và phạm vi công việc tiếp theo

**Thứ tự prototype (B6, Pending):**
1. **G0:** duyệt hướng giọng (B1), art direction (B3), mã màu (B4), âm thanh bản thử (B5).
2. **Bản thử short = S2/Video #01** (đã có `build.py`, nằm trong H1a): làm bản **hai hook** (phủ định và cảnh), thay đúng 3 giây đầu. Đo: thời gian dựng, các bước tay, chuyển động có đạt không.
3. **G3:** nghe thử 2–3 công cụ TTS và chọn công cụ (B2); xem vùng an toàn trên tài khoản thật.
4. **S5** (cặp hoán đổi của S2).
5. **Bản thử carousel = C1**; thử đăng 4:5 qua đường tự động (Instagram) và một bài nhiều ảnh (Facebook).
6. Các nội dung còn lại theo quy tắc khác biệt.
7. **L1 chỉ sau cổng ngày 14.**

**Phạm vi Phase 4 (Content Calendar):** lịch 30 ngày theo nguyên tắc A5; giờ đăng cho các cặp hoán đổi; mốc ghi số liệu. **Phase 5 (Production):** script theo beat sheet cho bản thử trước, sản xuất theo G1–G5. **Phase 6 (Performance Review):** đọc số liệu theo testing plan. Không bắt đầu Phase 4, 5, 6 khi chưa có chỉ đạo.

## 7. Sai sót tự phát hiện khi viết Phase 3 (đã sửa)

- Ban đầu giả định đã biết quy chuẩn thumbnail YouTube 1280×720: **chính thức là 3840×2160 khuyến nghị**, giới hạn dung lượng không thống nhất giữa các bản trang; dùng quy ước 1920×1080 JPG dưới 2 MB (suy luận, ghi rõ).
- Thông số Instagram và Facebook có nhiều nguồn mâu thuẫn: không chọn một nguồn thuận tiện mà ghi cả hai và dùng giá trị chặt nhất.
- Outline Phase 3 viết như thể đã có "ngôn ngữ chuyển động" và "bộ âm": kiểm tra mã `build.py` cho thấy chưa có (ảnh tĩnh + âm im lặng).

## 8. Vòng chỉnh sửa cuối (07/12/2026)

**Đã sửa (theo review):**

| File | Sửa gì |
| --- | --- |
| [01-short-form-playbook.md](01-short-form-playbook.md) | **S5/A08:** khóa lại hook (đã rút gọn tiếp ở mục 9), tình huống, cơ chế (khung "chuyển động và hành động" của Clear, không phải nghiên cứu), hành động 2 phút (nói/viết ba câu tiếng Anh, không mở bài học) đều nằm trong học tiếng Anh; thêm bài kiểm tra "thay chủ đề" để không thành nội dung trì hoãn chung; tách "2 phút" của S5 khỏi quy tắc 2 phút. **Attribution:** thêm nguyên tắc 6 (Duhigg 3 bước; Clear 4 giai đoạn, thêm "thèm muốn"; cách nói đúng và các câu cấm); sửa mục 3.4 (S3) cho đúng nguồn; sửa ví dụ hook Y |
| [00-platform-specifications.md](00-platform-specifications.md) | Mọi nguồn có **URL đầy đủ** (22 URL); ghi cách đã xác minh (từ kết quả tìm kiếm, chưa mở lại từng trang); giữ riêng ứng dụng/sản phẩm và API; không đổi trạng thái của thông số chưa xác minh |
| [06-production-workflow-qc.md](../../../1-instructions/learnings/learnings.md) | **G0** chỉ duyệt hướng giọng; **G3** nghe thử 2–3 công cụ và chọn công cụ; định nghĩa lại ✔ (chỉ khi đã chạy trong phiên); **đã chạy lại** `build.py`, `qc_media.py`, `xfade`, `zoompan` và ghi kết quả; hạ các mục chưa chạy xuống ◐ |
| [04-visual-identity-production-system.md](../../../1-instructions/brand-guideline/brand-guideline.md) | Ghi kết quả chạy thử `xfade`/`zoompan`; thêm tham chiếu ghi nguồn cho khuôn vòng lặp |
| 07 (file này) | Tách mục 5 thành Nhóm A (trước Phase 4) và Nhóm B (trước G0/G3/Phase 5); cập nhật giả định chưa kiểm chứng; mục 8 |

**Không sửa:** mọi file Phase 1 và Phase 2, kể cả `phase-3-format-strategy-outline.md`; không tạo lịch, script hoàn chỉnh, sản phẩm hay bài đăng.

**Vẫn Pending Owner Approval:** toàn bộ Phase 3; A1–A5; B1–B8; mọi phần [ĐỀ XUẤT] ở [04](../../../1-instructions/brand-guideline/brand-guideline.md); ba ứng viên khung L1–L3.

**Vẫn chưa xác minh:** vùng an toàn; caption/tiêu đề từng nền tảng; Buffer; carousel hữu cơ Facebook; chỉ số giữ chân 3 giây; điều khoản nhạc, footage, công cụ TTS; chất lượng chuyển động; đường đăng tự động cho 4:5 và 90 giây.

**Sẵn sàng sang Phase 4 chưa?** Bộ tài liệu đủ để bạn **review và duyệt Phase 3**; để lập lịch Phase 4 chỉ cần bạn quyết **Nhóm A (A1–A5)** hoặc xác nhận giả định tạm. Nhóm B không chặn Phase 4. Phase 3 vẫn **chưa được đánh dấu Approved**.

## 9. Vòng chỉnh sửa cuối thứ hai (07/12/2026)

Phạm vi hẹp, sửa trực tiếp file gốc trước, audit sau. Không sửa Phase 1, Phase 2 và `phase-3-format-strategy-outline.md`; không đổi pillar, angle, điểm; không tạo lịch, script hoàn chỉnh, sản phẩm hay bài đăng.

**Đã sửa:**

| File | Sửa gì |
| --- | --- |
| [01-short-form-playbook.md](01-short-form-playbook.md) | **S5, hook:** X = "Mua khóa tiếng Anh chưa chắc tiến bộ." (8 từ); Y = "Ba khóa tiếng Anh. Lần cuối bạn nói?" (8 từ); lời đọc trùng chữ hiển thị; ghi rõ đây là cách diễn đạt của Phase 3, bản gốc Phase 2 giữ nguyên; câu "nhưng nó cho bạn cảm giác đó" chuyển xuống beat 3–10 để không mất ý gốc. **S5, thí nghiệm 2 phút:** video chỉ giao việc, người xem tạm dừng hoặc xem hết rồi dành riêng 2 phút; bỏ đồng hồ đếm ngược trong video, thay bằng một thẻ tạm dừng tĩnh; thêm cảnh báo không tạo cảm giác làm xong trong 20 giây, không hứa cải thiện tiếng Anh. **S4/Lally:** viết lại cho đúng bài gốc (xem dưới). Thêm ghi chú rằng các hook gốc Phase 2 khác cũng dài hơn 8 từ |
| [02-carousel-playbook.md](02-carousel-playbook.md) | Bỏ tham chiếu tới một script riêng tên `qc_carousel` (không tồn tại); thay bằng `qc_media.py ... carousel` với hai lệnh theo thư mục làm việc; làm rõ Lally ở phần claim của C1 |
| [03-youtube-long-form-playbook.md](03-youtube-long-form-playbook.md) | Làm rõ Lally ở ví dụ L3 |
| [00-platform-specifications.md](00-platform-specifications.md) | **Thumbnail YouTube:** tách kích thước và dung lượng; dung lượng ghi theo từng bản trang (50 MB / 2 MB / 50 MB iPhone), trạng thái ◐ vì mâu thuẫn; URL đầy đủ; ngày truy cập; giữ 1920×1080 JPG dưới 2 MB làm **tiêu chuẩn nội bộ** |
| [04-visual-identity-production-system.md](../../../1-instructions/brand-guideline/brand-guideline.md) | Bỏ "đồng hồ số đổi mỗi giây", thay bằng thẻ tạm dừng tĩnh |
| [05](05-repurposing-system.md), [06](../../../1-instructions/learnings/learnings.md) | Đường dẫn script rõ theo thư mục làm việc |

**Đã chạy thật:** cả hai lệnh `python3 -I nghichamofficial/tools/qc_media.py carousel <thư mục>` (từ repository root) và `python3 -I tools/qc_media.py carousel <thư mục>` (từ `nghichamofficial/`) trên 8 slide NC01: đều PASS, thoát bình thường.

**Lally 2010: đối chiếu và kết quả.** Không mở được trang DOI và trang Wiley; đối chiếu qua phần tóm tắt trong cơ sở dữ liệu Crossref và toàn văn bản lưu trên CORE (`https://core.ac.uk/download/70653523.pdf`). Ghi nhận:
- 96 tình nguyện viên; 82 đủ dữ liệu; mô hình khớp 62, trong đó 39 khớp tốt.
- **66 ngày là trung vị**, tính cho **nhóm 39 người khớp tốt** (không phải 62 người), nên không được viết "trung bình". Phần thảo luận của chính bài viết cũng gọi nó là "average", mâu thuẫn với phần kết quả; Phase 3 dùng "trung vị" theo phần kết quả và bảng.
- 18–254 ngày là thời gian ước tính đạt 95% mức tự động hóa tiệm cận **trong nhóm 39 người này**, không phải khoảng thời gian ai cũng cần.
- Trung vị theo loại hành vi: ăn 65, uống 59, vận động 91 ngày; kiểm định không cho khác biệt có ý nghĩa thống kê (p = 0,328); câu "gấp rưỡi" nằm ở phần thảo luận, nên Phase 3 **không** dùng "vận động chậm gấp rưỡi" như một kết luận.
- Bỏ lỡ một lần: bài ghi "không ảnh hưởng đáng kể".
- Phạm vi: hành vi tự chọn, đơn giản, một lần mỗi ngày; không áp cho mọi thói quen.
- Cách nói của người dịch tóm tắt bằng công cụ có thể sai: các con số trên **nên được chủ dự án hoặc người kiểm tra đối chiếu lại với PDF gốc** trước khi dùng trong script (Phase 5).

**Sai lệch ở Phase 2 (không sửa, đề nghị chủ dự án quyết):** dòng sổ claim "Thời gian hình thành thói quen" trong `phase-2-final-audit.md` (và dòng trong `atomic-habits-campaign.md`) viết "trung bình 66 ngày ở nhóm khớp mô hình" và "đến ước tính 254". Theo đối chiếu trên, cần đổi thành "**trung vị** 66 ngày ở **nhóm 39 người khớp tốt**; 18–254 ngày là ước tính đạt 95% mức tiệm cận trong nhóm đó". Phase 3 đã dùng cách nói đúng; Phase 2 **giữ nguyên chờ quyết định**.

**Đã kiểm tra, giữ nguyên:**
- Hook Y bỏ chữ "tiếng Anh" ở câu thứ hai ("Lần cuối bạn nói?"): giữ, vì câu đầu đã nêu và để đạt 8 từ; cần nghe thử ở G3.
- Quy tắc ≤ 8 từ hiển thị: giữ.
- Tiêu chuẩn nội bộ thumbnail 1920×1080 JPG dưới 2 MB: giữ (an toàn trước mọi bản trang).
- Không tạo script QC mới.
- Mọi quyết định Pending (A1–A5, B1–B8) giữ nguyên trạng thái.

**Vấn đề mở mới phát hiện:** hook gốc Phase 2 của S1 (≈ 14 từ), S2 (10), S3 (13), S4 (10) cũng vượt 8 từ hiển thị, còn S5 gốc dài hơn nữa. Vòng này chỉ rút gọn S5 theo yêu cầu; việc rút gọn các hook còn lại là việc của cổng G1 (cần chủ dự án duyệt), **không tự ý sửa Phase 2**.

**Kiểm tra chéo cả 8 file:** xem kết quả ở mục 10.

## 10. Kiểm tra chéo cuối cùng (8 file, 07/12/2026)

| Kiểm tra | Kết quả |
| --- | --- |
| Đường dẫn script/tài liệu không tồn tại | Quét liên kết nội bộ và đường dẫn `.github/scripts/render/…`: **không còn**; `qc_media.py` tồn tại, hai lệnh đã chạy |
| Hook, beat, thời lượng, CTA của S5 | Nhất quán: hook 8 từ, beat 35–45 giây, CTA "xong rồi thì viết ba câu vào bình luận", 2 phút thực hiện **sau** video, không đồng hồ đếm ngược trong video (đã sửa cả mục 04) |
| Ví dụ hook trong thư viện (mục 4 của 01) | Rút các ví dụ minh họa về ≤ 8 từ cho khớp quy tắc; các hook gốc Phase 2 của S1–S4 vẫn dài hơn (ghi ở mục 9, chờ G1) |
| Thông số nền tảng | Tách ✔ (chính thức), ◐ (mâu thuẫn hoặc cũ), ✘ (không xác minh), quy ước nội bộ (vùng an toàn, thumbnail 1920×1080 < 2 MB); thumbnail YouTube dung lượng ghi ◐ |
| Claim khoa học | Lally đã chỉnh theo bài gốc (trung vị, 96/82/62/39, 18–254 ước tính trong nhóm 39); "chuyển động và hành động", Duhigg/Clear ghi rõ nguồn; dòng ✘ không dùng; nguyên văn con số còn cần đối chiếu PDF gốc trước khi vào script |
| Quyết định Pending | A1–A5 và B1–B8 **không đổi trạng thái**; không có mục nào bị khóa |
| Trạng thái Phase 3 | **Pending Owner Approval**; không có chỗ nào tuyên bố đã duyệt |
| Phạm vi | Không sửa Phase 1, Phase 2, outline; không lịch, script, sản phẩm, bài đăng |

**Chưa thể xác minh:** mở trực tiếp DOI và trang Wiley của Lally (trang trả lỗi; đã dùng Crossref và bản CORE); đọc thành tiếng thật hai hook S5 (chỉ đếm âm tiết, nghe thử ở G3); giới hạn dung lượng thumbnail YouTube thực tế (các bản trang mâu thuẫn); và các mục đã liệt kê ở mục 3 và mục 8.

**Còn chờ chủ dự án:** Nhóm A (A1–A5) trước Phase 4, Nhóm B (B1–B8) trước G0/G3/Phase 5 (mục 5); quyết định có sửa dòng Lally ở Phase 2 hay không; cách rút gọn hook S1–S4 ở G1.
