# Phase 2 Final Audit · Atomic Habits / Nghĩ Chậm

> **Ghi chú 09/12/2026:** đã bỏ cổng G0 (brand guideline là chuẩn, quy trình còn G1–G5), bỏ A/B testing và các giả thuyết H1a/H1b/H2–H6 (không còn kế hoạch thử nghiệm; hai file testing plan đã xóa), và đổi nhãn T1/T2 thành S6/S7. Phần dưới là hồ sơ lịch sử của giai đoạn lập kế hoạch: các nhắc tới G0, H… chỉ còn giá trị tham khảo. Quy tắc đang dùng nằm ở `1-instructions/`.

Ngày audit: 07/12/2026. Phạm vi: toàn bộ 7 file chiến lược đã đọc đầy đủ. Không nghiên cứu lại Phase 1. Có đối chiếu thêm nguồn gốc cho các claim khoa học (mục 2.2c) và hai chính sách nền tảng ảnh hưởng tới Phase 3 (mục 5).

## Tóm tắt

| Hạng mục | Kết luận |
| --- | --- |
| Testing plan | **Sửa nhiều.** Không giả thuyết nào là A/B có đối chứng như đã gọi; 2 giả thuyết tự mâu thuẫn; cỡ mẫu 30 ngày quá nhỏ cho chỉ số share/save/comment. Đã thiết kế lại |
| Angle và concept | Giữ chiến lược. Sửa tiêu đề/hook hứa quá mức (A03, A10, A14, A18, A24, A25, L2, L3, C2, C3), thêm giới hạn nguồn (A04, A13, A17, A18, A31), đánh dấu 5 cụm trùng lặp |
| Pillar | Giữ 5 pillar. Chuyển 3 angle sai pillar (A05, A15, A25). Làm rõ pillar khác kiểu kể |
| Chấm điểm | **Hiệu chỉnh 13 angle** vì điểm reach và khác biệt vượt trần của chính rubric. Tier 1: 9 → 8; A17 rời Tier 1 |
| Concept ưu tiên | Thay A29 bằng A14; thêm 2 short thử (S6, S7) để P4 và P5 có dữ liệu; thêm "việc làm ngay" riêng cho từng short |
| Chưa chắc chắn | Điểm reach/engagement là dự đoán; chỉ số giữ chân từng nền tảng chưa xác minh; chưa tìm riêng từng chủ đề trong video tiếng Việt; một số số liệu nghiên cứu chưa đối chiếu bài gốc |

---

## 2.1 Audit Content Testing Plan

### Phát hiện chung (ảnh hưởng cả 6 giả thuyết)

1. **Cỡ mẫu.** 30 ngày đầu chỉ có khoảng 7 short và 3 carousel. Tính độ nhạy (bảng ở content-testing-plan.md (đã bỏ)): chỉ số giữ chân cần khoảng 500 view mỗi bản để đọc chênh lệch ≥9 điểm %; chỉ số hiếm như share chỉ đọc được khi chênh gấp đôi và mỗi bản có ≥20 sự kiện. Ở bản trước, "vài trăm view" quá thấp cho chỉ số hiếm. Hệ quả: các thử nghiệm cho **hướng**, không cho kết luận.
2. **Tên gọi.** Bản cũ gọi tất cả là thử nghiệm A/B hoặc "đối chứng". Không bài nào là đối chứng ngẫu nhiên; đã phân thành Loại 1 (A/B một biến, có bù nhiễu), Loại 2 (so sánh concept), Loại 3 (quan sát).
3. **Đăng hai bản của cùng video trên cùng nền tảng** (bản cũ H1) gây nhiễu: người xem đã thấy bản đầu, thuật toán có thể giảm phân phối bản trùng. Chưa có nguồn xác nhận mức ảnh hưởng. Đã thay bằng thiết kế **hoán đổi nền tảng**, không đăng trùng trên cùng nền tảng.

### Từng giả thuyết

| # | Rõ và kiểm chứng được? | Biến độc lập | Chỉ đổi một biến? | Nhiễu | Chỉ số | Kết luận | Quyết định |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | Rõ | Hook | **Gần đúng**: chỉ đổi hook nhưng đăng nối tiếp cùng nền tảng | Thứ tự, người xem đã thấy, bản trùng | Giữ chân 3 giây: phù hợp, nhưng chưa xác minh nền tảng nào hiển thị | Hướng, nếu lặp lại | **Thiết kế lại** thành H1a (phủ định so với cảnh, hoán đổi nền tảng). Nhánh "có tên sách" tách thành H1b tùy chọn |
| H2 | Rõ | Kiểu nội dung | **Không**: S4 và S1 khác chủ đề, hook, tiêu đề, độ khó | Tất cả | Share/1.000: hiếm, nhiễu | Chỉ xếp hạng 2 concept | **Chuyển thành quan sát** (gắn thẻ, đọc khi ≥3 bài mỗi kiểu) |
| H3 | Mâu thuẫn | Ghi "slide 6 có/không" nhưng so hai carousel khác chủ đề | **Không** | Chủ đề, tệp người xem | Save/reach: hiếm | Chỉ so concept | **Sửa**: mặc định so concept; thêm bản hoán đổi nếu còn công sức |
| H4 | Rõ | "Pillar" | **Không** (một bài so với trung bình nhiều bài) | Chủ đề, hook | Share, comment | Chỉ "có thu hút không" | **Giữ ở Loại 2**, thêm bài thứ hai và đọc nội dung bình luận. Bản cũ dùng A31 nhưng A31 không nằm trong S1–S5 → thêm S6 |
| H5 | Rõ | "Pillar" | **Không** (S3 và S1 khác hook, tiêu đề) | Hook, tiêu đề | Reach | Không | **Bỏ khỏi giả thuyết**, chuyển quan sát |
| H6 | Rõ | CTA | **Không**: biến CTA trùng hoàn toàn với biến nền tảng | Nền tảng | Tổng comment: nhiễu | Không | **Sửa**: hoán đổi nền tảng, đo bình luận làm theo CTA |

### Điều không thể kết luận từ thiết kế mới

- Không kết luận hook X "gây ra" retention cao hơn; chỉ hướng, trong điều kiện này.
- Không suy ra nhu cầu thị trường cho P5 hay bất kỳ pillar nào.
- Không kết luận "phá huyền thoại tốt hơn hướng dẫn" từ 30 ngày đầu.
- Không đổi tỷ trọng pillar trước khi mỗi pillar có ≥3 bài trên cùng nền tảng.

---

## 2.2 Audit Content Angles và Priority Concepts

### a) Trùng lặp insight

| Cụm | Angle | Vấn đề | Quyết định |
| --- | --- | --- | --- |
| Bước đầu quá nặng, giảm ma sát | A01, A02 (và A16 phần giải pháp) | Cùng cơ chế: thu nhỏ để bắt đầu | A02 = biến thể của A01, làm ví dụ trong L1, không làm short riêng. Việc làm ngay của S1 và S2 viết khác nhau |
| Mục tiêu so với hệ thống (ch.1) | A16, A25, A29 | Cùng một ý | A25 đổi tiêu đề (xem b), A29 xuống reserve |
| Phần thưởng tức thì so với muộn | A14, A22 | A22 là A14 áp vào tiền | Làm một trong hai mỗi đợt; A22 coi là ví dụ ứng dụng |
| Kiểm tra con số | A17, A31, A35, A32 | A32 là vỏ chứa của A17, A31 | A32 làm sau khi các angle thành phần có dữ liệu; A35 là chương trong L3 |
| Tín hiệu và môi trường | A09, A10, A11, A12, A13, A05 | Khác góc (vòng lặp, giường, không gian, ma sát) nhưng cùng nền Quy luật 1 và 3 | Giữ; thứ tự đăng xen kẽ, không đăng liên tiếp |

### b) Tiêu đề hoặc hook hứa quá mức

| Mục | Vấn đề | Sửa |
| --- | --- | --- |
| A25 "Mục tiêu càng to, bạn càng dễ bỏ cuộc" (cũng là phương án C của Video #01) | **Không có trong sách** (Clear nói mục tiêu không tạo tiến độ, không nói "càng to càng dễ bỏ"); nghiên cứu đặt mục tiêu của Locke & Latham cho thấy mục tiêu cụ thể, khó thường tăng hiệu suất | Đổi tiêu đề: "Đặt mục tiêu xong chưa đủ: thứ giữ bạn đi tiếp là gì?"; phương án C của Video #01 coi như bị loại |
| A03 "Người kỷ luật không có ý chí mạnh hơn bạn" | Khẳng định tuyệt đối; tự chủ có khác biệt thật, cơ chế mới là điểm chính | "Người kỷ luật ít phải gồng ý chí hơn bạn" |
| A10 "thói quen đắt nhất của bạn" (cả C2) | Cực đại không có căn cứ; bằng chứng giấc ngủ chỉ ở trẻ em | Hook "Điện thoại của bạn đang cách tay bạn bao xa?" |
| A14 "Không phải lỗi của bạn" | Xóa trách nhiệm cá nhân | "Có một lý do" |
| A18 "Lỡ hai ngày mới nguy" | Tạo cảm giác có ngưỡng chắc chắn là 2; Lally cho biết chưa biết ngưỡng | "Quan trọng là quay lại ngay" |
| A24 "Một câu nói cho biết ai sẽ thành công" | Ví dụ bỏ thuốc là minh họa trong sách, không phải bằng chứng dự báo | "Hai câu, hai cách nhìn bản thân" |
| A05 "quyết định trong 10 giây đầu" | "10 giây" là hình ảnh, dễ bị hiểu là số liệu | "thường rẽ hướng ngay lúc bước vào nhà" |
| A29 "trống rỗng" | Sách không giải thích hiện tượng; sát sức khỏe tinh thần | Xuống reserve |
| L2 "Bạn không thiếu ý chí. Bạn đang sống trong môi trường sai" | Tuyệt đối và hơi trách người xem | "Đừng vội trách ý chí. Hãy nhìn căn phòng của bạn trước" |
| L3 "Cả ba đều bị hiểu sai" | 1% đúng toán, 2 phút là kỹ thuật thiết kế, không phải "huyền thoại" | "Mỗi con số đúng một phần, và dễ bị dùng sai ở một chỗ" |
| C3 "gần như không bao giờ xảy ra" | Tuyệt đối | "thường không xảy ra … dễ xảy ra hơn" |
| S1, S2 hook phủ định ("bạn không lười", "lỗi không nằm ở ý chí") | Cách nói tu từ, đúng với một số người | **Giữ hook** (đã chọn, hiệu quả), bắt buộc hedge trong thân video |

### c) Sổ claim: ai nói gì

**Clear** = nội dung James Clear trình bày. **Nghiên cứu** = nghiên cứu gốc. **Nghĩ Chậm** = diễn giải hoặc ứng dụng của kênh. Trạng thái: ✔ đã đối chiếu nguồn trong audit này hoặc Phase 1 · ◐ một phần · ✘ chưa đối chiếu.

| Chủ đề | Clear | Nghiên cứu gốc | Nghĩ Chậm | Trạng thái | Cách diễn đạt trong nội dung |
| --- | --- | --- | --- | --- | --- |
| Thời gian hình thành thói quen | Bác bỏ "21 ngày" (jamesclear.com/new-habit); 21 ngày bắt nguồn từ Maltz | Lally 2010 (đối chiếu bài gốc, bản CORE, 07/12/2026): 96 người tự chọn một hành vi ăn, uống hoặc vận động đơn giản, làm mỗi ngày trong 84 ngày; 82 đủ dữ liệu, mô hình khớp 62, khớp tốt 39. **Trung vị** 66 ngày đạt 95% mức tự động hóa tiệm cận **ở nhóm 39 người**; 18–254 ngày là **ước tính của mô hình** trong nhóm đó. Trung vị theo loại: ăn 65, uống 59, vận động 91 ngày, khác biệt **không có ý nghĩa** (p = 0,328); bỏ con số "1,5 lần" của BPS | Ứng dụng cho thói quen phức tạp (gym, ngoại ngữ) là suy luận | ✔ | "Trong một nghiên cứu nhỏ, mỗi người một khác; nhiều người mất lâu hơn 21 ngày rất nhiều." Nếu nêu số: "trung vị 66 ngày ở nhóm khớp mô hình tốt". Không nói "trung bình", không nói "cần 66 ngày", không gọi 18–254 là khoảng chung; không áp cho thói quen phức tạp |
| Nguồn gốc "21 ngày" (thêm 11/12/2026) | jamesclear.com/new-habit: Maltz, bác sĩ phẫu thuật thẩm mỹ, *Psycho-Cybernetics* (1960); "minimum of about 21 days"; bị rút gọn như trò chuyền tin ("Telephone") | Không phải nghiên cứu. Blog UCL (Gardner, 29/06/2012) trích lời mở đầu sách: "minimum of about 21 days to effect any perceptible change in a mental image"; bệnh nhân phẫu thuật thẩm mỹ ~21 ngày để quen gương mặt mới; chi ma sau cắt cụt ~21 ngày; nhà mới ~3 tuần. UCL ghi "we think we have tracked down the source" | Maltz nói về hình ảnh bản thân, không phải thói quen; bước nhảy sang "thói quen" là suy đoán (UCL) | ◐ (nguồn thứ cấp, chưa đọc sách gốc) | "Bác sĩ phẫu thuật thẩm mỹ Maxwell Maltz, sách 1960, thấy bệnh nhân cần ít nhất khoảng 21 ngày để quen gương mặt mới; câu ấy về sau bị rút thành quy tắc cho mọi thói quen." Không nói "khoa học chứng minh", không nói Maltz nghiên cứu thói quen |
| Lỡ một ngày | "Never miss twice" (quy tắc kinh nghiệm) | Lally 2010 (bài gốc): bỏ lỡ một lần "không ảnh hưởng đáng kể" tới quá trình, với hành vi đơn giản tự chọn trong nghiên cứu này; "người lỡ rất thường xuyên không hình thành thói quen; chưa biết ngưỡng" là từ UCL (thứ cấp), chưa đối chiếu với bài gốc | "Quay lại ngay" | ✔ | Không nói "lỡ hai ngày mới nguy", "lỡ bao nhiêu cũng được" hay "lỡ một ngày không sao trong mọi trường hợp" |
| Quy tắc 2 phút | Mẹo thiết kế để bắt đầu | Không có nghiên cứu gốc đi kèm | Ví dụ Việt | ✔ (Phase 1) | "Mẹo của Clear", không phải "khoa học chứng minh"; phân biệt với quy tắc của David Allen |
| Ý định thực hiện | Ch.5, trích Milne, Orbell & Sheeran 2002 | Gollwitzer (nền tảng lý thuyết); thí nghiệm 248 sinh viên, ngẫu nhiên, tự báo cáo | Công thức một câu | ◐ (91% và 35% mới thấy ở nguồn thứ cấp) | Không dùng con số; nói "một nghiên cứu cho thấy" nếu cần |
| Môi trường | Ví dụ căng tin bệnh viện | Thorndike 2012: can thiệp **hai pha** (nhãn màu, rồi bố trí lại); nước đóng chai +25,8% ở pha 2, không tăng ở 2 căng tin đối chứng | "Bạn đặt sai chỗ" | ✔ | Không kể như thí nghiệm một biến hay chỉ chuyện vị trí chai nước |
| Điện thoại và giấc ngủ | Không nói trực tiếp | Carter 2016 (JAMA Pediatrics): 20 nghiên cứu, hơn 125.000 trẻ và thanh thiếu niên 6–19 tuổi; liên quan tới ngủ ít và chất lượng kém; có điện thoại trong phòng, dù không dùng, cũng có liên quan; **tương quan** | Áp cho người lớn 18–35 | ✔ nhưng **không áp dụng cho khán giả mục tiêu** | Không nêu tác động giấc ngủ cho người lớn; chỉ dùng cơ chế môi trường |
| Tự chủ | Ch.7: người tự chủ tốt né cám dỗ | Galla & Duckworth 2015 (thói quen có lợi giải thích vì sao họ ít phải gồng); Milyavskaya & Inzlicht 2017 (hướng nghiên cứu đang tranh luận) | "Ít phải gồng" | ◐ | Không nói "ý chí không tồn tại" |
| Dopamine | Ch.8: mong đợi phần thưởng thúc đẩy hành động | **Chưa đối chiếu nghiên cứu gốc** | Đơn giản hóa | ✘ | Không đưa tuyên bố thần kinh học vào video; chỉ nói "mong đợi phần thưởng" như cách Clear mô tả |
| Phần thưởng không đoán trước | Không có trong Atomic Habits | Skinner; Nir Eyal (*Hooked*) | A14 từng đưa vào | ✔ (đã gỡ) | Chỉ dùng nếu ghi nguồn riêng |
| Quy tắc 1% | Minh họa lãi kép (1,01^365 ≈ 37,78) | Không | "Đúng toán, sai đời" | ◐ | Nguồn phê bình ở Phase 1 là blog thứ cấp chất lượng thấp: coi là suy luận của Nghĩ Chậm hoặc tìm nguồn mạnh hơn |
| Thói quen dựa trên danh tính | Khung khái niệm ch.2; ví dụ "bỏ thuốc" | Có thể có nghiên cứu về cách tự gọi mình; **chưa đối chiếu** | "Hai câu, hai cách nhìn" | ✘ | Nói là khung của Clear, không hứa dự báo |
| Mục tiêu so với hệ thống | Ch.1 | Locke & Latham 2002: mục tiêu cụ thể, khó thường tăng hiệu suất khi có cam kết và đủ năng lực | A25 từng nói "càng to càng dễ bỏ" | ✔ | "Mục tiêu cho hướng đi, hệ thống tạo tiến độ"; không nói "mục tiêu vô ích" |
| Vòng lặp 4 bước | Mở rộng từ Duhigg | Duhigg (3 bước) | | ✔ (Phase 1) | Ghi "mở rộng từ mô hình của Charles Duhigg" |
| Luật ít nỗ lực nhất, giảm ma sát | Ch.12 (The Law of Least Effort): hành vi nghiêng về cách ít tốn sức nhất; nên giảm bước và chuẩn bị sẵn môi trường (đối chiếu tên chương và tóm tắt trên jamesclear.com, 11/12/2026) | Không có nghiên cứu gốc đi kèm; chưa đối chiếu | Ví dụ nộp hồ sơ và các bước chắn (S7) | ◐ | "James Clear gọi đây là…", "hay", "nhiều khi"; là khung của Clear, không hứa kết quả; không "khoa học chứng minh", không "não"; không nói là nguyên nhân duy nhất của việc hoãn |

**Quy tắc cho Phase 3 trở đi:** mọi con số, tên nghiên cứu hoặc tuyên bố khoa học trong script phải có dòng tương ứng trong sổ này. Dòng ✘ chưa được dùng làm khẳng định.

### d) Các câu hỏi còn lại của brief

- **Angle chỉ khác cách đặt tiêu đề:** không có angle nào khác hẳn về insight mà chỉ khác tiêu đề, trừ các cặp ở mục (a).
- **Audience problem đủ cụ thể:** đủ cho phần lớn. Yếu: A27, A36 (trừu tượng), đã ở Tier 3.
- **Chuyển thành câu chuyện hay trải nghiệm trực quan:** tốt cho P1, P2 (cảnh phòng, điện thoại). Khó cho A27, A35, A36.
- **Mở rộng nhiều định dạng:** điểm M đã phản ánh; chưa có angle nào cần sửa.
- **Có giá trị độc lập hay chỉ diễn đạt lại sách:** các angle có việc làm ngay (S1–S5, C1–C3) có giá trị độc lập. Rủi ro còn lại: A24 và A27 gần với diễn đạt lại sách. Cổng kiểm tra ở Phase 3: mỗi nội dung phải trả lời được "người xem làm được gì sau khi xem mà sách không nói thẳng".

---

## 2.3 Audit Content Pillars và Prioritization

### Pillar

- Ranh giới chung ổn. Ba angle bị xếp sai theo chính quy tắc ranh giới số 2: **A05 → P2, A15 → P3, A25 → P3** (lý do ở [content-pillars.md](content-pillars.md)). Số angle mới: P1 7, P2 7, P3 10, P4 6, P5 6.
- P3 (10 angle, trong đó A22 và A23 là lớp ứng dụng) hơi rộng; P4 yếu nhất. Chưa tách hay gộp.
- Pillar và kiểu kể là hai trục khác nhau; P5 là pillar vì đối tượng, không vì cách kể.

### Chấm điểm

**Vấn đề:** rubric Phase 2 quy định reach = 5 chỉ khi chủ đề có video tiếng Việt >1 triệu view trong database. Đối chiếu với Phase 1:
- "Bỏ cuộc sau vài ngày" và "huyền thoại 21 ngày" được Phase 1 ghi là **chưa có dữ liệu nhu cầu**, nhưng A16 và A17 được chấm reach = 5.
- Chủ đề điện thoại: video tiếng Việt cao nhất 924K (<1 triệu), nhưng A09 được chấm 5, trong khi chủ đề trì hoãn (có 1,43 triệu) chỉ chấm 4 ở A01.
- "Khác biệt = 5" dựa vào việc không thấy chủ đề trong database 40 video, mẫu không được xây để tìm riêng các chủ đề đó.

**Sửa:** thêm trần theo bằng chứng vào rubric (không đổi trọng số), chỉ hạ điểm vượt trần, không nâng điểm nào. 13 angle bị ảnh hưởng, nhật ký trong [content-prioritization.md](content-prioritization.md).

| | Trước | Sau |
| --- | --- | --- |
| Tier 1 / Tier 2 / Tier 3 | 9 / 18 / 9 | 8 / 19 / 9 |
| Hạng 1 | A16 (4,55) | A01 và A08 (4,35) |
| A17 | Tier 1 (4,45) | Tier 2 (3,90) |

**Trọng số:** giữ nguyên. Chúng khớp mục tiêu tăng reach, engagement và tạo khác biệt; không có điểm cho evergreen, rủi ro kiến thức, độ nhạy cảm, và chưa có dữ liệu để chọn trọng số cho chúng. Thay vào đó dùng **cổng kiểm tra** trước khi sản xuất: (1) mọi claim có trong sổ mục 2.2c với trạng thái ✔; (2) angle chạm sức khỏe tinh thần hay tài chính cá nhân phải có câu giới hạn; (3) tìm riêng chủ đề trong video tiếng Việt trước khi gọi "khoảng trống".

**Giới hạn của điểm:** reach và engagement là dự đoán; R, Re, E tương quan cao; chênh lệch 0,10 giữa hai angle nhỏ hơn sai số của một đánh giá chiến lược.

---

## 2.4 Audit Priority Content Concepts

| Kiểm tra | Kết quả | Hành động |
| --- | --- | --- |
| Một insight chính mỗi concept | Đạt; S1 và S2 cùng dẫn tới "làm nhỏ lại" | Thêm hàng "Việc làm ngay" khác nhau; nếu người xem lẫn thì gộp |
| Lời hứa phù hợp nội dung | Chưa đạt ở L2, L3, C2, C3, S4 (xem 2.2b) | Đã sửa |
| Ba định dạng có vai trò riêng | Đạt | Thêm "giá trị độc lập" cho carousel |
| Video dài không thành tóm tắt sách | Đạt về cấu trúc (chương theo vấn đề) | Phase 3 thêm quy tắc cụ thể |
| Không lặp một cách kể | **Chưa đạt**: cả 5 short theo cùng flow; L1 và L2 cùng mở bằng nhân vật hư cấu | Thêm hàng "Kiểu kể" (Phase 3 chốt); L1 đổi sang dòng thời gian ngôi "bạn" |
| Ví dụ gần gũi người Việt 18–35 | Đạt (nhà trọ, khóa học tiếng Anh, nhóm chat) | Giữ |
| Phủ pillar | **Thiếu**: không short nào cho P4, P5 | Thêm S6 = A31, S7 = A26 |
| Đại diện P4 | A29 yếu về nguồn và nhạy cảm | Thay bằng A14 trong 15 angle; P4 còn A26 |

---

## 3. Quyết định đã thay đổi

1. Testing plan: H1 → H1a (hoán đổi nền tảng), H1b tùy chọn; H2 và H5 chuyển thành quan sát; H3, H4, H6 sửa; thêm bảng độ nhạy và quy tắc đọc kết quả.
2. Điểm 13 angle hạ về trần rubric; A17 rời Tier 1; hạng 1 đổi từ A16 sang A01/A08.
3. A05, A15, A25 đổi pillar.
4. Tiêu đề, hook sửa: A03, A05, A10, A14, A18, A24, A25, C1–C3 hook, L2, L3.
5. A29 xuống reserve; A14 vào danh sách 15; thêm S6 và S7.
6. Phương án C của Video #01 ("Mục tiêu càng to…") loại.

## 4. Chưa chắc chắn

- Điểm reach và engagement là dự đoán. Chưa có dữ liệu thật.
- Chưa xác minh nền tảng nào hiển thị chỉ số giữ chân 3 giây; chưa biết mức giảm phân phối khi đăng bản gần trùng trên cùng nền tảng.
- Chưa tìm riêng từng chủ đề (21 ngày, bỏ cuộc, chuẩn bị và làm) trong video tiếng Việt: "khoảng trống" vẫn là giả thuyết.
- Dopamine, danh tính, ý định thực hiện (con số 91%) chưa đối chiếu nghiên cứu gốc.
- Chưa đối chiếu từng trang sách giấy.
- Thiết kế hoán đổi giả định hiệu ứng nhân, có thể sai nếu hook tương tác với nền tảng.

## 5. Hai chính sách ảnh hưởng tới Phase 3 (mới xác minh)

- **YouTube** (trang hỗ trợ chính thức, cập nhật 15/07/2025): nội dung "inauthentic" gồm nội dung sản xuất hàng loạt hoặc lặp lại, kể cả dùng cùng một mẫu với ít thay đổi giữa các video. Kênh faceless dựa trên template cần nhận diện nhất quán **nhưng thực thi đa dạng**, có bình luận và góc nhìn riêng. Liên quan trực tiếp tới mục tiêu quảng cáo.
- **Facebook** (blog Meta cho nhà sáng tạo): chống đăng lại nội dung của người khác; Meta nêu rõ có thể chia sẻ cùng nội dung trên các Page hoặc trang cá nhân của chính mình, và nội dung gốc được phân phối tốt nhất. Đăng lại nội dung của chính Nghĩ Chậm lên nhiều nền tảng không bị nhắm tới, nhưng không nên là bản sao máy móc.

## Nguồn

- Lally và cộng sự 2010 ([bản gốc](https://core.ac.uk/download/70653523.pdf)), [UCL News](https://www.ucl.ac.uk/news/2009/aug/how-long-does-it-take-form-habit), [UCL Science of Habits](https://www.ucl.ac.uk/epidemiology-health-care/research/behavioural-science-health/research/healthy-habits/science-of-habits), [BPS Research Digest](https://bps.org.uk/research-digest/how-form-habit)
- [Thorndike và cộng sự 2012, PubMed](https://pubmed.ncbi.nlm.nih.gov/22390518/)
- [Carter và cộng sự 2016, JAMA Pediatrics (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5380441), [KCL](https://www.kcl.ac.uk/archive/news/ioppn/records/2016/october/bedtime-use-of-media-devices-doubles-risk-of-poor-sleep-in-children)
- [Milne, Orbell & Sheeran 2002 (Essex)](https://repository.essex.ac.uk/12693/); [bài phân tích thứ cấp về con số 91%](https://siliconcanals.com/?p=107751) (chưa đối chiếu bài gốc)
- [Galla & Duckworth 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4731333); [Milyavskaya & Inzlicht 2017](https://carleton.ca/goallab/wp-content/uploads/What%E2%80%99s-So-Great-About-Self-Control_-Examining-the-Importance-of-Effortful-Self-Control-and-Temptation-in-Predicting-Real-Life-Depletion-and-Goal-Attainment.pdf)
- [Locke & Latham 2002](https://goal-lab.psych.umn.edu/orgpsych/2020/readings/5.%20Motivation/Locke%20&%20Latham%20(2002).pdf)
- [YouTube: chính sách nội dung inauthentic](https://support.google.com/youtube/answer/1311392?hl=en); [Meta: combating unoriginal content](https://creators.facebook.com/blog/combating-unoriginal-content)
