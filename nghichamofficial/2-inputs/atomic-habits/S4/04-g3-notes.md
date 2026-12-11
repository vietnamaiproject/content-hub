# S4 · G3.2 · Ghi chú khung hình v1 (chờ chủ dự án duyệt lần 3)

Khung 1080×1920 ở `frames/01.png` … `07.png`; contact sheet `S4-frames-sheet.png`; ảnh bìa lưới TikTok cắt thử 3:4 (y 240–1680) ở `cover-3x4-preview.png`; `frames/chunks/` là các chunk phụ đề dài của khung 3, 4, 6, 7 để kiểm tràn chữ. Dựng lại bằng `python3 nghichamofficial/2-inputs/atomic-habits/S4/build_s4.py` từ gốc repo.

- Khung 1: chữ hook trong y 400–590, logo nhỏ ở y 300 (vùng an toàn ảnh bìa y 300–1500); cắt thử 3:4 thấy đủ chữ, logo và lịch.
- Mỗi khung có logo nhỏ góc trên phải (lề 100 px); khung 7 dùng logo lớn ở dưới.
- Phụ đề: pill, tối đa hai dòng mỗi chunk. Khung hình chỉ hiện chunk đầu; chunk đầy đủ (theo bảng G2 v5) nằm trong `build_s4.py` (`SUBS`) và sẽ khớp giờ giọng ở G4.2.
- Khung 3 và 4 có dòng nguồn nhỏ ở chân khung: "Maxwell Maltz, Psycho-Cybernetics, 1960"; "Lally và cộng sự, 2010 · University College London".
- Chấm đồng: chỉ ở khung 6 (trong ảnh nền, đầu đường dài nhất) và trong logo.
- Chữ số ở phụ đề viết bằng số (21, 66, 96, 39) như bảng G2; giọng đọc dùng `02-g2-voice-script.txt` (số viết thành chữ).
