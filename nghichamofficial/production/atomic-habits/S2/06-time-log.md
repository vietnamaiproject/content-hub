# S2 · Production time log (bản thử #1)

Thời gian đo bằng đồng hồ phiên làm việc của Claude ngày 07/12/2026 (giờ Việt Nam). **Chưa có thời gian duyệt của chủ dự án** (G1, G2 chưa duyệt); ghi thêm khi duyệt.

| Công đoạn | Ai | Thời gian | Ghi chú |
| --- | --- | --- | --- |
| Đọc lại tài liệu, viết lời đọc, cắt cho ≤ 45 giây | Claude | ~3 phút | Bản đầu 51 giây, phải rút gọn |
| Viết công cụ dựng `nc_render.py` + `build_s2.py` | Claude | ~3 phút | Một lần, dùng lại cho các video sau |
| Render 14 khung PNG | Máy | 2,7–3,6 giây mỗi lần | |
| Mã hóa MP4 (mỗi bản) | Máy | 25–30 giây | `zoompan` + `xfade` chậm hơn `concat` của NC01 (14,5 giây cho cả bản cũ) |
| Dựng lại (3 lần tổng) | Máy + Claude | ~1 phút máy mỗi lần | Lần 1: 49 giây, quá dài. Lần 2: hook X xuống dòng xấu. Lần 3: đạt |
| Xem bằng mắt khung và ảnh trích chuyển cảnh | Claude | ~2 phút | Phát hiện: mờ chéo chồng chữ |
| QC kỹ thuật | Máy | < 5 giây | FAIL âm thanh (có chủ đích) |
| Viết brief, script, storyboard, QC | Claude | ~4 phút | |
| **Tổng đến bản thử hình ảnh** | | **~14 phút** | Không tính giọng đọc, duyệt, caption |
| Giọng đọc (TTS) | — | **Chưa làm** | Blocker G3 |
| Duyệt G1/G2/G4 của chủ dự án | Chủ dự án | Chưa đo | |

**Bước phải làm tay (người hoặc Claude, chưa tự động):**
1. Cắt lời đọc cho vừa 30–45 giây.
2. Xem bằng mắt từng khung: lỗi xuống dòng, từ lẻ cuối dòng, cỡ chữ.
3. Kiểm claim bằng tay với sổ claim.
4. Khi có giọng thật: canh thời lượng từng cảnh theo giọng (hiện ước tính theo âm tiết), nghe dấu thanh.

**Lỗi phải làm lại:** 2 lần dựng lại (thời lượng, xuống dòng hook).
