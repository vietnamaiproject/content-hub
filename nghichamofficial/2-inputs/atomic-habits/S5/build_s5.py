"""S5 (A08) frames v1, 1080x1920. FRAMES ONLY until owner approves frames + voice script.
Run from repo root: python3 nghichamofficial/2-inputs/atomic-habits/S5/build_s5.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".github" / "scripts" / "render"))
from nc_render import render, GREEN, FOREST, MINT, CREAM, BRASS, WHITE

VO = [
 ("01", "Bạn mua ba khóa học rồi, sao vẫn chưa giỏi lên?"),
 ("02", "Đôi khi, mua khóa học khiến bạn có cảm giác mình đang tiến bộ. Nhưng chuẩn bị chưa phải là thực hành."),
 ("03", "Thay vì mua thêm một khóa học, hãy nói ba câu tiếng Anh."),
 ("04", "Thay vì tải thêm một ứng dụng từ vựng, hãy tự đặt ba câu với từ mới."),
 ("05", "Thay vì gom thêm tài liệu, hãy nghe một đoạn ngắn rồi tự kể lại."),
 ("06", "Thử ngay nhé. Tạm dừng video, dành hai phút nói ba câu tiếng Anh về ngày hôm nay của bạn."),
 ("07", "Khóa học cho bạn kiến thức và định hướng. Nhưng bạn chỉ tiến bộ khi thực sự bắt tay vào luyện tập."),
 ("08", "Xong rồi thì viết ba câu của bạn vào bình luận nhé."),
]

def ic(body, s=260, c=GREEN, vb="0 0 100 100"):
    return (f'<svg width="{s}" height="{s}" viewBox="{vb}" fill="none" stroke="{c}" stroke-width="4.5" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</svg>')
BOX = '<rect x="18" y="{y}" width="64" height="18" rx="3"/><path d="M30 {m}h40"/>'
BOXES = lambda c: ic(''.join(BOX.format(y=y, m=y + 9) for y in (20, 42, 64)), c=c)
SPEECH = lambda c: ic('<path d="M14 18h72v46H44L26 82V64H14z"/><path d="M28 34h44M28 48h30"/>', c=c)
PHONE = ic('<rect x="30" y="10" width="40" height="80" rx="7"/><rect x="38" y="24" width="10" height="10" rx="2"/><rect x="52" y="24" width="10" height="10" rx="2"/><rect x="38" y="40" width="10" height="10" rx="2"/><path d="M45 80h10"/>')
WRITE = ic('<path d="M18 30h44M18 48h44M18 66h30"/><path d="M70 74l14-40 6 3-14 40-7 4z"/>')
PAPERS = ic('<rect x="22" y="14" width="50" height="64" rx="3"/><path d="M30 86h48V24"/><path d="M32 30h30M32 42h30M32 54h20"/>')
LISTEN = ic('<path d="M20 60V48a30 30 0 0 1 60 0v12"/><rect x="14" y="58" width="16" height="26" rx="5"/><rect x="70" y="58" width="16" height="26" rx="5"/>')
CLOCK = ic(f'<circle cx="50" cy="52" r="34" stroke="{WHITE}"/><path d="M50 32v20l12 8" stroke="{WHITE}"/><path d="M40 10h20" stroke="{WHITE}"/>'
           f'<circle cx="84" cy="22" r="7" fill="{BRASS}" stroke="none"/>', s=300)
STAIRS = ic('<path d="M8 88h22V70h22V52h22V34h18"/><circle cx="86" cy="22" r="6" fill="#00704A" stroke="none"/>', s=340)
BUBBLE = ic('<path d="M14 18h72v46H44L26 82V64H14z"/>', s=200, c=WHITE)
ARROW = f'<div style="font-size:90px;color:{GREEN};font-weight:700;margin:0 30px">→</div>'

def sub(text, dark=False):
    i = text.rfind(" "); text = text[:i] + "&nbsp;" + text[i + 1:]
    bg, fg = (CREAM, FOREST) if dark else (FOREST, WHITE)
    return (f'<div style="position:absolute;left:90px;right:90px;bottom:440px;text-align:center">'
            f'<span style="display:inline-block;background:{bg};color:{fg};font-weight:600;font-size:52px;'
            f'line-height:1.3;padding:20px 34px;border-radius:24px">{text}</span></div>')

def pair(a, b):
    return f'<div style="display:flex;align-items:center;justify-content:center;margin-top:90px">{a}{ARROW}{b}</div>'

H = 'position:absolute;left:90px;right:90px;top:300px'
def head(t, size=96, color=FOREST):
    return f'<div style="font-size:{size}px;font-weight:700;line-height:1.15;letter-spacing:-1px;color:{color}">{t}</div>'

V = dict(VO)
F = {
 "01": f'<div class="f green"><div style="{H}">{head("MUA 3 KHÓA HỌC RỒI, SAO&nbsp;VẪN CHƯA&nbsp;GIỎI?", 110, WHITE)}'
       f'<div style="margin-top:100px">{BOXES(WHITE)}</div></div>{sub(V["01"], True)}</div>',
 "02": f'<div class="f cream"><div style="{H}">{head("Chuẩn bị ≠ Thực&nbsp;hành")}'
       f'<div style="display:flex;gap:40px;margin-top:90px">'
       f'<div style="flex:1;border:6px solid {FOREST};border-radius:28px;padding:40px;text-align:center;font-size:56px;font-weight:600;opacity:.55">Chuẩn bị<div style="margin-top:20px">{BOXES(FOREST)}</div></div>'
       f'<div style="flex:1;background:{GREEN};color:#fff;border-radius:28px;padding:40px;text-align:center;font-size:56px;font-weight:600">Thực hành<div style="margin-top:20px">{SPEECH(WHITE)}</div></div></div>'
       f'</div>{sub(V["02"])}</div>',
 "03": f'<div class="f cream"><div style="{H}">{head("Mua thêm khóa học → Nói 3&nbsp;câu", 84)}{pair(BOXES(FOREST), SPEECH(GREEN))}</div>{sub(V["03"])}</div>',
 "04": f'<div class="f cream"><div style="{H}">{head("Tải thêm app từ vựng → Đặt 3&nbsp;câu", 84)}{pair(PHONE, WRITE)}</div>{sub(V["04"])}</div>',
 "05": f'<div class="f cream"><div style="{H}">{head("Gom thêm tài liệu → Nghe rồi kể&nbsp;lại", 84)}{pair(PAPERS, LISTEN)}</div>{sub(V["05"])}</div>',
 "06": f'<div class="f forest"><div style="{H}">{head("Tạm dừng video. 2 phút: nói 3 câu tiếng&nbsp;Anh.", 96, WHITE)}'
       f'<div style="margin-top:80px;display:flex;justify-content:center">{CLOCK}</div></div>{sub(V["06"], True)}</div>',
 "07": f'<div class="f cream"><div style="{H}">{head("Kiến thức từ khóa học. Tiến bộ từ luyện&nbsp;tập.", 92)}'
       f'<div style="margin-top:70px;display:flex;justify-content:flex-end">{STAIRS}</div></div>{sub(V["07"])}</div>',
 "08": f'<div class="f green"><div style="{H}">{BUBBLE}{head("Viết 3 câu của bạn vào bình&nbsp;luận nhé!", 104, WHITE)}</div>'
       f'<div style="position:absolute;left:90px;bottom:200px" class="logo"><span class="ring"></span><span><b>nghĩ</b> <i>chậm</i></span></div></div>',
}

if __name__ == "__main__":
    render(F, HERE / "frames-v1", 1080, 1920)
    (HERE / "02-g2-voice-script.txt").write_text("\n\n".join(t for _, t in VO) + "\n")
