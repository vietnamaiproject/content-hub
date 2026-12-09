"""S6 video v1: frames-v1 + real voice+music (voice-music.mp3, VieNeu Duyên Hà My + Poor, But Happy 18%).
Scene cuts = midpoints of measured silences (ffmpeg silencedetect n=-22dB d=0.4)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import video
cuts = [0, 3.86, 9.78, 15.67, 22.68, 26.77, 33.05, 39.03, 46.944]
durs = [round(b - a, 3) for a, b in zip(cuts, cuts[1:])]
frames = [HERE / "frames-v1" / f"0{i}.png" for i in range(1, 9)]
total = video(frames, durs, HERE / "S6-video-v1.mp4", audio=HERE / "voice-music.mp3")
print(durs, round(total, 2))
