# Phase 3 · Format Strategy Outline · Nghĩ Chậm

> **Cập nhật 07/12/2026:** outline này đã được triển khai thành bộ tài liệu [phase-3/](phase-3/07-phase-3-final-audit.md) (chờ chủ dự án review). Giữ lại làm lịch sử.


**Đây là outline để chuẩn bị Phase 3, chưa phải playbook hoàn chỉnh.** Chưa có script, lịch đăng hay sản xuất. Mọi đề xuất bên dưới là **đề xuất chờ duyệt**; các thông số nền tảng đánh dấu *cần xác minh* sẽ được kiểm tra khi viết playbook, vì thay đổi nhanh. Đầu vào: [atomic-habits-campaign.md](atomic-habits-campaign.md), [phase-2-final-audit.md](phase-2-final-audit.md), [priority-content-concepts.md](priority-content-concepts.md), [content-testing-plan.md](content-testing-plan.md).

## Nguyên tắc xuyên suốt (rút ra từ audit)

1. **Vấn đề là hook, sách là nguồn.** Tên sách xuất hiện ở giữa như nguồn uy tín; hook không dựa vào việc đọc sách, không dùng "37 lần".
2. **Nhận diện nhất quán, thực thi đa dạng.** YouTube coi nội dung sản xuất hàng loạt theo cùng một mẫu, ít thay đổi giữa các video, là không đủ điều kiện kiếm tiền ([chính sách](https://support.google.com/youtube/answer/1311392?hl=en)). Hệ thống phải giữ bản sắc nhưng mỗi nội dung có cấu trúc, hình ảnh và lập luận riêng.
3. **Mọi claim đi qua sổ claim** ([phase-2-final-audit.md](phase-2-final-audit.md), mục 2.2c). Phân tách ba lớp trong nội dung: Clear nói gì, nghiên cứu nói gì, Nghĩ Chậm diễn giải gì.
4. **Mỗi định dạng có giá trị độc lập.** Carousel không phải ảnh chụp từ video; short của video dài phải tự đứng được.
5. **Chi phí thấp.** Dùng lại quy trình đã có: dựng bằng HTML → ảnh/video (build.py của NC01), đăng Facebook và Instagram qua GitHub Actions, YouTube và TikTok qua Buffer. Việc cơ học dùng mô hình nhẹ.
6. **Phase 3 không đóng khung hook và cấu trúc thành công thức duy nhất.** Chia theo kiểu kể, không áp một công thức cho mọi video.

---

## A. Short-form Video Playbook

### A1. Vai trò
Kéo người xem mới và làm phòng thử nghiệm angle. Mỗi short = một tình huống, một cơ chế, một việc làm ngay. Short thắng ở ngày 14 và 30 mới được mở rộng thành carousel hoặc video dài.

### A2. Khác biệt theo nền tảng (cần xác minh trong Phase 3)

| | TikTok | Instagram Reels | Facebook Reels | YouTube Shorts |
| --- | --- | --- | --- | --- |
| Vai trò đề xuất | Master cho mọi nền tảng | **Tùy chọn** (quyết định hiện tại: Instagram dùng carousel) | Dùng lại master TikTok, xuất sạch watermark | Master thứ hai, có tiêu đề |
| Khám phá | Đề xuất (giả thuyết) | Đề xuất | Đề xuất | Đề xuất, có tìm kiếm (giả thuyết) |
| Chữ đầu tiên | Dòng đầu caption | Caption + ảnh bìa | Caption | **Title** (đã có sẵn trong mọi đề xuất) |
| CTA phù hợp | Bình luận | Lưu, bình luận | Bình luận, chia sẻ | Bình luận, xem video tiếp |
| Thông số cần kiểm tra | Độ dài tối đa, vùng an toàn UI, giới hạn caption | Độ dài tối đa Reels, tỷ lệ ảnh bìa | Độ dài tối đa, định dạng | Độ dài tối đa, yêu cầu tiêu đề, cách tính view |

Khán giả mỗi nền tảng khác nhau ở hành vi xem: **giả thuyết**, chưa có dữ liệu; sẽ đọc từ [content-testing-plan.md](content-testing-plan.md).

### A3. Cấu trúc nền
Flow đã chốt (Vấn đề quen thuộc → Lật niềm tin → Cơ chế từ sách → Một việc làm ngay → Câu hỏi cam kết, khung 0–3 / 3–6 / 6–20 / 20–35 / 35–45 giây) làm **khung mặc định**, không phải bắt buộc. Mỗi kiểu kể dưới đây điều chỉnh khung này.

### A4. Hệ thống kiểu kể đề xuất (7 kiểu)

| Kiểu | Khi dùng | Mẫu hook | Hình thức | Pillar hợp | Rủi ro |
| --- | --- | --- | --- | --- | --- |
| Problem–Solution | Nỗi đau rõ, có giải pháp ngắn | Gọi đúng tình huống | Cảnh → cơ chế → việc làm | P1, P3 | Thành lời khuyên chung |
| Reframe (lật niềm tin) | Có niềm tin phổ biến cần đổi | Phủ định ("bạn không…") | Câu phủ định → lý do → việc làm | P1, P3 | Quá tay, tuyệt đối hóa |
| Myth check | Có con số hoặc câu nói sai phổ biến | "X? Nghiên cứu nói khác" | Hiện nguồn, hai bước phân biệt đúng và sai | P3, P5 | Phải đi đúng sổ claim |
| Giải thích hành vi | Muốn tháo một cơ chế | Câu hỏi về khoảnh khắc | Cảnh quen thuộc → từng bước vòng lặp | P2 | Đơn giản hóa thần kinh học |
| Thí nghiệm 2 phút | Công cụ làm ngay được | "Thử ngay…" | Làm cùng người xem, đồng hồ trên màn hình | P1, P2 | Hứa kết quả |
| Vi mô truyện (vignette) | Cần cảm xúc | Một câu mở truyện | Nhân vật hư cấu **ghi rõ hư cấu** | P4 | Giống tâm sự giả |
| Review công bằng | Góc phản biện | "Đúng ở đâu, sai ở đâu" | Ba ý: đúng, giới hạn, dùng sao cho đúng | P5 | Thành chê sách |

"Book Insight" **không** là kiểu kể riêng: là thành phần "nguồn" trong mọi kiểu, để tránh kênh tóm tắt sách. Gán kiểu cho từng concept trong [priority-content-concepts.md](priority-content-concepts.md) là gợi ý; Phase 3 chốt.

### A5. Hook và mở đầu
- Hook 0–3 giây: lời đọc và chữ trên màn hình trùng nhau; không chào, không logo, không tên sách.
- Thư viện kiểu hook: phủ định niềm tin, cảnh/câu hỏi, con số bị hiểu sai (có nguồn), thách thức nhỏ. Tiêu chí kiểm tra: hook phải đúng với thân video (không mồi nhử).
- Mở vòng lặp ở giây 3–6 và nối câu cuối với hook để người xem lặp lại.

### A6. Kể chuyện hình ảnh, nhịp, giữ chân
- Một ý mỗi video; đổi cảnh khoảng 2 giây là điểm xuất phát, điều chỉnh theo kiểu kể.
- Dùng cảnh gần gũi người Việt (phòng trọ, bàn học, điện thoại, nhóm chat); **không dùng giao diện app có thật** (rủi ro nhãn hiệu); dùng giao diện giả.
- Mỗi kiểu kể có nhịp riêng; chốt trong playbook bằng một "beat sheet" cho mỗi kiểu.

### A7. Giọng đọc, phụ đề, âm thanh, CTA
- **Giọng đọc:** nữ, khoảng 28–32 tuổi (đã chọn), khác kênh Câu chuyện Kinh doanh. Cần chốt: giọng vùng miền, công cụ tạo giọng (xem Quyết định cần xác nhận).
- **Phụ đề và chữ:** Montserrat; tối đa 2 dòng; tô sáng từ khóa bằng màu nhấn; tránh vùng giao diện nền tảng (*cần xác minh vùng an toàn*).
- **Âm thanh:** nền nhẹ + một bộ âm chuyển cảnh cố định; chỉ dùng nhạc có giấy phép dùng cho kênh bật quảng cáo (*cần xác minh nguồn*).
- **CTA:** một lời kêu gọi mỗi video, gắn nội dung (ví dụ "viết thói quen 2 phút của bạn"), không dùng chuỗi "like, share, subscribe".

### A8. Thời lượng
Master 30–45 giây chạy được trên cả bốn nền tảng; điều chỉnh độ dài theo nền tảng chỉ khi có dữ liệu. *Cần xác minh giới hạn độ dài hiện hành của từng nền tảng*; thiết kế không phụ thuộc vào giới hạn đó.

---

## B. Carousel Playbook (Facebook và Instagram)

- **Vai trò:** được lưu và chia sẻ; công cụ dùng lại được. Mục tiêu đo: save (xem độ nhạy trong testing plan).
- **Giá trị độc lập (quy tắc cứng):** người xem làm được việc gì đó chỉ từ carousel. Không ghép ảnh chụp video.
- **Ba kiểu slide:** (1) Công cụ/checklist, (2) Khung/sơ đồ (vòng lặp, thang, đường cong), (3) Kể chuyện qua chuỗi slide. Mỗi concept chọn một kiểu.
- **Khung 7–8 slide** (đã có ở file campaign) làm điểm xuất phát; slide 6 là slide "chụp màn hình" có thể dùng độc lập.
- **Thứ bậc hình ảnh và chữ:** một ý mỗi slide; cỡ chữ ba cấp; slide 1 là hook đọc được ở kích thước nhỏ; chữ ký (@nghichamofficial) ở chân slide checklist.
- **Infographic và sơ đồ:** bộ khuôn cố định (vòng lặp, thang bậc, đường cong, ma trận 2×2, checklist). Mọi sơ đồ có số liệu phải qua sổ claim.
- **CTA:** "Lưu lại" + một câu hỏi bình luận cụ thể.
- **Cần xác minh:** số slide tối đa, tỷ lệ khung hình hiện hành của Instagram và Facebook, hành vi vuốt của Facebook, lượt lưu có hiển thị trên Facebook không.
- **Kiểm tra giá trị độc lập:** carousel phải đứng được nếu người xem chưa từng xem short cùng chủ đề.

## C. YouTube Long-form Playbook

- **Vai trò:** chiều sâu, niềm tin, tìm kiếm và đề xuất; nền tảng chính của mô hình quảng cáo dài hạn. Chỉ làm sau cổng ngày 14.
- **Cấu trúc:** cold open (≤45 giây) → lời hứa + mục lục dạng câu hỏi → chương theo **vấn đề** (không theo chương sách) → móc giữa video (40–50%) → chương "khi nào lời khuyên này sai" → kế hoạch hành động + CTA.
- **Cold open:** mỗi video dài dùng thiết bị mở khác nhau (dòng thời gian ngôi "bạn", một buổi tối, ba con số); không lặp một công thức.
- **Open loops:** nêu 2–3 câu hỏi sớm, mỗi câu được trả lời ở đúng chương, đóng lại rõ ràng.
- **Giữ chân và nhịp:** ngắt nhịp thị giác theo đoạn; chương có tiêu đề đánh dấu thời gian. Số liệu cụ thể (khoảng cách ngắt) chốt sau khi xem dữ liệu video đầu tiên.
- **Kết hợp nguồn:** mỗi lập luận đi theo bốn lớp: sách nói gì → bằng chứng nói gì → chỗ nào không đúng → dùng thế nào ở đời sống Việt Nam.
- **Chiều sâu và góc nhìn riêng:** mỗi video có ít nhất một khung hoặc công cụ do Nghĩ Chậm tạo (ghi rõ là của kênh) và ít nhất một chỗ **giới hạn hoặc không đồng ý** với lời khuyên phổ biến.
- **Tránh thành video đọc tóm tắt sách:** chương theo vấn đề; không đi theo thứ tự chương sách; không đọc lại câu chữ; kiểm tra "người xem làm được gì sau video mà sách không nói thẳng".
- **Tiêu đề và thumbnail:** trung thực, không hứa quá nội dung; mẫu thumbnail cố định về lưới nhưng đổi hình.
- **Rủi ro chính sách:** xem nguyên tắc 2; kiểm tra giữ tính mới trước khi đăng.

---

## D. Visual Identity & Production System

Đã có: logo vòng, Montserrat chữ thường "nghĩ chậm", xanh #00704A, chấm vàng, bio "Đọc chậm. Nghĩ sâu. Sống tốt.", NC01 dùng nền kem #F6F1E7 và vàng #D4A72C. Phần sau **đề xuất hướng phong cách**, chưa khóa.

### D1. Art direction đề xuất: "giấy kem, mực xanh, một chấm vàng"
Phong cách biên tập tĩnh, chậm, có chủ ý. Nền kem như trang giấy, mực xanh lá làm điểm neo, **chấm vàng là dấu ấn riêng**: xuất hiện đúng lúc "lật niềm tin" của mỗi nội dung (lúc người xem dừng lại nghĩ), giống chấm vàng trong logo.

### D2. Bảng nhất quán và linh hoạt

| Bắt buộc nhất quán (tạo nhận diện) | Linh hoạt theo nội dung |
| --- | --- |
| Bảng màu (xanh, kem, vàng) và quy tắc dùng vàng | Cảnh, nhân vật minh họa, bối cảnh |
| Montserrat, hệ cỡ chữ, vị trí phụ đề | Bố cục từng cảnh, thứ tự chương |
| Chấm vàng làm điểm nhấn ở khoảnh khắc lật ý | Kiểu kể, độ dài, nhịp |
| Ngôn ngữ chuyển động (chậm vào, dừng rõ) | Số lượng cảnh, cảnh quay thực hay minh họa |
| Giọng đọc, bộ âm chuyển cảnh | Nhạc nền (trong danh sách có giấy phép) |
| Khuôn thumbnail/ảnh bìa | Hình và chữ cụ thể |

### D3. Các lớp hình ảnh
- **Chuyển động (motion language):** vào chậm, dừng rõ, một thứ chuyển động mỗi lúc; không rung, không hiệu ứng chói.
- **Minh họa:** nét đơn giản hai màu, cảnh đời thường Việt Nam (phòng trọ, bàn học, quán cà phê, xe máy). Nếu dùng ảnh do AI tạo, phải theo cùng bảng phong cách và tuân thủ quy định gắn nhãn nội dung AI của từng nền tảng (*cần xác minh*).
- **Cảnh quay điện ảnh:** dùng hạn chế ở khoảnh khắc nhấn; chỉnh màu theo bảng màu; chỉ dùng nguồn có giấy phép phù hợp kênh bật quảng cáo (*cần xác minh*); ưu tiên bối cảnh Việt.
- **Motion graphics và infographic:** làm bằng HTML trong quy trình hiện có (chi phí thấp); 5 khuôn: vòng lặp, thang bậc, đường cong, 2×2, checklist.
- **Ẩn dụ hình ảnh** (đề xuất, mỗi ẩn dụ do Nghĩ Chậm tự tạo, không mượn ẩn dụ của sách): ma sát = bậc cửa; quy tắc 2 phút = cánh cửa nhỏ; môi trường = căn phòng cắt lớp; vòng lặp = vòng tròn có chấm vàng chạy; đường cong thói quen = đường mờ có biên độ rộng.
- **Giọng đọc:** nữ 28–32 (đã chọn); chốt vùng miền, nhịp và công cụ.
- **Âm thanh:** nền nhẹ, bộ âm chuyển cảnh cố định, không dùng nhạc xu hướng khi chưa rõ giấy phép.
- **Phụ đề:** một kiểu duy nhất, từ khóa tô vàng hoặc xanh, tối đa 2 dòng.
- **Thumbnail và ảnh bìa:** ba khuôn (chữ lớn một ý, minh họa + chữ, sơ đồ); tối đa vài từ; trung thực.
- **Thư viện template và asset:** thư mục `brand-guideline/` và `templates/` trong repo; mỗi template có phiên bản; các module của build.py tách theo cảnh.

### D4. Rủi ro kênh faceless
Mọi video cùng một khuôn sẽ bị coi là "mẫu" (xem nguyên tắc 2). Giảm rủi ro: đổi cấu trúc kể giữa các nội dung, minh họa theo chủ đề riêng, luôn có phần bình luận và góc nhìn của Nghĩ Chậm.

---

## E. Repurposing System

### E1. Bộ khung chủ đề ("topic spine")
Một trang cho mỗi chủ đề: vấn đề người xem, cơ chế, việc làm ngay, nguồn (sổ claim), ví dụ Việt, ẩn dụ hình ảnh. Mọi định dạng sinh ra từ trang này, không sinh từ nhau.

### E2. Tái dùng và viết lại

| Tái dùng | Viết lại |
| --- | --- |
| Nghiên cứu, sổ claim, nguồn | Hook và lời hứa |
| Cơ chế, ẩn dụ hình ảnh, ví dụ | Nhịp, độ dài, cấu trúc |
| Số liệu đã kiểm chứng | Caption, tiêu đề, ảnh bìa |
| Tài sản hình ảnh theo bảng phong cách | CTA |

### E3. Quy tắc
- **Short → carousel:** chỉ lấy cơ chế và công cụ, tác giả lại thành checklist hoặc mẫu; không ghép ảnh từ video.
- **Video dài → short:** mỗi short lấy một "lối vào" riêng, có hook riêng và vòng cung trọn vẹn; không cắt clip.
- **Short → video dài:** chỉ mở rộng angle đã qua cổng ngày 14 và 30.
- **Đăng lại máy móc:** không đăng cùng phút; không dùng bản có watermark của nền tảng khác; đổi caption và tiêu đề theo nền tảng. Meta cho phép chia sẻ nội dung gốc của chính mình lên các Page và trang của mình ([Meta](https://creators.facebook.com/blog/combating-unoriginal-content)); mục tiêu của quy tắc là giữ chất lượng, không phải tránh vi phạm.
- **Quyết định hiện tại:** Facebook Reels dùng lại master TikTok.

## F. Production Workflow

| # | Bước | Đầu ra | Cổng duyệt |
| --- | --- | --- | --- |
| 1 | Research | Sổ claim cập nhật cho chủ đề | |
| 2 | Chọn angle | Angle từ danh sách đã duyệt, còn đủ điều kiện (cổng kiểm tra Phase 2) | **G1: Concept** (angle, tiêu đề, hook 0–3 giây) |
| 3 | Content brief | Trang topic spine | |
| 4 | Script | Kịch bản + dòng sổ claim cho mọi tuyên bố | **G2: Script** |
| 5 | Storyboard | Bảng cảnh, ẩn dụ hình ảnh | |
| 6 | Asset | Hình/cảnh từ thư viện hoặc tạo mới | |
| 7 | Voice-over | Bản giọng mẫu rồi bản chính | **G3: Giọng + storyboard** (một lần trước khi làm hàng loạt) |
| 8 | Dựng | Bản dựng | **G4: Bản thử** |
| 9 | QC | Danh sách kiểm: hook ≤3 giây khớp thân, mọi claim có nguồn, hedge đủ, nhãn AI, giấy phép nhạc, phụ đề đúng, thumbnail trung thực, có biến đổi so với video trước | |
| 10 | Đăng | Chỉ sau khi bạn duyệt, tạo `post.json` (quy trình hiện có) | **G5: Duyệt đăng** |
| 11 | Review hiệu suất | Ghi số ở mốc 24 giờ, 7 ngày, đối chiếu testing plan | Mốc ngày 3, 7, 14, 21, 30 |

**G0: Duyệt phong cách** (một lần): bảng màu, giọng, khuôn, ngôn ngữ chuyển động; trước G0 không làm hàng loạt.
**Quy tắc bản thử trước:** làm đúng **một bản thử cho mỗi định dạng** (một short, một carousel, một video dài) và duyệt trước khi làm hàng loạt.

---

## Quyết định cần bạn xác nhận

1. **Các thay đổi của final audit:** duyệt hay chỉnh (điểm hạ, hook sửa, A29 xuống reserve, thêm T1/T2).
2. **H1b:** có chạy nhánh hook có tên sách làm thử nghiệm không, hay coi "problem-first" là giả định thương hiệu chưa kiểm chứng?
3. **Instagram Reels:** có làm không, hay giữ Instagram chỉ carousel?
4. **Giọng đọc:** công cụ tạo giọng (sandbox hiện không có TTS) và giọng vùng miền cho giọng nữ 28–32.
5. **Hướng art direction "giấy kem, mực xanh, một chấm vàng"** ở mục D1: duyệt hay đổi hướng?
6. **Nhạc và cảnh quay:** nguồn có giấy phép dùng cho kênh bật quảng cáo bạn muốn dùng.
7. **Thứ tự bản thử:** bản thử nào làm trước (đề xuất S2/Video #01, vì đã có sẵn bản dựng).

## Phase 3 sẽ giao gì sau khi bạn duyệt

Ba playbook hoàn chỉnh (short, carousel, long-form) có beat sheet theo kiểu kể; hệ thống nhận diện trực quan có khuôn; quy trình tái sử dụng; quy trình sản xuất có cổng duyệt; đã xác minh thông số nền tảng. Phase 3 không gồm lịch đăng (Phase 4) và không sản xuất (Phase 5).
