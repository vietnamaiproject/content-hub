"""C1 v6 (short text, owner edits 08/12/2026). Reuses icons/helpers from build_c1_v5.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/C1/build_c1_v6.py"""
import sys, pathlib, time, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, GREEN, FOREST, MINT, CREAM, WHITE
from build_c1_v5 import pg, P, CAL, SHRINK, CAUSES, CHAIN, STAIRS, DOTS, BOOKMARK, BUBBLE

SIGNAL = ('<svg width="180" height="110" viewBox="0 0 120 70" fill="none" stroke="#00704A" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M6 60L34 26"/><rect x="28" y="10" width="16" height="9" rx="3" transform="rotate(-50 36 15)"/>'
          '<path d="M50 38h14M58 32l6 6-6 6"/>'
          '<path d="M92 20v42M92 20c-7-5-15-5-21-2v42c6-3 14-3 21 2M92 20c7-5 15-5 21-2v42c-6-3-14-3-21 2"/></svg>')

T = 'font-size:66px;font-weight:700;line-height:1.18;letter-spacing:-.5px'

def way(n, title, body, icon):
    return (f'<div style="display:flex;gap:40px;align-items:flex-start;margin-top:70px">'
            f'<div style="flex:none;width:180px;display:flex;justify-content:center;padding-top:8px">{icon}</div>'
            f'<div><div style="font-size:58px;font-weight:700;line-height:1.2;color:{GREEN}">#{n} · {title}</div>'
            f'<div style="font-size:48px;font-weight:500;line-height:1.38;margin-top:18px">{body}</div></div></div>')

def thought(q, a):
    return (f'<div style="margin-top:46px;background:rgba(212,233,226,.10);border-radius:28px;padding:36px 40px">'
            f'<div style="font-size:58px;font-weight:700;color:{CREAM};line-height:1.25">“{q}”</div>'
            f'<div style="font-size:48px;font-weight:500;color:{MINT};line-height:1.35;margin-top:14px">→ {a}</div></div>')

def check(t):
    return (f'<div style="display:flex;gap:30px;align-items:center;margin-top:46px">'
            f'<div style="flex:none;width:62px;height:62px;border:7px solid {FOREST};border-radius:12px"></div>'
            f'<div style="font-size:56px;font-weight:600;line-height:1.25">{t}</div></div>')

S = {
 "01": f'<div class="f green"><div style="{P};top:190px">'
       f'<div class="h1" style="font-size:118px">LỠ QUÊN 1&nbsp;NGÀY? THỬ 4&nbsp;CÁCH&nbsp;NÀY</div>'
       f'<div style="font-size:54px;font-weight:500;line-height:1.4;margin-top:64px">Ta bỏ thói quen không phải vì quên 1 ngày, mà vì nghĩ mai cũng không giữ&nbsp;được.</div></div>'
       f'<div style="position:absolute;left:90px;right:90px;bottom:170px;display:flex;justify-content:space-between">{DOTS}</div>{pg(1,True)}</div>',
 "02": f'<div class="f cream"><div style="{P};top:150px">'
       f'<div style="{T};font-size:84px;color:{GREEN}">QUÊN 1 NGÀY KHÔNG XÓA CÔNG SỨC CỦA&nbsp;BẠN</div>'
       f'<div class="body" style="font-size:54px;margin-top:60px">Một nghiên cứu năm 2010 cho thấy lỡ một lần không ảnh hưởng đáng kể đến việc hình thành thói&nbsp;quen.</div>'
       f'<div style="margin-top:40px;display:flex;justify-content:flex-end">{STAIRS}</div></div>'
       f'<div style="position:absolute;left:90px;bottom:110px;font-size:28px;opacity:.7">Nguồn: Lally et al. (2010).</div>{pg(2)}</div>',
 "03": f'<div class="f cream"><div style="{P};top:130px">'
       f'<div style="{T}">4 CÁCH TÁI LẬP THÓI&nbsp;QUEN</div>'
       + way(1, "Quay lại ở cơ hội gần nhất", "Không đợi thứ Hai. Lỡ sáng thì làm&nbsp;tối.", CAL)
       + way(2, "Làm bản nhỏ hơn", "30 phút đọc sách → 1 trang.<br>Một buổi tập → 5 phút vận&nbsp;động.", SHRINK)
       + f'</div>{pg(3)}</div>',
 "04": f'<div class="f cream"><div style="{P};top:130px">'
       f'<div style="{T}">4 CÁCH TÁI LẬP THÓI&nbsp;QUEN</div>'
       + way(3, "Tìm lý do bỏ lỡ", "Không có giờ cố định? Không có gì nhắc? Hay chuẩn bị quá&nbsp;lâu?", CAUSES)
       + way(4, "Tạo tín hiệu cho lần sau", "Đánh răng xong → đọc 1 trang. Để sẵn sách ở đầu&nbsp;giường.", SIGNAL)
       + f'</div>{pg(4)}</div>',
 "05": f'<div class="f forest"><div style="{P};top:130px">'
       f'<div style="{T};font-size:72px;color:#fff">3 SUY NGHĨ KHIẾN BẠN BỎ&nbsp;CUỘC</div>'
       + thought("Hỏng chuỗi rồi.", "Những ngày trước vẫn còn đó.")
       + thought("Mai bù gấp đôi.", "Chỉ cần quay lại nhịp cũ.")
       + thought("Tuần sau làm lại.", "Cơ hội gần nhất là tốt nhất.")
       + f'</div>{pg(5,True)}</div>',
 "06": f'<div class="f cream"><div style="position:absolute;right:90px;top:0">{BOOKMARK}</div><div style="{P};top:150px">'
       f'<div style="{T};font-size:76px;color:{GREEN};padding-right:80px">LƯU LẠI CHO LẦN LỠ&nbsp;NHỊP</div>'
       + check("Quay lại sớm nhất") + check("Làm bản nhỏ hơn")
       + check("Tìm lý do bỏ lỡ") + check("Tạo tín hiệu cho lần&nbsp;sau")
       + f'<div style="font-size:54px;font-weight:600;line-height:1.35;margin-top:90px;color:{GREEN}">Không cần hoàn hảo. Chỉ cần quay&nbsp;lại.</div>'
       f'</div>{pg(6,handle=True)}</div>',
 "07": f'<div class="f green"><div style="{P};top:200px">{BUBBLE}'
       f'<div class="h2" style="font-size:92px;margin-top:44px">LẦN GẦN NHẤT BẠN QUÊN THÓI QUEN&nbsp;GÌ?</div>'
       f'<div style="font-size:56px;font-weight:600;line-height:1.4;margin-top:60px">Kể Nghĩ Chậm nghe ở bình luận&nbsp;nhé!</div></div>'
       f'<div style="position:absolute;left:90px;bottom:150px" class="logo"><span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div>'
       f'{pg(7,True,handle=True)}</div>',
}

if __name__ == "__main__":
    t = time.time()
    render({f"C1-v6-{k}": v for k, v in S.items()}, HERE / "slides-v6", 1080, 1350)
    print(json.dumps({"render_s": round(time.time() - t, 1)}))
