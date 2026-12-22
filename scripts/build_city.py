"""Build src/data/cities/<city>.json from scan results.
Usage: python3 scripts/build_city.py <cityId> [--report]
Inputs: scripts/out/<city>.json (gmaps-scan), scripts/out/<city>-pick.json (select.py), scripts/out/michelin-levels.json
Rules: Google rating must be > 4.0, not closed, inside the city radius, Michelin names must match.
"""
import json, math, re, sys, urllib.parse
from select_lib import CENTERS, CITY_NAMES  # noqa
from dishes import TRANS, WARN, KIND, WARN_EN, KIND_EN, LEVEL_EN, DRINK

ROOT = '/Users/richard/Projects/food-map'
city = sys.argv[1]
report = '--report' in sys.argv
lat0, lng0, R = CENTERS[city]
scan = json.load(open(f'{ROOT}/scripts/out/{city}.json'))
pick = json.load(open(f'{ROOT}/scripts/out/{city}-pick.json'))
mich = {('m-' + re.sub(r'[^a-z0-9]+', '-', m['name'].lower().encode('ascii', 'ignore').decode()).strip('-')[:26]): m for m in pick['michelin']}
picked = {x['sid']: x for items in pick['pick'].values() for x in items}
import os
EXP = f'{ROOT}/scripts/queries/{city}-extra.json'
extra = json.load(open(EXP)) if os.path.exists(EXP) else {}

def km(a, b): return 6371 * math.hypot(math.radians(a[0] - b[0]), math.radians(a[1] - b[1]) * math.cos(math.radians(a[0])))
def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower().replace('ö', 'o').replace('ü', 'u').replace('ä', 'a').replace('é', 'e').replace('è', 'e'))

def category(kind, mlevel, name='', fallback='world'):
    if mlevel and ('一星' in mlevel or '二星' in mlevel or '三星' in mlevel): return 'fine'
    if re.search(r'brauhaus|brauerei|gaststätte|gasthaus|gaststaette|bierhaus|weinhaus', name.lower()): return 'german'
    k = (kind or '').lower()
    if k in ('restaurant', 'snack bar', 'buffet restaurant', 'takeout restaurant', 'fast food restaurant', '') and fallback != 'world': return fallback
    if k == 'gastropub': return 'german'
    for cat, words in (('chinese', ['chinese', 'hot pot', 'dim sum', 'cantonese', 'sichuan', 'taiwanese', 'uyghur', 'hong kong', 'shanghai', 'dumpling', 'noodle shop']),
                       ('japanese', ['japanese', 'ramen', 'sushi', 'korean', 'vietnamese', 'thai', 'asian', 'indonesian', 'filipino', 'izakaya', 'udon', 'pho', 'malaysian', 'pan-asian']),
                       ('bar', ['beer bar', 'craft beer', 'cocktail', 'wine bar', 'pub', 'lounge']),
                       ('german', ['brewpub', 'german', 'bavarian', 'beer hall', 'brewery', 'austrian', 'rhineland', 'westphalian', 'schnitzel']),
                       ('cafe', ['cafe', 'coffee', 'bakery', 'ice cream', 'dessert', 'patisserie', 'pastry', 'breakfast', 'brunch', 'tea house', 'cake', 'chocolate', 'gelato', 'confectionery']),
                       ('bar', ['bar', 'cocktail', 'pub', 'beer garden', 'wine', 'lounge', 'beer'])):
        if any(w in k for w in words): return cat
    return fallback

def price(s, mmeta):
    if mmeta:
        m = re.match(r'(€+)', mmeta)
        if m: return m.group(1)
    if not s: return '€€'
    nums = [int(x) for x in re.findall(r'\d+', s)]
    hi = nums[-1] if nums else 30
    return '€' if hi <= 20 else '€€' if hi <= 40 else '€€€' if hi <= 80 else '€€€€'

def parse_topic(t):
    m = re.match(r'(.+?) \((\d+)\)$', t)
    return (m.group(1).strip(), int(m.group(2))) if m else (t, 0)

untranslated = {}
shops = []
for sid, r in scan.items():
    if not r or not r.get('rating') or not r.get('lat'): continue
    is_m = sid in mich
    m = mich.get(sid)
    if is_m:  # Michelin lookups were by name: require the name to match
        a, b = norm(m['name']), norm(r['name'] or '')
        if not (a[:6] in b or b[:6] in a): continue
    elif sid in extra: pass
    elif sid not in picked: continue
    elif km((r['lat'], r['lng']), (picked[sid]['lat'], picked[sid]['lng'])) > 0.5: continue  # search hit a different shop
    if r['rating'] <= 4.0 or r.get('closed'): continue
    if km((r['lat'], r['lng']), (lat0, lng0)) > R + (6 if is_m else 0): continue
    level = m['level'] if m else None
    cat = category(r.get('kind'), level, r['name'] or '', picked[sid]['cat'] if sid in picked else extra.get(sid, {}).get('cat', 'world'))
    topics = [parse_topic(t) for t in r.get('topics', [])]
    food = [(TRANS[t.lower()], n, t) for t, n in topics if t.lower() in TRANS]
    for t, n in topics:
        if t.lower() not in TRANS and t.lower() not in WARN: untranslated[t.lower()] = untranslated.get(t.lower(), 0) + n
    seen = set(); dishes = []
    for zh, n, en in food:
        if zh in seen or zh is None: continue
        if cat not in ('bar', 'german') and zh in DRINK: continue
        seen.add(zh); dishes.append({'name': zh, 'nameEn': en[:1].upper() + en[1:], 'must': len(dishes) < 2 and n >= 8})
    dishes = dishes[:5]
    warns, warnsEn = [], []
    for t, n in topics:
        w = WARN.get(t.lower())
        if w and w not in warns and n >= 3: warns.append(w); warnsEn.append(WARN_EN[w])
    kind_en = r.get('kind') or ''
    kind_zh = KIND.get(kind_en.lower(), kind_en)
    if m:
        mkind = (m['meta'] or '').split('·')[-1].strip()
        mk = mkind.split(' ')[0] if mkind.lower() not in KIND else mkind
        kind_zh = KIND.get(mkind.lower(), kind_zh or mkind)
        kind_en = KIND_EN.get(kind_zh, kind_en or mkind)
    if not dishes:
        dishes = [{'name': '品鉴套餐', 'nameEn': 'Tasting menu', 'must': True}] if cat == 'fine' else [{'name': '招牌菜（看谷歌评论高频词）', 'nameEn': 'House specialties (see Google review topics)', 'must': False}]
    top = '、'.join(d['name'] for d in dishes[:3]); topEn = ', '.join(d['nameEn'] for d in dishes[:3])
    note = (f"{level.replace(' 2026', '')}，" if level else '') + (f"谷歌评论常提到：{top}" if food else f"谷歌 {r['rating']} 分（{r['count']:,} 条评价）")
    noteEn = (f"{LEVEL_EN[level]}. " if level else '') + (f"Google reviewers often mention: {topEn}" if food else f"Google {r['rating']} ({r['count']:,} reviews)")
    addr = (r.get('address') or '').replace(', Germany', '').replace(', Deutschland', '')
    nm = r['name']
    shops.append({
        'id': sid, 'name': nm, 'nameZh': '', 'category': cat, 'cuisine': kind_zh or '餐厅', 'address': addr,
        'lat': r['lat'], 'lng': r['lng'], 'price': price(r.get('price'), m and m['meta']), 'dishes': dishes,
        'note': note, 'warn': '；'.join(warns) or None, 'tip': None, 'michelin': level,
        'en': {'cuisine': re.sub(r'\s+restaurant$', '', kind_en or '', flags=re.I) or 'Restaurant', 'note': noteEn, 'warn': '; '.join(warnsEn) or None, 'tip': None, 'michelin': LEVEL_EN.get(level)},
        'google': {'rating': r['rating'], 'count': r['count'], 'checked': '2026-12', 'topics': r.get('topics', []),
                   'url': 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(f"{nm} {addr}")},
        'xhs': {'summary': None, 'mentions': [], 'checked': None,
                'searchUrl': 'https://www.xiaohongshu.com/search_result?keyword=' + urllib.parse.quote(f"{CITY_NAMES[city][0]} {nm}")},
    })

# keep Michelin stars + Bib; at most 6 "recommended"; cap 40 overall
def sc(s): return (s['google']['rating'] * s['google']['count'] + 4.3 * 250) / (s['google']['count'] + 250)
must = [s for s in shops if s['id'] in extra]
shops = [s for s in shops if s['id'] not in extra]
star = [s for s in shops if s['michelin'] and '推荐' not in s['michelin']]
rec = sorted([s for s in shops if s['michelin'] and '推荐' in s['michelin']], key=sc, reverse=True)[:4]
rest = sorted([s for s in shops if not s['michelin']], key=sc, reverse=True)
# fill remaining slots round-robin over categories so beer halls, Chinese etc. aren't crowded out
slots = 40 - len(star) - len(rec)
bycat = {}
for x in rest: bycat.setdefault(x['category'], []).append(x)
order = ['german', 'japanese', 'world', 'chinese', 'cafe', 'bar', 'fine']
chosen = []
while len(chosen) < slots and any(bycat.values()):
    for c in order:
        if bycat.get(c) and len(chosen) < slots: chosen.append(bycat[c].pop(0))
final = must + star + rec + chosen
for x in must:  # hand-written notes for user-requested shops
    e = extra[x['id']]
    if e.get('note'): x['note'] = e['note']; x['en']['note'] = e.get('noteEn', x['en']['note'])
    if e.get('warn'): x['warn'] = e['warn']; x['en']['warn'] = e.get('warnEn')
final.sort(key=lambda s: ['fine', 'german', 'chinese', 'japanese', 'world', 'cafe', 'bar'].index(s['category']))
data = {'id': city, 'name': CITY_NAMES[city][0], 'nameEn': CITY_NAMES[city][1], 'updated': '2026-12-22', 'minRating': 4.0,
        'sources': ['Google Maps', 'MICHELIN Guide 2026'], 'shops': final}
json.dump(data, open(f'{ROOT}/src/data/cities/{city}.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(city, len(final), dict(Counter(s['category'] for s in final)))
if report:
    for s in final: print(' ', s['category'], '|', s['name'], s['google']['rating'], '|', s['cuisine'], '|', ' · '.join(d['name'] for d in s['dishes']), '|', s['warn'] or '')
    print('UNTRANSLATED', sorted(untranslated.items(), key=lambda x: -x[1])[:80])
