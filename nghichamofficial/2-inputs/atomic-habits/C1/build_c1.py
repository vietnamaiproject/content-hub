"""C1 (A18) pilot carousel: 7 slides 1080x1350 PNG. Run from repo root:
python3 nghichamofficial/2-inputs/atomic-habits/C1/build_c1.py"""
import sys, pathlib, time, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, GREEN, FOREST, MINT, CREAM, BRASS, WHITE
N = 7
def pg(i, dark=False, handle=False):
    c = MINT if dark else FOREST
    h = f'<span style="font-weight:600">@nghichamofficial</span>' if handle else ''
    return f'<div style="position:absolute;left:90px;right:90px;bottom:60px;display:flex;justify-content:space-between;font-size:30px;font-weight:500;color:{c};opacity:.8"><span>{h}</span><span>{i}/{N}</span></div>'
def box(t, sub="", dot=False):
    d = f'<span class="dot" style="margin-left:18px"></span>' if dot else ''
    s = f'<div class="body" style="font-size:42px;margin-top:10px;opacity:.85">{sub}</div>' if sub else ''
    return f'<div style="display:flex;gap:30px;align-items:flex-start;margin-top:44px"><div style="flex:none;width:58px;height:58px;border:6px solid {FOREST};border-radius:10px;margin-top:8px"></div><div><div class="h3" style="font-size:58px;font-weight:700">{t}{d}</div>{s}</div></div>'
def item(n, t, s):
    return f'<div style="margin-top:56px"><div class="lbl" style="color:{GREEN}">việc {n}</div><div class="h2" style="font-size:76px;margin-top:14px">{t}</div><div class="body" style="margin-top:20px">{s}</div></div>'
P = 'position:absolute;left:90px;right:90px;top:110px'
S = {
 "01": f'<div class="f cream"><div style="{P}"><div class="lbl" style="color:{GREEN}">checklist · lưu lại</div><div class="h1" style="font-size:98px;margin-top:40px">Lỡ một ngày&nbsp;rồi?<br>Làm 4 việc&nbsp;này.</div><div class="h3" style="font-size:54px;margin-top:60px;font-weight:500">Bạn bỏ cuộc thường không phải vì lỡ một ngày. Mà vì ngày hôm&nbsp;sau.</div></div>{pg(1)}</div>',
 "02": f'<div class="f forest"><div style="{P}"><div class="lbl" style="color:{MINT}">vì sao</div><div class="h2" style="margin-top:40px">Lỡ một lần chưa làm hỏng thói quen. <span style="color:{MINT}">Bỏ luôn mới làm.</span></div><div class="body" style="margin-top:56px;color:{MINT}">Trong một nghiên cứu, bỏ lỡ một lần không ảnh hưởng đáng kể đến quá trình hình thành thói quen.</div><div style="margin-top:40px;font-size:30px;line-height:1.45;color:{MINT};opacity:.85">Lally và cộng sự (2010), European Journal of Social Psychology. Người tham gia tự chọn một việc ăn, uống hoặc vận động đơn giản, làm mỗi ngày. Không suy ra rằng lỡ bao nhiêu cũng được.</div></div>{pg(2,True)}</div>',
 "03": f'<div class="f cream"><div style="{P}"><div class="lbl">hôm nay</div>{item(1,"Quay lại ngay<br>hôm&nbsp;nay.","Đừng chờ thứ Hai hay đầu tháng. Hôm nay vẫn là một ngày để làm.")}{item(2,"Làm bản nhỏ nhất.","Không bù gấp đôi cho “đủ”. Định chạy 30 phút thì hôm nay đi bộ 5&nbsp;phút cũng&nbsp;được.")}</div>{pg(3)}</div>',
 "04": f'<div class="f cream"><div style="{P}"><div class="lbl">từ mai</div>{item(3,"Tìm đúng lý do lỡ.","Về muộn? Quên? Quá mệt? Sửa đúng chỗ đó: đổi giờ, để đồ sẵn, hay làm nhẹ&nbsp;hơn.")}{item(4,"Đừng lỡ hai lần liền.","Đây là quy tắc kinh nghiệm của James Clear, không phải ngưỡng khoa&nbsp;học.")}</div>{pg(4)}</div>',
 "05": f'<div class="f forest"><div style="{P}"><div class="lbl" style="color:{MINT}">dễ mắc</div><div class="h2" style="margin-top:40px">3 cách khiến một ngày lỡ dễ thành bỏ&nbsp;luôn</div><div class="h3" style="margin-top:60px;line-height:1.5">✕ Bù gấp đôi cho “đủ”<br>✕ Chờ thứ Hai mới làm lại<br>✕ Tự nhủ “mình hỏng rồi”</div><div style="margin-top:50px;font-size:30px;color:{MINT};opacity:.85">Cách nhìn của Nghĩ Chậm, không phải kết quả nghiên cứu.</div></div>{pg(5,True)}</div>',
 "06": f'<div class="f cream"><div style="{P}"><div class="lbl" style="color:{GREEN}">chụp màn hình · dùng khi lỡ</div><div class="h2" style="font-size:80px;margin-top:30px">Khi lỡ một ngày</div>{box("Quay lại ngay hôm nay","không chờ thứ Hai", dot=True)}{box("Làm bản nhỏ nhất","không bù gấp đôi")}{box("Tìm đúng lý do lỡ","rồi sửa đúng chỗ đó")}{box("Đừng lỡ hai lần liền","quy tắc kinh nghiệm")}</div>{pg(6,handle=True)}</div>',
 "07": f'<div class="f green"><div style="{P}"><div class="h2" style="font-size:80px">Việc đầu tiên bạn sẽ làm sau khi lỡ một&nbsp;ngày?</div><div class="h3" style="margin-top:50px;font-weight:500">Viết vào bình luận. Lưu bài này để dùng khi cần.</div><div style="margin-top:70px;font-size:42px;line-height:1.4;color:{MINT}">Lưu ý: nghiên cứu chỉ nói về lỡ <b>một</b> lần với thói quen đơn giản. Lỡ nhiều ngày liền thường là dấu hiệu kế hoạch đang quá nặng: hãy thu nhỏ lại.</div></div><div style="position:absolute;left:90px;bottom:150px" class="logo"><span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div>{pg(7,True,handle=True)}</div>',
}
if __name__ == "__main__":
    t = time.time(); render({f"C1-{k}": v for k, v in S.items()}, HERE / "slides", 1080, 1350)
    print(json.dumps({"render_s": round(time.time() - t, 1)}))
