"""Lấy giá bán ra vàng miếng SJC (sjc.com.vn) và bạc miếng 999 1 lượng (giabac.vn), ghi theo ngày vào docs/wallet/prices.json.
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


def gold():
    j = json.loads(get('https://sjc.com.vn/GoldPrice/Services/PriceService.ashx'))
    row = next(x for x in j['data'] if x['TypeName'].startswith('Vàng SJC 1L') and 'Hồ Chí Minh' in x['BranchName'])
    day = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', j['latestDate'])
    return iso(*day.groups()), round(float(row['SellValue']))


def silver():
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style).*?</\1>', ' ', get('https://giabac.vn/'))))
    t = re.sub(r'\s+', ' ', unicodedata.normalize('NFC', t))
    m = re.search(r'BẠC MIẾNG PHÚ QUÝ 999\s*,?\s*1 LƯỢNG\D{0,40}?([\d.,]{7,})\s+([\d.,]{7,})', t, re.I)
    if not m:
        raise ValueError('không thấy dòng bạc miếng 1 lượng: ' + t[:600])
    day = re.search(r'(\d{1,2})/(\d{1,2})/(20\d{2})', t)
    date = iso(*day.groups()) if day else datetime.datetime.now(VN).date().isoformat()
    return date, int(re.sub(r'\D', '', m.group(2)))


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
