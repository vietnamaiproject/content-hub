import math, subprocess, os
G='#00704A'; F='#1E3932'; M='#D4E9E2'; K='#F2F0EB'; B='#CBA258'; W='#FFFFFF'
def svg(bg, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"><rect width="1080" height="1920" fill="{bg}"/>{body}</svg>'
def pts(p): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in p)

# ---- 1. hai đường: mượt (kem) và gập ghềnh (bạc hà), nền xanh lá
sm=[]
k=2.4
for i in range(0,81):
    t=i/80; x=130+820*t; y=1060-520*((math.exp(k*t)-1)/(math.exp(k)-1))
    sm.append((x,y))
jag=[(130,1060),(225,1004),(300,1048),(395,972),(470,1000),(560,912),(640,952),(720,868),(790,900),(870,820),(950,790)]
s1=(f'<polyline points="{pts(sm)}" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
    f'<polyline points="{pts(jag)}" fill="none" stroke="{M}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
    f'<circle cx="130" cy="1060" r="26" fill="{W}"/>'
    f'<circle cx="{sm[-1][0]}" cy="{sm[-1][1]}" r="22" fill="{K}"/><circle cx="950" cy="790" r="22" fill="{M}"/>')
# ---- 2. cuốn sách đóng, bìa xanh rừng, nền kem
s2=(f'<g transform="translate(540 790) scale(1.1) translate(-540 -800)"><ellipse cx="560" cy="1052" rx="210" ry="22" fill="{M}"/>'
    f'<g transform="rotate(-7 540 800)">'
    f'<rect x="394" y="578" width="318" height="480" rx="16" fill="{W}"/>'
    f'<rect x="384" y="566" width="318" height="480" rx="16" fill="{F}"/>'
    f'<rect x="384" y="566" width="36" height="480" rx="16" fill="#162b26"/>'
    f'<rect x="402" y="566" width="18" height="480" fill="#162b26"/>'
    f'<rect x="440" y="566" width="6" height="480" fill="#2a4a41"/></g></g>')
# ---- 3. bậc thang khối đều đặn, nền xanh rừng
bl=''
for i in range(9):
    h=60+i*55; x=133+i*92
    bl+=f'<rect x="{x}" y="{1070-h}" width="78" height="{h}" rx="8" fill="{M if i%2==0 else G}"/>'
s3=bl+f'<rect x="120" y="1070" width="840" height="10" rx="5" fill="{M}"/>'
# ---- 4. con đường uốn lượn, nền bạc hà
road='M135,1058 C245,1058 260,880 390,880 L480,880 C600,880 600,700 720,700 L790,700 C885,700 875,560 950,560'
s4=(f'<path d="{road}" fill="none" stroke="{F}" stroke-width="64" stroke-linecap="round" stroke-linejoin="round"/>'
    f'<path d="{road}" fill="none" stroke="{G}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>'
    f'<path d="{road}" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round" stroke-dasharray="26 30"/>')
# ---- 5. giày chạy bộ cạnh bậc thềm thấp, nền kem
def shoe(dx=0,dy=0,rot=0,upper=G,sole=F,lace=M,collar=None):
    c=collar or upper
    return (f'<g transform="translate({dx} {dy}) rotate({rot} 400 1030)">'
      f'<path d="M215,1034 L215,905 Q215,872 252,872 L338,872 Q352,935 424,955 L568,990 Q612,1004 612,1034 Z" fill="{upper}"/>'
      f'<rect x="196" y="1020" width="436" height="52" rx="26" fill="{sole}"/>'
      f'<rect x="196" y="1020" width="436" height="12" rx="6" fill="{W}" opacity="0.5"/>'
      f'<g stroke="{lace}" stroke-width="10" stroke-linecap="round"><line x1="350" y1="925" x2="388" y2="905"/><line x1="378" y1="950" x2="418" y2="928"/><line x1="412" y1="972" x2="452" y2="950"/></g>'
      f'<path d="M232,872 Q232,848 262,848 L322,848 L338,872 Z" fill="{c}"/></g>')
s5=(f'<rect x="640" y="930" width="270" height="150" rx="16" fill="{F}"/><rect x="640" y="930" width="270" height="22" rx="11" fill="{M}"/>'
    +shoe())
# ---- 6. cuốn sách mở, trang trắng, mầm cây bạc hà, nền xanh lá
s6=(f'<path d="M222,1010 Q380,960 540,1015 Q700,960 858,1010 L858,720 Q700,672 540,722 Q380,672 222,720 Z" fill="{F}"/>'
    f'<path d="M240,980 Q400,930 540,985 L540,742 Q400,690 240,722 Z" fill="{W}"/>'
    f'<path d="M840,980 Q680,930 540,985 L540,742 Q680,690 840,722 Z" fill="{K}"/>'
    f'<path d="M540,742 L540,985" stroke="{M}" stroke-width="6" stroke-linecap="round"/>'
    f'<path d="M540,745 C540,690 548,640 540,580" fill="none" stroke="{M}" stroke-width="14" stroke-linecap="round"/>'
    f'<path d="M541,640 C590,640 626,610 630,566 C584,566 548,596 541,640 Z" fill="{M}"/>'
    f'<path d="M540,676 C492,676 458,650 452,610 C498,606 534,632 540,676 Z" fill="{M}"/>'
    f'<ellipse cx="540" cy="1030" rx="300" ry="14" fill="{F}" opacity="0.5"/>')
# ---- 7. la bàn phẳng, kim chỉ góc trên phải, chỉ đầu kim màu đồng, nền xanh rừng
cx,cy=540,800
ticks=''
for i in range(24):
    a=math.radians(i*15); r1=196 if i%6 else 184; r2=216
    ticks+=f'<line x1="{cx+r1*math.sin(a):.1f}" y1="{cy-r1*math.cos(a):.1f}" x2="{cx+r2*math.sin(a):.1f}" y2="{cy-r2*math.cos(a):.1f}" stroke="{F}" stroke-width="{10 if i%6==0 else 6}" stroke-linecap="round"/>'
s7=(f'<circle cx="{cx}" cy="{cy}" r="260" fill="{M}"/><circle cx="{cx}" cy="{cy}" r="228" fill="{K}"/>{ticks}'
    f'<g transform="rotate(45 {cx} {cy})">'
    f'<polygon points="{cx},610 {cx-38},{cy} {cx+38},{cy}" fill="{G}"/>'
    f'<polygon points="{cx},990 {cx-38},{cy} {cx+38},{cy}" fill="{F}"/>'
    f'<polygon points="{cx},610 {cx-17},660 {cx+17},660" fill="{B}"/></g>'
    f'<circle cx="{cx}" cy="{cy}" r="20" fill="{F}"/><circle cx="{cx}" cy="{cy}" r="8" fill="{K}"/>')
# ---- 8. bàn chân trong giày bước lên bậc thấp, nền xanh lá
s8=(f'<g transform="translate(-24 -14)"><rect x="224" y="1078" width="656" height="12" rx="6" fill="{M}"/>'
    f'<rect x="420" y="978" width="480" height="100" rx="14" fill="{F}"/><rect x="420" y="978" width="480" height="18" rx="9" fill="{M}"/>'
    f'<g transform="translate(236 -46) rotate(-6 400 1030)">'
    f'<path d="M262,880 L330,880 L352,640 L284,640 Z" fill="{M}"/>'
    + shoe(upper=K,sole=W,lace=G,collar=K).replace('<g transform="translate(0 0) rotate(0 400 1030)">','<g>') +
    '</g></g>')
scenes=[(G,s1),(K,s2),(F,s3),(M,s4),(K,s5),(G,s6),(F,s7),(G,s8)]
os.makedirs('svg',exist_ok=True); os.makedirs('png',exist_ok=True)
for i,(bg,b) in enumerate(scenes,1):
    open(f'svg/s6_{i:02d}.svg','w',encoding='utf-8').write(svg(bg,b))
    subprocess.run(['rsvg-convert','-w','1080','-h','1920',f'svg/s6_{i:02d}.svg','-o',f'png/s6_{i:02d}.png'],check=True)
from PIL import Image
sheet=Image.new('RGB',(4*272,2*484),'white')
for i in range(8):
    im=Image.open(f'png/s6_{i+1:02d}.png').resize((270,480)); sheet.paste(im,((i%4)*272,(i//4)*484))
sheet.save('sheet.png'); print('ok')
