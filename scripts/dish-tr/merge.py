"""Merge dish-tr/*.tsv (orig \t zh \t en; en '=' same as orig; zh '-' = hide) into dish-zh.json"""
import json, glob, os
H = os.path.dirname(os.path.abspath(__file__))
out = {}
for f in sorted(glob.glob(f'{H}/*.tsv')):
    for ln in open(f, encoding='utf8'):
        p = ln.rstrip('\n').split('\t')
        if len(p) != 3: continue
        o, zh, en = p
        out[o] = None if zh == '-' else [zh, o if en == '=' else en]
json.dump(out, open(f'{H}/../dish-zh.json', 'w'), ensure_ascii=False, indent=0)
print(len(out), 'translations')
