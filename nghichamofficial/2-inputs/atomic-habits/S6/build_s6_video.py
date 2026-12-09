"""S6 visual prototype (silent): frames-v1 + estimated durations (3.8 syll/s + 0.5 s). NOT final: replace durs with real-voice timings."""
import sys, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import video
vo = [l.split("|")[2].strip() for l in (HERE / "02-g2-script.md").read_text(encoding="utf-8").splitlines() if re.match(r"\| [1-8] \|", l)]
durs = [max(2.0, len(re.findall(r"\w+", t)) / 3.8 + 0.5) for t in vo]
frames = [HERE / "frames-v1" / f"0{i}.png" for i in range(1, 9)]
total = video(frames, durs, HERE / "S6-prototype-silent.mp4")
print([round(d, 1) for d in durs], round(total, 1))
