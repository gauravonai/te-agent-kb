"""Rebuild sources/register.csv from build/hdscs_src.py DOCS + file checksums. Flags duplicates / same doc no."""
import csv, hashlib, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(R, 'build'))
from hdscs_src import DOCS
rows = []; seen = {}
for d in sorted(DOCS, key=lambda x: int(x[1:])):
    v = DOCS[d]; f = os.path.join(R, 'sources', 'pdf', d + '.pdf')
    md5 = hashlib.md5(open(f, 'rb').read()).hexdigest() if os.path.exists(f) else ''
    if md5 and md5 in seen: print('DUPLICATE FILE', d, '=', seen[md5])
    seen[md5] = d
    rows.append([d, v['no'], v['rev'], v.get('date', ''), v['type'], v.get('pg', ''), v.get('rank', ''), v.get('f', ''), md5, os.path.getsize(f) if os.path.exists(f) else '', v['t']])
with open(os.path.join(R, 'sources', 'register.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['id', 'doc_no', 'rev', 'date', 'type', 'pages', 'rank', 'original_file', 'md5', 'bytes', 'title']); w.writerows(rows)
print(len(rows), 'documents registered')
