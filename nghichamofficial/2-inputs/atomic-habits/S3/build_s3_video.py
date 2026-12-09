"""S3 video: frames (nền + tiêu đề, không phụ đề) + zoom/crossfade (nc_render) + lớp phụ đề PNG gắn giờ theo giọng.
Run: python3 build_s3_video.py <out.mp4>"""
import sys, pathlib, tempfile, subprocess
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render")); sys.path.insert(0, str(HERE))
from playwright.sync_api import sync_playwright
import nc_render as r
import build_s3 as b
AUDIO = HERE / "voice-music.mp3"; OUT = sys.argv[1]
B = [0, 3.0, 8.6, 17.9, 22.8, 27.4, 34.5, 45.3, 51.5, 55.838]   # biên cảnh (s), đo từ quãng nghỉ của giọng
SUBS = [  # (cảnh, chunk, bắt đầu, kết thúc)
 ("02",0,3.05,6.30),("02",1,6.30,8.50),
 ("03",0,8.85,11.80),("03",1,11.80,15.30),("03",2,15.30,17.85),
 ("04",0,18.15,19.60),("04",1,19.60,22.75),
 ("05",0,22.95,27.35),
 ("06",0,27.60,30.90),("06",1,30.90,34.45),
 ("07",0,34.75,37.40),("07",1,37.40,40.50),("07",2,40.60,42.70),("07",3,42.70,45.25),
 ("08",0,45.50,49.00),("08",1,49.00,51.45),
 ("09",0,51.70,54.40),("09",1,54.40,55.80),
]
keys = sorted(b.S)
saved = {k: b.S[k]["sub"] for k in keys}
for k in keys: b.S[k]["sub"] = []          # khung nền không phụ đề
tmp = pathlib.Path(tempfile.mkdtemp())
r.render({k: b.frame(k) for k in keys}, tmp, 1080, 1920)
for k in keys: b.S[k]["sub"] = saved[k]
raw = tmp / "raw.mp4"
r.video([tmp / f"{k}.png" for k in keys], [B[i + 1] - B[i] for i in range(9)], raw, xf=0.25, audio=AUDIO)
def sub_html(k, text):
    i = text.rfind(" "); text = text[:i] + "&nbsp;" + text[i + 1:]
    bg, fg = ("rgba(255,255,255,.94)", r.FOREST) if k in ("01","04","08","09") else ("rgba(30,57,50,.92)", r.WHITE)
    return (f'<div style="width:1080px;height:1920px;position:relative"><div style="position:absolute;left:80px;right:80px;top:1100px;height:380px;'
            f'display:flex;align-items:center;justify-content:center"><span style="background:{bg};color:{fg};font-weight:600;font-size:50px;'
            f'line-height:1.32;padding:22px 36px;border-radius:26px;text-align:center">{text}</span></div></div>')
css = r.base_css(); pngs = []
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1920})
    for n, (k, c, s, e) in enumerate(SUBS):
        pg.set_content(f"<html><head><style>{css}html,body{{background:transparent}}</style></head><body>{sub_html(k, saved[k][c])}</body></html>")
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(60)
        f = tmp / f"sub{n}.png"; pg.screenshot(path=str(f), omit_background=True); pngs.append(f)
    br.close()
args = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw)]
for f in pngs: args += ["-i", str(f)]
fc, last = [], "0:v"
for n, (k, c, s, e) in enumerate(SUBS):
    fc.append(f"[{last}][{n + 1}:v]overlay=enable='between(t,{s},{e})'[o{n}]"); last = f"o{n}"
args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", OUT]
subprocess.run(args, check=True); print(OUT)
