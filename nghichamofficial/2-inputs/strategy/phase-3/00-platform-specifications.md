# Phase 3 · 00 · Thông số nền tảng · Nghĩ Chậm

Ngày truy cập tất cả nguồn: **07/12/2026** (riêng trang thumbnail YouTube: bản lưu truy xuất 06/12/2026 23:33 UTC, cùng các bản trong kết quả tìm kiếm 07/12/2026). Ưu tiên trang chính thức của nền tảng (help center, tài liệu API, trang creator).
**Cách đã xác minh:** nội dung đối chiếu với kết quả tìm kiếm ngày 07/12/2026 trên các trang chính thức; URL ghi nguyên văn từ kết quả; các trang **chưa được mở lại từng trang bằng trình duyệt**. Thông số **ứng dụng/sản phẩm** và **API** luôn ghi riêng; thông số API chỉ áp cho đường đăng tự động.
Trạng thái: **✔** trang chính thức, rõ ràng · **◐** chính thức nhưng cũ, mâu thuẫn với trang khác, hoặc chỉ áp cho API/quảng cáo · **✘** không xác minh được, **không dùng làm căn cứ**.
Thông số thay đổi nhanh: kiểm tra lại trước mỗi đợt sản xuất (cổng G0 và G3).

## 1. Video ngắn

| Nền tảng | Thông số | Giá trị | Nguồn | TT |
| --- | --- | --- | --- | --- |
| YouTube Shorts | Tỷ lệ, độ dài | Vuông hoặc dọc, **tối đa 3 phút** | https://support.google.com/youtube/answer/15424877?hl=en | ✔ |
| YouTube Shorts | Thumbnail Shorts | Tỷ lệ khuyến nghị 9:16 (2160×3840); chỉ đặt được trong YouTube Studio trên máy tính; tài khoản phải được xác minh | https://support.google.com/youtube/answer/72431?hl=en&rd=1 | ✔ |
| Instagram Reels | Tỷ lệ, tốc độ, độ phân giải | 1,91:1 đến 9:16; tối thiểu 30 FPS, tối thiểu 720 px; ảnh bìa khuyến nghị 420×654 (1:1,55) | https://help.instagram.com/1038071743007909 | ✔ |
| Instagram Reels | Độ dài | Tạo được video đến 3 phút (trang tính năng); trang trợ giúp khác ghi tổng clip đến 20 phút và Reels trên 3 phút không được đề xuất | https://about.instagram.com/features/reels · https://help.instagram.com/225190788256708 | ◐ (hai trang không khớp, một trang đã cũ) |
| Instagram Reels (API) | Đăng qua Graph API | 3 giây đến 15 phút; tối đa 300 MB; chiều ngang tối đa 1920 px; bitrate video VBR tối đa 25 Mbps; âm thanh 128 kbps; khuyến nghị 9:16 | https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media | ✔ (API) |
| Instagram | Nội dung gốc | Nên đăng nội dung gốc; tránh đăng lại reel đã có trên Instagram | https://creators.instagram.com/blog/instagram-recommendations-eligibility-tips-creators | ◐ (bài viết cũ) |
| Facebook Reels (API) | Đăng qua API | .mp4; 9:16; 1080×1920 khuyến nghị, tối thiểu 540×960; 24–60 fps; **3 đến 90 giây**; H.264/H.265; closed GOP 2–5 giây | https://developers.facebook.com/documentation/video-api/guides/reels-publishing | ✔ (API) |
| Facebook Reels (sản phẩm) | Độ dài | Tối thiểu 3 giây, **không giới hạn tối đa**; Meta thông báo mọi video sẽ đăng dưới dạng reel, không giới hạn độ dài hay định dạng | https://creators.facebook.com/tools/reels · https://about.fb.com/news/2025/06/making-it-easier-create-videos-facebook/ | ✔ (mâu thuẫn với giới hạn 90 giây của API) |
| TikTok | Độ dài trong ứng dụng | Quay tối đa 10 phút; **tải lên tối đa 60 phút** | https://support.tiktok.com/en/using-tiktok/creating-videos/camera-tools | ✔ |
| TikTok (API) | Định dạng, kích thước | MP4 (khuyến nghị), WebM, MOV; tối đa 4 GB; video gửi qua endpoint upload tối đa 10 phút | https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide | ✔ (API) |
| TikTok | Vùng an toàn giao diện, giới hạn caption, độ phân giải khuyến nghị cho bài hữu cơ | Không tìm được trang chính thức cho bài hữu cơ (kết quả chỉ là thông số quảng cáo) | — | ✘ |
| Cả 4 nền tảng | Chỉ số giữ chân 3 giây trong trang phân tích | Chưa kiểm tra | — | ✘ |

**Kết luận cho master video ngắn (đề xuất, thỏa mọi thông số ✔ ở trên):** MP4, H.264, yuv420p, **1080×1920**, 30 fps, AAC (≥128 kbps), **độ dài ≤ 90 giây** (giữ ≤ 45 giây theo thiết kế), có GOP đóng. Bản dựng NC01 hiện tại (1080×1920, 30 fps, h264, yuv420p, aac 44,1 kHz) **đã khớp** các thông số này; riêng âm thanh là rãnh im lặng (xem [04](../../../1-instructions/brand-guideline/brand-guideline.md)).
Giới hạn 90 giây lấy theo API Facebook vì quy trình đăng Facebook dùng GitHub Actions và Meta API; giới hạn của giao diện ứng dụng rộng hơn nhưng không áp cho đường đăng tự động (**chưa kiểm thử thực tế**).

## 2. Carousel

| Nền tảng | Thông số | Giá trị | Nguồn | TT |
| --- | --- | --- | --- | --- |
| Instagram (ứng dụng) | Số mục | Tối đa **20** ảnh và video trong một bài | https://help.instagram.com/269314186824048/ | ✔ |
| Instagram (ứng dụng, trang cũ) | Số mục | Tối đa 10 | https://help.instagram.com/125114757641244 | ◐ (trang cũ, mâu thuẫn) |
| Instagram (API) | Số mục | Carousel tối đa **10** ảnh/video | https://developers.facebook.com/documentation/instagram-platform/content-publishing | ◐ (tài liệu ghi cách đây hơn 600 ngày) |
| Instagram | Ảnh | Chiều rộng tối thiểu 1080 px; tỷ lệ 1,91:1 đến **3:4** (trang này) hoặc 1,91:1 đến **4:5** (trang cũ) | https://help.instagram.com/1631821640426723/ · https://help.instagram.com/125114757641244 | ◐ (hai trang không khớp) |
| Facebook | Carousel hữu cơ (bài nhiều ảnh) | Chỉ tìm thấy thông số **quảng cáo** (2–10 thẻ; 1:1, 4:5 hoặc 9:16); không có thông số cho bài đăng hữu cơ | https://www.facebook.com/business/help/1114358518575630 (quảng cáo) | ✘ cho bài hữu cơ |

**Kết luận cho carousel (đề xuất):** ảnh PNG/JPG **1080×1350 (4:5)**, **tối đa 10 slide** (thỏa cả giới hạn API và trang cũ; 4:5 nằm trong cả hai dải tỷ lệ). NC01 đã dùng 1080×1350, **chưa kiểm thử qua đường đăng tự động**. Facebook: giả định tạm là bài nhiều ảnh nhận cùng tập ảnh; **cần thử một bài trước khi tin**.

## 3. YouTube dài và thumbnail

| Thông số | Giá trị | Nguồn | TT |
| --- | --- | --- | --- |
| Thumbnail video: kích thước | 16:9; **3840×2160** khuyến nghị, tối thiểu rộng 640 px; JPG hoặc PNG | https://support.google.com/youtube/answer/72431 | ✔ |
| Thumbnail Shorts: kích thước | 9:16; **2160×3840** khuyến nghị, tối thiểu cao 640 px; chỉ thêm được trong YouTube Studio trên máy tính; tài khoản phải xác minh | https://support.google.com/youtube/answer/72431 | ✔ |
| Thumbnail video: **dung lượng tối đa** | **Các bản trang chính thức không thống nhất.** (a) Bản đọc 07/12/2026 qua WebFetch (bản lưu truy xuất 06/12/2026 23:33 UTC): video **50 MB** cả điện thoại lẫn máy tính; podcast 10 MB trên điện thoại; Shorts chỉ ghi 50 MB trên máy tính. (b) Bản `?hl=en&rd=1` trong kết quả tìm kiếm cùng ngày: điện thoại **2 MB** cho thumbnail video (10 MB podcast), máy tính 50 MB. (c) Bản `hl=en_ID` và bản Android trong kết quả tìm kiếm cũng ghi **2 MB** cho điện thoại; bản iPhone (`hl=en-BR`) ghi **50 MB** cho điện thoại | https://support.google.com/youtube/answer/72431 · https://support.google.com/youtube/answer/72431?hl=en&rd=1 · https://support.google.com/youtube/answer/72431?hl=en_ID · https://support.google.com/youtube/answer/72431?hl=en-BR&co=GENIE.Platform%3DiOS | ◐ (mâu thuẫn giữa các phiên bản; không kết luận chung 2 MB hay 50 MB) |
| Thumbnail video, **tiêu chuẩn nội bộ** của Nghĩ Chậm | Xuất **1920×1080 JPG dưới 2 MB** (nhỏ hơn mọi giới hạn nêu ở trên; đủ lớn hơn mức tối thiểu 640 px). **Đây là quy ước nội bộ, không phải giới hạn chính thức chung**; có thể nâng khi xác nhận được giới hạn thật trong YouTube Studio | — | quy ước nội bộ |
| Video dọc/vuông ≤ 3 phút | Được phân loại là Short; video dài ngang luôn là video thường | https://support.google.com/youtube/answer/15424877?hl=en | ✔ |
| Chương (timestamp), mid-roll, độ dài tối thiểu để chèn quảng cáo giữa video | Chưa kiểm tra trong phiên này | — | ✘ |

## 4. Chính sách ảnh hưởng thiết kế

| Chính sách | Nội dung | Nguồn | TT |
| --- | --- | --- | --- |
| YouTube: nội dung không xác thực | Từ 15/07/2025, nội dung sản xuất hàng loạt hoặc lặp lại không đủ điều kiện kiếm tiền; YouTube nói chào đón creator dùng AI để nâng cao cách kể chuyện | https://support.google.com/youtube/blog/356734251 · https://support.google.com/youtube/answer/1311392?hl=en | ✔ |
| YouTube: công bố AI | Bắt buộc công bố nội dung do AI tạo hoặc chỉnh sửa **trông chân thực**: người thật nói/làm điều chưa làm, sửa cảnh quay sự kiện/địa điểm thật, cảnh chân thực chưa từng xảy ra, nhạc là trọng tâm của video | https://support.google.com/youtube/answer/14328491?hl=en | ✔ |
| YouTube: giọng AI | Một câu trả lời cộng đồng (không phải trang chính sách) nói giọng AI/TTS được phép trong video kiếm tiền nếu nội dung gốc, có giá trị; giọng nhân bản của người thật kích hoạt quy tắc mạo danh | https://support.google.com/youtube/thread/398057983/is-using-ai-voice-allowed-on-youtube-videos?hl=en | ◐ (không phải tài liệu chính sách) |
| Meta: nội dung gốc | Facebook phạt việc đăng lại nội dung của người khác; chia sẻ nội dung của chính mình sang Page/hồ sơ khác của mình được phép (đã xác minh ở audit Phase 2, mục 5; **không mở lại trong phiên Phase 3**) | https://creators.facebook.com/blog/combating-unoriginal-content (URL ghi trong audit Phase 2) · [phase-2-final-audit.md](../phase-2-final-audit.md) | ✔ (Phase 2) |
| Instagram: nội dung gốc | Xem mục 1 | | ◐ |

## 5. Những thứ chưa xác minh (không được dùng như sự thật)

1. Vùng an toàn giao diện (thanh nút, caption) của TikTok, Reels, Shorts.
2. Giới hạn caption và tiêu đề từng nền tảng; giới hạn qua Buffer (YouTube, TikTok).
3. Chỉ số giữ chân 3 giây; lượt lưu hiển thị trên Facebook.
4. Carousel hữu cơ trên Facebook.
5. Điều khoản giấy phép nhạc và footage (xem mục Pending trong [07](07-phase-3-final-audit.md)).
6. Quy tắc mid-roll và chương của YouTube.

**Quy ước tạm cho vùng an toàn (không phải thông số nền tảng):** lề trái/phải 90 px, chừa 220 px trên và 420 px dưới của khung 1080×1920 cho chữ quan trọng; phải kiểm tra bằng bản xem thử trên tài khoản thật trước khi khóa (cổng G3).
