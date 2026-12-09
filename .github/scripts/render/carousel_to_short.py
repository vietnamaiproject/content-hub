"""Turn approved carousel slides (1080x1350 PNG/JPG) into a 9:16 YouTube Short with the house piano track.
Usage (repo root): python3 .github/scripts/render/carousel_to_short.py <slides_dir> <out.mp4>"""
import os, sys, pathlib, tempfile
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import nc_render as r
MUSIC = pathlib.Path(__file__).parents[3] / os.environ.get("CHANNEL", "nghichamofficial") / "1-instructions/brand-guideline/music/piano-nhe-carousel.wav"  # 25 s, self-made, no licence
src, out = pathlib.Path(sys.argv[1]), sys.argv[2]
files = sorted([p for p in src.iterdir() if p.suffix.lower() in (".png", ".jpg")])
tmp = pathlib.Path(tempfile.mkdtemp()); frames = []
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB"); bg = Image.new("RGB", (1080, 1920), im.getpixel((5, 5)))
    bg.paste(im, (0, (1920 - im.height) // 2)); p = tmp / f"{i}.png"; bg.save(p); frames.append(p)
d = min(4.0, 24.5 / len(frames))
r.video(frames, [d] * len(frames), out, xf=0.2, audio=MUSIC)
print(out)
