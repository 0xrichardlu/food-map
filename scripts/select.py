"""Pick candidate shops for a city from scripts/out/<city>-list.json + Michelin list.
Usage: python3 scripts/select.py <cityId>  -> writes scripts/queries/<cityId>.json and scripts/out/<cityId>-pick.json
"""
import json, math, sys, re
ROOT = '/Users/richard/Projects/food-map/scripts'
from select_lib import CENTERS, CITY_NAMES, CAP
CHAINS = re.compile(r"mcdonald|100 montaditos|telepizza|rossopomodoro|old wild west|la tagliatella|vips\b|goiko|febo\b|le pain quotidien|tibits|cojean|burger king|starbucks|vapiano|l'osteria|five guys|hans im gl|peter pane|dean ?& ?david|coffee fellows|tim hortons|kfc|subway|sausalitos|cafe del sol|extrablatt|block house|maredo|jim block|nordsee|backwerk|kamps|le crobag|ditsch|wienerwald|enchilada|frittenwerk|bäckerei schüren|yormas|sushi circle|asia gourmet|mongo's|miss pepper|pottsalat|ristorante da vinci restaurant & bar|bulls ?& ?bears|nooch|cotidiano|green ?gold|immergrün|ruff's|batman|alex |cafe & bar celona|celona|bonchon|tantris|mongos|xiao |^xiao|markt|market|supermarkt|超市|asia ?shop|lieferservice|gmbh|^paul$|^paul |brioche dor|^pret|pokawa|bagelstein|flunch|hippopotamus|^léon|leon de bruxelles|del arte|big fernand|columbus caf|class.croute|bistro régent|bistro regent|courtepaille|buffalo grill|pitaya|o.tacos|memphis coffee|la mie câline|marie blachère|marie blachere|starbucks|ladurée café", re.I)
QUOTA = {'local': 8, 'local2': 6, 'french': 8, 'french2': 6, 'german': 6, 'chinese': 5, 'japanese': 8, 'world': 8, 'cafe': 6, 'bar': 4, 'german2': 4, 'chinese2': 4, 'japanese2': 5, 'world2': 14, 'cafe2': 4, 'bar2': 4}
MINCOUNT = {'local': 300, 'local2': 200, 'french': 300, 'french2': 200, 'german': 300, 'chinese': 150, 'japanese': 150, 'world': 200, 'cafe': 120, 'bar': 120, 'german2': 250, 'chinese2': 100, 'japanese2': 120, 'world2': 150, 'cafe2': 100, 'bar2': 100}
city = sys.argv[1]
QUOTA = {k: round(v * max(CAP[city], 60) / 60) for k, v in QUOTA.items()}  # bigger cities get more candidates; small caps still get a full pool
lat0, lng0, R = CENTERS[city]
L = json.load(open(f'{ROOT}/out/{city}-list.json'))
import os
_mp = f'{ROOT}/out/{city}-michelin.json'  # written by scripts/michelin.js (new cities)
mich = json.load(open(_mp)) if os.path.exists(_mp) else json.load(open(f'{ROOT}/out/michelin-levels.json')).get(city, [])
if len(mich) > 80:
    _rec = [m for m in mich if '推荐' in m['level']]
    mich = [m for m in mich if '推荐' not in m['level']] + _rec[:15]
michnames = [m['name'].lower() for m in mich]
def km(a, b): return 6371 * math.hypot(math.radians(a[0]-b[0]), math.radians(a[1]-b[1]) * math.cos(math.radians(a[0])))
def score(r, n): return (r * n + 4.3 * 250) / (n + 250)
seen, pick = set(), {}
for key, items in L.items():
    cat, q = key.split('|', 1)
    ok = []
    for it in items:
        if not it['rating'] or not it['count'] or it['sponsored'] or it['closed'] or not it['lat']: continue
        if it['rating'] < 4.4 or it['count'] < MINCOUNT[cat]: continue
        if km((it['lat'], it['lng']), (lat0, lng0)) > R: continue
        if CHAINS.search(it['name']): continue
        if any(m in it['name'].lower() or it['name'].lower() in m for m in michnames): continue
        if re.search(r'supermarket|grocery|market|store(?<!coffee store)|lieferservice', it['text'].lower()) and 'coffee' not in it['text'].lower(): continue
        ok.append(it)
    ok.sort(key=lambda x: -score(x['rating'], x['count']))
    pick.setdefault(cat, []).append(ok)
out = {}
for cat, lists in pick.items():
    chosen = []; i = 0
    while len(chosen) < QUOTA[cat] and any(i < len(l) for l in lists):
        for l in lists:  # round-robin across sub-queries so cuisines are mixed
            if i < len(l) and l[i]['href'] not in seen and l[i]['name'] not in seen and len(chosen) < QUOTA[cat]:
                seen.add(l[i]['href']); seen.add(l[i]['name']); chosen.append(l[i])
        i += 1
    out[cat] = chosen
CNAME = CITY_NAMES[city][1]
Q = {}
for cat, items in out.items():
    for it in items:
        sid = re.sub(r'[^a-z0-9]+', '-', it['name'].lower().encode('ascii', 'ignore').decode()).strip('-')[:28] or f'{cat}-{len(Q)}'
        while sid in Q: sid += 'x'
        Q[sid] = f"{it['name']} {CNAME}"; it['cat'] = cat.rstrip('2'); it['sid'] = sid
for m in mich:
    sid = 'm-' + re.sub(r'[^a-z0-9]+', '-', m['name'].lower().encode('ascii', 'ignore').decode()).strip('-')[:26]
    Q[sid] = f"{m['name']} Restaurant {CNAME}"
import os
EX = f'{ROOT}/queries/{city}-extra.json'  # user-requested shops: always scanned and kept
if os.path.exists(EX):
    for sid, e in json.load(open(EX)).items(): Q[sid] = e['query']
json.dump(Q, open(f'{ROOT}/queries/{city}.json', 'w', errors='replace'), ensure_ascii=False, indent=1)
json.dump({'pick': out, 'michelin': mich}, open(f'{ROOT}/out/{city}-pick.json', 'w', errors='replace'), ensure_ascii=False, indent=1)
for cat, items in out.items():
    print(cat, len(items), ' | '.join(f"{x['name']} {x['rating']}({x['count']})" for x in items))
print('michelin', len(mich), 'total queries', len(Q))
