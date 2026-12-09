#!/usr/bin/env python3
"""Answer questions from te-kb.json with proof. Same logic as the offline TE Agent HTML.
Usage:
  kb_query.py KB.json part 1-1564514-1
  kb_query.py KB.json kit 1-1564514-1 [--zone engine|chassis|cab] [--tmax 140] [--diesel] [--panel 3] [--wire 1.5K=1.0 --ins 1.5K=1.9]
  kb_query.py KB.json search "6 pos group B"
  kb_query.py KB.json conflicts | docs | missing
  kb_query.py KB.json golden golden.json      (regression check, exit 1 on failure)
"""
import json, re, sys, argparse

def N(s): s = str(s).upper().replace(' ', ''); return s[2:] if s.startswith('0-') else s
def NS(s): return N(s).replace('-', '')

class KB:
    def __init__(self, path):
        self.K = json.load(open(path, encoding='utf-8'))
        self.P = self.K['p']; self.R = self.K['r']
        self.inv = {}
        for x in self.K['inv']: self.inv.setdefault(x[0], []).append(x)
    def ev(self, e):
        h, _, q = str(e).partition('|'); a = h.split(':'); d = self.K['doc'].get(a[0], {})
        return f"{a[0]} {d.get('no', '')} rev {d.get('rev', '')} p.{a[1]} {':'.join(a[2:])}" + (f' "{q}"' if q else '')
    def rels(self, n):
        out = []
        for r in self.R:
            if r[0] == n: out.append(dict(t=r[2], c=r[3], k=r[4], ev=r[5], o=r[1], dir=1))
            elif r[1] == n: out.append(dict(t=r[2], c=r[3], k=r[4], ev=r[5], o=r[0], dir=0))
        return out
    @staticmethod
    def side(x, s, o=None):
        if not x: return False
        for k, v in s.items():
            if k == 'pn' or v == '*': continue
            if v == '=':
                if o and x['k'].get(k) != o['k'].get(k): return False
                continue
            if k == 'cap' and v is None:
                if x['k'].get('cap'): return False
                continue
            if k == 'r':
                if x['r'] != v: return False
                continue
            xv = x['k'].get(k)
            if isinstance(v, list):
                if xv not in v: return False
            elif isinstance(xv, list):
                if v not in xv: return False
            elif xv != v: return False
        return True
    def rule_rels(self, n):
        p = self.P.get(n); out = []
        if not p: return out
        for u in self.K['ru']:
            if 'pn' in u['to']:
                if self.side(p, u['f']): out += [(u, m, 1) for m in u['to']['pn'] if m != n]
                elif n in u['to']['pn']: out += [(u, m, 0) for m, q in self.P.items() if m != n and not q['k'].get('base_of') and self.side(q, u['f'])]
                continue
            if self.side(p, u['f']):
                out += [(u, m, 1) for m, q in self.P.items() if m != n and not q['k'].get('base_of') and self.side(q, u['to'], p)]
            if self.side(p, u['to']):
                out += [(u, m, 0) for m, q in self.P.items() if m != n and not q['k'].get('base_of') and self.side(q, u['f']) and self.side(p, u['to'], q)]
        return out
    def ap_check(self, n, app):
        p = self.P[n]; o = []
        for a in self.K['ap']:
            c = a['c']; hit = True
            if c.get('zone') and app.get('zone') != c['zone']: hit = False
            if c.get('g') and p['k'].get('g') not in c['g']: hit = False
            if c.get('cs') and c['cs'] not in (p['k'].get('cs') or []): hit = False
            if c.get('tmax_gt') and not (float(app.get('tmax') or 0) > c['tmax_gt']): hit = False
            if c.get('ht') and p['k'].get('ht') != c['ht']: hit = False
            if c.get('diesel') and not app.get('diesel'): hit = False
            if c.get('mount') and p['k'].get('ht') != 'tabN': hit = False
            if c.get('tab') and not str(p['k'].get('ht') or '').startswith('tab'): hit = False
            if c.get('wire_gt') and not (float(app.get('wire', {}).get(c['wire_gt'][0]) or 0) > c['wire_gt'][1]): hit = False
            if hit: o.append(a)
        return o
    @staticmethod
    def rng(s):
        s = re.sub(r'mm²|mm', '', str(s or ''))
        m = re.search(r'(>?)\s*([\d.]+)\s*-\s*([\d.]+)', s)
        if m: return float(m.group(2)) + (1e-6 if m.group(1) else 0), float(m.group(3))
        m = re.search(r'max\s*([\d.]+)', s)
        if m: return 0, float(m.group(1))
        m = re.match(r'\s*([\d.]+)', s)
        if m: return float(m.group(1)), float(m.group(1))
        return None
    def inr(self, v, s):
        r = self.rng(s); return bool(r) and r[0] - 1e-9 <= v <= r[1] + 1e-9
    def kit(self, h, app):
        P = self.P; p = P[h]; L = []
        def add(sec, n, why, c, evs): L.append((sec, n, why, c, evs or []))
        for x in self.rels(h):
            if x['t'] == 'MW': add('Mates with', x['o'], x['k'], x['c'], x['ev'])
        ty = 'rec' if p['k'].get('ht') == 'rec' else 'tab'
        for s in p['k'].get('cs') or []:
            w = app.get('wire', {}).get(s); iD = app.get('ins', {}).get(s)
            u = next((x for x in self.K['ru'] if x['id'] == f"AT-{'R' if ty == 'rec' else 'T'}-{s}"), None)
            for b, q in P.items():
                if q['r'] == 'T' and q['k'].get('base') and q['k'].get('form') == 'strip' and q['k'].get('ty') == ty and s in (q['k'].get('cs') or []):
                    wr = q['a'].get('wire size (mm²)', [])
                    if w and not any(self.inr(float(w), v[0]) for v in wr): continue
                    add(f'Contacts {s}', b, '; '.join(v[0] for v in wr) + ' mm²' + (' LEGACY' if q['st'] == 'l' else ''), 'RULE', u['ev'] if u else [])
                    for r in self.rels(b):
                        if r['t'] == 'TB': add(f'Crimp tooling {s}', r['o'], f"for {q['d']}: {r['k']}", r['c'], r['ev'])
            us = next((x for x in self.K['ru'] if x['id'] == 'RS-' + s), {})
            for m, q in P.items():
                if q['r'] == 'WS' and s in (q['k'].get('cs') or []):
                    ir = q['a'].get('insulation Ø (mm)')
                    if iD and ir and not any(self.inr(float(iD), v[0]) for v in ir): continue
                    add(f'Wire seals {s}', m, (('Ø ' + ' / '.join(v[0] for v in ir)) if ir else '') + ('; ' + q['a']['temperature'][0][0] if q['a'].get('temperature') else ''), 'RULE', us.get('ev'))
                if q['r'] == 'CP' and s in (q['k'].get('cs') or []):
                    add(f'Cavity plugs {s}', m, 'fill unused cavities' + ('; cavity ' + q['a']['cavity size (mm)'][0][0] + ' mm' if q['a'].get('cavity size (mm)') else '') + ('; depth ' + q['a']['insertion depth'][0][0] if q['a'].get('insertion depth') else ''), 'RULE', next(x for x in self.K['ru'] if x['id'] == 'CP-' + s)['ev'])
            for u2 in self.K['ru']:
                if u2['id'].startswith('TB-T') and u2['f'].get('cs') == s and u2['f'].get('ty') == ty:
                    for m in u2['to']['pn']: add('Tools', m, u2['k'], 'RULE', u2['ev'])
        for x in self.rels(h):
            if x['t'] != 'MW': add('Stated for this housing', x['o'], x['k'], x['c'], x['ev'])
        g = p['k'].get('g')
        if g and not p['k'].get('nga'):
            for m, q in P.items():
                if q['k'].get('g') != g: continue
                if q['r'] == 'CV' and not q['k'].get('cap'):
                    st = q['k'].get('fitg') == g and q['a'].get('suitable for (stated)')
                    rv = next(x for x in self.K['ru'] if x['id'] == 'AC-CV')['ev']
                    add('Backshells / covers', m, q['a'].get('cable exit', [['']])[0][0] + (' - drawing: ' + st[0][0] if st else ''), 'STATED' if st else 'RULE', (st[0][1:] + rv) if st else rv)
                if q['r'] == 'CV' and q['k'].get('cap') == ('rec' if p['k'].get('ht') == 'rec' else 'tab'): add('Protection cap', m, q['a']['counterpart (stated)'][0][0], 'STATED', next(x for x in self.K['ru'] if x['id'] == ('AC-CAP-R' if p['k'].get('ht') == 'rec' else 'AC-CAP-T'))['ev'])
                if q['r'] == 'CL' and p['k'].get('ht') == 'tabF':
                    pt = app.get('panel')
                    if pt and abs(float(q['k'].get('th', 0)) - float(pt)) > 0.051: continue
                    onD = re.sub(r'^\d-', '', h) in (q['k'].get('dwg') or [])
                    add('Fixing slide', m, 'panel ' + str(q['k'].get('th')) + ' mm' + (' CUSTOMER RESTRICTED' if q['k'].get('restricted') else '') + (' (listed on housing drawing)' if onD else ''), 'STATED' if onD else 'RULE', [e for e in q['ev'] if e.startswith('D10')] + next(x for x in self.K['ru'] if x['id'] == 'AC-SL')['ev'] if onD else next(x for x in self.K['ru'] if x['id'] == 'AC-SL')['ev'])
        lk = next(x for x in self.K['ru'] if x['id'] == 'TB-LOCK')
        for m in lk['to']['pn']: add('Tools', m, lk['k'], 'STATED', lk['ev'])
        RK = dict(STATED=4, DRAWING=3, TABLE=2, RULE=1); M = {}
        for x in L:
            k = (x[0], x[1]); y = M.get(k)
            if not y: M[k] = x
            elif RK.get(x[3], 0) > RK.get(y[3], 0): M[k] = (x[0], x[1], x[2] + ' | ' + y[2], x[3], x[4] + y[4])
            else: M[k] = (y[0], y[1], y[2], y[3], y[4] + x[4])
        return list(M.values()), self.ap_check(h, app)
    def search(self, q):
        qs = NS(q); words = q.lower().split(); hits = []
        for n, p in self.P.items():
            t = (p['d'] + ' ' + p['t'] + ' ' + json.dumps(p['a'])).lower()
            if (len(qs) >= 3 and qs in NS(n)) or all(w in t for w in words): hits.append((n, p['t']))
        inv = [(n, x[0][3]) for n, x in self.inv.items() if n not in self.P and ((len(qs) >= 3 and qs in NS(n)) or all(w in x[0][3].lower() for w in words))]
        return hits, inv

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('kb'); ap.add_argument('cmd'); ap.add_argument('arg', nargs='?')
    ap.add_argument('--zone'); ap.add_argument('--tmax'); ap.add_argument('--diesel', action='store_true'); ap.add_argument('--panel')
    ap.add_argument('--wire', action='append', default=[]); ap.add_argument('--ins', action='append', default=[])
    a = ap.parse_args(); kb = KB(a.kb)
    app = dict(zone=a.zone, tmax=a.tmax, diesel=a.diesel, panel=a.panel, wire=dict(x.split('=') for x in a.wire), ins=dict(x.split('=') for x in a.ins))
    if a.cmd == 'part':
        n = N(a.arg); p = kb.P.get(n)
        if not p:
            print(f'{n}: not curated.'); [print('  inventory:', kb.ev(f'{x[1]}:{x[2]}:row|{x[3]}')) for x in kb.inv.get(n, [])]
            [print(f"  {x['t']} {'->' if x['dir'] else '<-'} {x['o']} [{x['c']}] {x['k']} | {kb.ev(x['ev'][0])}") for x in kb.rels(n)]
            return
        print(f"{p['d']} [{p['r']}] {p['t']} status={p['st']}")
        for k, v in p['a'].items():
            print(f"  {k}: " + ' || '.join(f"{x[0]} ({'; '.join(kb.ev(e) for e in x[1:])})" for x in v) + ('   <== DOCS DISAGREE' if len(v) > 1 else ''))
        for x in kb.rels(n): print(f"  {x['t']} {'->' if x['dir'] else '<-'} {x['o']} [{x['c']}] {x['k']} | {kb.ev(x['ev'][0])}")
        rr = kb.rule_rels(n); grp = {}
        for u, m, fw in rr: grp.setdefault((u['id'], fw), []).append(m)
        for (i, fw), ms in grp.items(): print(f"  RULE {i} {'->' if fw else '<-'} {len(ms)} parts: {' '.join(ms[:25])}{' ...' if len(ms) > 25 else ''}")
    elif a.cmd == 'kit':
        L, A = kb.kit(N(a.arg), app)
        for x in A: print(f"{x['l'].upper()}: {x['t']} | {kb.ev(x['ev'][0])}")
        cur = ''
        for sec, n, why, c, evs in L:
            if sec != cur: cur = sec; print(f'\n[{sec}]')
            print(f"  {kb.P[n]['d'] if n in kb.P else n}\t{why}\t{c}\t{kb.ev(evs[0]) if evs else ''}")
    elif a.cmd == 'search':
        h, inv = kb.search(a.arg)
        for n, t in h[:80]: print(n, '|', t)
        for n, t in inv[:40]: print('INV', n, '|', t)
    elif a.cmd == 'conflicts':
        for c in kb.K['cf']: print('CONFLICT', c[0], '::', ' || '.join(v[0] for v in c[1]))
    elif a.cmd == 'docs':
        for d, x in kb.K['doc'].items(): print(d, x['no'], x['rev'], x['t'])
    elif a.cmd == 'missing':
        for r in kb.K['ref']:
            if not r[3]: print('NOT UPLOADED', r[0], '-', r[1])
    elif a.cmd == 'golden':
        G = json.load(open(a.arg)); bad = 0
        for g in G:
            L, A = kb.kit(N(g['housing']), g.get('app', {}))
            pns = {x[1] for x in L}; aps = {x['id'] for x in A}
            miss = [m for m in g.get('must', []) if N(m) not in pns]; extra = [m for m in g.get('must_not', []) if N(m) in pns]
            amiss = [m for m in g.get('rules', []) if m not in aps]
            ok = not (miss or extra or amiss); bad += not ok
            print(('PASS ' if ok else 'FAIL ') + g['q'] + (f' missing={miss} unexpected={extra} rules_missing={amiss}' if not ok else ''))
        sys.exit(1 if bad else 0)

if __name__ == '__main__': main()
