"""Merge quote-tr/*.tsv (qid \t 中文) into quote-zh.json; qid = sha1(English quote)[:10] (see finalize.py)"""
import json, glob, os
H = os.path.dirname(os.path.abspath(__file__))
out = {}
for f in sorted(glob.glob(f'{H}/*.tsv')):
    for ln in open(f, encoding='utf8'):
        p = ln.rstrip('\n').split('\t')
        if len(p) == 2 and p[1]: out[p[0]] = p[1]
json.dump(out, open(f'{H}/../quote-zh.json', 'w'), ensure_ascii=False, indent=0)
print(len(out), 'quote translations')
