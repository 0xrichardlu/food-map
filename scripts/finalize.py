"""Rebuild src/data/cities/index.json from the city files and validate all data.
Checks: rating > 4.0, coords inside Germany, unique ids per city, English fields present, city cap.
Also writes src/data/markers.json (slim records the map/list/search load up front)."""
import json, glob, os, sys
# hand-written Xiaohongshu summaries, re-applied on every build: {"city:id": [zh, en]}
XS = json.load(open(os.path.join(os.path.dirname(__file__), 'xhs-summaries.json')))
used = set()
ROOT = '/Users/richard/Projects/food-map/src/data/cities'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from select_lib import STATE, STATES, CAP
NRW = ['duesseldorf', 'koeln', 'bonn', 'essen', 'dortmund', 'muenster', 'aachen', 'duisburg', 'bochum', 'wuppertal', 'bielefeld',
       'moenchengladbach', 'gelsenkirchen', 'krefeld', 'oberhausen']
STATE_ORDER = ['NW', 'BE', 'HH', 'BY', 'BW', 'HE', 'SN', 'NI', 'HB', 'RP', 'ST', 'TH', 'SH', 'MV']
ORDER = NRW + sorted((c for c in STATE if c not in NRW), key=lambda c: (STATE_ORDER.index(STATE[c]), -CAP[c], c))
markers = {}
def lite(s):  # only what the map, list and search need
    return {'id': s['id'], 'name': s['name'], 'nameZh': s.get('nameZh'), 'lat': s['lat'], 'lng': s['lng'], 'category': s['category'],
            'cuisine': s.get('cuisine'), 'price': s.get('price'), 'michelin': s.get('michelin'), 'address': s.get('address'),
            'google': {'rating': s['google']['rating'], 'count': s['google'].get('count')},
            'en': {'cuisine': s.get('en', {}).get('cuisine'), 'michelin': s.get('en', {}).get('michelin')},
            'dishes': [{'name': d['name'], 'nameEn': d.get('nameEn'), 'must': d.get('must', False)} for d in s.get('dishes', [])]}
idx, bad = [], []
for cid in ORDER:
    p = f'{ROOT}/{cid}.json'
    if not os.path.exists(p): continue
    d = json.load(open(p)); ids = set()
    for s in d['shops']:
        k = f"{cid}:{s['id']}"
        if k in XS:
            s.setdefault('xhs', {}).update({'summary': XS[k][0], 'checked': '2026-12'})
            s.setdefault('en', {})['xhsSummary'] = XS[k][1]; used.add(k)
        r = s.get('google', {}).get('rating') or 0
        if r <= 4.0: bad.append((cid, s['id'], 'rating', r))
        if not (47.2 <= s['lat'] <= 55.1 and 5.8 <= s['lng'] <= 15.1): bad.append((cid, s['id'], 'coords'))
        if s['id'] in ids: bad.append((cid, s['id'], 'dup id'))
        ids.add(s['id'])
        if 'en' not in s: bad.append((cid, s['id'], 'no en'))
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
    extras = len(json.load(open(f'{os.path.dirname(os.path.abspath(__file__))}/queries/{cid}-extra.json'))) if os.path.exists(f'{os.path.dirname(os.path.abspath(__file__))}/queries/{cid}-extra.json') else 0
    nstar = sum(1 for s in d['shops'] if s.get('michelin') and '推荐' not in s['michelin'])
    if cid != 'duesseldorf' and len(d['shops']) > CAP[cid] + extras + nstar: bad.append((cid, 'cap', len(d['shops']), CAP[cid]))
    st = STATE[cid]
    markers[cid] = [lite(s) for s in d['shops']]
    idx.append({'id': cid, 'name': d['name'], 'nameEn': d['nameEn'], 'state': st, 'stateZh': STATES[st][0], 'stateEn': STATES[st][1], 'count': len(d['shops'])})
json.dump(idx, open(f'{ROOT}/index.json', 'w'), ensure_ascii=False, indent=1)
json.dump(markers, open(f'{ROOT}/../markers.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(' · '.join(f"{c['name']} {c['count']}" for c in idx), '| total', sum(c['count'] for c in idx))
bad += [('xhs-summaries', k, 'no such shop') for k in XS if k not in used]
print('PROBLEMS', bad) if bad else print('all checks passed')
sys.exit(1 if bad else 0)
