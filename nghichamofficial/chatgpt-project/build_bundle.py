"""Gộp 6 file (00–05) thành BUNDLE.md để ChatGPT đọc qua link raw khi không dùng connector GitHub.
Chạy: python3 nghichamofficial/chatgpt-project/build_bundle.py"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
parts = sorted(HERE.glob("0[0-5]-*.md"))
out = ["# BUNDLE · Nghĩ Chậm Content Studio (tự sinh, đừng sửa tay; sửa file 00–05 rồi chạy lại)\n"]
for p in parts:
    out.append(f"\n\n<!-- ===== {p.name} ===== -->\n\n" + p.read_text(encoding="utf-8").strip())
(HERE / "BUNDLE.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("BUNDLE.md:", sum(len(p.read_text(encoding='utf-8')) for p in parts), "ký tự từ", len(parts), "file")
