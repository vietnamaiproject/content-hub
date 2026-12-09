"""Nghĩ Chậm render helpers (Phase 5 pilot).
Reuses the approach of 3-contents/2026-12-08-atomic-habits/build.py (HTML -> PNG via Playwright, ffmpeg),
with the font in a separate file (Phase 3 doc 04 §9) and the official brand-guideline palette.
Adds: per-scene slow push (zoompan, <=3%) and 250 ms crossfades (xfade). Visual-only: no TTS.
"""
import base64, pathlib, subprocess, json
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
FONT = ROOT / "fonts" / "Montserrat-VF.ttf"
# nghichamofficial/1-instructions/brand-guideline/brand-guideline.md (official)
GREEN, FOREST, MINT, CREAM, BRASS, WHITE = "#00704A", "#1E3932", "#D4E9E2", "#F2F0EB", "#CBA258", "#FFFFFF"

def base_css():
    b64 = base64.b64encode(FONT.read_bytes()).decode()
    return f"""@font-face{{font-family:M;src:url(data:font/ttf;base64,{b64});font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}html,body{{width:100%;height:100%}}body{{font-family:M;overflow:hidden;-webkit-font-smoothing:antialiased}}
.f{{width:100%;height:100%;position:relative;overflow:hidden}}
.cream{{background:{CREAM};color:{FOREST}}}.forest{{background:{FOREST};color:{WHITE}}}.green{{background:{GREEN};color:{WHITE}}}
.lbl{{font-weight:600;font-size:32px;letter-spacing:4px;text-transform:uppercase}}
.h1{{font-weight:700;font-size:118px;line-height:1.16;letter-spacing:-1.5px}}
.h2{{font-weight:700;font-size:86px;line-height:1.2;letter-spacing:-1px}}
.h3{{font-weight:600;font-size:64px;line-height:1.25}}
.body{{font-weight:500;font-size:48px;line-height:1.4}}
.dot{{display:inline-block;width:30px;height:30px;border-radius:50%;background:{BRASS};vertical-align:middle}}
.uline{{box-shadow:inset 0 -18px 0 {BRASS}}}
.logo{{display:flex;align-items:center;gap:22px;font-size:64px;letter-spacing:.5px}}
.logo b{{font-weight:600}}.logo i{{font-style:normal;font-weight:300}}
.ring{{width:64px;height:64px;border:9px solid currentColor;border-radius:50%;border-top-color:transparent;transform:rotate(45deg);position:relative}}
.ring:after{{content:'';position:absolute;width:18px;height:18px;border-radius:50%;background:{BRASS};right:-14px;top:-14px;transform:rotate(-45deg)}}
"""

def render(pages, out_dir, w, h):
    """pages: dict name -> inner HTML. Writes out_dir/name.png."""
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    css = base_css()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h})
        for name, inner in pages.items():
            pg.set_content(f"<html><head><style>{css}</style></head><body>{inner}</body></html>")
            pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(60)
            pg.screenshot(path=str(out / f"{name}.png"))
        b.close()
    return out

def video(frames, durs, out_mp4, fps=30, xf=0.25, push=0.03, audio=None):
    """frames: list of PNG paths; durs: seconds each (visible time). Builds slow push per scene + xfade.
    audio=None -> silent track (anullsrc) and the result is a VISUAL PROTOTYPE, not a finished video."""
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for f, d in zip(frames, durs):
        args += ["-loop", "1", "-framerate", str(fps), "-t", f"{d + xf:.3f}", "-i", str(f)]
    n = len(frames); fc = []
    for i, d in enumerate(durs):
        nf = int(round((d + xf) * fps))
        z = f"1+{push}*on/{nf}"
        fc.append(f"[{i}:v]scale=2160:-1,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={fps},format=yuv420p,setsar=1[v{i}]")
    last, t = "v0", durs[0]
    for i in range(1, n):
        fc.append(f"[{last}][v{i}]xfade=transition=fade:duration={xf}:offset={t:.3f}[x{i}]")
        last, t = f"x{i}", t + durs[i]
    total = sum(durs) + xf
    if audio:
        args += ["-i", str(audio)]; amap = [ "-map", f"{n}:a" ]
    else:
        args += ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]; amap = ["-map", f"{n}:a"]
    args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]"] + amap + [
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(fps),
        "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(out_mp4)]
    subprocess.run(args, check=True)
    return total
