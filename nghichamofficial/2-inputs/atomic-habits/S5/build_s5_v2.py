"""S5 v2: ChatGPT backgrounds (bg/s5_0N.png) + text layers. Frames only.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/S5/build_s5_v2.py"""
import sys, pathlib, base64
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render")); sys.path.insert(0, str(HERE))
from nc_render import render, FOREST, CREAM, WHITE
from build_s5 import VO
V = dict(VO)
HEAD = {"01": "MUA 3 KHÓA HỌC RỒI, SAO&nbsp;VẪN CHƯA&nbsp;GIỎI?", "02": "Chuẩn bị chưa phải là thực&nbsp;hành",
        "03": "Mua thêm khóa học → Nói 3&nbsp;câu", "04": "Tải thêm app từ vựng → Đặt 3&nbsp;câu",
        "05": "Gom thêm tài liệu → Nghe rồi kể&nbsp;lại", "06": "Tạm dừng video.<br>2&nbsp;phút: nói 3 câu tiếng&nbsp;Anh",
        "07": "Kiến thức từ khóa học. Tiến bộ từ luyện&nbsp;tập", "08": "Viết 3 câu của bạn vào bình&nbsp;luận nhé!"}
DARK = {"01", "06", "08"}   # green / forest backgrounds -> white text
SIZE = {"01": 104}
def frame(k):
    b64 = base64.b64encode((HERE / "bg" / f"s5_{k}.png").read_bytes()).decode()
    dark = k in DARK; fg = WHITE if dark else FOREST
    t = V[k]; i = t.rfind(" "); t = t[:i] + "&nbsp;" + t[i+1:]
    sub_bg, sub_fg = ("rgba(255,255,255,.94)", FOREST) if dark else ("rgba(30,57,50,.92)", WHITE)
    logo = ('<div style="position:absolute;left:0;right:0;top:1420px;display:flex;justify-content:center" class="logo">'
            '<span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div>') if k == "08" else (
            f'<div style="position:absolute;left:80px;right:80px;top:1400px;height:370px;display:flex;align-items:center;justify-content:center">'
            f'<span style="background:{sub_bg};color:{sub_fg};font-weight:600;font-size:50px;line-height:1.32;padding:22px 36px;border-radius:26px;text-align:center">{t}</span></div>')
    return (f'<div class="f" style="background:url(data:image/png;base64,{b64}) center/cover;color:{fg}">'
            f'<div style="position:absolute;left:80px;right:80px;top:220px;height:470px;display:flex;align-items:center">'
            f'<div style="font-size:{SIZE.get(k, 92)}px;font-weight:700;line-height:1.15;letter-spacing:-1px">{HEAD[k]}</div></div>{logo}</div>')
if __name__ == "__main__":
    render({k: frame(k) for k in HEAD}, HERE / "frames-v2", 1080, 1920)
