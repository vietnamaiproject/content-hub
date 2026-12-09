# Phase 3 · 05 · Repurposing System · Nghĩ Chậm

> **Ghi chú 09/12/2026:** đã bỏ cổng G0 (brand guideline là chuẩn, quy trình còn G1–G5), bỏ A/B testing và các giả thuyết H1a/H1b/H2–H6 (không còn kế hoạch thử nghiệm; hai file testing plan đã xóa), và đổi nhãn T1/T2 thành S6/S7. Phần dưới là hồ sơ lịch sử của giai đoạn lập kế hoạch: các nhắc tới G0, H… chỉ còn giá trị tham khảo. Quy tắc đang dùng nằm ở `1-instructions/`.

Mục tiêu: một lần nghiên cứu cho nhiều định dạng **mà không đăng lại máy móc**. Nguyên tắc: mọi định dạng sinh ra từ **trang topic spine**, không sinh từ nhau.

## 1. Trang topic spine (một trang mỗi chủ đề)

Lưu cùng thư mục chiến dịch; mẫu:

| Trường | Nội dung |
| --- | --- |
| ID angle, pillar | ví dụ A01 · P1 |
| Vấn đề người xem | một câu, ngôn ngữ của người xem |
| Cơ chế | điều xảy ra và vì sao (nói bằng lời của kênh) |
| Việc làm ngay | đúng một việc, ≤ 2 phút |
| Claim và nguồn | liệt kê **ID dòng sổ claim** ([phase-2-final-audit.md](../phase-2-final-audit.md) mục 2.2c) và trạng thái ✔/◐/✘; ✘ bỏ |
| Ba lớp | Clear nói gì · nghiên cứu nói gì · Nghĩ Chậm diễn giải |
| Giới hạn | khi nào lời khuyên không hợp |
| Ví dụ Việt | 2–3 bối cảnh |
| Ẩn dụ hình ảnh | từ thư viện ở [04](../../../1-instructions/brand-guideline/brand-guideline.md) |
| Khung/công cụ | nếu có (bắt buộc với video dài) |
| Hình thức dự kiến | short / carousel / dài, kiểu kể, kiểu hook |

## 2. Tái dùng và viết lại

| Tái dùng (từ topic spine) | Viết lại cho từng định dạng |
| --- | --- |
| Nghiên cứu, sổ claim, số liệu đã kiểm | Hook và lời hứa |
| Cơ chế, ẩn dụ hình ảnh, ví dụ Việt | Cấu trúc, nhịp, độ dài |
| Tài sản hình ảnh theo bảng phong cách | Caption, tiêu đề, ảnh bìa |
| Bảng màu, font, chấm vàng, giọng | CTA, thứ tự ý |

## 3. Quy tắc chuyển định dạng

| Chuyển | Điều kiện | Cách làm | Không làm |
| --- | --- | --- | --- |
| Short → carousel | Có **công cụ dùng lại được** (checklist, mẫu, sơ đồ) và bình luận/lưu cho thấy người xem muốn giữ lại | Lấy cơ chế và công cụ từ topic spine, thiết kế lại thành slide có giá trị độc lập ([02](02-carousel-playbook.md)) | Ghép khung hình video; chép lời thoại |
| Short → video dài | Đã qua cổng ngày 14/30; cần ≥ 3 bước lập luận hoặc có phản chứng; có khung/công cụ | Mở rộng theo [03](03-youtube-long-form-playbook.md); short gốc làm "mồi", có thể có short mới dẫn vào | Kéo dài short thành video |
| Video dài → short | Mỗi short là **một lối vào riêng**; tối đa 3 short/video | Hook riêng, vòng cung trọn vẹn, tự đứng được | Cắt clip; cắt giữa câu |
| Carousel → short | Slide tóm tắt có nhu cầu rõ | Viết lại như short mới | Quay lại cuộn slide |

Điều kiện "thắng ở ngày 14/30" theo content-testing-plan.md (đã bỏ): **tín hiệu định hướng, không phải bằng chứng** (30 ngày đầu chỉ là hướng). Mọi ngưỡng số (nếu đặt) là **giả thuyết** và được ghi lại là ngưỡng thử, không phải ngưỡng đã kiểm chứng.

## 4. Đóng gói theo nền tảng

| Nền tảng | Tài sản | Phần viết lại | Ghi chú |
| --- | --- | --- | --- |
| TikTok | Master 9:16 | Caption (dòng đầu là chữ đầu tiên); CTA bình luận | Giới hạn caption chưa xác minh ([00](00-platform-specifications.md)) |
| YouTube Shorts | Cùng master | **Tiêu đề** (đã có trong mỗi đề xuất), mô tả | Đăng qua Buffer; giới hạn Buffer chưa xác minh |
| Facebook Reels | Cùng master (đã chốt) | Caption | Đăng qua GitHub Actions + Meta API: giữ ≤ 90 giây |
| Instagram | **Carousel riêng** | Caption riêng | Reels: Pending Owner Approval |
| YouTube dài | Video riêng | Tiêu đề, thumbnail, mô tả | Chỉ YouTube (đã chốt) |

- Master **không có watermark** của nền tảng khác (master do kênh tự dựng, nên không có); không tải lại từ nền tảng.
- Nội dung của chính kênh đăng trên nhiều Page/nền tảng của kênh là hợp lệ ở Meta ([00](00-platform-specifications.md) mục 4); tuy vậy Instagram khuyến nghị tránh đăng lại reel đã có trên Instagram (◐), nên chỉ đăng master lên Instagram khi quyết định Reels được duyệt.
- **Giờ đăng:** cặp hoán đổi H1a/H6 đăng cùng khung giờ **trên hai nền tảng khác nhau**; nội dung khác nên so le để không gây nhiễu và để theo dõi từng bài.
- **Không đăng cùng một nội dung hai lần trên cùng một nền tảng** trong thử nghiệm.

## 5. Cấu trúc thư mục và thẻ

Theo quyết định đã chốt: thư mục theo **ngày đăng**: `3-contents/YYYY-MM-DD-slug/`. Chỉ khi chủ dự án duyệt ở G5 mới tạo `post.json` (workflow hằng giờ chỉ đăng thư mục có `post.json`).

Trong mỗi thư mục:

| File | Nội dung |
| --- | --- |
| `meta.md` | thẻ (dưới), trạng thái cổng G1–G5 |
| `brief.md` | topic spine rút gọn + ID sổ claim |
| `script.md` | kịch bản (từ Phase 5) |
| `assets-log.md` | nguồn, giấy phép, công cụ AI (có thể trống) |
| `qc.md` | kết quả `nghichamofficial/.github/scripts/render/qc_media.py` (đường dẫn tính từ repository root) + checklist tay |

Thẻ cho Loại 3 (observational) của testing plan: `pillar`, `angle`, `kiểu kể`, `loại hook`, `module hình ảnh`, `độ dài`, `nền tảng`, `giờ đăng`, `cặp thử nghiệm` (nếu có), `số bản hook`.

## 6. Rủi ro

- **Nhân bản máy móc:** nếu cùng một topic spine sinh ra ba định dạng nhưng hook, nhịp, hình giống nhau → coi là lỗi (QC ở [06](../../../1-instructions/learnings/learnings.md)).
- **Lệch số liệu giữa định dạng:** mọi số lấy từ cùng dòng sổ claim; không sửa ở một định dạng mà không sửa các định dạng còn lại.
- **Đối thủ/nội dung giống:** theo dõi, nhưng quyết định "khác biệt" trong Phase 2 là *giả thuyết chưa kiểm chứng* (chưa tìm riêng từng chủ đề); không coi là khoảng trống đã chứng minh.
