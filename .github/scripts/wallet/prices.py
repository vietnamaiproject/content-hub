"""Lấy giá bán ra vàng miếng SJC (banggia.phuquygroup.vn) và bạc miếng 999 1 lượng (giabac.vn), giá đóng cửa cổ phiếu
(toàn bộ mã, VNDirect), ghi vào docs/wallet/prices.json và stocks.json.
App wallet dùng giá của ngày gần nhất TRƯỚC hôm nay."""
import datetime, html, json, re, sys, unicodedata, urllib.request

OUT = 'docs/wallet/prices.json'
STOCKS = 'docs/wallet/stocks.json'
API = 'https://api-finfo.vndirect.com.vn/v4/stock_prices'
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


def fetch_stocks(now):
    """{ngày: {mã: giá đóng cửa, đồng/cổ phiếu}} của 12 ngày gần nhất. Phiên hôm nay chỉ lấy sau 15:00."""
    since = (now.date() - datetime.timedelta(days=12)).isoformat()
    out, page, pages = {}, 1, 1
    while page <= pages:
        r = json.loads(get('%s?sort=date&q=type:STOCK,ETF~date:gte:%s&size=5000&page=%d' % (API, since, page)))
        print('DEBUG', {k: (v if k != 'data' else v[:2]) for k, v in r.items()}.__repr__()[:700], len(r.get('data', [])))
        pages = r.get('totalPages', 1)
        for x in r['data']:
            day, v = x['date'], round((x.get('close') or 0) * 1000)
            if v > 0 and (day < now.date().isoformat() or (day == now.date().isoformat() and now.hour >= 15)):
                out.setdefault(day, {})[x['code'].upper()] = v
        page += 1
    out = {d: m for d, m in out.items() if len(m) > 500}  # ngày thiếu dữ liệu thì bỏ
    if not out:
        raise ValueError('không đọc được giá cổ phiếu')
    return out


def merge_stocks(old, new, today):
    """Giữ mọi ngày trong 12 ngày gần nhất; cũ hơn thì giữ ngày cuối của mỗi tháng, tối đa 24 tháng."""
    days = {}
    for i, d in enumerate(old.get('dates', [])):
        days[d] = {c: v[i] for c, v in old['close'].items() if v[i]}
    for d, m in new.items():
        days[d] = {**m, **days.get(d, {})}  # không sửa giá đã lưu
    since = (today - datetime.timedelta(days=12)).isoformat()
    last = {d[:7]: d for d in sorted(days)}
    keep = sorted(d for d in days if d >= since or d == last[d[:7]])
    keep = [d for d in keep if d[:4] >= str(today.year - 1)]
    codes = sorted({c for d in keep for c in days[d]})
    return {'dates': keep, 'close': {c: [days[d].get(c, 0) for d in keep] for c in codes}}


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
    try:
        now = datetime.datetime.now(VN)
        try:
            old = json.load(open(STOCKS, encoding='utf-8'))
        except FileNotFoundError:
            old = {}
        st = merge_stocks(old, fetch_stocks(now), now.date())
        st['unit'] = 'VND/cổ phiếu, giá đóng cửa (VNDirect); 0 = không có giá'
        json.dump(st, open(STOCKS, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('stocks', len(st['close']), 'mã, đến ngày', st['dates'][-1], 'FPT', st['close'].get('FPT', [None])[-1])
    except Exception as e:
        bad += 1
        print('::error::stocks: %s' % e)
    data.pop('stock', None)
    for name in ('gold', 'silver'):
        data[name] = dict(sorted(data[name].items()))
    data['unit'] = ('gold, silver: VND/lượng, giá bán ra, vàng miếng SJC (banggia.phuquygroup.vn), bạc miếng 999 1 lượng (giabac.vn)')
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
