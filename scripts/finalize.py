"""Rebuild src/data/cities/index.json from the city files and validate all data.
Checks: rating > 4.0, coords inside NRW, unique ids per city, English fields present."""
import json, glob, os, sys
ROOT = '/Users/richard/Projects/food-map/src/data/cities'
ORDER = ['duesseldorf', 'koeln', 'bonn', 'essen', 'dortmund', 'muenster', 'aachen', 'duisburg', 'bochum', 'wuppertal', 'bielefeld']
idx, bad = [], []
for cid in ORDER:
    p = f'{ROOT}/{cid}.json'
    if not os.path.exists(p): continue
    d = json.load(open(p)); ids = set()
    for s in d['shops']:
        r = s.get('google', {}).get('rating') or 0
        if r <= 4.0: bad.append((cid, s['id'], 'rating', r))
        if not (50.3 <= s['lat'] <= 52.6 and 5.8 <= s['lng'] <= 9.5): bad.append((cid, s['id'], 'coords'))
        if s['id'] in ids: bad.append((cid, s['id'], 'dup id'))
        ids.add(s['id'])
        if 'en' not in s: bad.append((cid, s['id'], 'no en'))
    idx.append({'id': cid, 'name': d['name'], 'nameEn': d['nameEn'], 'count': len(d['shops'])})
json.dump(idx, open(f'{ROOT}/index.json', 'w'), ensure_ascii=False, indent=1)
print(' · '.join(f"{c['name']} {c['count']}" for c in idx), '| total', sum(c['count'] for c in idx))
print('PROBLEMS', bad) if bad else print('all checks passed')
sys.exit(1 if bad else 0)
