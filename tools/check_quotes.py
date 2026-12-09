"""Verify every evidence quote in data/te-kb.json against sources/txt/<doc>.txt on the cited page.
exact  = quote found verbatim (whitespace-normalised)
words  = all words found on page (table columns split by layout) -> OK, but worth an image look
MISS   = not found -> must be fixed or marked '(read from page image)'
Run: python3 tools/check_quotes.py [--doc D11]
"""
import json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
K = json.load(open(os.path.join(R, 'data', 'te-kb.json'), encoding='utf-8'))
only = sys.argv[sys.argv.index('--doc') + 1] if '--doc' in sys.argv else None
T = {}
def page(d, p):
    if d not in T:
        f = os.path.join(R, 'sources', 'txt', d + '.txt')
        T[d] = [' '.join(x.split()).upper() for x in open(f, errors='ignore').read().split('\f')] if os.path.exists(f) else None
    return T[d][p - 1] if T[d] and 0 < p <= len(T[d]) else None
evs = set()
def walk(o):
    if isinstance(o, str):
        if re.match(r'^D\d+:\d+:', o) and '|' in o: evs.add(o)
    elif isinstance(o, dict): [walk(v) for v in o.values()]
    elif isinstance(o, list): [walk(v) for v in o]
walk(K)
n = {'exact': 0, 'words': 0, 'MISS': 0, 'image': 0}
for e in sorted(evs):
    head, q = e.split('|', 1); d, p = head.split(':')[:2]
    if only and d != only: continue
    if 'image' in head.lower(): n['image'] += 1; continue
    t = page(d, int(p)); q = ' '.join(q.replace('...', ' ').split()).upper()
    if t is None: print('NO TEXT', e); n['MISS'] += 1; continue
    if q in t: n['exact'] += 1
    elif all(w.strip(';,') in t for w in q.split()): n['words'] += 1
    else: n['MISS'] += 1; print('MISS', e)
print(n)
sys.exit(1 if n['MISS'] else 0)
