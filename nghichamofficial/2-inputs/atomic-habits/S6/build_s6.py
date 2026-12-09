"""S6 frames v1, 1080x1920: Claude-drawn backgrounds (bg/s6_0N.png) + text layers. Frames only, no video.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/S6/build_s6.py"""
import sys, pathlib, base64, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, FOREST, WHITE
rows = [l for l in (HERE / "02-g2-script.md").read_text(encoding="utf-8").splitlines() if re.match(r"\| [1-8] \|", l)]
VO, HEAD = {}, {}
for l in rows:
    c = [x.strip() for x in l.strip("|").split("|")]; k = f"0{c[0]}"
    VO[k] = c[1]; HEAD[k] = c[2]
def nb(t):  # keep the last two words together
    p = t.rsplit(" ", 1); return (p[0] + "&nbsp;" + p[1]) if len(p) == 2 else t
DARK = {"01", "03", "06", "07", "08"}
SIZE = {"01": 84, "02": 90, "03": 100, "04": 96, "05": 92, "06": 84, "07": 88, "08": 92}
def frame(k):
    b64 = base64.b64encode((HERE / "bg" / f"s6_{k}.png").read_bytes()).decode()
    dark = k in DARK; fg = WHITE if dark else FOREST
    sub_bg, sub_fg = ("rgba(255,255,255,.94)", FOREST) if dark else ("rgba(30,57,50,.92)", WHITE)
    sub = (f'<div style="position:absolute;left:80px;right:80px;top:1400px;height:370px;display:flex;align-items:center;justify-content:center">'
           f'<span style="background:{sub_bg};color:{sub_fg};font-weight:600;font-size:50px;line-height:1.32;padding:22px 36px;border-radius:26px;text-align:center">{nb(VO[k])}</span></div>')
    logo = ('<div style="position:absolute;left:0;right:0;top:1180px;display:flex;justify-content:center" class="logo">'
            '<span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div>') if k == "08" else ""
    return (f'<div class="f" style="background:url(data:image/png;base64,{b64}) center/cover;color:{fg}">'
            f'<div style="position:absolute;left:80px;right:80px;top:90px;height:370px;display:flex;align-items:center">'
            f'<div style="font-size:{SIZE[k]}px;font-weight:700;line-height:1.15;letter-spacing:-1px">{nb(HEAD[k])}</div></div>{logo}{sub}</div>')
if __name__ == "__main__":
    render({k: frame(k) for k in HEAD}, HERE / "frames-v1", 1080, 1920)
    from PIL import Image
    s = Image.new("RGB", (4 * 272, 2 * 484), "white")
    for i in range(8):
        s.paste(Image.open(HERE / "frames-v1" / f"0{i+1}.png").convert("RGB").resize((270, 480)), ((i % 4) * 272, (i // 4) * 484))
    s.save(HERE / "S6-frames-v1-sheet.png")
