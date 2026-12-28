"""Rebuild src/data/cities/index.json from the city files and validate all data.
Checks: rating > 4.0, coords inside Germany, unique ids per city, English fields present, city cap.
Also writes src/data/markers.json (slim records the map/list/search load up front)."""
import json, glob, os, sys, re
# hand-written Xiaohongshu summaries, re-applied on every build: {"city:id": [zh, en]}
XS = json.load(open(os.path.join(os.path.dirname(__file__), 'xhs-summaries.json')))
used = set()
# Google Maps menu highlights (scripts/out/<city>-dishes.json, from gmaps-dishes.js) + translations
# dish-zh.json: {"original dish": ["中文", "English"] | null}  (null = generic, not shown)
HERE = os.path.dirname(os.path.abspath(__file__))
DZ = json.load(open(os.path.join(HERE, 'dish-zh.json'))) if os.path.exists(os.path.join(HERE, 'dish-zh.json')) else {}
PLACEHOLDER = '招牌菜（看谷歌评论高频词）'
from dishes import TRANS
DZL = {k.lower(): v for k, v in DZ.items()}
SIZE = re.compile(r'\s+(\d+([.,]\d+)?\s*(l|cl|ml|st|stk|stück|pcs|g)|nr\.?\s*\d+|\(\d+\))\s*$', re.I)
def lookup(o):
    for k in (o, SIZE.sub('', o)):
        if k in DZ: return True, DZ[k]
        if k.lower() in DZL: return True, DZL[k.lower()]
        t = TRANS.get(k.lower())
        if t: return True, [t, k[:1].upper() + k[1:]]
    return False, None
missing = {}
# review-quote translations: quote-zh.json {qid: "中文"}, qid = sha1(quote)[:10]; sources in quote-tr/*.tsv (qid \t 中文)
import hashlib
QZ = json.load(open(os.path.join(HERE, 'quote-zh.json'))) if os.path.exists(os.path.join(HERE, 'quote-zh.json')) else {}
qid = lambda x: hashlib.sha1(x.encode()).hexdigest()[:10]
qmissing = {}
DRINKRE = re.compile(r'酒|啤|咖啡|拿铁|卡布奇诺|馥芮白|浓缩|奶茶|茶$|^茶|柠檬水|汽水|果昔|奶昔|拉西|可乐|Spritz|鸡尾酒|莫吉托|马天尼|尼格罗尼|骡子|司令|Ouzo|IPA|艾尔|世涛|拉格|皮尔森|香槟|Kölsch|Alt')
def merge_dishes(s, menu):
    base = s.setdefault('dishesTopic', s.get('dishes', []))  # dishes as built, before menu merge
    base = [d for d in base if d['name'] != PLACEHOLDER]
    cand = [(o, True) for o in menu.get('popular', [])[:6]] + [(o, False) for o in menu.get('other', [])[:6]]
    picked, nmiss = [], 0
    rest = s.get('category') not in ('bar', 'cafe', 'german')
    nfood = lambda: sum(1 for p in picked if not (rest and DRINKRE.search(p['name'])))
    for o, ispop in cand:
        o = o.strip().rstrip('.').strip()
        if nfood() + nmiss >= 4: break
        ok, v = lookup(o)
        if not ok: missing[o] = missing.get(o, 0) + 1; nmiss += 1; continue
        if v is None: continue
        zh, en = v
        if any(p['name'] == zh for p in picked): continue
        picked.append({'name': zh, 'nameEn': en, 'orig': o if o.lower() != en.lower() else None, 'must': ispop, 'src': 'menu'})
    pop = [d for d in picked if d['must']]; oth = [d for d in picked if not d['must']]
    musts = [d for d in base if d.get('must')]
    order = musts + pop[:4] + [d for d in base if not d.get('must')] + pop[4:] + oth
    seen, res = set(), []
    for d in order:
        k = d['name']
        if k in seen: continue
        seen.add(k); res.append(d)
    res = res[:6] or s['dishesTopic']
    res = [dict(d) for d in res]
    if s.get('category') not in ('bar', 'cafe', 'german'):  # restaurants: food first, at most one drink, never starred
        isdrink = lambda d: bool(DRINKRE.search(d['name']))
        food, drinks = [d for d in res if not isdrink(d)], [d for d in res if isdrink(d)][:1]
        for d in drinks: d['must'] = False
        if food: res = food + drinks
    nm = 0
    for d in res:
        if d.get('must'):
            nm += 1
            if nm > 3: d['must'] = False
    if not nm and pop: res[0]['must'] = True
    s['dishes'] = res
    names = [str(x.get('orig') or x.get('nameEn') or '').lower() for x in res] + [str(x.get('nameEn') or '').lower() for x in res]
    FOOD = re.compile(r'\b(food|dish|dishes|taste|tasty|delicious|flavou?r|fresh|cooked|meat|fish|soup|noodles?|sauce|dessert|cake|coffee|beer|wine|ramen|sushi|pizza|burger|steak|menu|portion|spicy|crispy)\b', re.I)
    NEG = re.compile(r"\b(bad|terrible|awful|horrible|rude|worst|disappoint\w*|overpriced|unfriendly|dirty|bland|never again|waited|wait(ing)? (for|almost)|cold food|not (good|worth|recommend\w*)|don'?t|didn'?t|wasn'?t|no one|expensive|mediocre|poor|slow|lack\\w*|tough|tho|would have|expected|but|not much|however|unfortunately)\b", re.I)
    score = lambda x: 2 * any(n and len(n) > 3 and n in x.lower() for n in names) + bool(FOOD.search(x))
    q = [x for x in menu.get('quotes', []) if len(x) > 20 and not NEG.search(x) and score(x) and QZ.get(qid(x)) != '-']
    q.sort(key=lambda x: -score(x))
    # the auto note ("谷歌评论常提到：…") only repeats the dish list once menu dishes exist
    s.setdefault('noteTopic', [s.get('note'), s.get('en', {}).get('note')])
    nz, ne = s['noteTopic']
    if picked and nz and ('谷歌评论常提到' in nz or re.search(r'谷歌 [\d.]+ 分', nz)):
        nz = re.split(r'谷歌', nz)[0].rstrip('，, ') or None
        ne = re.split(r'Google', ne or '')[0].rstrip('., ') or None
    s['note'] = nz
    s.setdefault('en', {})['note'] = ne
    s.setdefault('google', {}).pop('quotes', None)
    s['google'].pop('quotesZh', None)
    if q:
        s['google']['quotes'] = q[:2]
        for x in q[:2]:
            if qid(x) not in QZ: qmissing[qid(x)] = x
        s['google']['quotesZh'] = [QZ.get(qid(x)) for x in q[:2]]
ROOT = '/Users/richard/Projects/food-map/src/data/cities'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from select_lib import STATE, STATES, CAP, COUNTRY
NRW = ['duesseldorf', 'koeln', 'bonn', 'essen', 'dortmund', 'muenster', 'aachen', 'duisburg', 'bochum', 'wuppertal', 'bielefeld',
       'moenchengladbach', 'gelsenkirchen', 'krefeld', 'oberhausen']
STATE_ORDER = ['NW', 'BE', 'HH', 'BY', 'BW', 'HE', 'SN', 'NI', 'HB', 'RP', 'ST', 'TH', 'SH', 'MV', 'BB', 'IDF', 'PACA', 'ARA', 'NAQ', 'OCC', 'GES', 'NMD', 'HDF', 'BFC', 'PDL', 'BRE', 'CVL', 'MC',
              'LAZ', 'LOM', 'TOS', 'VEN', 'CAM', 'EMR', 'PIE', 'SIC', 'SAR', 'LIG', 'PUG', 'TAA', 'UMB', 'MAD', 'CAT', 'AND', 'ARG', 'CYL', 'CLM', 'VAL', 'BAL', 'GLC', 'PV', 'AST', 'NAV', 'NHO', 'GRO', 'ZHO', 'NBR', 'UTR', 'LIM', 'BRU', 'VLG', 'VBR', 'WAL', 'ZRH', 'SG', 'GE', 'BS', 'LU', 'TI', 'BRN', 'WIE', 'SBG', 'TIR', 'STM', 'KTN', 'OOE', 'LIS', 'HAR', 'TAR', 'LUX', 'REY', 'BEG', 'SJJ', 'KOT', 'TIA', 'LMS', 'CLJ', 'PDV', 'KUN', 'VOJ', 'MBX', 'KSC', 'HNK', 'BDV', 'NIC', 'SKP', 'OHD', 'TBS', 'BUS', 'EVN', 'KIV', 'CRT', 'SAE', 'CFU', 'MUG', 'ISR', 'RAM', 'AZO', 'CAN', 'BAS', 'PRN', 'PZR', 'PFO', 'FVG', 'WLS', 'WYK', 'LDZ', 'CBS', 'EXT', 'BRV', 'SBU', 'OLK', 'BAR', 'VAR', 'KPM', 'LBL', 'KLP', 'NIS', 'SHK', 'SYK', 'NTT', 'NFK', 'DEV', 'HAM', 'LEI', 'KNT', 'CHS', 'DUR', 'PEL', 'RIO', 'MUR', 'ALE', 'BRA', 'RIX', 'VNO', 'SOF', 'BUC', 'MLT', 'VGO', 'UPP', 'SKA', 'MJY', 'SDK', 'VLD', 'ROG', 'TRL', 'VD', 'LDN', 'EDH', 'MAN', 'BRS', 'NIR', 'ESX', 'NYK', 'TWR', 'WMD', 'MSY', 'SOM', 'OXF', 'CAM', 'DUB', 'COR', 'LMK', 'GAL', 'ZAG', 'SPL', 'ZAD', 'DBK', 'UUS', 'VSU', 'PIR', 'IST', 'IZM', 'ANT', 'LJU', 'NOR', 'BRG', 'CEN', 'ALG', 'PRG', 'JMK', 'BUD', 'HAJ', 'HOV', 'STO', 'OSL', 'MAZ', 'MPL', 'WLK', 'POM', 'DSL', 'ATT', 'CMA']
ORDER = NRW + sorted((c for c in STATE if c not in NRW), key=lambda c: (STATE_ORDER.index(STATE[c]), -CAP[c], c))
markers = {}
def lite(s):  # only what the map, list and search need
    return {'id': s['id'], 'name': s['name'], 'nameZh': s.get('nameZh'), 'lat': s['lat'], 'lng': s['lng'], 'category': s['category'],
            'cuisine': s.get('cuisine'), 'price': s.get('price'), 'michelin': s.get('michelin'), 'address': s.get('address'),
            'google': {'rating': s['google']['rating'], 'count': s['google'].get('count')},
            'en': {'cuisine': s.get('en', {}).get('cuisine'), 'michelin': s.get('en', {}).get('michelin')},
            'dishes': [{'name': d['name'], 'nameEn': d.get('nameEn'), 'orig': d.get('orig'), 'must': d.get('must', False)} for d in s.get('dishes', [])]}
idx, bad = [], []
BOX = {'DE': (47.2, 55.1, 5.8, 15.1), 'FR': (42.5, 51.2, -2.2, 8.5), 'IT': (36.5, 47.1, 6.6, 18.6), 'ES': (27.5, 43.8, -18.3, 4.4),
       'NL': (50.7, 53.6, 3.3, 7.3), 'BE': (49.5, 51.6, 2.5, 6.5), 'CH': (45.8, 47.9, 5.9, 10.5), 'AT': (46.3, 49.1, 9.5, 17.2),
       'PT': (32.4, 42.2, -31.4, -6.1), 'CZ': (48.5, 51.1, 12.0, 18.9), 'HU': (45.7, 48.6, 16.1, 22.9), 'DK': (54.5, 57.8, 8.0, 15.2),
       'SE': (55.2, 69.1, 10.9, 24.2), 'NO': (57.9, 71.2, 4.5, 31.2), 'PL': (49.0, 54.9, 14.1, 24.2), 'GR': (34.8, 41.8, 19.3, 28.3),
       'HR': (42.3, 46.6, 13.4, 19.5), 'FI': (59.7, 70.1, 19.4, 31.6), 'TR': (35.8, 42.2, 25.6, 44.9), 'SI': (45.4, 46.9, 13.3, 16.7), 'XK': (41.8, 43.3, 20.0, 21.8), 'MK': (40.8, 42.4, 20.4, 23.1), 'GE': (41.0, 43.6, 40.0, 46.8), 'AM': (38.8, 41.3, 43.4, 46.7), 'MD': (45.4, 48.5, 26.6, 30.2), 'BA': (42.5, 45.3, 15.7, 19.7), 'ME': (41.8, 43.6, 18.4, 20.4), 'AL': (39.6, 42.7, 19.2, 21.1), 'CY': (34.5, 35.8, 32.2, 34.7), 'SK': (47.7, 49.7, 16.8, 22.6), 'LV': (55.6, 58.1, 20.9, 28.3), 'LT': (53.9, 56.5, 20.9, 26.9), 'BG': (41.2, 44.3, 22.3, 28.7), 'RO': (43.6, 48.3, 20.2, 29.8), 'EE': (57.5, 59.9, 21.5, 28.3), 'LU': (49.4, 50.2, 5.7, 6.6), 'IS': (63.2, 66.6, -24.6, -13.4), 'RS': (42.2, 46.2, 18.8, 23.1), 'MT': (35.7, 36.1, 14.1, 14.6),
       'GB': (49.8, 60.9, -8.7, 1.8), 'IE': (51.3, 55.5, -10.7, -5.9)}
for cid in ORDER:
    p = f'{ROOT}/{cid}.json'
    if not os.path.exists(p): continue
    d = json.load(open(p)); ids = set()
    mp = f'{HERE}/out/{cid}-dishes.json'
    MENU = json.load(open(mp)) if os.path.exists(mp) else {}
    for s in d['shops']:
        k = f"{cid}:{s['id']}"
        if k in XS:
            s.setdefault('xhs', {}).update({'summary': XS[k][0], 'checked': '2026-12'})
            s.setdefault('en', {})['xhsSummary'] = XS[k][1]; used.add(k)
        if s['id'] in MENU: merge_dishes(s, MENU[s['id']])
        r = s.get('google', {}).get('rating') or 0
        if r <= 4.0: bad.append((cid, s['id'], 'rating', r))
        box = BOX[COUNTRY.get(cid, 'DE')]
        if not (box[0] <= s['lat'] <= box[1] and box[2] <= s['lng'] <= box[3]): bad.append((cid, s['id'], 'coords'))
        if s['id'] in ids: bad.append((cid, s['id'], 'dup id'))
        ids.add(s['id'])
        if 'en' not in s: bad.append((cid, s['id'], 'no en'))
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
    extras = len(json.load(open(f'{os.path.dirname(os.path.abspath(__file__))}/queries/{cid}-extra.json'))) if os.path.exists(f'{os.path.dirname(os.path.abspath(__file__))}/queries/{cid}-extra.json') else 0
    nstar = sum(1 for s in d['shops'] if s.get('michelin') and '推荐' not in s['michelin'])
    if cid != 'duesseldorf' and len(d['shops']) > CAP[cid] + extras + nstar: bad.append((cid, 'cap', len(d['shops']), CAP[cid]))
    st = STATE[cid]
    markers[cid] = [lite(s) for s in d['shops']]
    idx.append({'id': cid, 'name': d['name'], 'nameEn': d['nameEn'], 'country': COUNTRY.get(cid, 'DE'), 'state': st, 'stateZh': STATES[st][0], 'stateEn': STATES[st][1], 'count': len(d['shops'])})
json.dump(idx, open(f'{ROOT}/index.json', 'w'), ensure_ascii=False, indent=1)
json.dump(markers, open(f'{ROOT}/../markers.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(' · '.join(f"{c['name']} {c['count']}" for c in idx), '| total', sum(c['count'] for c in idx))
bad += [('xhs-summaries', k, 'no such shop') for k in XS if k not in used]
if missing: print('untranslated menu dishes:', len(missing), '(run with --missing to dump)')
if qmissing: print('untranslated quotes:', len(qmissing))
if '--missing' in sys.argv: open(f'{HERE}/out/quote-missing.tsv', 'w').write(''.join(f'{k}\t{v}\n' for k, v in qmissing.items()))
if '--missing' in sys.argv: json.dump(sorted(missing, key=lambda k: -missing[k]), open(f'{HERE}/out/dish-missing.json', 'w'), ensure_ascii=False, indent=0)
os.system(f'"{sys.executable}" -I "{HERE}/guides.py"')  # city must-eat guides follow the new shop lists
print('PROBLEMS', bad) if bad else print('all checks passed')
sys.exit(1 if bad else 0)
