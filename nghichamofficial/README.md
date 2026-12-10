# Nghĩ Chậm (@nghichamofficial) · bản đồ thư mục

Đọc file này một lần để hiểu cấu trúc. Rồi đọc ba file quy tắc ở `1-instructions/` (brand guideline, learnings, production-flow) trước khi làm bất cứ việc gì.

| Thư mục | Chứa gì |
| --- | --- |
| `1-instructions/brand-guideline/` | `brand-guideline.md`: màu, font, logo, khung short/carousel, lề, phụ đề. Kèm avatar, ảnh bìa, nhạc, bảng màu/font. |
| `1-instructions/` | `production-flow.md`: quy trình sản xuất G1–G5 (nguồn duy nhất): các cổng, điểm duyệt, ai làm ai review, đầu ra từng bước. |
| `1-instructions/learnings/` | `learnings.md`: quy tắc làm việc, prompt vẽ ảnh và danh sách tự kiểm, giọng, dựng, caption, đăng, nhật ký quyết định. Mục 0 là master prompt dán vào ChatGPT và Gemini. |
| `1-instructions/` | `glossary.md`: giải nghĩa các ký hiệu G1–G5, S/C/L, P1–P5, A##, Phase. |
| `2-inputs/strategy/` | Chiến lược chung: phase 1–4, pillar, playbook, sổ claim (`phase-2-final-audit.md` mục 2.2c), bảng sản xuất (`phase-5/00-production-board.md`, sinh từ `phase-5/board/board_data.py`). |
| `2-inputs/<chiến dịch>/` | Mỗi chiến dịch một thư mục (hiện có `atomic-habits/`). `_campaign/` là tài liệu chiến dịch (campaign, angle library, concept ưu tiên); `C1`, `S3`… là hồ sơ từng bài (brief, script, ảnh nền, script dựng, bản nháp). |
| `3-contents/` | Thành phẩm đã duyệt để đăng, mỗi bài một thư mục `YYYY-MM-DD-ten-ngan/` theo ngày đăng (video/slide, caption, `post.json`, `status.json`). Đổi tên hay chuyển thư mục này thì phải sửa link video trong các bài Buffer đang chờ (Buffer đọc video theo đường dẫn raw GitHub). `_stats/` là số liệu do bot ghi. |

Quy tắc chỉ nằm ở ba file trong `1-instructions/` (cổng và quy trình ở `production-flow.md`); các tài liệu khác là chiến lược, hồ sơ hay lịch sử. Script dùng chung ở `../.github/scripts/`.
