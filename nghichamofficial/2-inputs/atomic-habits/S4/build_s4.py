"""S4 G3.2 khung hình v1, 1080x1920: ảnh nền (bg/s4_0N.png) + title, phụ đề (chunk đầu), logo. Chỉ khung, chưa dựng video.
Chạy từ gốc repo: python3 nghichamofficial/2-inputs/atomic-habits/S4/build_s4.py"""
import sys, pathlib, base64, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, FOREST, WHITE
rows = [l for l in (HERE / "02-g2-script.md").read_text(encoding="utf-8").splitlines() if re.match(r"\| [1-7] \|", l)]
HEAD = {}
for l in rows:
    c = [x.strip() for x in l.strip("|").split(" | ")]; HEAD[f"0{c[0].strip('| ')}"] = c[1]
# phụ đề theo chunk (mỗi chunk tối đa 2 dòng); khung hình hiển thị chunk đầu, video dùng đủ chunk theo giờ giọng ở G4.2
SUBS = {
 "01": ["21 ngày tạo thói quen? Chưa chắc."],
 "02": ["Có thể bạn từng nghe: làm đều 21 ngày là có thói quen mới."],
 "03": ["Con số này từ đâu ra?", "Năm 1960, bác sĩ phẫu thuật thẩm mỹ Maxwell Maltz", "quan sát thấy bệnh nhân cần ít nhất 21 ngày", "để làm quen gương mặt mới.", "Đây cũng là con số được dùng phổ biến sau này", "khi nói về số ngày cần thiết", "để một người hình thành thói quen mới."],
 "04": ["Còn nghiên cứu thật?", "Bà Lally, ở một trường đại học tại Luân Đôn,", "theo dõi 96 người, mỗi người tự chọn", "một việc đơn giản, làm mỗi ngày."],
 "05": ["Trong đó, 39 người có dữ liệu đủ rõ;", "mốc ở giữa là 66 ngày", "để việc đó gần như không cần nghĩ."],
 "06": ["Trên thực tế, con số này", "không fix cứng cho từng người.", "Ngoài ra, có những việc sẽ có thể mất", "nhiều thời gian để hình thành thói quen hơn,", "ví dụ như việc tập gym."],
 "07": ["Thay vì đếm ngày, hãy chọn một việc nhỏ,", "đánh dấu mỗi lần làm.", "Qua ngày 21 mà chưa quen,", "không phải bạn làm sai.", "Bạn đang giữ thói quen nào?", "Viết vào bình luận nhé."],
}
SRC = {"03": "Maxwell Maltz, Psycho-Cybernetics, 1960", "04": "Lally và cộng sự, 2010 · University College London"}
def nb(t):
    p = t.rsplit(" ", 1); return (p[0] + "&nbsp;" + p[1]) if len(p) == 2 else t
DARK = {"01", "03", "05", "07"}
SIZE = {"01": 80, "02": 84, "03": 88, "04": 84, "05": 76, "06": 80, "07": 88}
RING = ('<svg width="76" height="76" viewBox="0 0 600 600" style="display:block;flex:none"><path d="M300 50 A250 250 0 1 1 117.2 129.5" '
        'fill="none" stroke="currentColor" stroke-width="54" stroke-linecap="round"/><circle cx="117.2" cy="129.5" r="54" fill="#CBA258"/></svg>')
def frame(k, chunk=None):
    b64 = base64.b64encode((HERE / "bg" / f"s4_{k}.png").read_bytes()).decode()
    dark = k in DARK; fg = WHITE if dark else FOREST
    sub_bg, sub_fg = ("rgba(255,255,255,.94)", FOREST) if dark else ("rgba(30,57,50,.92)", WHITE)
    text = chunk or SUBS[k][0]
    first = k == "01"; last = k == "07"
    ttop, theight = (400, 230) if first else (200, 280)
    subtop, subh = (1100, 300) if last else (1100, 380)
    sub = (f'<div style="position:absolute;left:100px;right:100px;top:{subtop}px;height:{subh}px;display:flex;align-items:center;justify-content:center">'
           f'<span style="background:{sub_bg};color:{sub_fg};font-weight:600;font-size:50px;line-height:1.32;padding:22px 36px;border-radius:26px;text-align:center">{nb(text)}</span></div>')
    src = (f'<div style="position:absolute;left:100px;right:100px;top:1430px;text-align:center;font-size:30px;font-weight:500;opacity:.85">{SRC[k]}</div>') if k in SRC else ""
    logo = ('<div style="position:absolute;left:0;right:0;top:1450px;display:flex;justify-content:center" class="logo">'
            + RING + '<span><b>nghĩ</b> <i>chậm</i></span></div>') if last else ""
    ltop = 300 if first else 100
    logo_top = "" if last else (f'<div class="logo" style="position:absolute;right:100px;top:{ltop}px;font-size:40px;gap:14px">'
            + RING.replace('width="76" height="76"', 'width="46" height="46"') + '<span><b>nghĩ</b> <i>chậm</i></span></div>')
    return (f'<div class="f" style="background:url(data:image/png;base64,{b64}) center/cover;color:{fg}">'
            f'<div style="position:absolute;left:100px;right:100px;top:{ttop}px;height:{theight}px;display:flex;align-items:{"flex-start" if first else "center"};{"padding-right:0;" if not first else ""}">'
            f'<div style="font-size:{SIZE[k]}px;font-weight:700;line-height:1.15;letter-spacing:-1px">{nb(HEAD[k])}</div></div>{logo}{logo_top}{sub}{src}</div>')
if __name__ == "__main__":
    render({k: frame(k) for k in HEAD}, HERE / "frames", 1080, 1920)
    from PIL import Image
    s = Image.new("RGB", (7 * 272, 484), "white")
    for i in range(7):
        s.paste(Image.open(HERE / "frames" / f"0{i+1}.png").convert("RGB").resize((270, 480)), (i * 272, 0))
    s.save(HERE / "S4-frames-sheet.png")
    Image.open(HERE / "frames" / "01.png").convert("RGB").crop((0, 240, 1080, 1680)).save(HERE / "cover-3x4-preview.png")
    # ảnh duyệt chi tiết: các chunk dài của khung 3, 4, 6, 7 để kiểm tràn chữ
    extra = {f"{k}_c{i+1}": frame(k, ch) for k in ("03", "04", "06", "07") for i, ch in enumerate(SUBS[k])}
    render(extra, HERE / "frames" / "chunks", 1080, 1920)
