"""C3 YouTube Shorts slideshow có giọng (VieNeu Duyên Hà My + nhạc Poor, But Happy 18%).
Mốc chuyển slide đo từ giọng thật (silencedetect), giữa các câu/slide.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/C3/build_c3_video.py"""
import sys, pathlib, tempfile
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render")); import nc_render as r
B = [6.0, 12.7, 23.2, 30.1, 38.0, 43.45]          # giây: chuyển slide 1→2, 2→3 ... 6→7
END = 50.54                                          # độ dài giọng
edges = [0] + B + [END]
durs = [edges[i + 1] - edges[i] for i in range(7)]
durs[0] -= 0.125                                    # xfade 0.25 s đặt quanh mốc, không trễ sau giọng
tmp = pathlib.Path(tempfile.mkdtemp()); frames = []
for i in range(1, 8):
    im = Image.open(HERE / "slides-v1" / f"slide_0{i}.jpg").convert("RGB")
    bg = Image.new("RGB", (1080, 1920), im.getpixel((5, 5))); bg.paste(im, (0, (1920 - im.height) // 2))
    p = tmp / f"{i}.png"; bg.save(p); frames.append(p)
out = HERE / "video-v2"; out.mkdir(exist_ok=True)
t = r.video(frames, durs, out / "short_9x16.mp4", xf=0.25, audio=HERE / "voice-music.mp3")
print(out / "short_9x16.mp4", round(t, 1))
