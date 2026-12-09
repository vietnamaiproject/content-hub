"""S5 video: ChatGPT backgrounds + headline layer (zoom/crossfade via nc_render) + timed subtitle layers (transparent PNG overlay).
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/S5/build_s5_video.py <out.mp4>"""
import sys, pathlib, base64, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render")); sys.path.insert(0, str(HERE))
from playwright.sync_api import sync_playwright
import nc_render as r
from nc_render import FOREST, WHITE
from build_s5_v2 import HEAD, DARK, SIZE
AUDIO = HERE / "voice-music.mp3"; OUT = sys.argv[1]
# scene boundaries (s) measured from the voice file's pauses
B = [0, 3.52, 10.48, 14.50, 19.85, 24.80, 31.85, 38.00, 41.52]
# subtitle chunks: (start, end, text, dark_scene)
SUBS = [
 (0.15, 3.50, "Bạn mua ba khóa học rồi, sao vẫn chưa giỏi lên?"),
 (3.60, 7.90, "Đôi khi, mua khóa học khiến bạn có cảm giác mình đang tiến bộ."),
 (7.90, 10.45, "Nhưng chuẩn bị chưa phải là thực hành."),
 (10.50, 14.45, "Thay vì mua thêm một khóa học, hãy nói ba câu tiếng Anh."),
 (14.55, 19.80, "Thay vì tải thêm một ứng dụng từ vựng, hãy tự đặt ba câu với từ mới."),
 (19.90, 24.75, "Thay vì gom thêm tài liệu, hãy nghe một đoạn ngắn rồi tự kể lại."),
 (24.85, 26.40, "Thử ngay nhé."),
 (26.40, 28.00, "Tạm dừng video,"),
 (28.00, 31.80, "dành hai phút nói ba câu tiếng Anh về ngày hôm nay của bạn."),
 (31.90, 34.30, "Khóa học cho bạn kiến thức và định hướng."),
 (34.30, 38.00, "Nhưng bạn chỉ tiến bổ khi thực sự bắt tay vào luyện tập.".replace("bổ", "bộ")),
]
def scene_of(t):
    return next(i for i in range(8) if B[i] <= t < B[i + 1])
def bg_frame(k):
    b64 = base64.b64encode((HERE / "bg" / f"s5_{k}.png").read_bytes()).decode()
    fg = WHITE if k in DARK else FOREST
    logo = ('<div style="position:absolute;left:0;right:0;top:1420px;display:flex;justify-content:center" class="logo">'
            '<span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div>') if k == "08" else ""
    return (f'<div class="f" style="background:url(data:image/png;base64,{b64}) center/cover;color:{fg}">'
            f'<div style="position:absolute;left:80px;right:80px;top:220px;height:470px;display:flex;align-items:center">'
            f'<div style="font-size:{SIZE.get(k, 92)}px;font-weight:700;line-height:1.15;letter-spacing:-1px">{HEAD[k]}</div></div>{logo}</div>')
def sub_html(text, dark):
    i = text.rfind(" "); text = text[:i] + "&nbsp;" + text[i + 1:]
    bg, fg = ("rgba(255,255,255,.94)", FOREST) if dark else ("rgba(30,57,50,.92)", WHITE)
    return (f'<div style="width:1080px;height:1920px;position:relative"><div style="position:absolute;left:80px;right:80px;top:1400px;height:370px;'
            f'display:flex;align-items:center;justify-content:center"><span style="background:{bg};color:{fg};font-weight:600;font-size:50px;'
            f'line-height:1.32;padding:22px 36px;border-radius:26px;text-align:center">{text}</span></div></div>')
tmp = pathlib.Path(tempfile.mkdtemp()); keys = [f"{i:02d}" for i in range(1, 9)]
r.render({k: bg_frame(k) for k in keys}, tmp, 1080, 1920)
raw = tmp / "raw.mp4"
r.video([tmp / f"{k}.png" for k in keys], [B[i + 1] - B[i] for i in range(8)], raw, xf=0.2, audio=AUDIO)
css = r.base_css(); pngs = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for n, (s, e, t) in enumerate(SUBS):
        dark = f"{scene_of(s) + 1:02d}" in DARK
        pg.set_content(f"<html><head><style>{css}html,body{{background:transparent}}</style></head><body>{sub_html(t, dark)}</body></html>")
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(60)
        f = tmp / f"sub{n}.png"; pg.screenshot(path=str(f), omit_background=True); pngs.append(f)
    b.close()
args = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw)]
for f in pngs: args += ["-i", str(f)]
fc, last = [], "0:v"
for n, (s, e, t) in enumerate(SUBS):
    fc.append(f"[{last}][{n + 1}:v]overlay=enable='between(t,{s},{e})'[o{n}]"); last = f"o{n}"
args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", OUT]
subprocess.run(args, check=True); print(OUT)
