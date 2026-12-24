"""Lấy giá bán ra vàng miếng SJC (banggia.phuquygroup.vn) và bạc miếng 999 1 lượng (giabac.vn), ghi theo ngày vào docs/wallet/prices.json.
App wallet dùng giá của ngày gần nhất TRƯỚC hôm nay."""
import datetime, html, json, re, sys, unicodedata, urllib.request

OUT = 'docs/wallet/prices.json'
UA = {'User-Agent': 'Mozilla/5.0 (wallet-prices; github.com/vietnamaiproject/content-hub)'}
VN = datetime.timezone(datetime.timedelta(hours=7))


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        return r.read().decode('utf-8', 'replace')


def iso(d, m, y):
    return '%04d-%02d-%02d' % (int(y), int(m), int(d))


def text(url):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style).*?</\1>', ' ', get(url))))
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', t))


def table(url, label):
    """Trả về (ngày niêm yết, giá bán ra) của dòng bắt đầu bằng label: cột 1 mua vào, cột 2 bán ra."""
    t = text(url)
    m = re.search(label + r'\D{0,40}?([\d.,]{7,})\s+([\d.,]{7,})', t, re.I)
    day = re.search(r'(\d{1,2})/(\d{1,2})/(20\d{2})', t)
    if not m or not day:
        raise ValueError('không đọc được bảng giá: ' + t[:400])
    return iso(*day.groups()), int(re.sub(r'\D', '', m.group(2))), t


def gold():
    day, v, t = table('https://banggia.phuquygroup.vn/', 'Vàng miếng SJC')
    if not re.search(r'BÁN LẺ \(Đơn vị: Đồng/Chỉ\)', t, re.I):
        raise ValueError('đơn vị trên bảng giá đã đổi')
    return day, v * 10  # đồng/chỉ -> đồng/lượng


def silver():
    return table('https://giabac.vn/', r'BẠC MIẾNG PHÚ QUÝ 999\s*,?\s*1 LƯỢNG')[:2]


def main():
    data = json.load(open(OUT, encoding='utf-8'))
    bad = 0
    for name, fn, lo, hi in (('gold', gold, 5e7, 1e9), ('silver', silver, 5e5, 2e7)):
        try:
            day, v = fn()
            days = data[name]
            last = days[max(days)] if days else v
            if not lo < v < hi or not 0.7 < v / last < 1.4:
                raise ValueError('giá bất thường %s (gần nhất %s)' % (v, last))
            if day > datetime.datetime.now(VN).date().isoformat():
                raise ValueError('ngày bất thường ' + day)
            days[day] = v
            print(name, day, v)
        except Exception as e:  # một nguồn lỗi thì vẫn lưu nguồn kia
            bad += 1
            print('::error::%s: %s' % (name, e))
    for name in ('gold', 'silver'):
        data[name] = dict(sorted(data[name].items()))
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
