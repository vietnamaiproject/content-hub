# Phase 3 · 07 · Final Audit · Nghĩ Chậm

**Trạng thái: chờ chủ dự án review. Phase 3 chưa được duyệt.** Tài liệu này trình bày kết quả tự kiểm; không có nội dung nào ở đây thay thế quyết định của chủ dự án. Không đổi quyết định chiến lược, pillar hay điểm của Phase 2; không ghi đè tài liệu Phase 1 và Phase 2.

## Bộ tài liệu Phase 3

| # | File | Nội dung |
| --- | --- | --- |
| 00 | [00-platform-specifications.md](00-platform-specifications.md) | Thông số 5 nền tảng, nguồn, ngày truy cập 07/12/2026, trạng thái |
| 01 | [01-short-form-playbook.md](01-short-form-playbook.md) | 7 kiểu kể (beat sheet), thư viện hook, quy tắc khác biệt |
| 02 | [02-carousel-playbook.md](02-carousel-playbook.md) | 3 kiểu carousel, quy tắc giá trị độc lập |
| 03 | [03-youtube-long-form-playbook.md](03-youtube-long-form-playbook.md) | 15–25 phút: mở đầu, vòng mở, chương, khung riêng, chương giới hạn |
| 04 | [04-visual-identity-production-system.md](04-visual-identity-production-system.md) | Màu, chữ, lưới, logo, chấm vàng, chuyển động, tài sản; tách ĐÃ CÓ / ĐỀ XUẤT |
| 05 | [05-repurposing-system.md](05-repurposing-system.md) | Topic spine, quy tắc chuyển định dạng, đóng gói, thẻ |
| 06 | [06-production-workflow-qc.md](06-production-workflow-qc.md) | 11 công đoạn, cổng G0–G5, QC, năng lực công cụ |
| — | [../../tools/qc_media.py](../../tools/qc_media.py) | Script QC kỹ thuật (đã chạy thử trên NC01) |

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
| 4 | T1 và T2 chưa có kiểu kể | Gán T1 = Review công bằng, T2 = Vi mô truyện |
| 5 | **C1–C3 cùng kiểu công cụ/checklist**, trong khi Phase 3 yêu cầu ba kiểu | Đề xuất C2 theo kiểu Khung: **Pending** (không đổi angle) |
| 6 | NC01 hiện có (video và carousel) vẫn dùng "37 lần", không có âm thanh thật | Đã biết ở Phase 2 (Video #01 làm lại); script QC xác nhận âm thanh im lặng (−91 dB) |
| 7 | Outline Phase 3 nói "bộ âm chuyển cảnh cố định" và "ngôn ngữ chuyển động": **chưa có trong quy trình** | Ghi là đề xuất chưa kiểm chứng ([04](04-visual-identity-production-system.md) mục 7) |
| 8 | Thông số nền tảng mâu thuẫn nội bộ: Facebook Reels API 90 giây so với "không giới hạn"; Instagram carousel 10 (API) so với 20; ảnh Instagram 3:4 so với 4:5; thumbnail YouTube giới hạn dung lượng điện thoại | Giữ giá trị chặt nhất trong thiết kế (≤ 90 giây, ≤ 10 slide, 4:5, < 2 MB): [00](00-platform-specifications.md) |

## 3. Điểm đang dựa trên giả định chưa xác minh

1. **Vùng an toàn** (220 px trên, 420 px dưới, lề 90 px) là quy ước nội bộ; chưa có nguồn nền tảng.
2. **Nhịp đọc 3,6 âm tiết/giây** (từ `build.py`) và mọi mốc giây của beat sheet.
3. **Cỡ chữ tối thiểu 42 px, ≤ 36 ký tự mỗi dòng phụ đề, ≤ 6 từ thumbnail, ≤ 8 từ hook:** chưa thử đọc trên điện thoại.
4. **Nhịp thị giác 8–15 giây** cho video dài: giả thuyết.
5. Chuyển động (`xfade`, `zoompan`): bộ lọc có mặt, **chưa chứng minh cho kết quả đạt chuẩn**.
6. Đăng carousel 4:5 và video 90 giây qua GitHub Actions/Meta API và Buffer: chưa kiểm thử.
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

## 5. Quyết định cần chủ dự án duyệt trước khi sang Phase 4 (đều **Pending Owner Approval**)

Không có quyết định nào ở đây đã bị khóa. Cột cuối là **giả định tạm** để viết tiếp Phase 3 mà không bị chặn.

| # | Quyết định | Đề xuất | Lập luận | Phương án khác | Giả định tạm |
| --- | --- | --- | --- | --- | --- |
| 1 | **Instagram Reels** | **Hoãn** đến sau cổng ngày 30; Instagram chỉ carousel | Giữ Instagram là phép thử sạch cho carousel; master có thể đăng được về mặt kỹ thuật ([00](00-platform-specifications.md): 9:16, 3 giây–15 phút qua API) nên chi phí thêm thấp; lý do hoãn là tránh pha loãng phân tích và tránh thêm một biến khi công suất đã căng | Làm ngay với cùng master (chi phí thấp, thêm dữ liệu) | Instagram chỉ carousel |
| 2 | **H1b (hook có tên sách)** | **Không chạy** trong 30 ngày đầu | Cần thêm ít nhất hai video, sẽ làm loãng H1a vốn đã yếu về cỡ mẫu; khi đó "problem-first" vẫn là *giả định thương hiệu* được ghi rõ | Chạy sau cổng ngày 30 với một cặp riêng | Không chạy; hook không có tên sách |
| 3 | **Giọng đọc** (vùng miền, công cụ TTS) | Giọng phổ thông, ít phương ngữ, nhịp chậm; so sánh **2–3 công cụ** trên cùng một đoạn 20 giây rồi chọn ở G3 theo: dấu thanh, nhịp, chi phí mỗi phút, điều khoản dùng thương mại cho kênh kiếm tiền | Chủ dự án muốn chi phí thấp nhất; chưa đọc điều khoản của công cụ nào, và nguồn chính sách cho giọng AI mới chỉ là một câu trả lời cộng đồng | Giọng người thật (tốn công, vẫn faceless) | Chưa chọn; kịch bản viết trung tính vùng miền; mốc giây tính lại ở G3 |
| 4 | **Art direction** | "Giấy kem, mực xanh, một chấm vàng" với mã màu của `brand-guideline` | Tương phản đã đo ([04](04-visual-identity-production-system.md)): rừng/kem 10,93; chấm vàng trên rừng 5,25; chấm vàng giữ vai trò dấu ấn thay vì chữ | (b) giữ nền xanh chủ đạo như NC01; (c) minh họa ấm, nhiều màu hơn | Dùng đề xuất để thiết kế bản thử |
| 5 | **Nhạc và footage** | **Không dùng** trong bản thử: chỉ giọng + âm chuyển cảnh tự tạo, minh họa tự dựng | Không rủi ro giấy phép, chi phí bằng 0, đủ để kiểm tra quy trình | Thư viện miễn phí/trả phí sau khi đọc điều khoản (chưa xác minh điều khoản của bất kỳ nguồn nào trong phiên này) | Không nhạc, không footage |
| 6 | **Thứ tự bản thử** | Xem mục 6 | | | Theo mục 6 |
| 7 | **Mã màu chuẩn** (brand-guideline hay NC01) | brand-guideline | Là tài liệu thương hiệu; NC01 chưa đăng | Cập nhật brand-guideline theo NC01 | brand-guideline |
| 8 | **C2 theo kiểu Khung** (đa dạng kiểu carousel) | Có | Thêm một kiểu mà không đổi angle | Giữ checklist; chấp nhận không thử hai kiểu còn lại | Giữ checklist cho đến khi duyệt |
| 9 | **Gán kiểu kể** cho 7 nội dung đầu ([01](01-short-form-playbook.md) mục 3) | Như đề xuất | Phủ đủ 7 kiểu | Chọn lại | Như đề xuất |

## 6. Đề xuất thứ tự và phạm vi công việc tiếp theo

**Thứ tự bản thử (Pending):**
1. **G0:** chốt mục 5 (#4, #5, #7) và xem lại thông số ở [00](00-platform-specifications.md).
2. **Bản thử short = S2/Video #01** (đã có `build.py`; nằm trong H1a): làm bản **hai hook** (phủ định và cảnh), thay đúng 3 giây đầu. Bản thử phải đo: thời gian dựng, những bước tay, chuyển động bằng `xfade`/`zoompan` có đạt chuẩn không, giọng.
3. **G3** (giọng + xem vùng an toàn trên tài khoản thật).
4. **S5** (cặp hoán đổi của S2).
5. **Bản thử carousel = C1** (kiểu công cụ), thử đăng 4:5 qua đường tự động (Instagram) và một bài nhiều ảnh (Facebook).
6. Các nội dung còn lại theo quy tắc khác biệt.
7. **L1 chỉ sau cổng ngày 14.**

**Phạm vi Phase 4 (lịch):** lịch 30 ngày cho 7 short + 3 carousel + tối đa 1 video dài, giờ đăng của các cặp hoán đổi, mốc ghi số liệu. **Phase 5:** script theo beat sheet cho bản thử trước, sản xuất theo G1–G5. Không bắt đầu Phase 4 hoặc 5 khi chưa có chỉ đạo.

## 7. Sai sót tự phát hiện khi viết Phase 3 (đã sửa)

- Ban đầu giả định đã biết quy chuẩn thumbnail YouTube 1280×720: **chính thức là 3840×2160 khuyến nghị**, giới hạn dung lượng không thống nhất giữa các bản trang; dùng quy ước 1920×1080 JPG dưới 2 MB (suy luận, ghi rõ).
- Thông số Instagram và Facebook có nhiều nguồn mâu thuẫn: không chọn một nguồn thuận tiện mà ghi cả hai và dùng giá trị chặt nhất.
- Outline Phase 3 viết như thể đã có "ngôn ngữ chuyển động" và "bộ âm": kiểm tra mã `build.py` cho thấy chưa có (ảnh tĩnh + âm im lặng).
