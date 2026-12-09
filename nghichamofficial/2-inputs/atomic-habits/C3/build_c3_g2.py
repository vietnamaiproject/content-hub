"""C3 G2 preview: 7 slides 1080x1350. Nền/minh họa: bg/c3_0X.png (ChatGPT, không chữ), c3_04 thay bằng SVG tự vẽ; chữ + logo đặt bằng HTML.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/C3/build_c3_g2.py"""
import sys, pathlib, base64, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, GREEN, FOREST, MINT, CREAM, BRASS, WHITE
from PIL import Image

N = 7
M = 100  # lề 100 px (brand-guideline mục 5, carousel)

def b64(name):
    return "data:image/png;base64," + base64.b64encode((HERE / "bg" / name).read_bytes()).decode()

def bgimg(name, shift=0, bgcolor=CREAM):
    # ảnh nền phẳng: dịch xuống `shift` px, phần hở phía trên tự trùng màu nền
    return (f'<div style="position:absolute;inset:0;background:{bgcolor}"></div>'
            f'<img src="{b64(name)}" style="position:absolute;left:0;top:{shift}px;width:1080px;height:1350px">')

def ringlogo(color, size=60):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 600 600" fill="none">'
            f'<path d="M300 50 A250 250 0 1 1 117.2 129.5" stroke="{color}" stroke-width="54" stroke-linecap="round"/>'
            f'<circle cx="117.2" cy="129.5" r="54" fill="{BRASS}"/></svg>')

def logo_small(color):
    return (f'<div style="position:absolute;right:{M}px;top:{M}px;display:flex;align-items:center;gap:14px;color:{color};font-size:42px;letter-spacing:.3px">'
            f'{ringlogo(color,56)}<span><b style="font-weight:600">nghĩ</b> <span style="font-weight:300">chậm</span></span></div>')

def logo_big(color):
    return (f'<div style="position:absolute;left:{M}px;bottom:190px;display:flex;align-items:center;gap:26px;color:{color};font-size:80px">'
            f'{ringlogo(color,96)}<span><b style="font-weight:600">nghĩ</b> <span style="font-weight:300">chậm</span></span></div>')

def pg(i, color, handle=False, source=''):
    h = '<span style="font-weight:600">@nghichamofficial</span>' if handle else ''
    s = (f'<div style="position:absolute;left:{M}px;right:{M}px;bottom:150px;font-size:28px;line-height:1.35;font-weight:500;color:{color};opacity:.85">{source}</div>' if source else '')
    return (s + f'<div style="position:absolute;left:{M}px;right:{M}px;bottom:{M}px;display:flex;justify-content:space-between;'
            f'font-size:30px;font-weight:500;color:{color};opacity:.85"><span>{h}</span><span>{i}/{N}</span></div>')

def title(t, color, size=72, top=232):
    return f'<div style="position:absolute;left:{M}px;right:{M}px;top:{top}px;font-size:{size}px;font-weight:700;line-height:1.16;letter-spacing:-.5px;color:{color}">{t}</div>'

def body(t, color, top, size=46, weight=500):
    return f'<div style="position:absolute;left:{M}px;right:{M}px;top:{top}px;font-size:{size}px;font-weight:{weight};line-height:1.38;color:{color}">{t}</div>'

# giày chạy bộ tự vẽ (SVG, nét phẳng, đúng bảng màu)
SHOE = (f'<svg width="760" height="405" viewBox="0 0 300 160" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M24 118V64Q24 52 36 50L74 46Q86 45 94 37L110 24Q117 19 124 24L140 40Q154 54 180 60L246 74Q290 84 292 110V118Z" fill="{GREEN}"/>'
        f'<path d="M232 72L246 74Q290 84 292 110V118H228Q244 98 232 72Z" fill="{MINT}"/>'
        f'<path d="M24 100L24 64Q24 52 36 50L50 48V100Z" fill="{FOREST}"/>'
        f'<path d="M112 36L132 58M126 30L146 52M140 38L158 56" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M62 100Q120 82 204 94" stroke="#fff" stroke-width="9" stroke-linecap="round" fill="none"/>'
        f'<rect x="14" y="114" width="276" height="22" rx="11" fill="{FOREST}"/></svg>')

def S():
    pages = {}
    # 1 hook (xanh lá, chữ trắng)
    pages["01"] = ('<div class="f green">' + bgimg("c3_01.png", 170, GREEN) + logo_small(WHITE)
        + title('“TUẦN SAU MÌNH SẼ TẬP”: MỘT KẾ HOẠCH DỄ TRÔI&nbsp;MẤT', WHITE, 84, 232)
        + body('Đổi sang câu có giờ và địa điểm để kế hoạch cụ thể&nbsp;hơn.', WHITE, 640, 44)
        + pg(1, MINT) + '</div>')
    # 2
    pages["02"] = ('<div class="f cream">' + bgimg("c3_02.png", 40) + logo_small(FOREST)
        + title('VÌ SAO CÂU ĐÓ HAY TRÔI&nbsp;MẤT?', FOREST)
        + body('“Tuần sau” chưa nói rõ khi nào, ở đâu. Thêm giờ và nơi để biết lúc nào mình sẽ làm.', FOREST, 440)
        + pg(2, FOREST) + '</div>')
    # 3 công thức (xanh rừng)
    pages["03"] = ('<div class="f forest">' + bgimg("c3_03.png", 30, FOREST) + logo_small(WHITE)
        + title('CÔNG THỨC MỘT&nbsp;CÂU', WHITE)
        + body('<b style="font-weight:800;color:#fff">Tôi sẽ [việc] lúc [giờ] ở&nbsp;[nơi].</b>', WHITE, 360, 54)
        + body('Một nghiên cứu về kế hoạch cụ thể cho thấy người tham gia thường làm theo ý định nhiều&nbsp;hơn.', MINT, 500, 40)
        + pg(3, MINT, source='Công thức: James Clear, <i>Atomic Habits</i> (ch.5). Nghiên cứu nói về các mục tiêu cụ thể, không đảm bảo kết quả cho mọi người.')
        + '</div>')
    # 4 việc (giày tự vẽ)
    pages["04"] = ('<div class="f cream">' + logo_small(FOREST)
        + title('<span style="color:' + GREEN + '">#1</span> Việc: nhỏ và đo&nbsp;được', FOREST)
        + body('“Tập thể dục” thì mơ hồ, “đi bộ 10 phút” thì làm được. “Học tiếng Anh” thì mơ hồ, “học 15 từ” thì làm&nbsp;được.', FOREST, 440, 44)
        + f'<div style="position:absolute;left:160px;top:760px">{SHOE}</div>'
        + pg(4, FOREST) + '</div>')
    # 5 giờ và nơi
    pages["05"] = ('<div class="f cream">' + bgimg("c3_05.png", 20) + logo_small(FOREST)
        + title('<span style="color:' + GREEN + '">#2</span> Giờ và nơi: chọn thật cụ&nbsp;thể', FOREST)
        + body('Ví dụ: “Tôi sẽ đi bộ 10 phút lúc 6 giờ chiều ở công viên gần&nbsp;nhà.”', FOREST, 440)
        + pg(5, FOREST, source='Ví dụ của Nghĩ Chậm') + '</div>')
    # 6 mẫu điền sẵn
    pages["06"] = ('<div class="f cream">' + bgimg("c3_06.png", 70) + logo_small(FOREST)
        + title('MẪU ĐIỀN SẴN, CHỤP MÀN HÌNH DÙNG&nbsp;LUÔN', FOREST, 64)
        + body('<b style="font-weight:700;color:' + GREEN + '">Tôi sẽ ______ lúc ______ ở&nbsp;______.</b>', FOREST, 430, 46)
        + body('Nếu lỡ, tôi sẽ làm bản nhỏ nhất.', FOREST, 560, 44)
        + pg(6, FOREST, handle=True) + '</div>')
    # 7 CTA (xanh lá), logo lớn ở dưới, bỏ logo nhỏ
    pages["07"] = ('<div class="f green">' + bgimg("c3_07.png", -60, GREEN)
        + title('CÂU KẾ HOẠCH CỦA BẠN TUẦN NÀY LÀ&nbsp;GÌ?', WHITE, 74, 130)
        + body('Viết theo công thức ở bình luận. Kể Nghĩ Chậm nghe&nbsp;nhé!', WHITE, 420, 46)
        + logo_big(WHITE) + pg(7, MINT, handle=True) + '</div>')
    return pages

if __name__ == "__main__":
    out = HERE / "preview-g2"
    render({f"C3-g2-{k}": v for k, v in S().items()}, out, 1080, 1350)
    ims = [Image.open(out / f"C3-g2-0{i}.png").convert("RGB") for i in range(1, 8)]
    s = 0.4; tw, th = int(1080 * s), int(1350 * s)
    sheet = Image.new("RGB", (tw * 4 + 50, th * 2 + 30), "#888")
    for k, im in enumerate(ims):
        sheet.paste(im.resize((tw, th)), (10 + (k % 4) * (tw + 10), 10 + (k // 4) * (th + 10)))
    sheet.save(out / "C3-g2-contact-sheet.jpg", quality=90)
    print(json.dumps({"ok": True}))
