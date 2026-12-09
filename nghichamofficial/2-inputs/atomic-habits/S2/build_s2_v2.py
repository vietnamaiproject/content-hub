"""S2 v2 (owner feedback 07/12): new hook X, 3 examples (tập thể dục / học kỹ năng mới / dọn nhà),
one visual motif (the step) across all frames. FRAMES ONLY until owner approves; video later.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/S2/build_s2_v2.py"""
import sys, pathlib, re, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, GREEN, FOREST, MINT, CREAM, BRASS, WHITE

# (id, voice-over = subtitle)
VO = [
 ("h1", "Lười?"),
 ("h2", "Không. Bước đầu tiên quá nặng."),
 ("s03", "Lười tập thể dục. Lười học kỹ năng mới. Lười dọn nhà."),
 ("s04", "Nhưng thứ bạn né là bản to nhất: một tiếng ở phòng gym, một khóa học ba tháng, cả căn nhà."),
 ("s05", "Bước đầu cao quá, nên ta chưa bắt đầu. Nhiều khi, đó không phải lười."),
 ("s06", "Cách gỡ: hạ bước đầu xuống còn hai phút. Đây là mẹo của James Clear."),
 ("s07", "Tập thể dục: chỉ cần mặc đồ tập vào."),
 ("s08", "Học kỹ năng mới: mở bài đầu tiên, học hai phút."),
 ("s09", "Dọn nhà: dọn đúng một mặt bàn."),
 ("s10", "Bạn không lười. Bạn chỉ cần một bước đủ thấp."),
 ("s11", "Bước hai phút của bạn là gì?"),
]
EXTRA = {"James": 1, "Clear": 1, "gym": 1}
def dur(line, pad=0.1):
    w = re.findall(r"[\wÀ-ỹ]+", line); s = sum(EXTRA.get(x, 1) for x in w)
    return round(s / 3.6 + line.count(",") * .15 + line.count(".") * .3 + line.count(":") * .2 + line.count("?") * .3 + pad, 2), s

def sub(text, dark=False):
    i = text.rfind(" ")
    if i > 0: text = text[:i] + "&nbsp;" + text[i+1:]
    bg, fg = (CREAM, FOREST) if dark else (FOREST, WHITE)
    return f'<div style="position:absolute;left:90px;right:90px;bottom:440px;text-align:center"><span style="display:inline-block;background:{bg};color:{fg};font-weight:600;font-size:56px;line-height:1.3;padding:20px 34px;border-radius:24px;max-width:900px">{text}</span></div>'

GROUND = 1110  # y of the ground line in every frame (visual anchor)
def scene(steps, dot=None, ghost=None, w=1080, ground=GROUND, fg=FOREST, fill=GREEN):
    """steps: list of (x, width, height, label, style). dot: (x, on_top_of_step_index or None)."""
    out = [f'<svg width="{w}" height="1920" viewBox="0 0 {w} 1920" style="position:absolute;left:0;top:0">',
           f'<line x1="70" y1="{ground}" x2="{w-70}" y2="{ground}" stroke="{fg}" stroke-width="8" stroke-linecap="round"/>']
    if ghost:
        x, sw, h = ghost
        out.append(f'<rect x="{x}" y="{ground-h}" width="{sw}" height="{h}" fill="none" stroke="{fg}" stroke-width="6" stroke-dasharray="18 14" opacity=".45"/>')
    for i, (x, sw, h, label, style) in enumerate(steps):
        f_ = fill if style == "solid" else ("none" if style == "outline" else MINT)
        out.append(f'<rect x="{x}" y="{ground-h}" width="{sw}" height="{h}" rx="6" fill="{f_}" stroke="{fg}" stroke-width="6"/>')
        if label:
            tc = WHITE if style == "solid" else fg
            ly = ground - h/2 + 16
            col = tc
            out.append(f'<text x="{x+sw/2}" y="{ly}" text-anchor="middle" font-family="M" font-weight="700" font-size="44" fill="{col}">{label}</text>')
    if dot:
        x, on = dot
        y = ground - (steps[on][2] if on is not None else 0) - 30
        out.append(f'<circle cx="{x}" cy="{y}" r="30" fill="{BRASS if False else fg}"/>')
    out.append('</svg>')
    return "".join(out)

C = '<div class="f cream">'; F = '<div class="f forest">'; G_ = '<div class="f green">'; E = '</div>'
HEAD = 'position:absolute;left:90px;right:90px;top:250px'
t = dict(VO)
TALL = 500
P = {
 # 0–1.0s: one word, huge, a question that hits the viewer's self-image
 "h1": C + f'<div style="{HEAD};top:520px"><div class="h1" style="font-size:230px">Lười?</div></div>' + scene([], dot=(250, None)) + E,
 # 1.0–3.0s: answer + the image that carries the whole video: a step taller than you
 "h2": C + f'<div style="{HEAD}"><div class="h3" style="opacity:.5"><s>Lười?</s> Không.</div><div class="h1" style="font-size:104px;margin-top:10px">Bước đầu tiên<br>quá nặng.</div></div>'
       + scene([(420, 500, TALL, "", "solid")], dot=(300, None)) + E,
 "s03": C + f'<div style="{HEAD}"><div class="lbl" style="color:{GREEN}">bạn hoãn mãi</div></div>'
       + scene([(110, 260, 380, "", "mint"), (410, 260, 470, "", "mint"), (710, 260, 420, "", "mint")])
       + f'<div style="position:absolute;left:110px;width:860px;top:{GROUND-230}px;display:flex;justify-content:space-between;text-align:center;font-weight:700;font-size:40px;line-height:1.25"><span style="width:260px">Tập<br>thể dục</span><span style="width:260px">Học kỹ<br>năng mới</span><span style="width:260px">Dọn<br>nhà</span></div>'
       + sub(t["s03"]) + E,
 "s04": C + f'<div style="{HEAD}"><div class="h2">Thứ bạn né là<br><span style="color:{GREEN}">bản to nhất.</span></div></div>'
       + scene([(110, 260, 460, "", "solid"), (410, 260, 540, "", "solid"), (710, 260, 500, "", "solid")])
       + f'<div style="position:absolute;left:110px;width:860px;top:{GROUND-250}px;display:flex;justify-content:space-between;text-align:center;font-weight:700;font-size:40px;color:{WHITE};line-height:1.25"><span style="width:260px">1 tiếng<br>phòng gym</span><span style="width:260px">khóa học<br>3 tháng</span><span style="width:260px">cả căn<br>nhà</span></div>'
       + sub(t["s04"]) + E,
 "s05": C + f'<div style="{HEAD}"><div class="lbl" style="color:{GREEN}">dành cho người chưa bắt đầu</div><div class="h3" style="margin-top:20px;opacity:.6">Không phải lười.</div><div class="h1" style="font-size:104px;margin-top:6px">Bước đầu<br><span class="uline">cao quá</span> <span class="dot" style="width:36px;height:36px"></span></div></div>'
       + scene([(420, 500, 440, "", "solid")], dot=(300, None)) + sub(t["s05"]) + E,
 "s06": C + f'<div style="{HEAD}"><div class="h1" style="font-size:104px">Hạ bước đầu<br>còn <span style="color:{GREEN}">2 phút</span>.</div><div class="body" style="margin-top:20px;opacity:.75">mẹo của James Clear: quy tắc 2 phút</div></div>'
       + scene([(420, 500, 130, "2 phút", "solid")], dot=(300, None), ghost=(420, 500, TALL)) + sub(t["s06"]) + E,
 "s07": C + f'<div style="{HEAD}"><div class="h3" style="opacity:.5"><s>1 tiếng phòng gym</s></div><div class="h1" style="font-size:104px;margin-top:10px">Mặc đồ tập vào.</div></div>'
       + scene([(420, 500, 130, "2 phút", "solid")], dot=(670, 0), ghost=(420, 500, TALL)) + sub(t["s07"]) + E,
 "s08": C + f'<div style="{HEAD}"><div class="h3" style="opacity:.5"><s>khóa học 3 tháng</s></div><div class="h1" style="font-size:104px;margin-top:10px">Mở bài đầu,<br>học 2 phút.</div></div>'
       + scene([(420, 500, 130, "2 phút", "solid")], dot=(670, 0), ghost=(420, 500, TALL)) + sub(t["s08"]) + E,
 "s09": C + f'<div style="{HEAD}"><div class="h3" style="opacity:.5"><s>cả căn nhà</s></div><div class="h1" style="font-size:104px;margin-top:10px">Dọn một<br>mặt bàn.</div></div>'
       + scene([(420, 500, 130, "2 phút", "solid")], dot=(670, 0), ghost=(420, 500, TALL)) + sub(t["s09"]) + E,
 "s10": F + f'<div style="{HEAD}"><div class="h1" style="font-size:104px">Bạn không lười.</div><div class="h2" style="margin-top:20px;color:{MINT}">Bạn chỉ cần một bước đủ thấp.</div></div>'
       + scene([(240, 200, 120, "", "solid"), (440, 200, 240, "", "outline"), (640, 200, 360, "", "outline")], dot=(340, 0), fg=MINT) + sub(t["s10"], dark=True) + E,
 "s11": G_ + f'<div style="{HEAD};top:380px;text-align:center"><div class="h1">Bước 2 phút<br>của bạn<br>là gì?</div></div>' + scene([(440, 200, 110, "", "solid")], dot=(540, 0), ground=1180, fg=WHITE, fill=FOREST) + f'<div style="position:absolute;left:0;right:0;bottom:470px;display:flex;justify-content:center"><div class="logo"><span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div></div>' + E,
}
if __name__ == "__main__":
    out = HERE / "frames-v2"; render(P, out, 1080, 1920)
    rows = [(k, l, *dur(l, pad=0 if k in ("h1", "h2") else .1)) for k, l in VO]
    tot = 0; tl = []
    for k, l, d, s in rows: tl.append((k, round(tot, 1), round(tot + d, 1), s, l)); tot += d
    (HERE / "frames-v2" / "timing.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1))
    print(json.dumps(tl, ensure_ascii=False)); print("total", round(tot + .25, 1))
