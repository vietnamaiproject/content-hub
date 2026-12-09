"""C2 v1 (G2 v2 approved 08/12/2026): 8 slides 1080x1350. Reuses helpers from C1 v5.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/C2/build_c2_v1.py"""
import sys, pathlib, time, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "C1")); sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, GREEN, FOREST, MINT, CREAM, WHITE
from build_c1_v5 import P, BOOKMARK, BUBBLE, svg

N = 8
def pg(i, dark=False, handle=False):
    c = MINT if dark else FOREST
    h = '<span style="font-weight:600">@nghichamofficial</span>' if handle else ''
    return (f'<div style="position:absolute;left:90px;right:90px;bottom:70px;display:flex;'
            f'justify-content:space-between;font-size:30px;font-weight:500;color:{c};opacity:.8">'
            f'<span>{h}</span><span>{i}/{N}</span></div>')

def ic(body, s=170, col=GREEN):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100" fill="none" stroke="{col}" '
            f'stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')
PHONE = '<rect x="34" y="14" width="32" height="58" rx="6"/><path d="M46 64h8"/>'
CHARGER = ic(PHONE + '<path d="M50 72v10M42 82h16v8H42z"/><path d="M50 30l-6 12h12l-6 12"/>')
CLOCK = ic('<circle cx="50" cy="54" r="30"/><path d="M50 38v16l10 7"/><path d="M22 26l10-8M78 26l-10-8M34 86l-6 8M66 86l6 8"/>')
MOON = ic('<path d="M64 18a34 34 0 1 0 22 46A28 28 0 0 1 64 18z"/><path d="M28 30h10M33 25v10" />')
NOTEBOOK = ic('<rect x="26" y="14" width="50" height="72" rx="5"/><path d="M38 14v72M48 34h18M48 46h18M48 58h12"/>')
FOLDER = ic('<path d="M14 30h26l7 8h39v44H14z"/><rect x="28" y="48" width="12" height="12" rx="2"/>'
            '<rect x="46" y="48" width="12" height="12" rx="2"/><rect x="64" y="48" width="12" height="12" rx="2"/>')
GRAY = ic(PHONE + '<path d="M34 50h32"/><rect x="38" y="20" width="24" height="26" fill="#9a9a9a" stroke="none"/>'
          '<rect x="38" y="52" width="24" height="8" fill="#555" stroke="none"/>')
REACH = ('<svg width="520" height="300" viewBox="0 0 260 150" fill="none" stroke="#D4E9E2" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M10 120h150v-20H40a14 14 0 0 1 0-28h20" /><rect x="10" y="100" width="30" height="20" rx="6"/>'
         '<circle cx="80" cy="95" r="62" stroke-dasharray="4 8" opacity=".7"/>'
         '<rect x="104" y="80" width="16" height="26" rx="3" stroke="#fff" stroke-width="4"/>'
         '<path d="M150 64c14-12 30-16 44-10M200 46l-6 8 10 2" /></svg>')
BED = ('<svg width="720" height="250" viewBox="0 0 288 100" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">'
       '<path d="M8 80V36M8 62h120V80M8 52h30a8 8 0 0 1 8 8"/><rect x="246" y="40" width="20" height="34" rx="4"/>'
       '<path d="M140 57h92" stroke-dasharray="5 8"/><path d="M226 51l8 6-8 6M146 51l-8 6 8 6"/></svg>')
def stairs():
    pts, x, y = [], 20, 140
    for k in range(6):
        pts.append(f'M{x} {y}h40v-20'); x += 40; y -= 20
    dot = '<circle cx="40" cy="128" r="8" fill="#fff" stroke="none"/>'
    return (f'<svg width="640" height="320" viewBox="0 0 280 150" fill="none" stroke="#D4E9E2" stroke-width="4" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{" ".join(pts)}"/>{dot}</svg>')

TT = 'font-size:72px;font-weight:700;line-height:1.16;letter-spacing:-.5px'
def tip(n, body, icon):
    return (f'<div style="display:flex;gap:44px;align-items:center;margin-top:52px;background:#fff;'
            f'border-radius:32px;padding:44px 44px">'
            f'<div style="flex:none;width:170px">{icon}</div>'
            f'<div><div style="font-size:60px;font-weight:800;color:{GREEN};line-height:1">#{n}</div>'
            f'<div style="font-size:48px;font-weight:500;line-height:1.36;margin-top:14px">{body}</div></div></div>')
def tips(i, title, a, b, foot=''):
    f = (f'<div style="position:absolute;left:90px;bottom:120px;font-size:30px;opacity:.7">{foot}</div>' if foot else '')
    return f'<div class="f cream"><div style="{P};top:120px"><div style="{TT}">{title}</div>{a}{b}</div>{f}{pg(i)}</div>'
def check(t):
    return (f'<div style="display:flex;gap:30px;align-items:center;margin-top:34px">'
            f'<div style="flex:none;width:58px;height:58px;border:6px solid {FOREST};border-radius:10px"></div>'
            f'<div style="font-size:50px;font-weight:600;line-height:1.2">{t}</div></div>')

S = {
 "01": f'<div class="f green"><div style="{P};top:200px">'
       f'<div class="h1" style="font-size:112px">ĐIỆN THOẠI CÁCH TAY BẠN BAO&nbsp;XA?</div>'
       f'<div style="font-size:54px;font-weight:500;line-height:1.4;margin-top:60px">6 thay đổi nhỏ giúp bạn bớt cầm điện thoại trong phòng&nbsp;ngủ.</div></div>'
       f'<div style="position:absolute;left:180px;bottom:170px">{BED}</div>{pg(1,True)}</div>',
 "02": f'<div class="f forest"><div style="{P};top:150px">'
       f'<div style="{TT};font-size:80px;color:#fff">KHÔNG CHỈ LÀ CHUYỆN Ý&nbsp;CHÍ</div>'
       f'<div style="font-size:50px;font-weight:600;line-height:1.38;margin-top:54px;color:{CREAM}">Khi điện thoại nằm cạnh gối, bạn dễ với tay lấy nó&nbsp;hơn.</div>'
       f'<div style="font-size:46px;font-weight:500;line-height:1.4;margin-top:34px;color:{MINT}">Trong <i>Atomic Habits</i>, James Clear nhấn mạnh việc thiết kế môi trường để hành vi tốt trở nên dễ thực hiện&nbsp;hơn.</div></div>'
       f'<div style="position:absolute;left:280px;bottom:150px">{REACH}</div>{pg(2,True)}</div>',
 "03": tips(3, "ĐỂ ĐIỆN THOẠI XA TẦM&nbsp;TAY",
            tip(1, "Sạc điện thoại xa giường: muốn cầm máy, bạn phải đứng&nbsp;dậy.", CHARGER),
            tip(2, "Dùng đồng hồ báo thức riêng: sáng dậy không cần mở điện thoại chỉ để xem&nbsp;giờ.", CLOCK),
            "Gợi ý áp dụng của Nghĩ Chậm"),
 "04": tips(4, "BỚT NHỮNG THỨ GỌI BẠN CẦM&nbsp;MÁY",
            tip(3, "Bật Không làm phiền từ một giờ bạn chọn, ví dụ 22h, để bớt thông báo chen vào buổi&nbsp;tối.", MOON),
            tip(4, "Để sách giấy hoặc cuốn sổ cạnh giường, để trong tầm tay có thứ&nbsp;khác.", NOTEBOOK)),
 "05": tips(5, "THÊM MỘT BƯỚC TRƯỚC KHI&nbsp;LƯỚT",
            tip(5, "Cất app hay lướt vào thư mục, ra khỏi màn hình&nbsp;chính.", FOLDER),
            tip(6, "Bật màn hình đen trắng buổi tối: lướt có thể kém hấp dẫn&nbsp;hơn.", GRAY)),
 "06": f'<div class="f cream"><div style="position:absolute;right:90px;top:70px">{BOOKMARK}</div><div style="{P};top:150px">'
       f'<div style="{TT};font-size:78px;color:{GREEN};padding-right:90px">LƯU LẠI, TỐI NAY&nbsp;THỬ</div>'
       + check("Sạc điện thoại xa giường") + check("Đồng hồ báo thức riêng")
       + check("Không làm phiền buổi tối") + check("Sách/sổ cạnh giường")
       + check("Cất app vào thư mục") + check("Màn hình đen trắng")
       + f'</div>{pg(6,handle=True)}</div>',
 "07": f'<div class="f forest"><div style="{P};top:150px">'
       f'<div style="{TT};font-size:80px;color:#fff">KHÔNG CẦN LÀM CẢ 6 TRONG MỘT&nbsp;TỐI</div>'
       f'<div style="font-size:50px;font-weight:500;line-height:1.4;margin-top:54px;color:{CREAM}">Chọn một thay đổi dễ nhất, thử 7 tối xem có hợp với mình&nbsp;không. Hợp thì giữ lại, rồi mới thêm cái tiếp&nbsp;theo.</div></div>'
       f'<div style="position:absolute;left:220px;bottom:150px">{stairs()}</div>{pg(7,True)}</div>',
 "08": f'<div class="f green"><div style="{P};top:200px">{BUBBLE}'
       f'<div class="h2" style="font-size:92px;margin-top:44px">TỐI QUA ĐIỆN THOẠI CỦA BẠN NẰM Ở&nbsp;ĐÂU?</div>'
       f'<div style="font-size:56px;font-weight:600;line-height:1.4;margin-top:60px">Kể Nghĩ Chậm nghe ở bình luận&nbsp;nhé!</div></div>'
       f'<div style="position:absolute;left:90px;bottom:150px" class="logo"><span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div>'
       f'{pg(8,True,handle=True)}</div>',
}

if __name__ == "__main__":
    t = time.time()
    render({f"C2-v1-{k}": v for k, v in S.items()}, HERE / "slides-v1", 1080, 1350)
    print(json.dumps({"render_s": round(time.time() - t, 1)}))
