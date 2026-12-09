"""S2 v4 (owner feedback 07/12 22:36, builds on v3 22:25): hook screen 'BẠN CÓ THẬT SỰ LƯỜI?' on green; natural female voice copy;
structure lười A/B/C (each with its 'big version') -> 2-minute rule from Atomic Habits (green screen) -> A/B/C fixes -> close.
FRAMES ONLY until owner approves. Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/S2/build_s2_v3.py"""
import sys, pathlib, re, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, GREEN, FOREST, MINT, CREAM, BRASS, WHITE

VO = [
 ("01", "Bạn có thật sự lười?"),
 ("02", "Không hẳn. Đôi khi, bạn chỉ ngại làm việc quá nặng thôi."),
 ("03", "Bạn lười tập thể dục, vì bạn nghĩ tập thể dục là phải dành một tiếng ở phòng gym."),
 ("04", "Bạn lười học kỹ năng mới, vì bạn nghĩ học là phải theo hết một khóa ba tháng."),
 ("05", "Bạn lười dọn nhà, vì bạn nghĩ dọn nhà là phải dọn cả căn nhà."),
 ("06", "Việc to quá thì mình né thôi. Đó không hẳn là lười đâu."),
 ("07", "Tất cả những gì bạn cần là dành hai phút làm một điều thật nhỏ liên quan tới việc đó."),
 ("07b", "Đây là một trong những mẹo hình thành thói quen của James Clear, tác giả cuốn Atomic Habits."),
 ("08", "Muốn tập chạy? Hôm nay chỉ cần vài bước đi bộ."),
 ("09", "Muốn học điều mới? Hôm nay chỉ cần nghe một phần bài học."),
 ("10", "Muốn dọn nhà? Hãy bắt đầu từ việc lau một chiếc bàn."),
 ("11", "Bạn không lười đâu. Chỉ cần bắt đầu bằng một việc đủ nhỏ thôi."),
 ("12", "Bước hai phút của bạn là gì? Kể mình nghe nhé."),
]
EXTRA = {"Atomic": 3, "Habits": 2, "James": 1, "Clear": 1, "gym": 1}
def dur(line):
    w = re.findall(r"[\wÀ-ỹ]+", line); s = sum(EXTRA.get(x, 1) for x in w)
    return round(s / 3.6 + line.count(",") * .15 + line.count(".") * .3 + line.count(":") * .2 + line.count("?") * .3 + .1, 2), s

def sub(text, dark=False):
    i = text.rfind(" ")
    if i > 0: text = text[:i] + "&nbsp;" + text[i+1:]
    bg, fg = (CREAM, FOREST) if dark else (FOREST, WHITE)
    return f'<div style="position:absolute;left:90px;right:90px;bottom:440px;text-align:center"><span style="display:inline-block;background:{bg};color:{fg};font-weight:600;font-size:54px;line-height:1.3;padding:20px 34px;border-radius:24px;max-width:900px">{text}</span></div>'

GROUND = 1110
def scene(steps=(), dot=None, ghost=None, ground=GROUND, line=FOREST):
    """steps: (x, w, h, label, fill, text_color). dot: (x, step_index or None, color)."""
    o = [f'<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">',
         f'<line x1="70" y1="{ground}" x2="1010" y2="{ground}" stroke="{line}" stroke-width="8" stroke-linecap="round"/>']
    if ghost:
        x, w, h = ghost
        o.append(f'<rect x="{x}" y="{ground-h}" width="{w}" height="{h}" fill="none" stroke="{line}" stroke-width="6" stroke-dasharray="18 14" opacity=".5"/>')
    for x, w, h, label, fill, tc in steps:
        o.append(f'<rect x="{x}" y="{ground-h}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{line}" stroke-width="6"/>')
        for j, part in enumerate(label.split("|") if label else []):
            n = len(label.split("|")); y = ground - h/2 + 16 + (j - (n-1)/2) * 52
            o.append(f'<text x="{x+w/2}" y="{y}" text-anchor="middle" font-family="M" font-weight="700" font-size="42" fill="{tc}">{part}</text>')
    if dot:
        x, on, col = dot
        y = ground - (steps[on][2] if on is not None else 0) - 30
        o.append(f'<circle cx="{x}" cy="{y}" r="30" fill="{col}"/>')
    o.append('</svg>'); return "".join(o)

C, F, G_, E = '<div class="f cream">', '<div class="f forest">', '<div class="f green">', '</div>'
HEAD = 'position:absolute;left:90px;right:90px;top:250px'
t = dict(VO)
def lazy(title, why, big_label, h):
    return C + f'<div style="{HEAD}"><div class="h1" style="font-size:84px">{title}</div><div class="h3" style="margin-top:18px;opacity:.7">{why}</div></div>' \
        + scene([(420, 500, h, big_label, GREEN, WHITE)], dot=(300, None, FOREST)) + sub(t[k_]) + E
P = {}
P["01"] = G_ + f'<div style="{HEAD};top:560px"><div class="h1" style="font-size:132px;line-height:1.12">BẠN CÓ<br>THẬT SỰ<br>LƯỜI?</div></div>' + scene(dot=(250, None, WHITE), line=WHITE, ground=1180) + E
P["02"] = C + f'<div style="{HEAD}"><div class="h1" style="font-size:110px">Không hẳn.</div><div class="h2" style="font-size:72px;margin-top:20px">Đôi khi, bạn chỉ ngại làm việc quá nặng thôi.</div></div>' + scene([(420, 500, 470, "", GREEN, WHITE)], dot=(300, None, FOREST)) + E
for k_, title, why, lab, h in (("03", "Lười tập thể dục", "vì nghĩ phải dành<br>1 tiếng ở phòng gym", "1 tiếng|phòng gym", 440),
                               ("04", "Lười học<br>kỹ năng mới", "vì nghĩ phải học hết<br>khóa 3 tháng", "khóa học|3 tháng", 400),
                               ("05", "Lười dọn nhà", "vì nghĩ phải dọn<br>cả căn nhà", "cả căn|nhà", 460)):
    P[k_] = lazy(title, why, lab, h)
P["06"] = C + f'<div style="{HEAD}"><div class="lbl" style="color:{GREEN}">dành cho người chưa bắt đầu</div><div class="h3" style="margin-top:20px">Việc to quá thì mình né.</div><div class="h1" style="font-size:92px;margin-top:6px">Không hẳn là <span class="uline">lười</span>&nbsp;<span class="dot" style="width:34px;height:34px"></span></div></div>' \
    + scene([(110, 260, 330, "1 tiếng|gym", GREEN, WHITE), (410, 260, 380, "khóa|3 tháng", GREEN, WHITE), (710, 260, 350, "cả căn|nhà", GREEN, WHITE)]) + sub(t["06"]) + E
P["07"] = G_ + f'<div style="{HEAD}"><div class="lbl" style="color:{MINT}">Atomic Habits · James Clear</div><div class="h1" style="font-size:112px;margin-top:20px">Quy tắc 2 phút</div><div class="h3" style="margin-top:20px;color:{MINT}">Dành 2 phút<br>cho một việc thật nhỏ.</div></div>' \
    + scene([(420, 500, 130, "2 phút", MINT, FOREST)], dot=(300, None, WHITE), ghost=(420, 500, 360), line=WHITE, ground=1060) + sub(t["07"], dark=True) + E
P["07b"] = G_ + f'<div style="{HEAD};top:400px"><div class="lbl" style="color:{MINT}">mẹo hình thành thói quen</div><div class="h1" style="font-size:112px;margin-top:24px">Quy tắc 2 phút</div><div class="h2" style="margin-top:40px;color:{MINT}">James Clear</div><div class="h3" style="margin-top:8px">tác giả <i>Atomic Habits</i></div></div>' + scene([(420, 500, 130, "2 phút", MINT, FOREST)], dot=(670, 0, WHITE), line=WHITE, ground=1060) + sub(t["07b"], dark=True) + E
for k_, old, new in (("08", "1 tiếng phòng gym", "Đi bộ<br>vài bước."), ("09", "khóa học 3 tháng", "Nghe một phần<br>bài học."), ("10", "cả căn nhà", "Lau một<br>chiếc bàn.")):
    P[k_] = C + f'<div style="{HEAD}"><div class="h3" style="opacity:.5"><s>{old}</s></div><div class="h1" style="font-size:104px;margin-top:10px">{new}</div></div>' \
        + scene([(420, 500, 130, "2 phút", GREEN, WHITE)], dot=(670, 0, FOREST), ghost=(420, 500, 460)) + sub(t[k_]) + E
P["11"] = F + f'<div style="{HEAD}"><div class="h1" style="font-size:104px">Bạn không lười.</div><div class="h2" style="margin-top:20px;color:{MINT}">Chỉ cần bắt đầu<br>bằng một việc đủ nhỏ.</div></div>' \
    + scene([(240, 200, 120, "", GREEN, WHITE), (440, 200, 240, "", "none", WHITE), (640, 200, 360, "", "none", WHITE)], dot=(340, 0, MINT), line=MINT) + sub(t["11"], dark=True) + E
P["12"] = G_ + f'<div style="{HEAD};top:380px;text-align:center"><div class="h1">Bước 2 phút<br>của bạn<br>là gì?</div><div class="h3" style="margin-top:24px;color:{MINT}">Kể mình nghe nhé.</div></div>' \
    + scene([(440, 200, 110, "", FOREST, WHITE)], dot=(540, 0, WHITE), line=WHITE, ground=1240) \
    + '<div style="position:absolute;left:0;right:0;bottom:470px;display:flex;justify-content:center"><div class="logo"><span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div></div>' + E

if __name__ == "__main__":
    out = HERE / "frames-v4"; render(P, out, 1080, 1920)
    tot, tl = 0, []
    for k, l in VO:
        d, s = dur(l); tl.append([k, round(tot, 1), round(tot + d, 1), s, l]); tot += d
    (out / "timing.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1))
    from PIL import Image
    ks = [k for k, _ in VO]
    for n, g in enumerate([ks[:6], ks[6:]]):
        im = Image.new("RGB", (300 * len(g) + 12 * (len(g) - 1), 533), "white")
        for i, k in enumerate(g): im.paste(Image.open(out / f"{k}.png").resize((300, 533)), (i * 312, 0))
        im.save(out / f"S2-v4-frames-{n+1}.png")
    print(json.dumps(tl, ensure_ascii=False)); print("total", round(tot + .25, 1))
