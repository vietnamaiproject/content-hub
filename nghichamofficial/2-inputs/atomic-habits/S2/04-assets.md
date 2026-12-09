# S2 · Tài sản (assets log)

Mọi hình đều **tự dựng bằng HTML/SVG** trong [build_s2.py](build_s2.py). Không footage, không ảnh, không nhạc, không ảnh AI, không giao diện app có thật.

| Tài sản | Nguồn | Giấy phép |
| --- | --- | --- |
| Font Montserrat (bản biến thiên) | Lấy từ font nhúng trong `3-contents/2026-12-08-atomic-habits/build.py` (NC01), tách ra [tools/fonts/Montserrat-VF.ttf](../../../../.github/scripts/render/fonts/Montserrat-VF.ttf) | SIL Open Font License (Montserrat là font của Google Fonts). **Chưa đối chiếu file license đi kèm** vì bản gốc chỉ có dạng base64 |
| Thẻ việc, ngọn núi, laptop + điện thoại, hai cánh cửa, logo vòng hở | Vẽ bằng CSS/SVG trong `build_s2.py` | Của kênh |
| Bảng màu | `1-instructions/brand-guideline/brand-guideline.md` | Của kênh |
| Giọng đọc | **Chưa có** (TTS chưa chọn, G3) | — |
| Âm chuyển cảnh | **Chưa có** | — |

Công cụ dựng: [tools/nc_render.py](../../../../.github/scripts/render/nc_render.py), dựa trên cách của `build.py` (Playwright → PNG → ffmpeg), thêm `zoompan` và `xfade`. NC01 gốc **không bị sửa**.
