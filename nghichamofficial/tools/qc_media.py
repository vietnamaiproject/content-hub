#!/usr/bin/env python3
"""QC kỹ thuật cho video dọc và carousel của Nghĩ Chậm (Phase 3).
Chỉ kiểm phần máy kiểm được. Không thay thế QC của con người (claim, hook, giấy phép).

Dùng:
  python3 -I tools/qc_media.py video  path/to/master.mp4 [--max-seconds 90]
  python3 -I tools/qc_media.py carousel path/to/folder_with_png
Thông số lấy từ strategy/phase-3/00-platform-specifications.md (ngày 07/12/2026).
Thoát mã 1 nếu có mục FAIL.
"""
import json, re, struct, subprocess, sys, pathlib

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def qc_video(path, max_s=90.0):
    res = []
    def add(name, ok, detail, warn=False):
        res.append(('PASS' if ok else ('WARN' if warn else 'FAIL'), name, detail))
    p = run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path])
    if p.returncode:
        return [('FAIL', 'ffprobe', p.stderr.strip()[:200])]
    j = json.loads(p.stdout)
    v = next((s for s in j['streams'] if s['codec_type'] == 'video'), None)
    a = next((s for s in j['streams'] if s['codec_type'] == 'audio'), None)
    dur = float(j['format']['duration']); size = int(j['format']['size'])
    add('video stream', v is not None, '')
    if v:
        w, h = v['width'], v['height']
        add('kích thước 1080x1920', (w, h) == (1080, 1920), f'{w}x{h}')
        num, den = v['r_frame_rate'].split('/'); fps = float(num) / float(den)
        add('fps 24-60 (Facebook API) và >=30 (Instagram)', 30 <= fps <= 60, f'{fps:g}')
        add('codec h264', v['codec_name'] == 'h264', v['codec_name'])
        add('pix_fmt yuv420p (4:2:0)', v.get('pix_fmt') == 'yuv420p', v.get('pix_fmt', '?'))
    add(f'độ dài 3-{max_s:g} s', 3 <= dur <= max_s, f'{dur:.1f}s')
    add('dung lượng < 300 MB (Instagram API)', size < 300 * 1024 * 1024, f'{size/1e6:.1f} MB')
    add('có rãnh âm thanh', a is not None, a['codec_name'] if a else 'không có')
    if a:
        m = run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'volumedetect', '-vn', '-f', 'null', '-'])
        mm = re.search(r'mean_volume:\s*(-?[\d.]+) dB', m.stderr)
        if mm:
            mv = float(mm.group(1))
            add('âm thanh không im lặng (mean_volume > -60 dB)', mv > -60, f'{mv} dB')
    return res

def png_size(f):
    with open(f, 'rb') as fh:
        d = fh.read(24)
    if d[:8] != b'\x89PNG\r\n\x1a\n':
        return None
    return struct.unpack('>II', d[16:24])

def qc_carousel(folder):
    res = []
    files = sorted(pathlib.Path(folder).glob('*.png'))
    res.append(('PASS' if 2 <= len(files) <= 10 else 'FAIL', 'số slide 2-10 (API Instagram)', str(len(files))))
    for f in files:
        s = png_size(f)
        ok = s is not None and s[0] == 1080 and s[1] == 1350
        res.append(('PASS' if ok else 'FAIL', f'{f.name} 1080x1350', 'không đọc được' if s is None else f'{s[0]}x{s[1]}'))
    return res

if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('video', 'carousel'):
        print(__doc__); sys.exit(2)
    if sys.argv[1] == 'video':
        mx = 90.0
        if '--max-seconds' in sys.argv:
            mx = float(sys.argv[sys.argv.index('--max-seconds') + 1])
        out = qc_video(sys.argv[2], mx)
    else:
        out = qc_carousel(sys.argv[2])
    for st, n, d in out:
        print(f'[{st}] {n}: {d}')
    sys.exit(1 if any(s == 'FAIL' for s, *_ in out) else 0)
