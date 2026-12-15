"""Refresh prices.json with TCGplayer market prices (via tcgcsv.com, a daily mirror of TCGplayer's catalog).

Standard library only. Run: python3 scripts/update_prices.py
"""
import json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATEGORY = 89  # Riftbound League of Legends Trading Card Game
SET_NAMES = {'OGN': 'Origins', 'SFD': 'Spiritforged', 'UNL': 'Unleashed', 'VEN': 'Vendetta', 'RAD': 'Radiance'}


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'riftbound-pack-opener/1.0'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode()


def main():
    cards = json.load(open(os.path.join(ROOT, 'data', 'cards.json')))
    updated = get('https://tcgcsv.com/last-updated.txt').strip()[:10]
    groups = json.loads(get(f'https://tcgcsv.com/tcgplayer/{CATEGORY}/groups'))['results']
    by_name = {g['name']: g['groupId'] for g in groups}
    out = {'date': updated, 'p': {}, 'sealed': {}}
    for sid, name in SET_NAMES.items():
        gid = by_name.get(name)
        if not gid:
            print(f'warning: no TCGplayer group for {name}', file=sys.stderr)
            continue
        products = json.loads(get(f'https://tcgcsv.com/tcgplayer/{CATEGORY}/{gid}/products'))['results']
        prices = json.loads(get(f'https://tcgcsv.com/tcgplayer/{CATEGORY}/{gid}/prices'))['results']
        price = {}
        for x in prices:
            price.setdefault(x['productId'], {})[x['subTypeName']] = x['marketPrice'] or x['midPrice']
        by_num = {}
        for q in products:
            num = next((e['value'] for e in q.get('extendedData', []) if e['name'] == 'Number'), None)
            if num and num.upper() not in by_num:
                by_num[num.upper()] = q['productId']
            n = q['name']
            if n.endswith('- Booster Pack'):
                out['sealed'].setdefault(sid, {})['pack'] = price.get(q['productId'], {}).get('Normal')
            if n.endswith('- Booster Display'):
                out['sealed'].setdefault(sid, {})['box'] = price.get(q['productId'], {}).get('Normal')
        for c in cards.get(sid, []):
            pid = by_num.get(c[0].split('-', 1)[1].upper())
            pp = price.get(pid, {}) if pid else {}
            n, f = pp.get('Normal'), pp.get('Foil')
            if n is not None or f is not None:
                out['p'][c[0]] = [n, f]
    if len(out['p']) < 1000:
        sys.exit(f'only {len(out["p"])} prices matched; not writing prices.json')
    json.dump(out, open(os.path.join(ROOT, 'prices.json'), 'w'), separators=(',', ':'))
    print(f'{len(out["p"])} card prices as of {updated}')


if __name__ == '__main__':
    main()
