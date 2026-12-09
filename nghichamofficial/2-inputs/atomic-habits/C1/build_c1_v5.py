"""C1 v5 (owner-edited content, 08/12/2026): 7 slides 1080x1350 PNG.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/C1/build_c1_v5.py"""
import sys, pathlib, time, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, GREEN, FOREST, MINT, CREAM, BRASS, WHITE

N = 7
P = 'position:absolute;left:90px;right:90px;top:100px'

def pg(i, dark=False, handle=False):
    c = MINT if dark else FOREST
    h = '<span style="font-weight:600">@nghichamofficial</span>' if handle else ''
    return (f'<div style="position:absolute;left:90px;right:90px;bottom:56px;display:flex;'
            f'justify-content:space-between;font-size:30px;font-weight:500;color:{c};opacity:.8">'
            f'<span>{h}</span><span>{i}/{N}</span></div>')

def svg(body, w=150, h=150, vb="0 0 100 100"):
    return (f'<svg width="{w}" height="{h}" viewBox="{vb}" fill="none" stroke="{GREEN}" '
            f'stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')

# --- icons (flat line, brand green) ---
CAL = svg('<rect x="12" y="20" width="76" height="68" rx="8"/><path d="M12 38h76M32 12v14M68 12v14"/>'
          '<circle cx="50" cy="63" r="14" stroke-width="6"/>')
SHRINK = ('<div style="display:flex;align-items:center;gap:10px;color:' + GREEN + ';font-weight:700">'
          '<span style="font-size:52px">30\'</span><span style="font-size:44px">→</span>'
          '<span style="font-size:52px">5\'</span></div>')
CAUSES = svg('<circle cx="20" cy="30" r="14"/><path d="M20 22v8l6 4"/>'           # clock
             '<path d="M44 40c0-10 6-16 13-16s13 6 13 16v6l4 6H40l4-6z"/><path d="M53 58h8"/>'  # bell
             '<rect x="78" y="18" width="18" height="10" rx="2"/><rect x="74" y="32" width="24" height="10" rx="2"/>'
             '<rect x="70" y="46" width="30" height="10" rx="2"/>', w=180, h=110, vb="0 0 104 64")
CHAIN = ('<div style="display:flex;align-items:center;gap:14px">'
         + svg('<path d="M20 80L70 30"/><rect x="62" y="14" width="26" height="14" rx="4" transform="rotate(45 75 21)"/>', 90, 90)
         + f'<span style="font-size:44px;color:{GREEN};font-weight:700">→</span>'
         + svg('<path d="M50 24v62M50 24c-12-8-26-8-36-4v62c10-4 24-4 36 4M50 24c12-8 26-8 36-4v62c-10-4-24-4-36 4"/>', 90, 90)
         + f'<span style="font-size:44px;color:{GREEN};font-weight:700">→</span>'
         + f'<span style="font-size:40px;color:{GREEN};font-weight:700">1 trang</span></div>')
STAIRS = svg('<path d="M10 150h50v-30h50v-30"/><path d="M150 60h50v-30h50" />'
             '<path d="M110 90h40" stroke-dasharray="3 9" opacity=".5"/>'
             f'<circle cx="250" cy="14" r="11" fill="{GREEN}" stroke="none"/>', w=600, h=320, vb="0 0 270 160")
DOTS = ''.join(
    f'<span style="width:62px;height:62px;border-radius:50%;'
    + ('border:6px solid #fff' if i == 5 else 'background:#fff') + '"></span>' for i in range(7))
BOOKMARK = f'<svg width="70" height="90" viewBox="0 0 70 90"><path d="M6 4h58v82L35 64 6 86z" fill="{BRASS}"/></svg>'
BUBBLE = ('<svg width="130" height="120" viewBox="0 0 100 92" fill="none" stroke="#fff" stroke-width="6" '
          'stroke-linejoin="round"><path d="M10 10h80v56H40L20 86V66H10z"/></svg>')

def way(n, title, body, icon):
    return (f'<div style="display:flex;gap:34px;align-items:flex-start;margin-top:48px">'
            f'<div style="flex:none;width:170px;display:flex;justify-content:center;padding-top:6px">{icon}</div>'
            f'<div><div style="font-size:50px;font-weight:700;line-height:1.2;color:{GREEN}">Cách {n} · {title}</div>'
            f'<div style="font-size:40px;font-weight:500;line-height:1.38;margin-top:14px">{body}</div></div></div>')

def thought(q, a):
    return (f'<div style="margin-top:40px;background:rgba(212,233,226,.10);border-radius:28px;padding:30px 36px">'
            f'<div style="font-size:50px;font-weight:700;color:{CREAM};line-height:1.25">“{q}”</div>'
            f'<div style="font-size:40px;font-weight:500;color:{MINT};line-height:1.38;margin-top:14px">→ {a}</div></div>')

def check(t):
    return (f'<div style="display:flex;gap:28px;align-items:center;margin-top:38px">'
            f'<div style="flex:none;width:56px;height:56px;border:6px solid {FOREST};border-radius:10px"></div>'
            f'<div style="font-size:48px;font-weight:600;line-height:1.25">{t}</div></div>')

T = 'font-size:58px;font-weight:700;line-height:1.18;letter-spacing:-.5px'
S = {
 "01": f'<div class="f green"><div style="{P};top:170px">'
       f'<div class="h1" style="font-size:112px">LỠ QUÊN 1&nbsp;NGÀY? THỬ 4&nbsp;CÁCH&nbsp;NÀY</div>'
       f'<div style="font-size:50px;font-weight:500;line-height:1.4;margin-top:60px">Bạn bỏ thói quen không chỉ do lỡ quên làm 1 ngày, mà vì nghĩ ngày hôm sau cũng sẽ không duy trì&nbsp;được.</div></div>'
       f'<div style="position:absolute;left:90px;right:90px;bottom:170px;display:flex;justify-content:space-between">{DOTS}</div>{pg(1,True)}</div>',
 "02": f'<div class="f cream"><div style="{P}">'
       f'<div style="{T};font-size:70px;color:{GREEN}">QUÊN 1 NGÀY KHÔNG XÓA CÔNG SỨC CỦA&nbsp;BẠN</div>'
       f'<div class="body" style="font-size:44px;margin-top:44px">Bạn đã duy trì thói quen 10 ngày, nhưng hôm qua lỡ quên và cảm thấy như mọi thứ trở về số&nbsp;0?</div>'
       f'<div class="body" style="font-size:44px;margin-top:30px">Không phải vậy. Một nghiên cứu năm 2010 cho thấy việc bỏ lỡ một lần không ảnh hưởng đáng kể đến quá trình hình thành thói&nbsp;quen.</div>'
       f'<div style="margin-top:30px;display:flex;justify-content:flex-end">{STAIRS}</div></div>'
       f'<div style="position:absolute;left:90px;bottom:110px;font-size:28px;opacity:.7">Nguồn: Lally et al. (2010).</div>{pg(2)}</div>',
 "03": f'<div class="f cream"><div style="{P}">'
       f'<div style="{T}">4 CÁCH TÁI LẬP NGAY THÓI&nbsp;QUEN</div>'
       + way(1, "Quay lại ở cơ hội gần nhất", "Đừng đợi thứ Hai, đầu tháng hay một ngày thật nhiều động lực. Nếu sáng nay bạn lỡ buổi tập, hãy quay lại vào buổi tối hoặc lần tiếp theo phù&nbsp;hợp.", CAL)
       + way(2, "Bắt đầu bằng phiên bản nhỏ hơn", "Thay vì chờ đủ 30 phút để đọc sách, hãy đọc 1 trang. Thay vì bỏ luôn buổi tập, hãy vận động 5 phút. Mục tiêu là bắt đầu lại, không phải cố hoàn thành tất cả ngay lập&nbsp;tức.", SHRINK)
       + f'</div>{pg(3)}</div>',
 "04": f'<div class="f cream"><div style="{P}">'
       f'<div style="{T}">4 CÁCH TÁI LẬP NGAY THÓI&nbsp;QUEN</div>'
       + way(3, "Tìm lý do khiến bạn bỏ lỡ", "Bạn quên vì không có giờ cố định, không có gì nhắc nhớ, hay vì phải chuẩn bị quá nhiều mới bắt đầu được? Xác định đúng nguyên nhân để tìm cách khắc&nbsp;phục.", CAUSES)
       + way(4, "Tạo tín hiệu cho lần tiếp theo", "Gắn thói quen với một việc bạn vốn đã làm. Ví dụ: “Sau khi đánh răng buổi tối, tôi sẽ đọc 1 trang sách.” Bạn cũng có thể đặt sách ở đầu giường hoặc chuẩn bị sẵn đồ tập để dễ bắt đầu&nbsp;hơn.", "")
       + f'<div style="margin-top:30px;padding-left:204px;transform:scale(.85);transform-origin:left">{CHAIN}</div></div>{pg(4)}</div>',
 "05": f'<div class="f forest"><div style="{P}">'
       f'<div style="{T};color:#fff">3 SUY NGHĨ DỄ KHIẾN BẠN BỎ CUỘC SAU MỘT LẦN&nbsp;QUÊN</div>'
       + thought("Hỏng chuỗi rồi, làm tiếp cũng vô ích.", "Một ngày bị ngắt không xóa những ngày bạn đã cố gắng.")
       + thought("Mai mình bù gấp đôi.", "Không cần bù hay tự phạt. Chỉ cần quay lại với nhịp bình thường.")
       + thought("Để tuần sau bắt đầu lại.", "Không cần chờ một mốc mới. Hãy bắt đầu ở cơ hội gần nhất.")
       + f'</div>{pg(5,True)}</div>',
 "06": f'<div class="f cream"><div style="position:absolute;right:90px;top:0">{BOOKMARK}</div><div style="{P};top:130px">'
       f'<div style="{T};font-size:66px;color:{GREEN};padding-right:80px">LƯU LẠI CHO LẦN BẠN LỠ&nbsp;NHỊP</div>'
       f'<div class="body" style="font-size:44px;margin-top:36px">Khi lỡ một ngày, hãy nhớ:</div>'
       + check("Quay lại ở cơ hội gần nhất.") + check("Làm phiên bản nhỏ hơn để bắt đầu&nbsp;lại.")
       + check("Tìm nguyên nhân khiến mình bỏ&nbsp;lỡ.") + check("Tạo tín hiệu cụ thể cho lần tiếp&nbsp;theo.")
       + f'<div style="font-size:46px;font-weight:600;line-height:1.35;margin-top:70px;color:{GREEN}">Bạn không cần một khởi đầu hoàn hảo. Bạn cần một lần quay&nbsp;lại.</div>'
       f'</div>{pg(6,handle=True)}</div>',
 "07": f'<div class="f green"><div style="{P};top:170px">{BUBBLE}'
       f'<div class="h2" style="font-size:84px;margin-top:40px">LẦN GẦN NHẤT BẠN QUÊN LÀ THÓI QUEN&nbsp;GÌ?</div>'
       f'<div style="font-size:48px;font-weight:500;line-height:1.4;margin-top:50px;color:{MINT}">Đọc sách, tập thể dục, học ngoại ngữ hay một thói quen&nbsp;khác?</div>'
       f'<div style="font-size:50px;font-weight:600;line-height:1.4;margin-top:40px">Kể Nghĩ Chậm nghe ở phần bình luận&nbsp;nhé!</div></div>'
       f'<div style="position:absolute;left:90px;bottom:150px" class="logo"><span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div>'
       f'{pg(7,True,handle=True)}</div>',
}

if __name__ == "__main__":
    t = time.time()
    render({f"C1-v5-{k}": v for k, v in S.items()}, HERE / "slides-v5", 1080, 1350)
    print(json.dumps({"render_s": round(time.time() - t, 1)}))
