"""quote-tr/add.py <name> < numbered  — lines 'N<TAB>中文' (N = line in out/quote-src.tsv, from 1) -> quote-tr/<name>.tsv (qid<TAB>中文)"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
src = [l.split('\t')[0] for l in open(f'{H}/../out/quote-src.tsv', encoding='utf8')]
rows = []
for ln in sys.stdin:
    p = ln.rstrip('\n').split('\t')
    if len(p) == 2 and p[0].strip().isdigit(): rows.append(f'{src[int(p[0]) - 1]}\t{p[1].strip()}\n')
open(f'{H}/{sys.argv[1]}.tsv', 'w', encoding='utf8').writelines(rows)
print(len(rows), 'rows ->', sys.argv[1])
