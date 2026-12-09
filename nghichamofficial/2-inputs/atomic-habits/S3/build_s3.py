"""S3 frames v1: ChatGPT backgrounds (bg/s3_0N.png) + text layers. Frames only (no video).
Run from repo root: python3 -I nghichamofficial/2-inputs/atomic-habits/S3/build_s3.py
Backgrounds are cropped 45/80 px (white borders / slivers from the generator) then rescaled to 1080x1920."""
import sys, pathlib, base64, io
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, FOREST, CREAM, WHITE, MINT, GREEN
from PIL import Image

CROP = (45, 80, 1035, 1840)  # 990x1760 -> 9:16
NODES = {}  # toạ độ tâm 4 nút vòng lặp (cảnh 07), tính khi dựng nền
def bg64(k):
    import numpy as np
    im = Image.open(HERE / "bg" / f"s3_{k}.png").convert("RGB").crop(CROP).resize((1080, 1920), Image.LANCZOS)
    a = np.array(im).astype(int)
    edge = np.concatenate([a[:30].reshape(-1, 3), a[-30:].reshape(-1, 3), a[:, :30].reshape(-1, 3), a[:, -30:].reshape(-1, 3)])
    bgc = tuple(int(v) for v in np.median(edge, axis=0))
    if k == "01":  # hook ở giữa màn hình: thu nhỏ minh hoạ, neo đáy, nền xanh lá phẳng
        sc = 0.5; w, h = int(1080 * sc), int(1920 * sc)
        small = im.resize((w, h), Image.LANCZOS)
        im = Image.new("RGB", (1080, 1920), bgc); im.paste(small, ((1080 - w) // 2, 1920 - h))
    if k == "07":  # vòng lặp: đặt vào vùng hình chính, giữ đủ lớn để ghi chữ vào 4 nút
        ys, xs = np.where(np.abs(a - np.array(bgc)).max(axis=2) > 30)
        x0, y0, x1, y1 = max(xs.min() - 12, 0), max(ys.min() - 12, 0), min(xs.max() + 12, 1080), min(ys.max() + 12, 1920)
        ring = im.crop((x0, y0, x1, y1)); H = 780; sc = H / ring.height; W = int(ring.width * sc)
        ring_s = ring.resize((W, H), Image.LANCZOS)
        px, py = (1080 - W) // 2, 768 - H // 2
        # tâm 4 nút = trọng tâm vùng màu nút trong mỗi hướng (trên, phải, dưới, trái)
        ra = np.array(ring).astype(int); rh, rw = ra.shape[:2]
        fill = ra[int(rh * 0.14), rw // 2]  # màu nút trên cùng
        m = np.abs(ra - fill).max(axis=2) < 18
        yy, xx = np.mgrid[0:rh, 0:rw]; cx, cy = rw / 2, rh / 2
        ang = np.degrees(np.arctan2(yy - cy, xx - cx))  # 0=phải, 90=dưới, -90=trên
        sect = {"top": (ang > -135) & (ang <= -45), "right": (ang > -45) & (ang <= 45),
                "bottom": (ang > 45) & (ang <= 135), "left": (ang > 135) | (ang <= -135)}
        for name, sel in sect.items():
            mm = m & sel
            ys2, xs2 = np.where(mm)
            NODES[name] = (px + xs2.mean() * sc, py + ys2.mean() * sc, (xs2.max() - xs2.min()) * sc)
        from PIL import ImageFilter
        ra2 = np.array(ring_s).astype(int); diff = np.abs(ra2 - np.array(bgc)).max(axis=2)
        mask = Image.fromarray((np.clip((diff - 9) / 10, 0, 1) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.6))
        im = Image.new("RGB", (1080, 1920), bgc); im.paste(ring_s, (px, py), mask)
    b = io.BytesIO(); im.save(b, "PNG"); return base64.b64encode(b.getvalue()).decode()

# title, size, text color, band colour (None = no band), subtitle chunks (first one shown on the static frame)
S = {
 "01": dict(t="BẠN CÓ BIẾT VÌ SAO MÌNH VỪA MỞ ĐIỆN&nbsp;THOẠI KHÔNG?", sz=92, dark=True, band=None, sub=[]),
 "02": dict(t="CẦM MÁY,<br>DÙ CHẲNG CÓ&nbsp;GÌ", sz=96, dark=False, band=CREAM,
            sub=["Nhiều lúc, chẳng ai gọi, cũng không có thông báo.", "Vậy mà tay bạn đã cầm máy."]),
 "03": dict(t="TÍN HIỆU", sz=130, dark=False, band=MINT,
            sub=["Có khi, đó là một vòng lặp nhỏ.", "Bắt đầu từ tín hiệu: một khoảng trống giữa hai việc,", "hay một chút chán, một chút mệt."]),
 "04": dict(t=None, sz=0, dark=True, band=None,
            sub=["Tiếp theo là khao khát:", "trong đầu bật ra một ý nghĩ, xem có gì mới không?"]),
 "05": dict(t="PHẢN HỒI", sz=130, dark=False, band=CREAM, sub=["Rồi đến phản hồi: tay làm theo, gần như không cần nghĩ."]),
 "06": dict(t="PHẦN THƯỞNG", sz=78, dark=False, band=None,
            sub=["Cuối cùng là phần thưởng: bạn thấy dễ chịu một chút.", "Nên lần sau, vòng lặp này dễ chạy lại."]),
 "07": dict(t="VÒNG LẶP THÓI&nbsp;QUEN", sz=84, dark=False, band=None,
            sub=["Đây là cách James Clear, trong Atomic Habits,", "trình bày việc một thói quen hình thành.", "Hiểu cơ chế này là một bước đầu", "để xây thói quen tốt và bỏ thói quen xấu."]),
 "08": dict(t="DỪNG MỘT NHỊP", sz=120, dark=True, band=FOREST,
            sub=["Lần tới, khi tay vừa chạm máy, hãy dừng một nhịp.", "Tự hỏi: mình đang tìm gì?"]),
 "09": dict(t="LÚC NÀO BẠN CẦM MÁY NHIỀU&nbsp;NHẤT?", sz=92, dark=True, band=None,
            sub=["Thời điểm bạn cầm máy nhiều nhất là lúc nào?", "Viết vào bình luận nhé."]),
}
RING = ('<svg width="76" height="76" viewBox="0 0 600 600" style="display:block;flex:none"><path d="M300 50 A250 250 0 1 1 117.2 129.5" '
        'fill="none" stroke="currentColor" stroke-width="54" stroke-linecap="round"/><circle cx="117.2" cy="129.5" r="54" fill="#CBA258"/></svg>')
SUBTITLE_CHUNKS = {k: v["sub"] for k, v in S.items()}  # dùng ở G4 khi gắn thời gian theo giọng

TT = {"01": (560, 560), "06": (50, 330), "08": (110, 430), "07": (110, 215)}  # (top, height) khối tiêu đề; mặc định (40, 430)
def frame(k, chunk=0):
    bgimg = bg64(k)
    d = S[k]; fg = WHITE if d["dark"] else FOREST
    # nền tối hoặc lục: pill trắng; nền sáng: pill xanh rừng (như S5)
    sub_bg, sub_fg = ("rgba(255,255,255,.94)", FOREST) if k in ("01","04","08","09") else ("rgba(30,57,50,.92)", WHITE)
    band = ""
    if d["band"]:
        c = d["band"]
        band = (f'<div style="position:absolute;left:0;right:0;top:0;height:600px;'
                f'background:linear-gradient(to bottom,{c} 0,{c} 440px,rgba(0,0,0,0) 600px)"></div>')
        if c == MINT: band = band.replace("rgba(0,0,0,0)", "rgba(212,233,226,0)")
        if c == CREAM: band = band.replace("rgba(0,0,0,0)", "rgba(242,240,235,0)")
        if c == FOREST: band = band.replace("rgba(0,0,0,0)", "rgba(30,57,50,0)")
    if k == "04":  # tiêu đề nằm trong bong bóng suy nghĩ
        title = (f'<div style="position:absolute;left:230px;width:640px;top:400px;height:200px;display:flex;align-items:center;justify-content:center">'
                 f'<div style="font-size:104px;font-weight:700;color:{FOREST};letter-spacing:-1px;text-align:center">KHAO KHÁT</div></div>')
    else:
        extra = ""
        if k == "07":
            extra = f'<div style="font-size:40px;font-weight:600;margin-top:22px;opacity:.85;letter-spacing:.5px">James Clear · Atomic Habits</div>'
        tt, th = TT.get(k, (40, 430))
        title = (f'<div style="position:absolute;left:100px;right:100px;top:{tt}px;height:{th}px;display:flex;flex-direction:column;justify-content:center">'
                 f'<div style="font-size:{d["sz"]}px;font-weight:700;line-height:1.15;letter-spacing:-1px;text-align:{"center" if k=="01" else "left"}">{d["t"]}</div>{extra}</div>')
    sub = ""
    if d["sub"]:
        t = d["sub"][chunk]; i = t.rfind(" "); t = t[:i] + "&nbsp;" + t[i+1:]
        sub = (f'<div style="position:absolute;left:100px;right:100px;top:1100px;height:380px;display:flex;align-items:center;justify-content:center">'
               f'<span style="background:{sub_bg};color:{sub_fg};font-weight:600;font-size:50px;line-height:1.32;padding:22px 36px;border-radius:26px;text-align:center">{t}</span></div>')
    nodes = ""
    if k == "07":
        order = [("top", "TÍN<br>HIỆU"), ("right", "KHAO<br>KHÁT"), ("bottom", "PHẢN<br>HỒI"), ("left", "PHẦN<br>THƯỞNG")]
        for name, label in order:
            x, y, d_ = NODES[name]
            nodes += (f'<div style="position:absolute;left:{x-110:.0f}px;top:{y-110:.0f}px;width:220px;height:220px;display:flex;align-items:center;justify-content:center;'
                      f'text-align:center;font-weight:700;font-size:38px;line-height:1.1;color:{FOREST}">{label}</div>')
    logo = ""
    if k == "09":
        logo = ('<div style="position:absolute;left:0;right:0;top:1420px;display:flex;justify-content:center;color:#fff" class="logo">'
                + RING + '<span><b>nghĩ</b> <i>chậm</i></span></div>')
    # logo nhỏ góc trên bên phải, lề 100 px (mọi khung; khung 09 đã có logo lớn ở dưới)
    logo_top = ('<div class="logo" style="position:absolute;right:172px;top:172px;zoom:.58">'
                + RING + '<span><b>nghĩ</b> <i>chậm</i></span></div>') if k != "09" else ""
    return (f'<div class="f" style="background:url(data:image/png;base64,{bgimg}) center/cover;color:{fg}">{band}{title}{nodes}{sub}{logo}{logo_top}</div>')

if __name__ == "__main__":
    render({k: frame(k) for k in S}, HERE / "frames-v1", 1080, 1920)
    # sheet để duyệt
    from PIL import ImageDraw
    W, H = 360, 640
    sh = Image.new("RGB", (W * 5 + 60, H * 2 + 30), (40, 40, 40))
    for i, k in enumerate(sorted(S)):
        im = Image.open(HERE / "frames-v1" / f"{k}.png").convert("RGB").resize((W, H), Image.LANCZOS)
        sh.paste(im, (10 + (i % 5) * (W + 10), 10 + (i // 5) * (H + 10)))
    sh.save(HERE / "S3-frames-v1-sheet.png")
