"""S4 video v1: frames (nền + tiêu đề + logo, không phụ đề) + zoom/crossfade (nc_render) + lớp phụ đề PNG gắn giờ theo giọng thật.
Giọng + nhạc: voice-music.mp3 (VieNeu Duyên Hà My + Poor, But Happy 18%), 57,4 s.
Biên cảnh = giữa các quãng nghỉ giữa đoạn (đường bao RMS 25 ms). Giờ chunk phụ đề = chia theo số âm tiết trong khoảng nói của từng cảnh.
Chạy từ gốc repo: python3 nghichamofficial/2-inputs/atomic-habits/S4/build_s4_video.py <out.mp4>"""
import sys, pathlib, tempfile, subprocess
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render")); sys.path.insert(0, str(HERE))
from playwright.sync_api import sync_playwright
import nc_render as r
import build_s4 as b
OUT = sys.argv[1]; AUDIO = HERE / "voice-music.mp3"
B = [0, 2.88, 7.48, 19.78, 30.38, 37.94, 48.91, 57.384]            # biên cảnh (s)
SPEECH = {"01": (0.15, 2.65), "02": (3.1, 7.08), "03": (7.88, 19.5), "04": (20.05, 30.15), "05": (30.62, 37.5), "06": (38.38, 48.62), "07": (49.2, 55.6)}
SYL = {"01": [9], "02": [16], "03": [6, 15, 12, 6], "04": [4, 11, 10, 7], "05": [11, 8, 8], "06": [6, 6, 9, 9, 6], "07": [9, 5, 6, 5]}
subs = []
for k, (s0, s1) in SPEECH.items():
    n = SYL[k]; assert len(n) == len(b.SUBS[k]), k
    t, tot = s0, sum(n)
    for i, x in enumerate(n):
        e = t + (s1 - s0) * x / tot
        subs.append((k, i, round(t - 0.05, 2), round(e + (0.12 if i == len(n) - 1 else 0), 2))); t = e
keys = sorted(b.HEAD)
tmp = pathlib.Path(tempfile.mkdtemp())
r.render({k: b.frame(k, nosub=True) for k in keys}, tmp, 1080, 1920)
raw = tmp / "raw.mp4"
r.video([tmp / f"{k}.png" for k in keys], [B[i + 1] - B[i] for i in range(7)], raw, xf=0.25, audio=AUDIO)
css = r.base_css(); pngs = []
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1920})
    for n, (k, c, s, e) in enumerate(subs):
        dark = k in b.DARK; bg, fg = ("rgba(255,255,255,.94)", r.FOREST) if dark else ("rgba(30,57,50,.92)", r.WHITE)
        subh = 300 if k == "07" else 380
        html = (f'<div style="width:1080px;height:1920px;position:relative"><div style="position:absolute;left:100px;right:100px;top:1100px;height:{subh}px;'
                f'display:flex;align-items:center;justify-content:center"><span style="background:{bg};color:{fg};font-weight:600;font-size:50px;'
                f'line-height:1.32;padding:22px 36px;border-radius:26px;text-align:center">{b.nb(b.SUBS[k][c])}</span></div></div>')
        pg.set_content(f"<html><head><style>{css}html,body{{background:transparent}}</style></head><body>{html}</body></html>")
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(60)
        f = tmp / f"sub{n}.png"; pg.screenshot(path=str(f), omit_background=True); pngs.append(f)
    br.close()
args = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw)]
for f in pngs: args += ["-i", str(f)]
fc, last = [], "0:v"
for n, (k, c, s, e) in enumerate(subs):
    fc.append(f"[{last}][{n + 1}:v]overlay=enable='between(t,{s},{e})'[o{n}]"); last = f"o{n}"
args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", OUT]
subprocess.run(args, check=True); print(OUT, [(k, c, s, e) for k, c, s, e in subs][:3])
