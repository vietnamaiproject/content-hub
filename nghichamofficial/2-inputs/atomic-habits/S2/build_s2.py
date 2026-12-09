"""S2 / Video #01 (A01) pilot: visual prototype, hook X (TikTok) and hook Y (YouTube Shorts).
Body scenes are byte-identical between the two versions; only scene 01 differs.
No voice-over yet (TTS not chosen, G3 pending): the MP4s are VISUAL PROTOTYPES with a silent track.
Run from repo root:  python3 nghichamofficial/2-inputs/atomic-habits/S2/build_s2.py
"""
import sys, pathlib, json, time, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, video, GREEN, FOREST, MINT, CREAM, BRASS, WHITE

HOOK = {"X": "Bạn không lười. Việc đầu tiên quá lớn.", "Y": "Mở laptop rồi, sao vẫn chưa làm?"}
HOOK_HTML = {"X": "Bạn không lười.<br>Việc đầu tiên<br>quá lớn.", "Y": "Mở laptop rồi,<br>sao vẫn<br>chưa làm?"}
# (id, voice-over line = subtitle, scene html builder key)
VO = [
 ("s02", "Bạn định tập thể dục, viết lại CV, dọn căn phòng."),
 ("s03", "Nhưng trong đầu, mỗi việc là cả một ngọn núi."),
 ("s04", "Thế là mở máy, nhìn một lúc, rồi cầm điện thoại."),
 ("s05", "Nhiều khi, đó không phải lười."),
 ("s06", "Mà là bước đầu tiên quá nặng, nên ta né nó."),
 ("s07", "Đây là lúc chưa bắt đầu, không phải bắt đầu rồi bỏ."),
 ("s08", "Thử thu việc đó còn hai phút. Đây là một mẹo của James Clear."),
 ("s09", "Không phải tập thể dục, mà là trải thảm ra."),
 ("s10", "Không phải viết lại CV, mà là mở file, sửa một dòng."),
 ("s11", "Gắn vào việc bạn vẫn làm: cà phê sáng xong là làm."),
 ("s12", "Hai phút chỉ là cánh cửa."),
 ("s13", "Việc hai phút của bạn là gì?"),
]
EXTRA = {"CV": 2, "James": 1, "Clear": 1, "file": 1, "laptop": 2}
RATE = 3.6  # syllables/s, assumption from build.py; recalc at G3 with real voice

def dur(line, pad=0.1):
    w = re.findall(r"[\wÀ-ỹ]+", line); s = sum(EXTRA.get(x, 1) for x in w)
    return round(s / RATE + line.count(",") * .15 + line.count(".") * .3 + line.count(":") * .2 + pad, 2), s

def sub(text, dark=False):
    i = text.rfind(" "); text = text[:i] + "&nbsp;" + text[i+1:]  # no orphan last word
    bg, fg = (CREAM, FOREST) if dark else (FOREST, WHITE)
    return f'<div style="position:absolute;left:90px;right:90px;bottom:440px;text-align:center"><span style="display:inline-block;background:{bg};color:{fg};font-weight:600;font-size:58px;line-height:1.3;padding:20px 34px;border-radius:24px;max-width:900px">{text}</span></div>'

def card(t, rot):
    return f'<div style="background:{WHITE};border:5px solid {FOREST};border-radius:28px;padding:34px 40px;font-weight:700;font-size:70px;transform:rotate({rot}deg);box-shadow:14px 14px 0 {MINT};width:760px">☐ {t}</div>'

C = '<div class="f cream">'; F = '<div class="f forest">'; G_ = '<div class="f green">'; E = '</div>'
TOP = 'position:absolute;left:90px;right:90px;top:300px'
LAPTOP = f'''<svg width="760" height="560" viewBox="0 0 760 560"><rect x="110" y="40" width="540" height="340" rx="22" fill="{WHITE}" stroke="{FOREST}" stroke-width="10"/>
<rect x="150" y="80" width="460" height="40" rx="10" fill="{MINT}"/><rect x="150" y="150" width="300" height="24" rx="8" fill="{MINT}"/><rect x="150" y="196" width="360" height="24" rx="8" fill="{MINT}"/>
<path d="M60 400 H700 L740 450 H20 Z" fill="{FOREST}"/>
<g transform="translate(560 250) rotate(-12)"><rect width="150" height="270" rx="26" fill="{GREEN}" stroke="{FOREST}" stroke-width="8"/><rect x="18" y="30" width="114" height="200" rx="10" fill="{MINT}"/></g></svg>'''
MOUNTAIN = f'''<svg width="900" height="620" viewBox="0 0 900 620"><path d="M40 600 L330 150 L470 330 L600 90 L860 600 Z" fill="none" stroke="{MINT}" stroke-width="12" stroke-linejoin="round"/>
<circle cx="120" cy="590" r="26" fill="{WHITE}"/></svg>'''
DOORS = f'''<svg width="900" height="640" viewBox="0 0 900 640"><rect x="60" y="40" width="380" height="580" rx="10" fill="none" stroke="{FOREST}" stroke-width="10" opacity=".35"/>
<text x="250" y="340" text-anchor="middle" font-family="M" font-weight="700" font-size="56" fill="{FOREST}" opacity=".45">cả việc</text>
<rect x="580" y="380" width="170" height="240" rx="8" fill="{GREEN}"/><circle cx="725" cy="505" r="10" fill="{WHITE}"/>
<text x="665" y="350" text-anchor="middle" font-family="M" font-weight="800" font-size="64" fill="{FOREST}">2 phút</text></svg>'''

def body():
    t = dict(VO)
    return {
     "s02": C+f'<div style="{TOP};display:flex;flex-direction:column;gap:46px;align-items:center">{card("Tập thể dục",-3)}{card("Viết lại CV",2)}{card("Dọn căn phòng",-1.5)}</div>'+sub(t["s02"])+E,
     "s03": F+f'<div style="{TOP};text-align:center"><div class="lbl" style="color:{MINT}">trong đầu</div><div style="margin-top:40px">{MOUNTAIN}</div><div class="h3" style="color:{MINT};margin-top:10px">từ đâu? bao lâu? làm sao cho đúng?</div></div>'+sub(t["s03"],dark=True)+E,
     "s04": C+f'<div style="{TOP};display:flex;justify-content:center;padding-top:80px">{LAPTOP}</div>'+sub(t["s04"])+E,
     "s05": C+f'<div style="{TOP};padding-top:180px"><div class="h1">Không phải<br><span style="text-decoration:line-through;text-decoration-thickness:12px;text-decoration-color:{GREEN}">lười.</span></div></div>'+sub(t["s05"])+E,
     "s06": C+f'<div style="{TOP};padding-top:180px"><div class="h1">Bước đầu<br><span class="uline">quá nặng</span> <span class="dot" style="width:40px;height:40px"></span></div></div>'+sub(t["s06"])+E,
     "s07": F+f'<div style="{TOP};padding-top:160px"><div class="lbl" style="color:{MINT}">video này dành cho</div><div class="h2" style="margin-top:34px">Người <u style="text-decoration-color:{MINT};text-underline-offset:14px">chưa bắt đầu</u></div><div class="h3" style="margin-top:40px;color:{MINT}">không phải người bắt đầu rồi bỏ</div></div>'+sub(t["s07"],dark=True)+E,
     "s08": C+f'<div style="{TOP};display:flex;justify-content:center;padding-top:60px">{DOORS}</div><div style="position:absolute;left:90px;top:1080px;font-weight:600;font-size:36px;opacity:.7">mẹo của James Clear: quy tắc 2 phút</div>'+sub(t["s08"])+E,
     "s09": C+f'<div style="{TOP};padding-top:120px"><div class="h3" style="opacity:.45;text-decoration:line-through">Tập thể dục</div><div class="h1" style="margin-top:30px;color:{GREEN}">Trải thảm ra.</div></div>'+sub(t["s09"])+E,
     "s10": C+f'<div style="{TOP};padding-top:120px"><div class="h3" style="opacity:.45;text-decoration:line-through">Viết lại CV</div><div class="h1" style="margin-top:30px;color:{GREEN}">Mở file,<br>sửa một dòng.</div></div>'+sub(t["s10"])+E,
     "s11": F+f'<div style="{TOP};padding-top:160px;text-align:center"><div class="h2">Cà phê sáng xong</div><div class="h1" style="color:{MINT};margin:24px 0">↓</div><div class="h2">2 phút</div></div>'+sub(t["s11"],dark=True)+E,
     "s12": C+f'<div style="{TOP};display:flex;justify-content:center;padding-top:120px"><svg width="300" height="460"><rect x="40" y="20" width="220" height="420" rx="10" fill="{GREEN}"/><circle cx="225" cy="240" r="14" fill="{WHITE}"/></svg></div>'+sub(t["s12"])+E,
     "s13": G_+f'<div style="{TOP};padding-top:220px;text-align:center"><div class="h1">Việc 2 phút<br>của bạn<br>là gì?</div></div><div style="position:absolute;left:0;right:0;bottom:470px;display:flex;justify-content:center"><div class="logo"><span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div></div>'+E,
    }

def hook(v):
    return C+f'<div style="position:absolute;left:90px;right:90px;top:520px"><div class="h1" style="font-size:108px">{HOOK_HTML[v]}</div></div>'+E

if __name__ == "__main__":
    t0 = time.time(); out = HERE / "frames"; prev = HERE / "preview"; prev.mkdir(exist_ok=True)
    pages = {"s01_hookX": hook("X"), "s01_hookY": hook("Y"), **body()}
    render(pages, out, 1080, 1920); t1 = time.time()
    order = [k for k, _ in VO]; ds = {k: dur(l)[0] for k, l in VO}
    log = {"render_s": round(t1 - t0, 1)}
    for v, plat in (("X", "tiktok-fbreels"), ("Y", "shorts")):
        fr = [out / f"s01_hook{v}.png"] + [out / f"{k}.png" for k in order]
        du = [dur(HOOK[v], pad=0)[0]] + [ds[k] for k in order]
        mp4 = prev / f"S2-hook{v}-{plat}-VISUAL-PROTOTYPE-no-voice.mp4"
        tt = time.time(); total = video(fr, du, mp4)
        log[f"hook{v}"] = {"file": mp4.name, "duration_s": round(total, 2), "encode_s": round(time.time() - tt, 1), "scene_durations": du}
    log["total_s"] = round(time.time() - t0, 1)
    (HERE / "build-log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1))
    print(json.dumps(log, ensure_ascii=False))
