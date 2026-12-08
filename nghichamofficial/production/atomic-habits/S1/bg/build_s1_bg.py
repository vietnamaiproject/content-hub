import subprocess, pathlib
G,F,M,C,B,W="#00704A","#1E3932","#D4E9E2","#F2F0EB","#CBA258","#FFFFFF"
M2="#A9D1C0"; G2="#4E9A7C"; SK="#F3C9AA"; GR="#9DB5AD"; GR2="#C9D8D2"
OUT=pathlib.Path("/home/claude/s1/bg")
def svg(bg,body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="{bg}"/>{body}</svg>'
def person(cx,y_head,shirt=G,arms="down",scale=1.0,hair=F):
    # front view faceless; cx center, y_head = head center y
    s=scale
    h=f'<g transform="translate({cx},{y_head}) scale({s})">'
    h+=f'<rect x="-70" y="48" width="140" height="150" rx="52" fill="{shirt}"/>'
    h+=f'<rect x="-14" y="30" width="28" height="30" fill="{SK}"/>'
    h+=f'<circle cx="0" cy="0" r="46" fill="{SK}"/>'
    h+=f'<path d="M-48 -4 C-52 -52 -12 -66 14 -60 C44 -56 54 -30 48 -4 C40 -26 20 -34 0 -30 C-20 -26 -38 -22 -48 -4Z" fill="{hair}"/>'
    if arms=="up":
        h+=f'<path d="M-62 80 L-110 -20" stroke="{shirt}" stroke-width="34" stroke-linecap="round" fill="none"/><path d="M62 80 L110 -20" stroke="{shirt}" stroke-width="34" stroke-linecap="round" fill="none"/>'
        h+=f'<circle cx="-112" cy="-36" r="18" fill="{SK}"/><circle cx="112" cy="-36" r="18" fill="{SK}"/>'
    elif arms=="down":
        h+=f'<path d="M-62 84 L-74 170" stroke="{shirt}" stroke-width="34" stroke-linecap="round" fill="none"/><path d="M62 84 L74 170" stroke="{shirt}" stroke-width="34" stroke-linecap="round" fill="none"/>'
    h+='</g>'
    return h
def shoe(x,y,s=1.0,flip=False,col=G,sole=W,lace=W):
    t=f'translate({x},{y}) scale({-s if flip else s},{s})'
    return f'<g transform="{t}"><path d="M0 60 L0 0 C30 6 52 -2 76 -16 C90 4 120 24 168 30 C190 32 200 44 200 60 Z" fill="{col}"/><rect x="-6" y="56" width="212" height="22" rx="11" fill="{sole}" stroke="{F}" stroke-width="0" /><path d="M66 -4 l14 18 M88 4 l14 16 M110 12 l14 14" stroke="{lace}" stroke-width="7" stroke-linecap="round"/></g>'
def check(x,y,r,fill=G,stroke=W,w=None):
    w=w or r*0.28
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/><path d="M{x-r*0.42} {y+r*0.02} L{x-r*0.1} {y+r*0.34} L{x+r*0.46} {y-r*0.32}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
def cbox(x,y,s,fill=G,stroke=W):
    w=s*0.14
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*0.22}" fill="{fill}"/><path d="M{x+s*0.24} {y+s*0.52} L{x+s*0.43} {y+s*0.72} L{x+s*0.77} {y+s*0.3}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
scenes={}
# 1 calendar on GREEN
b=''
b+=f'<rect x="290" y="560" width="500" height="470" rx="34" fill="{W}"/>'
b+=f'<path d="M290 594 a34 34 0 0 1 34 -34 h432 a34 34 0 0 1 34 34 v62 h-500z" fill="{F}"/>'
for x in (370,470,570,670,740): pass
for x in (360,450,540,630,720): b+=f'<rect x="{x-9}" y="532" width="18" height="62" rx="9" fill="{M}"/>'
for i in range(15):
    r,c=divmod(i,5); x=326+c*88; y=690+r*104
    if i<3: b+=cbox(x,y,72)
    else: b+=f'<rect x="{x}" y="{y}" width="72" height="72" rx="16" fill="{M}"/>'
scenes[1]=svg(G,b)
# 2 bedroom dawn on CREAM
b=''
b+=f'<rect x="130" y="520" width="250" height="270" rx="22" fill="{M}"/><circle cx="255" cy="740" r="84" fill="{W}"/><rect x="130" y="700" width="250" height="90" fill="{M2}"/><rect x="250" y="520" width="10" height="270" fill="{C}"/><rect x="130" y="640" width="250" height="10" fill="{C}"/>'
b+=f'<rect x="110" y="1058" width="800" height="14" rx="7" fill="{M2}"/>'
b+=f'<rect x="130" y="880" width="520" height="170" rx="26" fill="{G}"/><rect x="130" y="840" width="520" height="70" rx="26" fill="{M}"/><rect x="130" y="900" width="520" height="26" fill="{G2}"/>'
b+=person(470,740,shirt=F,arms="up",scale=1.0)
b+=f'<rect x="130" y="840" width="60" height="214" rx="14" fill="{F}"/>'
b+=f'<rect x="720" y="880" width="200" height="176" rx="14" fill="{F}"/><rect x="740" y="900" width="160" height="60" rx="10" fill="{G}"/>'
b+=f'<circle cx="820" cy="826" r="52" fill="{W}" stroke="{F}" stroke-width="12"/><path d="M820 794 V826 L842 840" stroke="{F}" stroke-width="9" stroke-linecap="round" fill="none"/><circle cx="772" cy="772" r="14" fill="{F}"/><circle cx="868" cy="772" r="14" fill="{F}"/>'
b+=shoe(690,1004,0.42,col=G)
scenes[2]=svg(C,b)
# 3 rainy day on CREAM
b=''
b+=f'<rect x="140" y="510" width="430" height="250" rx="24" fill="{GR2}"/><path d="M190 640 a52 52 0 0 1 90 -30 a60 60 0 0 1 112 12 a44 44 0 0 1 8 88 h-196 a44 44 0 0 1 -14 -70z" fill="{GR}"/>'
for x,y in ((210,716),(280,706),(350,722),(420,704),(490,718)): b+=f'<path d="M{x} {y} l-12 30" stroke="{G2}" stroke-width="8" stroke-linecap="round"/>'
# desk
b+=f'<rect x="100" y="960" width="800" height="28" rx="14" fill="{F}"/><rect x="160" y="988" width="26" height="100" fill="{F}"/><rect x="814" y="988" width="26" height="100" fill="{F}"/>'
# person slumped: torso behind desk, head on arms
b+=f'<rect x="230" y="850" width="190" height="120" rx="50" fill="{G}"/>'
b+=f'<rect x="250" y="920" width="260" height="44" rx="22" fill="{G}"/><rect x="250" y="920" width="260" height="44" rx="22" fill="{G2}" opacity="0.35"/>'
b+=f'<circle cx="360" cy="880" r="48" fill="{SK}"/><path d="M312 886 C306 836 352 822 388 830 C418 838 416 872 408 892 C396 864 372 858 350 864 C334 868 318 876 312 886Z" fill="{F}"/>'
b+=f'<path d="M330 790 c-24 -40 36 -56 44 -24 c8 30 -38 40 -34 6 c3 -24 30 -22 30 -8" stroke="{F}" stroke-width="9" fill="none" stroke-linecap="round" transform="translate(0,-10)"/>'
# laptop
b+=f'<path d="M560 960 L590 850 L760 850 L790 960Z" fill="{F}"/><rect x="540" y="948" width="270" height="16" rx="8" fill="{GR}"/>'
# papers stack
b+=f'<rect x="810" y="900" width="130" height="62" rx="10" fill="{W}"/><rect x="800" y="850" width="140" height="56" rx="10" fill="{M2}"/><rect x="815" y="806" width="120" height="50" rx="10" fill="{W}"/><rect x="805" y="764" width="130" height="46" rx="10" fill="{M}"/>'
# shoes pushed in corner
b+=shoe(120,1040,0.44,col=G)
scenes[3]=svg(C,b)
# 4 two states on FOREST
b=''
def lamp(x,top,on):
    c=M if on else G2
    t=f'<path d="M{x} {top+240} v-120 l60 -26" stroke="{c}" stroke-width="12" stroke-linecap="round" fill="none"/><path d="M{x+36} {top+60} l84 -22 l12 42 l-84 22z" fill="{c}"/>'
    if on: t=f'<path d="M{x+60} {top+88} L{x-40} {top+240} L{x+190} {top+240}Z" fill="{M}" opacity="0.22"/>'+t
    return t
def battery(x,y,n,on):
    c=W if on else GR
    t=f'<rect x="{x}" y="{y}" width="150" height="70" rx="16" fill="none" stroke="{c}" stroke-width="10"/><rect x="{x+152}" y="{y+20}" width="12" height="30" rx="4" fill="{c}"/>'
    for i in range(n): t+=f'<rect x="{x+14+i*40}" y="{y+14}" width="30" height="42" rx="6" fill="{M if on else GR}"/>'
    return t
# panel A: energetic
b+=lamp(190,500,True)+battery(770,510,3,True)
b+=f'<rect x="120" y="740" width="840" height="18" rx="9" fill="{M2}"/>'
b+=person(480,590,shirt=G,arms="up",scale=0.78)
b+=f'<rect x="500" y="540" width="0" height="0"/>'
b+=f'<g transform="translate(700,628)"><rect x="0" y="0" width="86" height="112" rx="8" fill="{W}"/><rect x="14" y="20" width="50" height="8" rx="4" fill="{M2}"/><rect x="14" y="40" width="58" height="8" rx="4" fill="{M2}"/><rect x="14" y="60" width="44" height="8" rx="4" fill="{M2}"/></g>'
# divider + dot
b+=f'<rect x="120" y="787" width="840" height="4" rx="2" fill="{G2}" opacity="0.35"/><circle cx="540" cy="789" r="22" fill="{B}"/>'
# panel B: drained, same plan sheet but huge
b+=lamp(190,840,False)+battery(770,850,1,False)
b+=f'<rect x="120" y="1070" width="840" height="18" rx="9" fill="{G2}"/>'
b+=f'<rect x="300" y="1004" width="230" height="70" rx="35" fill="{G2}"/><circle cx="340" cy="990" r="34" fill="{SK}"/><path d="M308 994 C304 958 336 950 362 956 C384 962 380 986 374 998 C364 980 346 976 332 980 C320 984 312 990 308 994Z" fill="{F}"/>'
b+=f'<g transform="translate(540,912) rotate(-4)"><rect x="12" y="12" width="330" height="150" rx="14" fill="{F}" opacity="0.55"/><rect x="0" y="0" width="330" height="150" rx="14" fill="{W}"/><rect x="26" y="26" width="170" height="12" rx="6" fill="{M2}"/><rect x="26" y="58" width="250" height="12" rx="6" fill="{M2}"/><rect x="26" y="90" width="210" height="12" rx="6" fill="{M2}"/><rect x="26" y="122" width="270" height="12" rx="6" fill="{M2}"/></g>'
scenes[4]=svg(F,b)
# 5 main plan + small note on CREAM
b=''
b+=f'<g transform="translate(110,560) rotate(-3)"><rect x="12" y="14" width="500" height="480" rx="26" fill="{F}" opacity="0.10"/><rect x="0" y="0" width="500" height="480" rx="26" fill="{W}"/><rect x="40" y="36" width="140" height="22" rx="11" fill="{G}"/><circle cx="420" cy="62" r="22" fill="{M2}"/>'
for i in range(5):
    y=110+i*70
    b+=cbox(46,y,44) if i<2 else f'<rect x="46" y="{y}" width="44" height="44" rx="10" fill="{M}"/>'
    b+=f'<rect x="116" y="{y+16}" width="{300-i*20}" height="12" rx="6" fill="{M2}"/>'
b+='</g>'
b+=f'<g transform="translate(640,720) rotate(5)"><rect x="8" y="10" width="270" height="250" rx="22" fill="{F}" opacity="0.10"/><rect x="0" y="0" width="270" height="250" rx="22" fill="{M}"/><rect x="104" y="-14" width="62" height="34" rx="12" fill="{G}"/>'
b+=f'<path d="M70 120 a30 30 0 0 1 56 -14 a38 38 0 0 1 72 8 a28 28 0 0 1 4 56 h-120 a28 28 0 0 1 -12 -50z" transform="translate(0,0)" fill="{GR}"/>'
b+=f'<rect x="50" y="196" width="170" height="12" rx="6" fill="{G2}"/>'
b+='</g>'
b+=f'<g transform="translate(860,820) rotate(35)"><rect x="-12" y="-130" width="24" height="220" rx="12" fill="{F}"/><path d="M-12 90 L0 130 L12 90Z" fill="{SK}"/></g>'
scenes[5]=svg(C,b)
# 6 fork on MINT
b=''
b+=f'<ellipse cx="540" cy="1034" rx="430" ry="20" fill="{M2}" opacity="0.55"/>'
b+=f'<path d="M440 1010 C470 880 640 860 600 640" stroke="{G}" stroke-width="30" stroke-linecap="round" fill="none"/><path d="M440 1010 C470 880 640 860 600 640" stroke="{M}" stroke-width="3" stroke-dasharray="14 18" fill="none"/>'
b+=f'<path d="M440 1010 C540 1030 640 1010 740 970" stroke="{F}" stroke-width="20" stroke-linecap="round" stroke-dasharray="2 40" fill="none"/>'
b+=f'<circle cx="770" cy="956" r="24" fill="{F}"/>'
b+=f'<rect x="594" y="500" width="12" height="130" fill="{F}"/><path d="M606 500 h100 l-26 36 l26 36 h-100z" fill="{F}"/>'
b+=shoe(190,960,0.6,col=G,sole=W)
scenes[6]=svg(M,b)
# 7 chain on CREAM
b=''
base=980
b+=f'<rect x="90" y="{base+12}" width="840" height="14" rx="7" fill="{M2}"/>'
xs=[100+i*116 for i in range(6)]
hs=[260,130,260,130,260,130]
for x,h in zip(xs,hs):
    b+=f'<rect x="{x}" y="{base-h}" width="100" height="{h}" rx="22" fill="{G}"/>'
    b+=f'<path d="M{x+26} {base-h/2} L{x+46} {base-h/2+20} L{x+76} {base-h/2-20}" stroke="{W}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
b+=f'<path d="M{xs[-1]+112} {base-65} H 872" stroke="{G2}" stroke-width="10" stroke-dasharray="4 24" stroke-linecap="round"/>'
b+=f'<rect x="890" y="{base-420}" width="14" height="432" rx="7" fill="{F}"/><path d="M904 {base-420} h76 l-18 34 l18 34 h-76z" fill="{G}"/>'
scenes[7]=svg(C,b)
# 8 comment bubble on GREEN
b=''
b+=f'<path d="M290 610 h500 a110 110 0 0 1 110 110 v150 a110 110 0 0 1 -110 110 h-330 l-130 100 v-100 h-40 a110 110 0 0 1 -110 -110 v-150 a110 110 0 0 1 110 -110z" fill="{W}"/>'
for x in (440,540,640): b+=f'<circle cx="{x}" cy="795" r="26" fill="{M2}"/>'
scenes[8]=svg(G,b)
for k,v in scenes.items():
    p=OUT/f"s1_{k:02d}.svg"; p.write_text(v)
    subprocess.run(["rsvg-convert","-w","1080","-h","1920",str(p),"-o",str(OUT/f"s1_{k:02d}.png")],check=True)
# contact sheet
from PIL import Image, ImageDraw
ims=[Image.open(OUT/f"s1_{k:02d}.png").convert("RGB") for k in range(1,9)]
tw,th=270,480
sheet=Image.new("RGB",(tw*4+50,th*2+30),"#888")
for i,im in enumerate(ims):
    t=im.resize((tw,th)); d=ImageDraw.Draw(t)
    # safe zone guides
    for y in (480,1100,1480): d.line([(0,y*th/1920),(tw,y*th/1920)],fill="#FF4D4D",width=1)
    sheet.paste(t,(10+(i%4)*(tw+10),10+(i//4)*(th+10)))
sheet.save("/home/claude/s1/sheet.png")
