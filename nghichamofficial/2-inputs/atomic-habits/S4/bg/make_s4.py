"""S4 ảnh nền G3.1 (Claude vẽ SVG, 7 cảnh theo 02-g2-script.md v5) -> s4_01.png ... s4_07.png, 1080x1920. Cần rsvg-convert."""
import math, subprocess, pathlib
HERE = pathlib.Path(__file__).resolve().parent
G='#00704A'; F='#1E3932'; M='#D4E9E2'; K='#F2F0EB'; B='#CBA258'; W='#FFFFFF'
def svg(bg, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"><rect width="1080" height="1920" fill="{bg}"/>{body}</svg>'
def tick(x, y, s, col, w=14):
    return f'<polyline points="{x-s*0.5},{y} {x-s*0.1},{y+s*0.4} {x+s*0.55},{y-s*0.4}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def person(x, base, h, col, head=None, arm=None):
    """người đơn giản không mặt: đầu tròn + thân bo tròn, chân đứng ở y=base"""
    r = h*0.17; bw = h*0.34; bh = h*0.55
    s = f'<circle cx="{x}" cy="{base-h+r}" r="{r}" fill="{head or col}"/>'
    s += f'<rect x="{x-bw/2}" y="{base-bh}" width="{bw}" height="{bh}" rx="{bw/2.2}" fill="{col}"/>'
    return s
def cal(x, y, w, h, filled, cols, rows, head=F, body=K, cell=M, tickcol=G, tickw=10, header=None):
    hh = h*0.17
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{body}"/>'
    s += f'<path d="M{x},{y+hh} L{x},{y+22} Q{x},{y} {x+22},{y} L{x+w-22},{y} Q{x+w},{y} {x+w},{y+22} L{x+w},{y+hh} Z" fill="{head}"/>'
    gx = w*0.09; gy = hh + h*0.07
    cw = (w-2*gx)/cols; ch = (h-gy-h*0.08)/rows
    n = 0
    for r in range(rows):
        for c in range(cols):
            cx = x+gx+c*cw+cw/2; cy = y+gy+r*ch+ch/2
            sz = min(cw, ch)*0.72
            if n < filled:
                s += f'<rect x="{cx-sz/2}" y="{cy-sz/2}" width="{sz}" height="{sz}" rx="10" fill="{cell}"/>' + tick(cx, cy, sz*0.62, tickcol, tickw)
            else:
                s += f'<rect x="{cx-sz/2}" y="{cy-sz/2}" width="{sz}" height="{sz}" rx="10" fill="none" stroke="{cell}" stroke-width="6"/>'
            n += 1
    return s
out = {}
# 1. lịch treo tường nhỏ, ô cuối trống (nền xanh lá), vật thể y 620–1100
s1 = (f'<circle cx="440" cy="640" r="12" fill="{M}"/><circle cx="640" cy="640" r="12" fill="{M}"/>'
      + cal(290, 670, 500, 400, 19, 5, 4, head=F, body=K, cell=M, tickcol=G, tickw=9))
out[1] = svg(G, s1)
# 2. người ngồi bàn, tờ lịch gần đánh dấu hết (nền kem), vật thể y 520–1080
s2 = (f'<rect x="180" y="940" width="720" height="26" rx="13" fill="{F}"/><rect x="230" y="966" width="22" height="110" fill="{F}"/><rect x="830" y="966" width="22" height="110" fill="{F}"/>'
      f'<rect x="250" y="900" width="170" height="26" rx="13" fill="{G}"/><rect x="262" y="926" width="18" height="150" fill="{G}"/>'
      f'<circle cx="335" cy="650" r="60" fill="{F}"/><rect x="262" y="730" width="146" height="190" rx="64" fill="{G}"/>'
      f'<rect x="372" y="770" width="190" height="40" rx="20" fill="{G}"/>'
      + cal(560, 660, 300, 280, 13, 4, 4, head=F, body=W, cell=M, tickcol=G, tickw=7))
out[2] = svg(K, s2)
# 3. ống nghe, sách cũ, gương tròn trơn có chân đế (nền xanh rừng), vật thể y 520–1080
s3 = (f'<ellipse cx="540" cy="1050" rx="400" ry="18" fill="#162b26"/>'
      f'<circle cx="185" cy="600" r="16" fill="{M}"/><circle cx="295" cy="600" r="16" fill="{M}"/>'
      f'<path d="M185,616 C185,720 240,730 240,780 M295,616 C295,720 240,730 240,780" fill="none" stroke="{M}" stroke-width="16" stroke-linecap="round"/>'
      f'<path d="M240,780 L240,880" fill="none" stroke="{M}" stroke-width="16" stroke-linecap="round"/>'
      f'<circle cx="240" cy="950" r="62" fill="{M}"/><circle cx="240" cy="950" r="38" fill="{F}"/><circle cx="240" cy="950" r="20" fill="{M}"/>'
      f'<g transform="rotate(-6 520 820)"><rect x="380" y="610" width="300" height="420" rx="14" fill="{K}"/><rect x="380" y="610" width="38" height="420" rx="14" fill="{M}"/>'
      f'<rect x="440" y="680" width="180" height="14" rx="7" fill="{M}"/><rect x="440" y="720" width="130" height="14" rx="7" fill="{M}"/></g>'
      f'<circle cx="830" cy="740" r="118" fill="{M}"/><circle cx="830" cy="740" r="94" fill="{K}"/><path d="M768,690 Q830,660 892,690" fill="none" stroke="{W}" stroke-width="12" stroke-linecap="round"/>'
      f'<rect x="814" y="858" width="32" height="150" rx="10" fill="{M}"/><rect x="740" y="1000" width="180" height="26" rx="13" fill="{M}"/>')
out[3] = svg(F, s3)
# 4. nhóm nhỏ 6 người, mỗi người một việc khác nhau (nền bạc hà), vật thể y 520–1080
def cup(x, y): return f'<rect x="{x-26}" y="{y-28}" width="52" height="56" rx="9" fill="{F}"/><path d="M{x+26},{y-14} q28,6 0,32" fill="none" stroke="{F}" stroke-width="10"/>'
def box(x, y): return f'<rect x="{x-32}" y="{y-32}" width="64" height="64" rx="12" fill="{F}"/>' + tick(x, y, 40, K, 9)
def shoe(x, y): return f'<path d="M{x-36},{y+22} L{x-36},{y-14} Q{x-36},{y-28} {x-20},{y-28} L{x-6},{y-28} Q{x-2},{y-4} {x+22},{y} Q{x+42},{y+4} {x+42},{y+22} Z" fill="{F}"/><rect x="{x-40}" y="{y+18}" width="88" height="13" rx="6" fill="{G}"/>'
s4 = ''
items = [box, cup, shoe]
spots = [(220, 800, G), (540, 800, F), (860, 800, G), (220, 1040, F), (540, 1040, G), (860, 1040, F)]
for i, (x, base, col) in enumerate(spots):
    s4 += person(x-30, base, 230, col)
    it = items[i % 3] if i < 3 else items[(i + 1) % 3]
    s4 += it(x+62, base-120)
out[4] = svg(M, s4)
# 5. vạch ở giữa, người hai bên (nền xanh rừng), vật thể y 560–1040
s5 = (f'<rect x="120" y="880" width="840" height="10" rx="5" fill="{M}"/><rect x="533" y="640" width="14" height="250" rx="7" fill="{K}"/>'
      f'<path d="M547,646 L640,676 L547,706 Z" fill="{G}"/>')
for x, col in ((200, M), (310, G), (420, M)): s5 += person(x, 880, 210, col)
for x, col in ((660, G), (770, M), (880, G)): s5 += person(x, 880, 210, col)
out[5] = svg(F, s5)
# 6. ba đường ngắn + một đường rất dài kết thúc bằng quả tạ, chấm đồng ở đầu đường dài (nền kem)
s6 = ''
for y, xe, col in ((690, 420, G), (790, 540, F), (890, 660, G)):
    s6 += f'<line x1="140" y1="{y}" x2="{xe}" y2="{y}" stroke="{col}" stroke-width="26" stroke-linecap="round"/><circle cx="140" cy="{y}" r="24" fill="{F}"/>'
s6 += f'<line x1="140" y1="990" x2="800" y2="990" stroke="{G}" stroke-width="26" stroke-linecap="round"/>'
s6 += (f'<rect x="830" y="978" width="100" height="24" rx="8" fill="{F}"/><rect x="812" y="940" width="30" height="100" rx="10" fill="{F}"/><rect x="918" y="940" width="30" height="100" rx="10" fill="{F}"/>'
       f'<circle cx="140" cy="990" r="22" fill="{B}"/>')
out[6] = svg(K, s6)
# 7. dấu tích đầu tiên trên lịch, bút chì (nền xanh lá), vật thể y 560–1080
s7 = (cal(240, 620, 600, 420, 1, 4, 3, head=F, body=K, cell=M, tickcol=G, tickw=11)
      + f'<g transform="rotate(35 760 560)"><rect x="730" y="480" width="60" height="230" rx="10" fill="{F}"/><rect x="730" y="480" width="60" height="34" rx="10" fill="{M}"/><polygon points="730,710 790,710 760,770" fill="{K}"/><polygon points="748,744 772,744 760,770" fill="{F}"/></g>')
out[7] = svg(G, s7)
(HERE/'svg').mkdir(exist_ok=True)
for k, v in out.items():
    p = HERE/'svg'/f's4_0{k}.svg'; p.write_text(v, encoding='utf-8')
    subprocess.run(['rsvg-convert', '-w', '1080', '-h', '1920', '-o', str(HERE/f's4_0{k}.png'), str(p)], check=True)
print('ok')
