# Phase 5 · 01 · G0 Creative Direction (đề xuất)

**Trạng thái G0: Awaiting Owner Review.** Đây là **đề xuất để duyệt**, không phải quyết định đã thông qua. Phase 3 Group B (B1–B8) vẫn Pending cho đến khi chủ dự án duyệt.
Cơ sở: [phase-3/04](../phase-3/04-visual-identity-production-system.md), [phase-3/06](../phase-3/06-production-workflow-qc.md), [phase-3/07](../phase-3/07-phase-3-final-audit.md) mục 5, [brand-guideline/colors.md](../../brand-guideline/colors.md).

## Khung mẫu để xem

| Ảnh | Nội dung |
| --- | --- |
| [G0-palette-type-board.png](../../production/atomic-habits/G0/G0-palette-type-board.png) | Bảng màu, cỡ chữ, cách dùng chấm vàng, logo |
| [S2-frames-1.png](../../production/atomic-habits/G0/S2-frames-1.png) · [S2-frames-2.png](../../production/atomic-habits/G0/S2-frames-2.png) | 14 khung S2: hệ thống hình ảnh, bố cục, nhịp nền |
| [S2-motion-stills.png](../../production/atomic-habits/G0/S2-motion-stills.png) | Ảnh trích giữa chuyển cảnh (mờ chéo 250 ms, đẩy chậm 3%) |
| [Hai video S2](../../production/atomic-habits/S2/preview/) | Bản thử hình ảnh, **không giọng** |
| [7 slide C1](../../production/atomic-habits/C1/slides/) | Cùng hệ thống trên khung 4:5 |

## Đề xuất

| ID | Hạng mục | Đề xuất | Căn cứ / đã kiểm | Cần chủ dự án quyết |
| --- | --- | --- | --- | --- |
| **B1** | Hướng giọng | Nữ ~28–32 tuổi, giọng phổ thông ít phương ngữ, nhịp chậm (~3,6 âm tiết/giây là mốc tạm) | Quyết định giọng nữ đã chốt trước đó | Duyệt hướng; vùng miền (Bắc/Nam) nếu muốn cụ thể |
| **B2** | TTS | **Chưa chọn.** Nghe thử 3 ứng viên ở G3 (xem [02](02-production-workflow-status.md) mục 3) | Không tạo được audio trong phiên này | Cho phép tạo tài khoản dùng thử miễn phí (không trả phí) |
| **B3** | Art direction | **Giấy kem, mực xanh, một chấm vàng**: nền kem cho đời thường/vấn đề, rừng thẫm cho cơ chế/nguồn, xanh chủ đạo chỉ ở kết; minh họa nét CSS/SVG phẳng, không ảnh, không người thật, không giao diện app thật | Đã dựng thử trên 14 khung S2 + 7 slide C1 | Duyệt phong cách |
| **B4** | Màu | Theo brand guideline chính thức: Green `#00704A`, Dark forest `#1E3932`, Mint `#D4E9E2`, Cream `#F2F0EB`, Brass `#CBA258`, White `#FFFFFF`. **Bỏ** màu NC01 (`#F6F1E7`, `#D4A72C`) | Tương phản đã đo ở Phase 3: vàng/kem 2,08, vàng/xanh 2,59 (không đạt) → **vàng không làm chữ** trên kem hoặc xanh; chỉ chấm/gạch dưới, ≤ 2% diện tích | Xác nhận |
| **B5** | Âm thanh | Bản thử **không nhạc, không footage**; chỉ giọng + âm chuyển cảnh tự tạo (chưa làm) | Không rủi ro giấy phép, chi phí 0 | Xác nhận |
| **B7** | Motion | Đẩy chậm `zoompan` 3% mỗi cảnh; **cắt thẳng giữa hai khung chữ, mờ 250 ms chỉ khi đổi nền** (sửa so với bản thử: mờ chéo giữa khung chữ làm chữ chồng chữ) | Đã chạy `zoompan` + `xfade` trong bản thử S2, xem ảnh trích; **chưa xem trên điện thoại** | Xem hai video và chọn: (a) như đề xuất, (b) cắt thẳng toàn bộ, (c) giữ mờ chéo |
| **B8** | Approval workflow | Chủ dự án duyệt **G1, G2, G5** (và G0, G3, G4 cho bản thử); QC kỹ thuật tự động bằng `qc_media.py`; Claude không đánh dấu cổng nào là duyệt | Theo chỉ đạo Phase 5 | Xác nhận; G4 sau bản thử có thể chuyển sang kiểm mẫu? |
| B6 | Thứ tự prototype | S2 → (G3 TTS) → C1 → S5 | Phase 3 audit mục 6 | Đã theo trong phiên này; C1 làm song song vì không cần giọng |

## Quy tắc hình ảnh đề xuất (rút từ bản thử)

- **Chữ:** Montserrat; hook 108 px, H1 118, H2 86, H3 64, thân ≥ 48 (video) / ≥ 42 (carousel), nhãn 30–32 chữ hoa; phụ đề 58 px trên khung rừng (video nền kem) hoặc kem (video nền rừng).
- **Bố cục video:** lề 90 px; chữ chính bắt đầu ~300 px từ trên; phụ đề cách đáy 440 px; 420 px dưới để trống (quy ước tạm, kiểm ở G3 trên tài khoản thật).
- **Chấm vàng:** một lần mỗi video, ở khoảnh khắc lật niềm tin (S2: cảnh 06 "Bước đầu **quá nặng** ●"); trong carousel đánh dấu đúng một mục quan trọng nhất; ngoài ra chỉ có trong logo.
- **Logo:** vòng hở + chấm vàng + "**nghĩ** chậm" (600/300); chỉ ở cảnh kết ≤ 2,3 giây và slide cuối; không trong 3 giây đầu; không watermark thường trực.
- **Không:** giao diện app có thật, ảnh người thật, ảnh AI chân thực, nhạc/footage chưa có giấy phép.
