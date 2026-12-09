> **LỊCH SỬ (Phase 3, đã thay thế).** Quy tắc hiện hành chỉ nằm ở [production/learnings.md](../../production/learnings.md). Nếu khác nhau, theo learnings.md.

# Phase 3 · 04 · Visual Identity & Production System · Nghĩ Chậm

**Quy ước trạng thái trong tài liệu:**
- **[ĐÃ CÓ]** đã nằm trong `brand-guideline/` hoặc quyết định đã chốt.
- **[ĐỀ XUẤT]** mới do Phase 3 đưa ra, **Pending Owner Approval** (cổng G0). Không được áp dụng như đã duyệt.
- **[ĐÃ ĐO]** do Phase 3 tính hoặc kiểm tra ngày 07/12/2026 (độ tương phản WCAG, ký tự font, thông số ffprobe).

## 1. Cái đã có (không đổi)

[ĐÃ CÓ] (`brand-guideline/colors.md`): xanh chủ đạo `#00704A`, xanh rừng thẫm `#1E3932`, bạc hà `#D4E9E2`, kem `#F2F0EB`, vàng đồng `#CBA258`, trắng `#FFFFFF`. Montserrat: "nghĩ" SemiBold 600, "chậm" Light 300, viết thường. Logo: vòng tròn hở + chấm vàng. Slogan "Đọc chậm. Nghĩ sâu. Sống tốt." Handle `nghichamofficial`. Avatar 1024², cover Facebook 1640×624.

## 2. Mâu thuẫn cần chủ dự án quyết (G0)

| Mục | brand-guideline | NC01 (`build.py`) |
| --- | --- | --- |
| Kem | `#F2F0EB` | `#F6F1E7` |
| Vàng | `#CBA258` | `#D4A72C` |
| Xanh rừng thẫm, bạc hà | có | không dùng |

**Đề xuất:** coi `brand-guideline` là chuẩn, sửa NC01 theo. Lý do: là tài liệu thương hiệu đã duyệt; NC01 chưa đăng. **Pending Owner Approval.** Cho tới khi chốt, mọi tính toán ở dưới dùng bảng `brand-guideline`.

## 3. Màu [ĐỀ XUẤT] và độ tương phản [ĐÃ ĐO]

Tỷ lệ tương phản WCAG (chữ thường cần ≥ 4,5; chữ lớn ≥ 3):

| Cặp (chữ/nền) | Tỷ lệ | Dùng cho chữ? |
| --- | --- | --- |
| Rừng `#1E3932` / Kem | 10,93 | Có (chữ chính trên nền sáng) |
| Xanh `#00704A` / Kem | 5,40 | Có (nhấn, tiêu đề) |
| Trắng / Xanh `#00704A` | 6,15 | Có |
| Trắng / Rừng | 12,45 | Có |
| Bạc hà / Rừng | 9,82 | Có (chữ phụ trên nền tối) |
| Bạc hà / Xanh `#00704A` | 4,84 | Có, vừa đủ |
| **Vàng `#CBA258` / Rừng** | 5,25 | Có, **chỉ ≤ 3 từ** |
| **Vàng / Kem** | **2,08** | **Không** |
| **Vàng / Xanh `#00704A`** | **2,59** | **Không** |

**Hệ quả:** vàng **không dùng làm chữ** trên nền kem hoặc nền xanh `#00704A` (không đạt kể cả chữ lớn). NC01 hiện dùng chữ vàng lớn ("37×") trên nền xanh `#00704A`: bản `build.py` hiện tại lệch quy tắc này (tỷ lệ với màu NC01 là 2,74).

**Tỷ lệ diện tích khung [ĐỀ XUẤT]:** kem 55–60% · xanh rừng 20–25% · xanh chủ đạo 12–15% · bạc hà 3–5% (nét, đường) · **vàng ≤ 2%** (một chấm hoặc một gạch dưới mỗi cảnh).
**Ngữ nghĩa nền [ĐỀ XUẤT]:** kem = đời thường/vấn đề; rừng thẫm = cơ chế/nguồn; xanh chủ đạo = thương hiệu (ảnh bìa, mở/kết ngắn).

## 4. Chữ [ĐỀ XUẤT trừ khi ghi khác]

[ĐÃ ĐO] Font nhúng trong `build.py` là Montserrat bản biến thiên, **có đủ ký tự tiếng Việt dựng sẵn** (kiểm tra 07/12/2026, không thiếu glyph).

| Cấp | Cỡ trên khung 1080 px | Độ đậm | Dùng cho |
| --- | --- | --- | --- |
| Hiển thị | 160–190 | 800 | Một số hoặc một từ lớn mỗi cảnh |
| H1 | 110–128 | 700 | Câu chính |
| H2 | 78–92 | 700 | Câu phụ |
| H3 | 60–72 | 600 | Dòng giải thích ngắn |
| Thân | 42–52 | 400–500 | Giải thích, mục danh sách |
| Nhãn | 30–34, chữ hoa, giãn chữ | 600 | Nguồn, "Sự thật", "Quy tắc" |
| Phụ đề video | ~56–64 | 600 | Lời đọc, ≤ 2 dòng, ≤ ~36 ký tự mỗi dòng |

Dãn dòng ≥ 1,2 (dấu tiếng Việt chồng). Chữ thường cho thương hiệu, câu thường theo chính tả, không viết hoa toàn bộ trừ nhãn. Các cỡ lấy từ khoảng giá trị thực trong NC01; chưa kiểm thử đọc trên điện thoại.

## 5. Lưới bố cục [ĐỀ XUẤT]

- **Video 1080×1920:** lề trái/phải 90 px; **chừa 220 px trên, 420 px dưới** cho chữ quan trọng (quy ước tạm, xem [00](00-platform-specifications.md) mục 5; kiểm bằng xem thử trên tài khoản thật ở G3).
- **Carousel 1080×1350:** lề 90 px, chân 70 px (số trang, handle).
- **Thumbnail 1920×1080:** vùng chữ trong 80% giữa; thumbnail Shorts/ảnh bìa dọc: ghi theo thông số ở [00](00-platform-specifications.md); nội dung quan trọng nằm trong 80% giữa (chưa xác minh cách Instagram cắt lưới trang cá nhân).

## 6. Logo và chấm vàng

- **Logo [ĐỀ XUẤT]:** không xuất hiện trong 3 giây đầu video; chỉ ở màn kết (≤ 1,5 giây) và ảnh bìa/avatar. **Không đặt watermark thường trực trong master** (master dùng lại trên nhiều nền tảng). Vùng trống quanh logo ≥ nửa đường kính vòng.
- **Chấm vàng [ĐỀ XUẤT]:** một lần mỗi cảnh/mỗi chương; xuất hiện ở **khoảnh khắc lật niềm tin** (hoặc "người xem thấy mình"); dạng chấm tròn hoặc gạch dưới ngắn, **không dùng làm bullet danh sách**, không trang trí. Trong carousel: chấm vàng đánh dấu một mục quan trọng nhất hoặc ô trọng tâm của sơ đồ.
- Đây là mở rộng từ chấm vàng của logo ("khoảnh khắc hiểu ra") nên cần chủ dự án xác nhận ý nghĩa dùng này.

## 7. Ngôn ngữ chuyển động

**Thực trạng [ĐÃ ĐO]:** `build.py` chụp mỗi cảnh thành **ảnh tĩnh** rồi ghép bằng `ffmpeg concat` với thời lượng cố định; **không có chuyển động, không chuyển cảnh, rãnh âm thanh là `anullsrc` im lặng**; phụ đề vẽ trong ảnh. Vậy "ngôn ngữ chuyển động" **chưa tồn tại trong quy trình** và mọi mô tả dưới đây là **[ĐỀ XUẤT]**, chưa kiểm thử.

Nguyên tắc: vào chậm, dừng rõ, một thứ chuyển động mỗi lúc; không rung, không nháy, không hiệu ứng chói.

| Thành phần | Quy tắc | Cách làm ứng viên (`ffmpeg` có các bộ lọc `xfade`, `zoompan`, `drawtext`, `subtitles` [ĐÃ ĐO]; ngày 07/12/2026 đã chạy thử kỹ thuật `xfade`: hai khung → video 3,53 giây, và `zoompan`: một khung → 60 khung 1080×1920; **chưa xem chất lượng chuyển động, chưa dùng trong quy trình**; `drawtext`/`subtitles` chưa chạy) |
| --- | --- | --- |
| Chữ vào | mờ dần + trượt 24–40 px, 400–500 ms | Dựng 2–3 khung trung gian rồi `xfade` |
| Đẩy chậm | zoom nhẹ ≤ 5% trong cảnh | `zoompan` |
| Chuyển cảnh | cắt thẳng hoặc mờ 250 ms | `xfade` |
| Chấm vàng | xuất hiện 300 ms rồi giữ | Chồng lớp ở khung riêng |
| Thẻ tạm dừng (kiểu "Thí nghiệm 2 phút") | một thẻ **tĩnh** "2 phút", không đếm ngược trong video | Một khung tĩnh 3–4 giây |

Phương án nặng hơn (chụp từng khung từ HTML động bằng Playwright) chậm và chưa thử: chỉ cân nhắc nếu `xfade`/`zoompan` không đủ. **Bản thử đầu tiên (S2) phải kiểm xem cách nào cho kết quả chấp nhận được và đo thời gian dựng.**

## 8. Minh họa, footage, infographic, tài sản AI

- **Minh họa [ĐỀ XUẤT]:** nét đơn giản hai màu (rừng + xanh chủ đạo, một chấm vàng), cảnh Việt Nam đời thường (phòng trọ, bàn học, quán cà phê, xe máy, nhóm chat). Thư viện **12 "mảnh cảnh"** dùng lại và ghép khác nhau (để đa dạng mà không tốn công vẽ mới mỗi lần). Không dùng giao diện app có thật (nhãn hiệu); dùng giao diện giả.
- **Ẩn dụ hình ảnh [ĐỀ XUẤT]** (do Nghĩ Chậm tạo, không mượn của sách): ma sát = bậc cửa; quy tắc 2 phút = cánh cửa nhỏ; môi trường = căn phòng cắt lớp; vòng lặp = vòng tròn có chấm vàng chạy; đường cong thói quen = đường mờ có biên độ rộng.
- **Infographic: 5 khuôn [ĐỀ XUẤT]:** vòng lặp · thang bậc · đường cong · ma trận 2×2 · checklist. Khuôn vòng lặp khi dùng cho vòng thói quen phải theo quy tắc ghi nguồn ở [01](01-short-form-playbook.md) mục 1 (nguyên tắc 6: Duhigg 3 bước, Clear 4 giai đoạn). Mọi con số trong khuôn có ID sổ claim; số ◐/✘ không đưa vào khuôn.
- **Footage:** mặc định **không dùng** trong bản thử; thêm chỉ khi có nguồn đã đọc điều khoản và đã ghi giấy phép vào nhật ký (mục 10). Không dùng ảnh/footage người thật làm "nhân chứng".
- **Tài sản AI:** (a) chỉ dùng phong cách minh họa **phi chân thực**; (b) **không** tạo cảnh/người trông chân thực; (c) **không** nhân bản giọng người thật; (d) nếu vi phạm (a)-(c) hoặc nghi ngờ, **công bố AI khi tải lên YouTube** ([00](00-platform-specifications.md): bắt buộc cho nội dung chân thực); (e) ghi công cụ và ngày tạo trong nhật ký tài sản. Công cụ tạo ảnh/giọng: Pending, chưa chọn.
- **Âm thanh:** bộ âm chuyển cảnh/nhấn tự tạo (không nhạc); nhạc nền chỉ khi có nguồn đã duyệt. Mức âm lượng giọng: chuẩn hóa một mức duy nhất (giá trị cụ thể chốt ở G3).

## 9. Thumbnail, ảnh bìa, template

- **Ba khuôn [ĐỀ XUẤT]:** (1) chữ lớn một ý trên nền kem, một chấm vàng; (2) minh họa + chữ; (3) sơ đồ + nhãn. ≤ 6 từ; trung thực với nội dung; cùng lưới, đổi hình.
- **Template:** thư mục `templates/` (chưa tạo) gồm các module HTML của `build.py` tách theo loại cảnh (hook, lật, nguồn, việc làm, khép) và loại slide; mỗi module có số phiên bản; đổi module = ghi vào nhật ký.
- Bản `build.py` hiện đã **nhúng font vào mã (≈1 MB)**: khi tách module cần tách font ra file riêng để mã đọc được.

## 10. Chống lặp lại (kênh faceless)

**Cố định (nhận diện):** bảng màu, Montserrat, cấp chữ, vị trí phụ đề, chấm vàng, giọng, ngôn ngữ chuyển động, khuôn thumbnail.
**Linh hoạt (đa dạng):** kiểu kể, module cảnh, ẩn dụ, nhịp, bối cảnh, cách kết, tỷ lệ nền sáng/tối, mảnh minh họa.
**Ngân sách khác biệt:** mỗi nội dung đổi ≥ 3 trong 7 trục của [01](01-short-form-playbook.md) mục 6; nhật ký tài sản ghi mảnh minh họa đã dùng ở 3 nội dung gần nhất để tránh cùng một bộ cảnh.

**Nhật ký tài sản/giấy phép [ĐỀ XUẤT]:** file `assets-log.md` mỗi nội dung: tên tài sản · nguồn · giấy phép · ngày kiểm điều khoản · công cụ AI (nếu có). Trống = không dùng tài sản ngoài.
