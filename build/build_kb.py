"""Build te-kb.json (schema te-kb/2-lite) from curated HDSCS tables + bulk PN inventory.
Run from repo root: python3 build/build_kb.py  (reads sources/txt/D*.txt, writes data/te-kb.json)
"""
import json, re, sys, os, datetime
sys.path.insert(0, os.path.dirname(__file__))
from hdscs_src import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TX = os.path.join(ROOT, 'sources', 'txt')
def pages(d): return open(os.path.join(TX, d + '.txt'), errors='ignore').read().split('\f')
P = {d: pages(d) for d in DOCS}

def ev(doc, pg, loc, q=''):
    return f"{doc}:{pg}:{loc}" + (f"|{q[:90]}" if q else '')

def norm(pn):
    s = pn.strip().upper().replace(' ', '')
    if s.startswith('0-'): s = s[2:]
    return s

KB = dict(s="te-kb/2-lite", gen=str(datetime.date.today()), fam={}, doc=DOCS, p={}, r=[], ru=[], ap=[], pr=[], spec=[],
          ref=[], un=[], q=[], gap=[], cf=[], inv=[], log=[])
PARTS = KB['p']

def part(pn, role, desc, ev0, fam='hdscs', disp=None, **k):
    n = norm(pn)
    p = PARTS.get(n)
    if not p:
        p = PARTS[n] = dict(d=disp or pn, f=fam, r=role, t=desc, k={}, a={}, ev=[], st='u')
    if ev0 and ev0 not in p['ev']: p['ev'].append(ev0)
    for kk, vv in k.items():
        if vv is not None and kk not in p['k']: p['k'][kk] = vv
    return p

def attr(pn, name, val, e):
    p = PARTS[norm(pn)]
    lst = p['a'].setdefault(name, [])
    for v in lst:
        if v[0] == val:
            if e not in v[1:]: v.append(e)
            return
    lst.append([val, e])

def rel(a, b, t, conf, cond, *evs):
    a, b = norm(a), norm(b)
    for r in KB['r']:
        if r[0] == a and r[1] == b and r[2] == t:
            for e in evs:
                if e not in r[5]: r[5].append(e)
            return
    KB['r'].append([a, b, t, conf, cond, list(evs)])

def cs_list(contacts):
    out = []
    for s in ['1.5K', '2.8', '6.3/4.8K']:
        if s in contacts: out.append(s)
    return out

# ---------------- family ----------------
KB['fam']['hdscs'] = dict(n="HDSCS - Heavy Duty Sealed Connector Series", al=["HDSCS", "Heavy Duty Sealed Connector Series", "Hoch beanspruchbare Steckverbinder-Serie"],
    type="Sealed wire-to-wire / wire-to-device rectangular connector, AMP MCP contacts",
    desc="2 to 18 positions, five housing groups A-E plus group MINI (D8), four keying codes A-D (black/gray/green/blue), integrated secondary lock with poka-yoke, slide lock mating.")

def spec(name, val, unit, cond, *evs): KB['spec'].append([name, val, unit, cond, list(evs)])
spec("Voltage", "< 60", "V DC", "Mating/un-mating under load not permitted", ev('D7', 6, '3.3 A', 'up to < 60V DC (Connector Mating & Un-mating under load is not permitted)'), ev('D1', 7, 'Performance spec', 'Voltage: Up to 60 V DC'))
spec("Temperature, plastic parts", "-40 to +140", "°C", "Terminals: see contact system product specs", ev('D7', 6, '3.3 C 2)', '-40°C to +140°C'), ev('D1', 7, 'Performance spec', 'Operating at temperatures -40°C to +140°C'))
spec("Current", "1.5K up to 20 A; 2.8 up to 40 A; 6.3/4.8K up to 40 A", "A", "See derating curves D7 p20-22 and contact product specs", ev('D1', 19, 'Current Rating table'), ev('D3', 7, 'AMP MCP (HDSCS) contacts'))
spec("Degree of protection", "IP67; IP69K with cover only / for tab housings with flange only by observing mounting instructions", "", "See 114-18756", ev('D7', 7, '3.3 D', 'IP69K (with cover only / for tab housings with flange only'), ev('D7', 17, '3.5.21'))
spec("Ice water shock", "Wire-to-wire/interface Tmax 140 °C; flange variant Tmax 120 °C", "", "ISO 16750-4 5.4.3", ev('D7', 17, '3.5.21', 'Flange variant: Tmax = 120°C'))
spec("Insulation resistance", "> 10^7", "Ohm", "500 V DC, ISO 16750-2 (4.12)", ev('D7', 16, '3.5.17'))
spec("Voltage proof", "500 V AC, 60 s, no flash over", "", "ISO 16750-2 (4.11)", ev('D7', 16, '3.5.16'))
spec("Contact resistance", "Rinit < 5 mOhm; after test < 10 mOhm", "", "DIN EN 60512-2 test 2a", ev('D7', 16, '3.5.15'))
spec("Temperature rise", "< 40 K after 1 h", "", "DIN EN 60512-5-1/-2", ev('D7', 16, '3.5.14'))
spec("Vibration", "Random 177 m/s², 94 h per axis; sine 120 m/s²", "", "ISO 16750-3 test VI/VII; see restrictions", ev('D7', 12, '3.5.10'), ev('D1', 7, 'Random Vibration'))
spec("Mating durability", "10 cycles tin, 50 silver, 100 gold", "cycles", "Depends on contact surface", ev('D1', 7, 'Mating Durability'), ev('D7', 7, '3.3 E'))
spec("Flammability", "UL 94 V-0; covers for group B only: HB", "", "FMVSS 302", ev('D7', 19, '3.5.24', 'Covers for Group B only: HB'))
spec("Materials", "Housing, secondary lock, slide lock: glass-filled PBT; flange seal & secondary-lock seal: silicone rubber", "", "", ev('D1', 7, 'Material specifications'))
spec("Positions", "2,3,4,6,7,8,10,12,13,15,16,18", "", "13 pos only in D8 (group E 2358263)", ev('D3', 16, 'HDSCS overview'), ev('D8', 2, 'group E 13 pos'))
spec("Wire range", "0.20-6.00 mm²", "mm²", "Max per contact system: 1.5K 1.5 mm², 2.8 2.5 mm², 6.3 6.0 mm²", ev('D3', 16, 'HDSCS overview', '6.00-0.20 mm2'), ev('D8', 1, 'contact drawing row', 'WIRE SIZE: MAX. 1.5mm²'))
spec("Static load, coupled", "250 N axial unmating; 150 N at 90°", "N", "10 s, aged parts", ev('D7', 11, '3.5.6'))
spec("Coding/polarization", "No false mating; 200 N test", "", "Each position count has its own polarization rib", ev('D7', 19, '3.5.25'), ev('D6', 19, '3.5.1'))

# ---------------- references ----------------
REFS = [("108-94020", "Product spec HDSCS", True), ("114-18756", "Application spec HDSCS", True), ("1563709", "Product group drawing HDSCS", True),
        ("1654326-1", "Catalog section (named in D4 p48)", False), ("1654282-2", "Product catalogue HDSCS for commercial vehicles (named in D7 p4)", False),
        ("109-1", "General requirements for test specs", False),
        ("1241436", "Customer drawing AMP MCP 1.5K (receptacle contacts)", False), ("108-18716", "Product spec AMP MCP 1.5K", False), ("114-18386", "Application spec AMP MCP 1.5K", False),
        ("1355055", "Customer drawing tab 1.6x0.6", False), ("108-18331", "Product spec tab 1.6x0.6 (in work)", False), ("114-18082-1", "Application spec tab 1.6x0.6", False),
        ("1355036", "Customer drawing AMP MCP 2.8", False), ("108-18513-1", "Product spec AMP MCP 2.8", False), ("114-18148-1", "Application spec AMP MCP 2.8", False),
        ("1355052", "Customer drawing tab 2.8x0.8", False), ("108-18063-1", "Product spec tab 2.8x0.8", False), ("114-18051-1", "Application spec tab 2.8x0.8", False),
        ("1241438", "Customer drawing AMP MCP 6.3/4.8K", False), ("108-18718", "Product spec AMP MCP 6.3/4.8K", False), ("114-18388", "Application spec AMP MCP 6.3/4.8K", False),
        ("1241895", "Customer drawing tab 5.8x0.8", False), ("108-18064-1", "Product spec tab 5.8x0.8", False), ("114-18052", "Application spec tab 5.8x0.8", False),
        ("114-18743-1", "Interface drawing group A", False), ("114-18739-1", "Interface drawing group B", False), ("114-18740-1", "Interface drawing group C", False),
        ("114-18807-1", "Interface drawing group D", False), ("114-18799-1", "Interface drawing group E", False), ("208-18158", "Interface drawing group MINI", False),
        ("1564516", "Customer drawing tab housing 10 pos group D (counterpart of 1564514)", False), ("1564514", "Customer drawing receptacle housing 10 pos group D (uploaded as D5)", True), ("1564518", "Customer drawing tab housing with flange 10 pos group D (uploaded as D10)", True),
        ("PCN-22-134411", "Change notice for 1564518 rev J4", False), ("108-94808", "Product spec HDSCS headers", False), ("114-94684", "Application spec HDSCS PCB headers", False), ("2382043", "Product group drawing HDSCS PCB headers", False), ("PCN E-16-011236", "Change for 1563111 rev G2", False), ("ECR-21-111166", "Change request for 1564518 rev J3", False), ("E-16-001359", "PCN for 1564518 rev J1", False), ("1563110", "Customer drawing cover 90° group D (uploaded as D12)", True), ("1563111", "Customer drawing cover 180° group D (uploaded as D13)", True),
        ("ISO 16750-2/-3/-4/-5", "Road vehicles environmental conditions", False), ("ISO 8092-2", "Road vehicle connectors tests", False), ("ISO 20653", "IP code road vehicles", False),
        ("IEC 60512", "Connector tests", False), ("ISO 15170 / DIN 72585", "Connector standard; TE covers usable on groups A and B", False), ("SAE J1939", "CAN bus", False), ("UL 94", "Flammability", False),
        ("PCN-22-132727", "Change notice for 1564514 rev J5", False), ("1-1773971-7", "Catalogue number of D2 (HDSCS catalogue 2019)", True), ("DIN 700070", "AdBlue standard named in D7", False), ("ECN-24-272309", "Change for 1563709 rev C15", False)]
REF_EV = {"108-94020": [ev('D1', 7, 'Product documentation'), ev('D6', 4, '1.3')], "114-18756": [ev('D1', 7, 'Product documentation'), ev('D7', 4, '2.1 E')],
          "1563709": [ev('D1', 7, 'Product documentation'), ev('D6', 4, '1.4'), ev('D7', 4, '2.1 B')], "1654326-1": [ev('D4', 48, 'Applicable documentation')],
          "1654282-2": [ev('D7', 4, '2.1 C')], "109-1": [ev('D7', 4, '2.1 A')], "1564516": [ev('D5', 1, 'Note 10')], "1563110": [ev('D5', 1, 'Note 7')], "1563111": [ev('D5', 1, 'Note 7')],
          "PCN-22-132727": [ev('D5', 1, 'revision J5')], "ECN-24-272309": [ev('D8', 1, 'revision C15')], "208-18158": [ev('D8', 1, 'group MINI interface')],
          "1564514": [ev('D10', 1, 'Note 9')], "1564518": [ev('D10', 1, 'title block')], "PCN-22-134411": [ev('D10', 1, 'revision J4')], "ECR-21-111166": [ev('D10', 1, 'revision J3')], "E-16-001359": [ev('D10', 1, 'revision J1')], "108-94808": [ev('D11', 6, 'Product specifications')], "114-94684": [ev('D11', 6, 'Product specifications')], "2382043": [ev('D11', 6, 'Product specifications')], "PCN E-16-011236": [ev('D13', 1, 'revision G2')], "1563110": [ev('D5', 1, 'Note 7'), ev('D12', 1, 'title block')], "1563111": [ev('D5', 1, 'Note 7'), ev('D13', 1, 'title block')]}
for n, t, up in REFS:
    e = REF_EV.get(n) or ([ev('D6', 5, '1.5 contact systems'), ev('D7', 4, '2.1 D/E')] if n[:3] in ('124', '135', '108', '114') and n not in ('114-18743-1', '114-18739-1', '114-18740-1', '114-18807-1', '114-18799-1') else [ev('D7', 4, '2.1 B interface drawings')] if n.startswith('114-187') or n.startswith('114-188') else [ev('D7', 5, '2.2')])
    KB['ref'].append([n, t, e, up])

# ---------------- housings ----------------
HT_NAME = {"rec": "Receptacle housing", "tabF": "Tab housing with flange", "tabN": "Tab housing without flange"}
for (g, pg, plab, pos, cont, rb, fb, nb, miss, d3p, d4p, d8s) in HROWS:
    for color, pref in COL.items():
        mr = miss.get(color, [0, 0, 0])
        bases = [("rec", rb, mr[0]), ("tabF", fb, mr[1]), ("tabN", nb, mr[2])]
        made = {}
        for ht, base, m in bases:
            if not base or m: continue
            pn = f"{pref}-{base}"
            cs = cs_list(cont)
            desc = f"{HT_NAME[ht]}, {plab} pos, {cont}, group {g}, coding {KEY[color]} ({color})"
            part(pn, 'H', desc, ev('D1', pg, f'Ordering info {plab}p {color}', pn), g=g, cs=cs, ht=ht, pos=pos, key=KEY[color], col=color, cont=cont)
            attr(pn, 'positions', plab, ev('D1', pg, f'Ordering {plab}p'))
            attr(pn, 'contacts', cont, ev('D1', pg, f'Ordering {plab}p'))
            attr(pn, 'keying color', color, ev('D1', pg, f'Ordering {plab}p {color}'))
            attr(pn, 'group', g, ev('D1', pg, f'Group {g} header'))
            attr(pn, 'interface drawing', GROUP_IF[g], ev('D8', d8s, f'group {g} interface row'))
            dm = DIMS[pg]
            if ht == 'rec': attr(pn, 'dimensions L x H x W (mm)', f"{dm[0]} x {dm[1]} x {dm[2]}", ev('D1', pg, 'Dimensions A,B,C'))
            elif ht == 'tabF': attr(pn, 'dimensions L x H x W (mm)', f"{dm[3]} x {dm[4]} x {dm[5]}", ev('D1', pg, 'Dimensions D,E,F'))
            else: attr(pn, 'dimensions L x H x W (mm)', f"{dm[6]} x {dm[7]} x {dm[8]}", ev('D1', pg, 'Dimensions G,H,I'))
            if d3p:
                attr(pn, 'TPA / secondary lock', 'Included (integrated)', ev('D3', d3p, 'WEDGE/TPA column', 'Included'))
                PARTS[norm(pn)]['ev'].append(ev('D3', d3p, 'HDSCS row'))
            if d4p: PARTS[norm(pn)]['ev'].append(ev('D4', d4p, f'Ordering {plab}p {color}'))
            PARTS[norm(pn)]['st'] = 'a'
            made[ht] = pn
        for ht in ('tabF', 'tabN'):
            if 'rec' in made and ht in made:
                q = ' '.join(made.get(h, '*') for h in ('rec', 'tabF', 'tabN'))
                evs = [ev('D1', pg, f'Ordering table row {plab}p {color}', q)]
                if d4p: evs.append(ev('D4', d4p, f'Ordering row {plab}p {color}'))
                rel(made['rec'], made[ht], 'MW', 'TABLE', 'Same row of ordering table (positions, contacts, keying colour); D1 does not use the word "mates"', *evs)
# drawing 1564514 (D5) stated counterpart & data
for pre in '1234':
    pn = f"{pre}-1564514-1"
    attr(pn, 'drawing rev', 'J5 (PCN-22-132727, 16MAR2022)', ev('D5', 1, 'title block/revisions'))
    attr(pn, 'weight', '24.1 g', ev('D5', 1, 'title block', 'WEIGHT 24.1 g'))
    attr(pn, 'material', 'Housing PBT-GF30/V-0; seal MVQ', ev('D5', 1, 'item table'))
    attr(pn, 'delivery condition', 'Secondary locking and slide in pre-locked position', ev('D5', 1, 'Delivery condition'))
    attr(pn, 'cavities', '6x AMP MCP 1.5K (max 1.5 mm² FLR, drawing 1241436); 4x AMP MCP 2.8 (max 2.5 mm² FLR, drawing 1355036)', ev('D5', 1, 'Notes 5, 6'))
    for t in ('1564516-1',):
        rel(pn, f"{pre}-{t}", 'MW', 'DRAWING', 'Note 10 names counterpart drawing 1564516 (same coding prefix assumed by table row D1 p11)', ev('D5', 1, 'Note 10', 'SUITABLE COUNTERPART SEE DRAWING: 1564516'), ev('D1', 11, 'Ordering 10p'))
    for c in ('1563110-1', '1563111-1'):
        rel(pn, c, 'AC', 'DRAWING', 'Note 7: suitable cover', ev('D5', 1, 'Note 7', 'SUITABLE COVER SEE DRAWING: 1563110, 1563111'))
    rel(pn, '2287497-1', 'RS', 'DRAWING', 'Standard application up to 120 °C, 1.5K cavities, wire 1.5 mm² FLR (recommended)', ev('D5', 1, 'Note 5', 'SINGLE WIRE SEAL PN 0-2287497-1 AT WIRE SIZE 1.5mm² FLR RECOMMENDED'))
    rel(pn, '964972-1', 'RS', 'DRAWING', 'Up to 140 °C, 1.5 mm² FLR (AWG 16 TXL), slightly hindered mounting. NOTE: product spec D7 rev E2 now recommends 2287497-2 + ACW0219 for 140 °C', ev('D5', 1, 'Note 5', 'PN 0-964972-1 ... BUT SLIGHTLY HINDERED MOUNTING'))

# CAN bus
part('2306960-1', 'H', '120 Ohm resistor receptacle housing, 3 pos: (2x) 1.5K + (1x) 120 Ohm resistor, keying X, white (CAN bus SAE J1939)', ev('D1', 15, 'CAN ordering', '2306960-1'), cs=['1.5K'], ht='rec', pos=3, g='CAN')
part('2278730-1', 'H', 'CAN Y-connector tab housing 3/3/3, (3x) 1.5K each, keying A/B/C, black', ev('D1', 15, 'CAN ordering', '2278730-1'), cs=['1.5K'], ht='tabY', pos=9, g='CAN')
part('2278730-2', 'H', 'CAN Y-connector tab housing 3/3/3, (3x) 1.5K each, keying A/A/A, black', ev('D1', 15, 'CAN ordering', '2278730-2'), cs=['1.5K'], ht='tabY', pos=9, g='CAN')
for pn in ('2306960-1', '2278730-1', '2278730-2'): PARTS[pn]['st'] = 'a'
attr('2306960-1', 'dimensions L x H x W (mm)', '30.75 x 18.5 x 26.0', ev('D1', 15, 'CAN dimensions A,B,C'))
attr('2278730-1', 'dimensions L x H x W (mm)', '53.1 x 25.9 x 42.4', ev('D1', 15, 'CAN dimensions D,E,F'))
attr('2278730-2', 'dimensions L x H x W (mm)', '53.1 x 25.9 x 42.4', ev('D1', 15, 'CAN dimensions D,E,F'))
rel('2278730-1', '1-1418448-1', 'MW', 'DRAWING', 'CAN network diagram: Y-connector with 3P plug code A', ev('D1', 14, 'SAE J1939 diagram', '1-1418448-1 3P Plug Code A ... 2278730-1 3P Y-Connector'))
rel('2278730-1', '2-1418448-1', 'MW', 'DRAWING', 'CAN network diagram: Y-connector with 3P plug code B', ev('D1', 14, 'SAE J1939 diagram', '2-1418448-1 3P Plug Code B'))
rel('2278730-1', '3-1418448-1', 'MW', 'DRAWING', 'CAN network diagram: Y-connector with 3P plug code C', ev('D1', 14, 'SAE J1939 diagram', '3-1418448-1 3P Plug Code C'))
KB['un'] += [["X-1703843-1", [ev('D1', 14, 'CAN diagram, 3P Cap')], "Pattern with X prefix (coding prefix not fixed in diagram)"],
             ["X-1670730-1", [ev('D1', 14, 'CAN diagram, 3P Cap next to 2306960-1 resistor')], "Pattern; diagram pairs 2306960-1 resistor with X-1670730-1 cap"],
             ["X-1418448-1", [ev('D1', 14, 'CAN diagram, 3P Plug')], "Pattern"],
             ["X-1418448-2", [ev('D8', 1, 'group A 2 pos 1.5K receptacle basic PN')], "Pattern in group drawing"],
             ["X-2299782-2", [ev('D8', 2, 'group E 6 pos receptacle basic PN')], "Pattern in group drawing"]]
KB['q'].append(["CAN parts 2306960-1 / 2278730-x: which accessory group (backshell, cap, slide)? D1 p14 says 'fully compatible with ... 3-position plug and backshell/dust cap' but names no part.", [ev('D1', 14, 'CAN intro', 'fully compatible wth our heavy duty sealed connector series accessories')]])

# group drawing extras + MINI
for pn, ro, d, g, pos, cont, sh, loc in D8_EXTRA:
    ht = 'rec' if 'Receptacle' in d else ('tabF' if 'with flange' in d else 'tabN')
    p = part(pn, ro, d, ev('D8', sh, loc, 'PN: ' + pn), g=g, pos=pos, ht=ht, cs=[s for s in ('1.5K', '2.8', '6.3/4.8K') if (s[:3] in cont) or (s == '1.5K' and '1.6x0.6' in cont) or (s == '2.8' and '2.8x0.8' in cont) or (s == '6.3/4.8K' and '5.8x0.8' in cont)])
    attr(pn, 'basic PN note', 'Basic part number only; full PN needs coding prefix (see customer drawing)', ev('D8', sh, 'row label', 'TE PART NUMBER (BASIC)'))
    attr(pn, 'interface drawing', GROUP_IF[g], ev('D8', sh, 'interface row'))
for rb, tb, ht, sh, loc in D8_MATES:
    rel(rb, tb, 'MW', 'DRAWING', 'Same column of product group drawing (basic PNs)', ev('D8', sh, loc))
# housings with basic PN columns in D8 not represented: TBD tabs
KB['gap'] += [["D8", 1, "Group C 6 pos (2.8) tab housings: PN TBD and column crossed out"],
              ["D8", 2, "Group D 4 pos and 8 pos flanged, group E 12 pos and 6 pos tab housings: PN TBD"],
              ["D8", 1, "Drawing note: 'NOT SUBJECT TO CONSTANT CHANGING SERVICE ... FOR DEFINITE SPECIFICATION SEE RESPECTIVE TE CUSTOMER DRAWINGS'"]]
KB['cf'].append(["Group E 4 pos tab housing with flange 1564536: D1 lists only coding 1-/2-; D8 lists basic PN 1564536 without coding restriction", [["1-,2-1564536-1 only (green/blue '*')", [ev('D1', 12, 'Ordering 4p')]], ["1564536 (basic)", [ev('D8', 2, 'group E 4 pos flanged')]]]])
KB['cf'].append(["Group A 2 pos 1.5K (3-cavity, 1 blank) tab housings: D1 '*' (none); D8 shows 1703843 / 1670730 (3 pos tab housings) in that column", [["none ('*')", [ev('D1', 8, 'Ordering (3) 2p')]], ["1703843 / 1670730", [ev('D8', 1, 'group A X-1418448-2 column')]]]])

# ---------------- accessories ----------------
for g, d, pn, exitd, nw in BACKSHELLS + D8_COVERS_MINI:
    src = ev('D1', 16, f'Backshells group {g}', pn) if g != 'MINI' else ev('D8', 3, 'covers MINI', 'PN: 0-' + pn)
    part(pn, 'CV', f"Backshell / cover group {g}: {d}", src, g=g, ex=exitd)
    PARTS[norm(pn)]['st'] = 'a'
    attr(pn, 'cable exit', exitd + '°', ev('D8', 3, f'covers group {g}', 'CABLE EXIT DIRECTION'))
    if nw: attr(pn, 'tube / cable', nw, ev('D8', 3, f'covers group {g}') if g in ('MINI', 'A', 'C', 'D', 'E') else ev('D1', 16, 'description'))
    if g != 'MINI': PARTS[norm(pn)]['ev'] += [ev('D3', 110, 'backshell row'), ev('D4', 53, 'backshell row'), ev('D8', 3, f'covers group {g}')]
attr('1418916-1', 'flammability', 'UL94 HB (all group B covers)', ev('D7', 19, '3.5.24'))
for pn in [b[2] for b in BACKSHELLS if b[0] == 'B']: attr(pn, 'flammability', 'UL94 HB (covers for group B only)', ev('D7', 19, '3.5.24', 'Covers for Group B only: HB'))
for g, col, th, pn in SLIDES:
    part(pn, 'CL', f"Fixing slide group {g}, {col}, panel {th} mm", ev('D1', 17, f'Fixing slides group {g}', pn), g=g, th=th)
    PARTS[norm(pn)]['st'] = 'a'
    attr(pn, 'panel thickness', th + ' mm', ev('D1', 17, f'Fixing slides group {g}'))
    attr(pn, 'colour', col, ev('D1', 17, f'Fixing slides group {g}'))
for g, pn, note in D8_SLIDE_RESTRICTED:
    part(pn + ('' if '-' in pn else ''), 'CL', f"Fixing slide group {g}, customer restricted, {note}", ev('D8', 3, f'fixing slide group {g}', f'CUSTOMER RESTRICED: PN {pn} FOR {note}'), g=g, th=re.findall(r'[\d.]+', note)[0], restricted=True)
    attr(pn, 'restriction', 'Customer restricted', ev('D8', 3, f'fixing slide group {g}'))
for g, ht, pn in CAPS:
    part(pn, 'CV', f"Protection cap for {'receptacle' if ht == 'rec' else 'tab'} housing, group {g}", ev('D1', 18, f'Protection caps group {g}', pn), g=g, cap=ht)
    PARTS[norm(pn)]['st'] = 'a'
    PARTS[norm(pn)]['ev'] += [ev('D8', 3, f'protection cap group {g}'), ev('D3', 124, 'cover row'), ev('D4', 54, 'protection caps')]
    attr(pn, 'protection', 'IP67 / IP69k', ev('D6', 11, '2.3.3'))
    attr(pn, 'counterpart (stated)', (f"All receptacle housings of group {g}" if ht == 'rec' else f"Interface {GROUP_IF[g]} and all tab housings of group {g}"), ev('D8', 3, f'protection cap group {g}', 'SUITABLE FOR ALL ... HOUSINGS OF GROUP'))


# ---------------- drawing 1564518 rev J4 (D10): tab housing with flange, 10 pos, group D ----------------
D10E = lambda loc, q='': ev('D10', 1, loc, q)
for pre in '1234':
    pn = f"{pre}-1564518-1"
    attr(pn, 'drawing rev', 'J4 (PCN-22-134411, 21MAR2022); J3 ECR-21-111166 24AUG2021; J2 table update with available slides 28JUL2020; J1 PCN E-16-001359 27APR2016', D10E('revision block'))
    attr(pn, 'weight', '28.7 g', D10E('title block', 'WEIGHT 28.7 g'))
    attr(pn, 'material', 'Housing PBT-GF30/V-0; secondary locking device PBT-GF30/V-0 yellow; seal for secondary locking MVQ white; axial seal 37x45 MVQ green', D10E('item table items 1-4'))
    attr(pn, 'housing colour', {'1': 'Black', '2': 'Grey', '3': 'Green', '4': 'Blue'}[pre], D10E('item table item 1'))
    attr(pn, 'axial seal', '37x45, MVQ, green (item 4)', D10E('item table item 4', 'AXIAL SEAL 37x45'))
    attr(pn, 'delivery condition', 'Secondary locking device in pre-locked position', D10E('Delivery condition', 'SECONDARY LOCKING DEVICE IN PRE-LOCKED POSITION'))
    attr(pn, 'cavities', '6x tab 1.6x0.6 (SWS, drawing 1355055) max 1.0 mm² FLR - 1.5 mm² FLR only with single wire seal 2287497-1, max 120 °C; 4x tab 2.8x0.8 (SWS, drawing 1355052) max 2.5 mm² FLR (AWG 12 TXL)', D10E('Notes 10, 11'))
    attr(pn, 'interface drawing', '114-18807-1', D10E('Note 12', 'INTERFACE ACC. DRAWING: 114-18807-1'))
    attr(pn, 'dimensions (drawing)', '50.5 ±0.4 x 39.8 ±0.4 (section E-E); height 48.1 ±0.4; 30.5 from flange to top; collar 29.6 ±0.2 x (15.4) R15', D10E('views E-E, L-L'))
    attr(pn, 'fixing slide direction', 'Slide mountable from both directions', D10E('slide view', 'SLIDE FROM BOTH DIRECTIONS MOUNTABLE'))
    attr(pn, 'fixing slide by wall thickness X', '1.0 → 1564562-4; 1.5 → 1564562-5; 2.5 → 1564562-2; 3.0 → 1564562-1; 3.5 → 1564562-6; 4.0 → N.N. (none)', D10E('table FIXING WITH SLIDE'))
    attr(pn, 'panel cut-out (symmetric)', '26 ±0.1 x 39 ±0.1, corner R5.2 ±0.1; sheet min 40 x min 53; wall X ±0.1', D10E('CUT OFF (SYMMETRIC)'))
    attr(pn, 'panel cut-out (with polarisation)', '26 ±0.1 x 39 ±0.1, R5.2 ±0.1; bottom step 4.6 ±0.1 high, opening 19 ±0.1 / 16.9 ±0.1; R0.5 ±0.1, R1 ±0.1; angle 17° (-1°); sheet min 40 x min 53. Uses the housing polarisation feature', D10E('CUT OFF WITH POLARISATION'))
    attr(pn, 'panel sealing surface', 'Flatness within sheet tolerance ±0.1 mm; no sink marks, ejector, draft, dents, scratches, recesses allowed on sealing area', D10E('Notes 16 + sealing area notes'))
    attr(pn, 'lacquer', 'Malfunction caused by lacquer is not covered by TE warranty', D10E('Note 15', 'MALFUNCTION CAUSED BY LAQUER IS NOT COVERED BY TE WARRANTY'))
    attr(pn, 'markings', 'TE order no, cavity numbering, production date, mould revision letter, VDA 260 material marking, mould cavity marking, TE logo (notes 1-8); bulk packed in corrugated box', D10E('Notes 1-8'))
    PARTS[norm(pn)]['ev'].append(D10E('order table', pn))
    rel(pn, f"{pre}-1564514-1", 'MW', 'DRAWING', 'Note 9 names counterpart drawing 1564514 (same coding prefix: order table code A-D)', D10E('Note 9', 'SUITABLE COUNTERPART SEE DRAWING: 1564514'), D10E('order table'))
    for c in ('1563110-1', '1563111-1'):
        rel(pn, c, 'AC', 'DRAWING', 'Note 13: cover mates on the wire side of this tab housing', D10E('Note 13', 'MATED WITH COVER SEE DRAWING: 1563110, 1563111'))
    rel(pn, '2287497-1', 'RS', 'DRAWING', 'Tab 1.6x0.6 cavities with 1.5 mm² FLR only; max 120 °C', D10E('Note 10', 'SINGLE WIRE SEALING PN 0-2287497-1 ALLOWED TEMPERATURE 120'))
for th, pn in (('1.0', '1564562-4'), ('1.5', '1564562-5'), ('2.5', '1564562-2'), ('3.0', '1564562-1'), ('3.5', '1564562-6')):
    q = PARTS[norm(pn)]; q['k'].setdefault('dwg', []).append('1564518-1'); q['ev'].append(D10E('table FIXING WITH SLIDE', f'{th}mm 0-{pn}'))
    attr(pn, 'listed on housing drawing', f'1564518 rev J4 for wall thickness {th} mm; slide mountable from both directions', D10E('table FIXING WITH SLIDE', f'{th}mm 0-{pn}'))
KB['gap'] += [["D10", 1, "Section H-H mould marking shows '1-1564518-1 / 1-1564519-1' and front view shows '1564418-3 H': marking examples only, no relation stated for 1564519 / 1564418"],
              ["D10", 1, "Polarised cut-out angle printed '17°' with '-1°'; upper tolerance not printed (read at 1200 dpi)"]]
KB['q'] += [["1.2 mm slide 2317070-1 (D1 p17, customer restricted D8) is not on drawing 1564518 J4 table; 4.0 mm = N.N. - confirm with TE before using either", [D10E('table FIXING WITH SLIDE'), ev('D8', 3, 'fixing slide group D')]]]


# ---------------- D11 HDSCS catalogue 03-2026 (newest catalogue) ----------------
E11 = lambda pg, loc, q='': ev('D11', pg, loc, q)
HTN = {"rec": "Receptacle housing", "tabF": "Tab housing with flange", "tabN": "Tab housing without flange"}
def hpart(pn, ht, g, pos, cont, cs, col, key, pg, loc):
    p = part(pn, 'H', f"{HTN[ht]}, {pos} pos, {cont}, group {g}, {col}", E11(pg, loc, pn), g=g, cs=cs, ht=ht, pos=pos, key=key, col=col, cont=cont)
    p['st'] = 'a'
    attr(pn, 'positions', str(pos), E11(pg, loc)); attr(pn, 'contacts', cont, E11(pg, loc)); attr(pn, 'keying color', col, E11(pg, loc, pn))
    attr(pn, 'group', g, E11(pg, loc)); attr(pn, 'catalogue status', 'New PN in 2026 catalogue (bold)', E11(pg, loc, 'New PN appear in bold'))
    return p
# group A (3)2 tab housings now listed
for pre, col in zip('1234', ('Black', 'Gray', 'Green', 'Blue')):
    for ht, base in (('tabF', '1703843-2'), ('tabN', '1670730-2')):
        hpart(f'{pre}-{base}', ht, 'A', 2, '(2x) 1.5K, (1x) blank', ['1.5K'], col, KEY[col], 8, 'Ordering (3) 2p')
        rel(f'{pre}-1418448-2', f'{pre}-{base}', 'MW', 'TABLE', 'Same row of 2026 ordering table', E11(8, f'Ordering (3) 2p {col}', f'{pre}-1418448-2 {pre}-1703843-2 {pre}-1670730-2'))
# violet / red codings (code letter not stated)
for pre, col in (('5', 'Violet'), ('6', 'Red')):
    hpart(f'{pre}-1418448-1', 'rec', 'A', 3, '(3x) 1.5K', ['1.5K'], col, col, 8, f'Ordering 3p {col}')
    hpart(f'{pre}-1703843-1', 'tabF', 'A', 3, '(3x) 1.5K', ['1.5K'], col, col, 8, f'Ordering 3p {col}')
    rel(f'{pre}-1418448-1', f'{pre}-1703843-1', 'MW', 'TABLE', 'Same row of 2026 ordering table (flangeless: *)', E11(8, f'Ordering 3p {col}', f'{pre}-1418448-1 {pre}-1703843-1'))
    hpart(f'{pre}-1418390-1', 'rec', 'B', 4, '(4x) 2.8', ['2.8'], col, col, 9, f'Ordering 4p {col}')
    attr(f'{pre}-1418390-1', 'tab housing', 'none listed (* with flange, * without flange)', E11(9, f'Ordering 4p {col}'))
# MCON 1.2 4 pos receptacle (group A table)
for pre, col in (('1', 'Black'), ('2', 'Gray')):
    hpart(f'{pre}-2366768-1', 'rec', 'A', 4, '(4x) MCON 1.2', ['MCON 1.2'], col, KEY[col], 8, f'Ordering 4p MCON {col}')
    attr(f'{pre}-2366768-1', 'dimensions L x H x W (mm)', '42.5 x 30.45-31.05 x 18.2-18.8', E11(7, 'Dimensions 4POS MCON 1.2'))
    attr(f'{pre}-2366768-1', 'tab housing', 'with flange: *; without flange: Coming Soon. Counterpart in 2026 = PCB header 2430011 (p17)', E11(8, 'Ordering 4p MCON'))
# MINI 2 pos full PNs
for pre, col in (('1', 'Black'), ('2', 'Gray')):
    hpart(f'{pre}-2382278-1', 'rec', 'MINI', 2, '(2x) 1.5K', ['1.5K'], col, KEY[col], 8, f'Ordering 2 Mini {col}')
    hpart(f'{pre}-2382274-1', 'tabN', 'MINI', 2, '(2x) 1.5K', ['1.5K'], col, KEY[col], 8, f'Ordering 2 Mini {col}')
    attr(f'{pre}-2382278-1', 'dimensions L x H x W (mm)', '33.3 x 30.45-31.05 x 18.2-18.8', E11(7, 'Dimensions 2POS MINI'))
    attr(f'{pre}-2382274-1', 'dimensions L x H x W (mm)', '14.5 x 46.65-47.45 x 9.8 (as printed)', E11(7, 'Dimensions 2POS MINI'))
    rel(f'{pre}-2382278-1', f'{pre}-2382274-1', 'MW', 'TABLE', 'Same row of 2026 ordering table', E11(8, f'Ordering 2 Mini {col}', f'{pre}-2382278-1 * {pre}-2382274-1'))
    for x in ('2382278', '2382274'): rel(f'{pre}-{x}-1', x, 'VO', 'TABLE', 'Coded full PN of basic PN in group drawing', E11(8, 'Ordering 2 Mini'), ev('D8', 1, 'group MINI'))
# group E 8 pos tab housings (gray flanged printed as 1-2383510-1: not expanded)
for pre, col in zip('1234', ('Black', 'Gray', 'Green', 'Blue')):
    hpart(f'{pre}-2383519-1', 'tabN', 'E', 8, '(6x) 2.8, (2x) 6.3/4.8K', ['2.8', '6.3/4.8K'], col, KEY[col], 12, f'Ordering 8p {col}')
    rel(f'{pre}-2299782-1', f'{pre}-2383519-1', 'MW', 'TABLE', 'Same row of 2026 ordering table', E11(12, f'Ordering 8p {col}', f'{pre}-2383519-1'))
    rel(f'{pre}-2383519-1', '2383519', 'VO', 'TABLE', 'Coded full PN of basic PN in group drawing', E11(12, 'Ordering 8p'), ev('D8', 2, 'group E 8 pos'))
    if pre != '2':
        hpart(f'{pre}-2383510-1', 'tabF', 'E', 8, '(6x) 2.8, (2x) 6.3/4.8K', ['2.8', '6.3/4.8K'], col, KEY[col], 12, f'Ordering 8p {col}')
        rel(f'{pre}-2299782-1', f'{pre}-2383510-1', 'MW', 'TABLE', 'Same row of 2026 ordering table', E11(12, f'Ordering 8p {col}', f'{pre}-2383510-1'))
        rel(f'{pre}-2383510-1', '2383510', 'VO', 'TABLE', 'Coded full PN of basic PN in group drawing', E11(12, 'Ordering 8p'), ev('D8', 2, 'group E 8 pos'))
attr('1-2383510-1', 'catalogue note', '2026 catalogue prints 1-2383510-1 in BOTH Black and Gray rows (Gray should carry its own PN; 2-2383510-1 NOT printed - ask TE)', E11(12, 'Ordering 8p Gray', '1-2383510-1'))
# group E 13 pos receptacle (contacts conflict)
for pre, col in zip('1234', ('Black', 'Gray', 'Green', 'Blue')):
    hpart(f'{pre}-2358263-1', 'rec', 'E', 13, 'CONFLICT: table (12x) 2.8 vs size icon 10x 1.5K + 2x 2.8 + 1x 6.3/4.8K', ['1.5K', '2.8', '6.3/4.8K'], col, KEY[col], 13, f'Ordering 13p {col}')
    rel(f'{pre}-2358263-1', '2358263', 'VO', 'TABLE', 'Coded full PN of basic PN in group drawing', E11(13, 'Ordering 13p'), ev('D8', 2, 'group E 13 pos'))
    attr(f'{pre}-2358263-1', 'tab housing', 'none listed (*)', E11(13, 'Ordering 13p'))
KB['cf'].append(["Group E 13 pos receptacle 2358263 contact layout", [["10x 1.5K + 2x 2.8 + 1x 6.3/4.8K (size icon; group drawing column = mix)", [E11(13, 'Size configurations icon (read from page image)'), ev('D8', 2, 'group E 13 pos')]], ["(12x) 2.8 (ordering table, likely copied from 12 pos row)", [E11(13, 'Ordering 13p', '(12x) 2.8')]]]])
KB['cf'].append(["Group A (3)2 tab housings: now listed in 2026 catalogue", [["X-1703843-2 / X-1670730-2 (2026)", [E11(8, 'Ordering (3) 2p')]], ["'*' none (2021)", [ev('D1', 8, 'Ordering (3) 2p')]]]])
# potential distributor 18 pos
for pre, col in zip('123', ('Black', 'Gray', 'Green')):
    pn = f'{pre}-2369516-1'
    part(pn, 'H', f"Potential distributor 18 pos group E, code {KEY[col]}, {col} (mates with 18 pos receptacle)", E11(14, 'Potential distributors table', pn), g='E', pos=18, ht='dist', key=KEY[col], col=col, cs=[])
    PARTS[pn]['st'] = 'a'
    attr(pn, 'rating', 'up to 60 V DC; up to 15 A; -40 to +140 °C; IP67, IP69K (with cover); UL94 V-0', E11(14, 'Potential distributors features'))
    rel(pn, f'{pre}-1563759-1', 'MW', 'STATED', 'Potential distributor table: receptacle housing for this distributor', E11(14, 'Potential distributors table', f'{pre}-1563759-1 18 {KEY[col]} {col} {pn}'), E11(13, 'Ordering 18p'))
# current splitter
part('2365741-1', 'H', 'Current splitter 2 pos x 16 pos, code A, black (chassis harness to battery harness; 2 inputs to 16 outputs)', E11(14, 'Current splitter table', '2365741-1'), g='E', ht='split', key='A', col='Black', cs=[])
PARTS['2365741-1']['st'] = 'a'
attr('2365741-1', 'rating', '-40 to +140 °C; IP67, IP69K (with cover); UL94 V-0; mount with cable ties (integrated holding feature)', E11(14, 'Current splitter features'))
rel('2365741-1', '1-1564542-1', 'MW', 'STATED', 'Mating part 2 pos group C', E11(14, 'Current splitter table', 'Mating Part 2pos Gr. C 1-1564542-1'))
rel('2365741-1', '1-1564337-1', 'MW', 'STATED', 'Mating part 16 pos group E', E11(14, 'Current splitter table', 'Mating Part 16pos Gr.E 1-1564337-1'))
# PCB headers (p17): group, pos, contact size, keying, colour, 90°, 180°, counterpart, dims L/H/W
PCBH = [("A", 4, "1,2", "A", "Black", None, "1-2430011-1", "1-2366768-1", "41.2-42", "35.4-40.5", "25.9-26.7"),
        ("A", 4, "1,2", "B", "Grey", None, "2-2430011-1", "2-2366768-1", "41.2-42", "35.4-40.5", "25.9-26.7"),
        ("B", 4, "2,8", "A", "Black", None, "1-2377473-1", "1-1418390-1", "48.3-49.1", "36.2-41.3", "38.6-39.04"),
        ("B", 4, "2,8", "B", "Grey", None, "2-2377473-1", "2-1418390-1", "48.3-49.1", "36.2-41.3", "38.6-39.04"),
        ("B", 6, "1,5", "A", "Black", None, "1-2377477-1", "1-1418469-1", "48.3-49.1", "36.2-41.3", "38.6-39.04"),
        ("B", 6, "1,5", "B", "Grey", None, "2-2377477-1", "2-1418469-1", "48.3-49.1", "36.2-41.3", "38.6-39.04"),
        ("C", 8, "1,5", "A", "Black", "1-2409332-1", "1-2378182-1", "1-1418479-1", "53.3-54.1", "36.2-41.3", "38.6-39.04"),
        ("C", 8, "1,5", "B", "Grey", None, "2-2378182-1", "2-1418479-1", "53.3-54.1", "36.2-41.3", "38.6-39.04"),
        ("C", 7, "1,5/2,8", "A", "Black", None, "1-2378180-1", "1-1418480-1", "53.3-54.1", "36.2-41.3", "38.6-39.04"),
        ("C", 7, "1,5/2,8", "B", "Grey", None, "2-2378180-1", "2-1418480-1", "53.3-54.1", "36.2-41.3", "38.6-39.04"),
        ("D", 10, "1,5/2,8", "A", "Black", None, "1-2378187-1", "1-1564514-1", "61.3-62.1", "36.2-41.3", "38.6-39.04"),
        ("D", 10, "1,5/2,8", "B", "Grey", None, "2-2378187-1", "2-1564514-1", "61.3-62.1", "36.2-41.3", "38.6-39.04"),
        ("D", 12, "1,5", "A", "Black", None, "1-2478265-1", "1-1703639-1", "61.3-62.1", "36.2-41.3", "38.6-39.04"),
        ("E", 15, "1,5/2,8", "A", "Black", None, "1-2378191-1", "1-1563878-1", "73.4-74.1", "36.2-41.3", "38.6-39.04"),
        ("E", 15, "1,5/2,8", "B", "Grey", None, "2-2378191-1", "2-1563878-1", "73.4-74.1", "36.2-41.3", "38.6-39.04"),
        ("E", 18, "1,5", "A", "Black", "1-2409486-1", "1-2377481-1", "1-1563759-1", "73.4-74.1", "36.2-41.3", "38.6-39.04"),
        ("E", 18, "1,5", "B", "Grey", None, "2-2377481-1", "2-1563759-1", "73.4-74.1", "36.2-41.3", "38.6-39.04")]
for g, pos, cs, key, col, h90, h180, cp, L, H, W in PCBH:
    for ang, pn in (('90° glue mount', h90), ('180° flange mount', h180)):
        if not pn: continue
        part(pn, 'H', f"PCB header {ang}, group {g}, {pos} pos, contact size {cs.replace(',', '.')}, keying {key}, {col}", E11(17, f'PCB header table group {g} {pos}p {key}', pn), g=g, pos=pos, ht='header', key=key, col=col, cs=[])
        PARTS[pn]['st'] = 'a'
        attr(pn, 'dimensions L x H x W (mm)', f'{L} x {H} x {W}', E11(17, f'PCB header table group {g} {pos}p'))
        attr(pn, 'pin / contact size', cs.replace(',', '.'), E11(17, f'PCB header table group {g} {pos}p'))
        attr(pn, 'mounting', ang + '; solder pins; up to 60 V DC; IP69K; engine & gearbox vibration level; V-0', E11(16, 'PCB header product features'))
        attr(pn, 'documents', '108-94808 product spec, 114-94684 application spec, 2382043 group drawing (not uploaded)', E11(6, 'Product specifications'))
        rel(pn, cp, 'MW', 'STATED', 'PCB header table: Counterpart column', E11(17, f'PCB header table group {g} {pos}p {key}', f'{pn} {cp}'))
for pn in ('2409553-1', '2409554-1'):
    PARTS[pn]['ev'].append(E11(20, 'Backshells group A rows', pn))
    attr(pn, 'catalogue description', 'Adapter, Mini 2POS, ' + ('vertical backshell' if pn == '2409553-1' else 'right-angle backshell') + ' (listed under group A)', E11(20, 'Backshells', pn))
# MCON 1.2 contacts
MCON = [("rec", "1534594", "1534595", "0.25-0.35", "1.1-1.75", "0-1579001-6"), ("rec", "1670144", "1670145", "0.5-0.75", "1.4-1.9", "5-1579021-6"), ("rec", "1452503", "1452504", "1.0-1.5", "1.9-2.4", "1-1579001-3"),
        ("tab", "1718348", "1703698", "0.25-0.35", "1.1-1.75", "2363758-1"), ("tab", "1718350", "1718390", "0.5-0.75", "1.4-1.9", "2-1579016-1"), ("tab", "1718352", None, "1.0-1.5", "1.9-2.4", "1-1579001-3")]
MCON_APP = {"1534594": "2151041", "1670144": "2151037", "1452503": "2151468", "1718348": "2151042", "1718350": "2151037", "1718352": "2151468"}
FIN_MCON = {"-1": "CuNiSi / pre-tin", "-2": "CuNiSi / gold", "-3": "CuNiSi / silver"}
for ty, strip, loose, wire, ins, die in MCON:
    e0 = E11(33, f'MCON 1.2 contacts table {ty} {wire}', f'{strip} {loose or "*"} -1; -2; -3')
    for base, isstrip in ((strip, True), (loose, False)):
        if not base: continue
        part(base, 'T', f"MCON 1.2 {'receptacle' if ty == 'rec' else 'tab'} contact, {wire} mm², {'strip form' if isstrip else 'loose piece'} (base number)", e0, cs=['MCON 1.2'], ty=ty, base=True, strip=strip, form='strip' if isstrip else 'loose')
        PARTS[base]['st'] = 'a'
        attr(base, 'wire size (mm²)', wire, e0); attr(base, 'insulation diameter FLR (mm)', ins, e0); attr(base, 'finish codes', '-1; -2; -3', e0)
        for c, f in FIN_MCON.items():
            full = base + c
            part(full, 'T', f"MCON 1.2 {'receptacle' if ty == 'rec' else 'tab'}, {wire} mm², {'strip' if isstrip else 'loose piece'}, finish code {c}", e0, cs=['MCON 1.2'], ty=ty, base_of=base, form='strip' if isstrip else 'loose')
            PARTS[full]['st'] = 'a'
            attr(full, 'material / plating', f, E11(34, f'MCON 1.2 finish code {c}'))
            rel(full, base, 'VO', 'TABLE', f'Finish-code variant {c} of base {base}', e0)
        rel(base, die, 'TB', 'TABLE', 'Die set for hand tool 539635-1', E11(34, f'MCON 1.2 die set row {strip}', f'{strip} {loose or "*"} {die}'))
    a = MCON_APP[strip]
    for sfx, kind in (('-1', 'Mechanical'), ('-2', 'Pneumatic')):
        rel(strip, a + sfx, 'TB', 'TABLE', f'Applicator OCEAN 2.0, side feed, {kind}', E11(36, f'MCON 1.2 applicator row {strip}', f'{strip} {kind} {a}{sfx}'))
for die in sorted({m[5] for m in MCON}):
    part(die, 'TC', 'Die set for hand tool 539635-1 (MCON 1.2)', E11(34, 'MCON 1.2 die set column', die)); PARTS[norm(die)]['st'] = 'a'
for a in sorted(set(MCON_APP.values())):
    for sfx, kind in (('-1', 'mechanical'), ('-2', 'pneumatic')):
        part(a + sfx, 'TA', f'OCEAN 2.0 applicator, side feed, {kind} (MCON 1.2)', E11(36, 'MCON 1.2 applicators', a + sfx)); PARTS[a + sfx]['st'] = 'a'
part('1452426-1', 'TX', 'Extraction tool MCON 1.2 receptacle and tab', E11(36, 'Extraction tools MCON 1.2', '1452426-1')); PARTS['1452426-1']['st'] = 'a'
for pn, cav, col in (('1-1452424-1', '1.4-1.9', 'Brown'), ('1-1452424-3', '1.4-1.9', 'Natural'), ('1-1452424-2', '1.9-2.4', 'Blue')):
    part(pn, 'CP', f'Sealing plug MCON 1.2, cavity {cav} mm, {col}', E11(35, 'MCON 1.2 sealing plugs', pn), cs=['MCON 1.2']); PARTS[pn]['st'] = 'a'
    attr(pn, 'cavity size (mm)', cav, E11(35, 'MCON 1.2 sealing plugs')); attr(pn, 'colour', col, E11(35, 'MCON 1.2 sealing plugs'))
KB['gap'] += [["D11", 35, "No MCON 1.2 wire seals listed (only sealing plugs) - seal concept for 2366768 not stated"],
              ["D11", 36, "Extraction tool table prints contact size '12' (read as 1.2)"],
              ["D11", 34, "Die set 1-1579001-3 listed for both receptacle 1452503 and tab 1718352"],
              ["D11", 7, "4POS MCON flanged tab housing (header) dimensions printed garbled: '48.4-49 mm (1.905 1.929\") / 48.4-49 mm (1.905 41.3 mm' - read with care"]]
KB['q'] += [["Gray group E 8 pos flanged tab housing: 2026 catalogue prints 1-2383510-1 in Gray row - is it 2-2383510-1?", [E11(12, 'Ordering 8p Gray')]],
            ["Violet / red codings (5-, 6- prefix): coding letter not stated", [E11(8, 'Ordering 3p'), E11(9, 'Ordering 4p')]]]

# ---------------- D12 / D13 covers 1563110 (90°) / 1563111 (180°) rev G2 ----------------
for d, pn, ang, wt, revs, dims in (('D12', '1563110-1', '90°', '5.9 g', 'G2 28NOV2017 new view, TE logo depending on mold; G1 04FEB2010 PCN E-10-002668; G 04MAR2009 ECR-09-012156', 'assembled (57) x (51.4) x (21.6); halves 53.9 ±0.3 / 48.4 ±0.3, open (109.2); 29.1 ±0.3'),
                                     ('D13', '1563111-1', '180°', '5.2 g', 'G2 11AUG2016 PCN E-16-011236; G1 04FEB2010 PCN E-10-002668; G 04MAR2009 ECR-09-012156', 'assembled (41.9) x (62.3) x (21.6); halves 38.8 ±0.3 / 38.7 ±0.3, open (84.4); 40 ±0.3 / 34.5 ±0.3')):
    E = lambda loc, q='': ev(d, 1, loc, q)
    PARTS[pn]['ev'].append(E('title block', '0-' + pn))
    PARTS[pn]['k']['fitg'] = 'D'
    attr(pn, 'drawing rev', revs, E('revision block'))
    attr(pn, 'description', f'COVER {ang}, HDSCS group D (one-piece, two halves joined)', E('title block', f'COVER, {ang[:-1]}'))
    attr(pn, 'material', 'PA66/6 (V-0), black', E('title block', 'PA66/6 (V-0)'))
    attr(pn, 'weight', wt, E('title block'))
    attr(pn, 'suitable for (stated)', 'Tab AND receptacle housings of group D (see 1563709)', E('Note 11', 'SUITABLE FOR TAB AND RECEPTACLE HOUSING GROUP D'))
    attr(pn, 'tube / cable', 'NW 13 corrugated tube; cable exit Ø16.2', E('Note 7', 'CABLE EXIT DESIGNED FOR CORRUGATED TUBE NW 13'))
    attr(pn, 'cable tie', 'max width 3.8 mm', E('Note 10', 'MAX. CABLE TIE WIDTH: 3.8mm'))
    attr(pn, 'mounting options', 'Two mounted cover options shown (cover turned 180°)', E('view MOUNTED COVER OPTIONS'))
    attr(pn, 'warpage', 'up to -1.0 mm from nominal permitted', E('Note 9', 'WARPAGE UP TO -1.0mm FROM NOM. DIMENSION PERMITTED'))
    attr(pn, 'lacquer', 'Malfunction caused by lacquer not covered by TE warranty', E('Note 8'))
    attr(pn, 'dimensions (drawing)', dims, E('views'))

# ---------------- contacts ----------------
def nmat(m):
    m = m.lower().replace(' ', '')
    for k in ('cunisi', 'cusn', 'cufe'):
        if k in m: return k
    return m
def nplat(p):
    p = p.lower()
    if 'tin-silver' in p: return 'tin-silver'
    if 'gold' in p: return 'gold'
    if 'silver' in p: return 'silver'
    if 'tin' in p: return 'tin'
    return p
def expand(base, code):
    c = code.rstrip('*')
    if c.startswith('-'): return f"{base}{c}"
    a, _, b = c.split('-')
    return f"{a}-{base}-{b}"

# D3 explicit rows
d3 = '\n'.join(P['D3'][133:138])
a = d3.find('AMP MCP (HDSCS/LEAVYSEAL) STAMPED & FORMED RECEPTACLES'); b = d3.find('DEUTSCH STAMPED & FORMED SOCKETS')
s = d3[a:b]; s = re.sub(r'\n\s*2\s*\n', ' ', s); s = re.sub(r'PAGE \d+.*?\n', '', s); s = re.sub(r'INDUSTRIAL & COMMERCIAL.*?\n', '', s)
s = re.sub(r'CONTACTS\s+CURRENT RATING\s+AMPS\s+PART DESCRIPTION\s+PART NUMBER', '', s); s = re.sub(r'\bUp to \d+\b', ' ', s)
s = re.sub(r'(?m)^\s*(1\.5K|2\.8|6\.3/4\.8K|4\.8K|6\.3/|AMP MCP.*)\s*$', ' ', s); s = re.sub(r'selec-\s+tive', 'selective', s); s = re.sub(r'pre-\s+tin', 'pre-tin', s)
s = ' '.join(s.split())
D3C = {}
for d, pn in re.findall(r'((?:Recept|Tab)\., S&F, sz\. .*?)\s+((?:\d-)?\d{6,7}-\d)(?=\s|$)', s):
    pgx = next((i + 1 for i in range(133, 138) if pn in P['D3'][i]), 135)
    D3C[pn] = (d, pgx)

ALL_CONTACTS = [(c, 'D1') for c in CONTACTS] + [(D2_ONLY_CONTACT, 'D2'), (D4_ONLY_CONTACT, 'D4')]
for (size, ty, strip, loose, wire, ins, codes, pg), src in ALL_CONTACTS:
    for base, isstrip in ((strip, True), (loose, False)):
        if not base: continue
        desc = f"AMP MCP {size} {'receptacle' if ty == 'rec' else 'tab'} contact, {wire} mm², {'strip form' if isstrip else 'loose piece'} (base number)"
        qc = (lambda c: c.replace('-x-', '-xxx-')) if src == 'D4' else (lambda c: c)
        e0 = ev(src, pg, f'MCP {size} contacts table, {wire}', f'{strip} {loose or "-"} {"; ".join(qc(c) for c in codes)}')
        part(base, 'T', desc, e0, cs=[size], ty=ty, base=True, strip=strip, form='strip' if isstrip else 'loose')
        attr(base, 'wire size (mm²)', wire, e0)
        attr(base, 'insulation diameter FLR (mm)', ins, e0)
        attr(base, 'finish codes', '; '.join(codes), e0)
        PARTS[norm(base)]['st'] = 'a' if src == 'D1' else 'l'
        if src != 'D1':
            attr(base, 'status note', f'Only in {src} ({DOCS[src]["rev"]}); not in 2021 catalogue D1', e0)
        if strip in D4_CONTACTS:
            w4, i4, c4, p4, q4 = D4_CONTACTS[strip]
            e4 = ev('D4', p4, 'AMP MCP contacts for HDSCS table', strip)
            attr(base, 'wire size (mm²)', w4, e4); attr(base, 'insulation diameter FLR (mm)', i4, e4)
            if isstrip: attr(base, 'package qty', q4, e4)
            else: attr(base, 'package qty', '500', e4)
        # expansions
        for code in codes:
            star = code.endswith('*')
            if star and not isstrip: continue
            full = expand(base, code)
            c = code.rstrip('*')
            fin = FIN_D1.get((size, ty), {}).get(c, 'nd')
            vdesc = f"AMP MCP {size} {'receptacle' if ty == 'rec' else 'tab'}, {wire} mm², {'strip' if isstrip else 'loose piece'}, finish code {c}"
            part(full, 'T', vdesc, ev(src, pg, f'MCP {size} row {strip} codes', '; '.join(qc(x) for x in codes)), cs=[size], ty=ty, base_of=norm(base), form='strip' if isstrip else 'loose')
            PARTS[norm(full)]['st'] = PARTS[norm(base)]['st']
            if fin is None or fin == 'nd':
                attr(full, 'material / plating', 'not defined in D1 code table (*)' if fin is None else 'code not in D1 code table', ev('D1', FIN_D1_PAGE[size], f'{size} terminal material and finish codes'))
            else:
                attr(full, 'material / plating', f"{fin[0]} / {fin[1]}", ev('D1', FIN_D1_PAGE[size], f'{size} finish code {c}'))
            rel(full, base, 'VO', 'TABLE', f'Finish-code variant {c} of base {base}', ev(src, pg, f'MCP {size} row {strip}', f'{base} ... {qc(c)}'))
            # D4 table
            if strip in D4_CONTACTS and c in [x.rstrip('*') for x in D4_CONTACTS[strip][2]] and c in FIN_D4[ty]:
                m4 = FIN_D4[ty][c]; attr(full, 'material / plating', f"{m4[0]} / {m4[1]}", ev('D4', 56 if ty == 'tab' else 57, f'finish code {c}'))
            if full in D3C:
                d, pgx = D3C[full]
                mm = re.search(r'(CuNiSi|CuSn4|CuSn|CuFe2|CuFe),\s*([a-z \-]+?)(?:,|$)', d)
                if mm: attr(full, 'material / plating', f"{mm.group(1)} / {mm.group(2).strip()}", ev('D3', pgx, 'HDSCS/LEAVYSEAL contact row', d[:80]))
# D3 contacts not produced by expansion
for pn, (d, pgx) in D3C.items():
    if norm(pn) not in PARTS:
        base = re.sub(r'^\d-', '', pn).rsplit('-', 1)[0]
        part(pn, 'T', d, ev('D3', pgx, 'HDSCS/LEAVYSEAL contact row', d[:80]), cs=[ '1.5K' if '1.5K' in d else '2.8' if 'sz. 2.8' in d else '6.3/4.8K'], ty='rec' if d.startswith('Recept') else 'tab', base_of=base)
        PARTS[norm(pn)]['st'] = 'l'
        attr(pn, 'status note', 'Only in D3 (2016) contact list; no matching code in D1 (2021)', ev('D3', pgx, 'row'))
        if base in PARTS: rel(pn, base, 'VO', 'TABLE', 'Listed variant', ev('D3', pgx, 'row', pn))
# material conflicts -> cf
for n, p in PARTS.items():
    mp = p['a'].get('material / plating')
    if p['r'] == 'T' and mp and len(mp) > 1:
        keyset = {(nmat(v[0].split('/')[0]), nplat(v[0].split('/')[-1])) for v in mp if '/' in v[0]}
        if len(keyset) > 1:
            KB['cf'].append([f"{p['d']} material/plating", [[v[0], v[1:]] for v in mp]])
            p['k']['cf'] = 1
KB['cf'].append(["AMP MCP 1.5K tab finish codes -2/-3/-5 mean different things", [["-2 CuSn4 pre-tin; -3 CuFe2 pre-tin; -5 CuSn4 select gold (2021)", [ev('D1', 20, '1.5K finish code table')]], ["-2 CuFe2 pre-tin; -3 CuSn4 gold; -5 CuSn4 selective silver (2015/2016)", [ev('D4', 56, 'tab finish codes'), ev('D3', 136, 'tab rows')]]]])
# wire/ins conflicts
for n, p in PARTS.items():
    if p['r'] == 'T' and p['k'].get('base'):
        for an in ('wire size (mm²)', 'insulation diameter FLR (mm)'):
            v = p['a'].get(an)
            if v and len(v) > 1: KB['cf'].append([f"{p['d']} {an}", [[x[0], x[1:]] for x in v]])

# seals & plugs
for size, ins, cav, col, pn, pg in SEALS:
    part(pn, 'WS', f"Single wire seal AMP MCP {size}, insulation Ø {ins} mm, {col}", ev('D1', pg, f'MCP {size} wire seals', pn), cs=[size], ins=ins)
    PARTS[norm(pn)]['st'] = 'a'
    attr(pn, 'insulation Ø (mm)', ins, ev('D1', pg, f'MCP {size} wire seals'))
    attr(pn, 'colour', col, ev('D1', pg, f'MCP {size} wire seals'))
    attr(pn, 'cavity size (mm)', cav, ev('D1', pg, f'MCP {size} wire seals'))
    if pn in SEALS_D3:
        i3, c3 = SEALS_D3[pn]
        attr(pn, 'insulation Ø (mm)', i3, ev('D3', 128, 'HDSCS/LEAVYSEAL seals')); attr(pn, 'insulation Ø (mm)', i3, ev('D4', 58, 'wire seals'))
        if c3.lower().replace('-', ' ') != col.lower().replace('-', ' ') and not (c3 == 'blue' and col == 'Light Blue'):
            attr(pn, 'colour', c3.capitalize(), ev('D3', 128, 'seals')); attr(pn, 'colour', c3.capitalize(), ev('D4', 58, 'seals'))
    for an in ('insulation Ø (mm)', 'colour'):
        v = PARTS[norm(pn)]['a'].get(an)
        if v and len(v) > 1: KB['cf'].append([f"Wire seal {pn} {an}", [[x[0], x[1:]] for x in v]])
attr('2287497-1', 'temperature', 'Reduced 120 °C limit; preferred for 2.2-2.4 mm (improved insertion)', ev('D1', 21, 'footnote †', 'wire seal 2287497-1 is preferred'))
attr('2112323-1', 'temperature', '140 °C limit but increased insertion forces', ev('D1', 21, 'footnote †', '2112323-1 has 140°C temperature limit'))
part('2287497-2', 'WS', 'Single wire seal AMP MCP 1.5K for 140 °C with ACW0219 cable 1.5 mm²', ev('D7', 6, '3.3 C 3a', 'single wire seal PN 2287497-2 with ACW0219 cable; wire size: 1.5mm²'), cs=['1.5K'], ins='')
PARTS['2287497-2']['st'] = 'a'
attr('2287497-2', 'temperature', 'Recommended up to 140 °C with ACW0219 cable, 1.5 mm² (rev E2 26OCT2023)', ev('D7', 6, '3.3 C 3a'))
KB['cf'].append(["140 °C single wire seal for 1.5K / 1.5 mm² FLR", [["2287497-2 with ACW0219 cable (spec rev E2, 2023; spec overrides drawing)", [ev('D7', 6, '3.3 C 3a')]], ["964972-1 (slightly hindered mounting)", [ev('D5', 1, 'Note 5')]], ["2112323-1 has 140 °C limit", [ev('D1', 21, 'footnote †')]]]])
for size, cav, col, pn, pg in PLUGS:
    part(pn, 'CP', f"Cavity (sealing) plug AMP MCP {size}, cavity {cav} mm, {col}", ev('D1', pg, f'MCP {size} sealing plugs', pn), cs=[size])
    PARTS[norm(pn)]['st'] = 'a'
    attr(pn, 'cavity size (mm)', cav, ev('D1', pg, f'MCP {size} sealing plugs'))
    attr(pn, 'colour', col, ev('D1', pg, f'MCP {size} sealing plugs'))
    attr(pn, 'insertion depth', '1 +3 mm (defined)', ev('D6', 16, '3.3', 'defined insertion depth of 1+3mm'))
attr('828922-1', 'cavity size (mm)', '5.6 mm wire', ev('D3', 126, 'cavity plug row')); attr('828922-2', 'cavity size (mm)', '5.6 mm wire', ev('D3', 126, 'cavity plug row'))
KB['cf'].append(["AMP MCP 2.8 sealing plug 828922-x size", [["cavity 5.4 mm (seal cavity 5.6 mm on same doc)", [ev('D1', 23, 'sealing plugs')]], ["'5.6 mm wire'", [ev('D3', 126, 'cavity plug'), ev('D4', 58, 'sealing plugs')]]]])

# ---------------- tooling ----------------
def tool(pn, role, desc, e, **k):
    part(pn, role, desc, e, **k); PARTS[norm(pn)]['st'] = 'a'
tool('539635-1', 'TC', 'Hand tool frame (ERGOCRIMP hand tool and die assembly per D4)', ev('D1', 26, 'Hand tool column', '539635-1'))
for base, (ht, die) in HAND.items():
    tool(die, 'TC', 'Crimp die set (for hand tool 539635-1)', ev('D1', 26, f'die set row {base}', die))
    row = next(c for c in CONTACTS if c[2] == base)
    for b in (row[2], row[3]):
        if not b: continue
        rel(b, ht, 'TB', 'TABLE', 'Hand tool frame', ev('D1', 26, f'Hand tool row {base}', f'{row[2]} {row[3]} {ht} {die}'))
        rel(b, die, 'TB', 'TABLE', 'Die set in hand tool 539635-1', ev('D1', 26, f'Hand tool row {base}', f'{row[2]} {row[3]} {die}'))
for base in HAND_NONE:
    if norm(base) in PARTS: attr(base, 'hand tool', "'-' (none listed)", ev('D1', 26, f'Hand tool row {base}'))
for base, die in HAND_D4.items():
    if norm(die) not in PARTS: tool(die, 'TC', 'Crimp die (D4)', ev('D4', 59, f'hand tool row {base}', die))
    if norm(base) in PARTS: rel(base, die, 'TB', 'TABLE', 'Die (D4 2015, frame 539635-1)', ev('D4', 59, f'hand tool row {base}', f'{base} {die} (die)'))
KB['cf'].append(["1703278 (1.5K tab 1.5 mm²) hand tool", [["none ('-')", [ev('D1', 26, 'row 1703278')]], ["die 539663-2", [ev('D4', 59, 'row 1703278 964269 969028')]]]])
KB['gap'].append(["D4", 59, "1.5K tab row prints frame as '539663-2 (frame)' (other rows: 539635-1); 6.3 rows pair strip 1241416 with loose 1241415 and 1241414 with 1241417 (D1 pairs 1241414/1241415, 1241416/1241417)"])
for base, apps in APP_D1.items():
    for typ, ap in apps:
        tool(ap, 'TA', f'OCEAN 2.0 applicator, side feed, {typ.lower()}', ev('D1', 27 if base not in ('1241410', '1241412', '1241414', '1241416', '1241418', '962917', '962918', '962919', '2112966') else 28, f'applicator row {base}', ap))
        rel(base, ap, 'TB', 'TABLE', f'Applicator OCEAN 2.0, side feed, {typ}', ev('D1', 27 if ap not in ('2151695-2', '2151234-2', '2151177-2', '2151151-2', '2151466-1', '2151466-2', '2266535-2', '2151783-2', '2151782-2', '2151841-2') else 28, f'applicator row {base}', f'{base} {typ} {ap}'))
rel('968859', '2151173-1', 'TB', 'TABLE', 'Applicator, side feed, mechanical (D2 only)', ev('D2', 27, 'applicator row 968859'))
rel('968859', '2151173-2', 'TB', 'TABLE', 'Applicator, side feed, pneumatic (D2 only)', ev('D2', 27, 'applicator row 968859'))
rel('968859', '539727-2', 'TB', 'TABLE', 'Die (D2 only)', ev('D2', 26, 'hand tool row 968859'))
for base, ap in APP_D4.items():
    for sfx, typ in (('-1', 'Mechanical'), ('-2', 'Pneumatic')):
        pn = ap + sfx
        if norm(pn) not in PARTS: tool(pn, 'TA', f'OCEAN end feed applicator, {typ.lower()} (D4 2015)', ev('D4', 60 if base not in ('962917', '962918', '962919', '1241410', '1241412', '1241416', '1241414', '1241418') else 61, f'applicator row {base}', pn))
        if norm(base) in PARTS: rel(base, pn, 'TB', 'TABLE', f'OCEAN end feed applicator, {typ} (2015 catalogue)', ev('D4', 60 if base not in ('962917', '962918', '962919', '1241410', '1241412', '1241416', '1241414', '1241418') else 61, f'applicator row {base}', f'{base} {pn} {typ} end feed'))
KB['cf'].append(["Applicator 2151056-x feed type", [["side feed (OCEAN 2.0)", [ev('D1', 27, 'rows 969028, 2141884')]], ["end feed (OCEAN)", [ev('D4', 60, 'row 969028')]]]])
for size, ty, kind, pn in XTOOLS:
    tool(pn, kind, f"{'Insertion' if kind == 'TI' else 'Extraction'} tool AMP MCP {size} {'receptacle' if ty == 'rec' else 'tab'}", ev('D1', 28, f'Extraction/insertion {size} {ty}', pn))
tool('1579008-9', 'TI', 'Insertion tool AMP MCP 1.5K (2015/2016 catalogues)', ev('D4', 62, 'insertion 1.5K', '1579008-9'))
PARTS['1579008-9']['ev'].append(ev('D3', 118, 'HDSCS/LEAVYSEAL tools'))
KB['cf'].append(["Insertion tool AMP MCP 1.5K", [["5-1579018-6 (receptacle)", [ev('D1', 28, 'insertion 1.5K receptacle')]], ["1579008-9", [ev('D4', 62, 'insertion 1.5K'), ev('D3', 118, 'tool row')]]]])
KB['cf'].append(["Extraction tool AMP MCP 2.8 receptacle", [["1579007-1 (receptacle), 1-1579007-6 (tab)", [ev('D1', 28, 'extraction 2.8')]], ["1-1579007-6 for '2.8 and 6.3/4.8K'", [ev('D3', 118, 'tool row'), ev('D4', 62, 'extraction 2.8')]]]])
tool('DT-RT1', 'TX', 'Tool to lock/unlock integrated secondary lock (or screwdriver)', ev('D1', 29, 'How-to step 4', 'Push the integrated secondary lock into the locked position with a DT-RT1 or a screwdriver'))
PARTS['DT-RT1']['ev'].append(ev('D3', 118, 'Tool, contact/TPA/wedgelock removal DT-RT1'))
tool('3-1579018-8', 'TX', 'Screwdriver to move secondary locking device into final locked position', ev('D6', 14, '3.2.1', 'a screwdriver TE PN 3-1579018-8'))

# ---------------- join rules (ru) ----------------
def rule(i, t, f, to, c, k, *evs): KB['ru'].append(dict(id=i, t=t, f=f, to=to, c=c, k=k, ev=list(evs)))
for s in ('1.5K', '2.8', '6.3/4.8K'):
    rule(f'AT-R-{s}', 'AT', dict(r='H', ht=['rec'], cs=s), dict(r='T', ty='rec', cs=s), 'DRAWING',
         f'Receptacle (socket) housing cavities for {s} take AMP MCP {s} receptacle contacts with single wire seal; pick by wire size. Max wire per D8 contact drawing.',
         ev('D6', 12, 'Fig 3.1.1.1 loading socket housing', 'AMP MCP*2.8 AMP MCP*1.5'), ev('D8', 1, 'contact drawing row (receptacle)'), ev('D1', 19, 'Contacts intro', 'utilize the common AMP MCP stamped & formed contact system'))
    tabn = {'1.5K': 'tab 1.6x0.6 (drawing 1355055)', '2.8': 'tab 2.8x0.8 (drawing 1355052)', '6.3/4.8K': 'tab 5.8x0.8 (drawing 1241895)'}[s]
    rule(f'AT-T-{s}', 'AT', dict(r='H', ht=['tabF', 'tabN', 'tabY'], cs=s), dict(r='T', ty='tab', cs=s), 'DRAWING',
         f'Tab housing cavities for {s} take {tabn}. The D1 catalogue lists these tabs under "AMP MCP {s}"; confirm on the tab contact drawing (not uploaded).',
         ev('D6', 13, 'Fig 3.1.2.1 loading tab housing', 'Flachstecker 2.8x0.8 / 1.6x0.6'), ev('D8', 1, 'contact drawing row (tab)'), ev('D1', 20 if s == '1.5K' else 22 if s == '2.8' else 24, 'Tab contacts table'))
    rule(f'RS-{s}', 'RS', dict(r='T', cs=s), dict(r='WS', cs=s), 'STATED',
         'Wire seal required (connectors without integrated rear seal). Choose seal whose insulation Ø range covers your wire insulation.',
         ev('D1', 21 if s == '1.5K' else 23 if s == '2.8' else 25, 'Wire seals intro', 'Wire Seals are required for connectors without an integrated rear seal'))
    rule(f'CP-{s}', 'CP', dict(r='H', cs=s), dict(r='CP', cs=s), 'STATED',
         'Every unused cavity must be filled with the cavity plug of that size; insertion depth 1 +3 mm.',
         ev('D1', 21 if s == '1.5K' else 23 if s == '2.8' else 25, 'Sealing plugs intro', 'any unused cavity must be filled with the appropriate size sealing plug'), ev('D6', 16, '3.3'))
    for kind in ('TI', 'TX'):
        for ty in ('rec', 'tab'):
            if any(x for x in XTOOLS if x[0] == s and x[1] == ty and x[2] == kind):
                rule(f'TB-{kind}-{s}-{ty}', 'TB', dict(r='T', cs=s, ty=ty), dict(r=kind, pn=[x[3] for x in XTOOLS if x[0] == s and x[1] == ty and x[2] == kind]), 'TABLE',
                     f"{'Insertion' if kind == 'TI' else 'Extraction'} tool for {s} {ty}", ev('D1', 28, f'Extraction/insertion {s} {ty}'))
rule('AC-CV', 'AC', dict(r='H', g='*'), dict(r='CV', g='=', cap=None), 'TABLE', 'Backshell/cover of the same housing group (90° or 180° exit, choose by tube/cable). TE ISO 15170/DIN 72585 covers also fit groups A and B (gap on group A; standard group A cover recommended).',
     ev('D1', 16, 'Backshells by group'), ev('D8', 3, 'cover table by group'), ev('D6', 35, '3.7.3'))
rule('AC-CAP-R', 'AC', dict(r='H', g='*', ht=['rec']), dict(r='CV', g='=', cap='rec'), 'STATED', 'Protection cap: "suitable for all receptacle housings of group X"', ev('D8', 3, 'protection cap for receptacle housing', 'SUITABLE FOR ALL RECEPTACLE HOUSINGS OF GROUP'))
rule('AC-CAP-T', 'AC', dict(r='H', g='*', ht=['tabF', 'tabN']), dict(r='CV', g='=', cap='tab'), 'STATED', 'Protection cap: "suitable for interface 114-xxxx and all tab housings of group X"', ev('D8', 3, 'protection cap for tab housing', 'SUITABLE FOR INTERFACE ... AND ALL TAB HOUSINGS OF GROUP'))
rule('AC-SL', 'AC', dict(r='H', g='*', ht=['tabF']), dict(r='CL', g='='), 'TABLE', 'Fixing slide of same group for flanged tab housing; choose by panel (sheet metal) thickness 1.0-4.0 mm. Mount: start tilt max ±15°, after 5-10 mm max ±2°.',
     ev('D1', 17, 'Fixing slides by group'), ev('D8', 3, 'fixing slide for tab housing by group'), ev('D6', 27, '3.6.2.2'))
rule('TB-LOCK', 'TB', dict(r='H'), dict(pn=['DT-RT1', '3-1579018-8']), 'STATED', 'Lock/unlock the integrated secondary lock (DT-RT1 or screwdriver 3-1579018-8)', ev('D1', 29, 'How-to'), ev('D6', 14, '3.2.1'))

# ---------------- application rules ----------------
def ap(i, cond, lvl, text, *evs): KB['ap'].append(dict(id=i, c=cond, l=lvl, t=text, ev=list(evs)))
ap('ENG-63', dict(zone='engine', g=['C', 'D', 'E'], cs='6.3/4.8K'), 'block', 'Groups C, D, E housings with AMP MCP 6.3/4.8: application on engine/gearbox not possible (wire-to-device and wire-to-wire).', ev('D7', 8, '3.4 table', 'X = Application not possible'))
ap('T140-SEAL', dict(tmax_gt=120, cs='1.5K', ht='rec'), 'warn', 'Receptacle with AMP MCP 1.5K and 1.5 mm² FLR above 120 °C: use seal 2287497-2 with ACW0219 cable (up to 140 °C). 2287497-1 is limited to 120 °C.', ev('D7', 6, '3.3 C 3a'))
ap('TAB16-WIRE', dict(tab=True, cs='1.5K'), 'info', 'Tab 1.6x0.6 cavities: max wire 1.0 mm² FLR. 1.5 mm² FLR only with single wire seal 2287497-1, max 120 °C.', ev('D10', 1, 'Note 10', 'MAX. WIRE SIZE: 1.0mm² FLR'), ev('D7', 7, '3.3 C 3b'))
ap('TAB16-T', dict(tab=True, cs='1.5K', tmax_gt=120, wire_gt=['1.5K', 1.0]), 'block', 'Tab 1.6x0.6 with wire above 1.0 mm² FLR: max 120 °C (only with seal 2287497-1). No uploaded TE document gives a solution above 120 °C on the tab side - ask TE.', ev('D10', 1, 'Note 10', 'ALLOWED TEMPERATURE 120 DEGREE CELSIUS'), ev('D7', 7, '3.3 C 3b', 'maximum temperature 120°C allowed'))
ap('T-PLASTIC', dict(tmax_gt=140), 'block', 'Plastic parts rated -40 °C to +140 °C.', ev('D7', 6, '3.3 C 2'))
ap('T-FLANGE', dict(tmax_gt=120, ht='tabF'), 'warn', 'Ice-water-shock qualified with flange variant at Tmax 120 °C (wire-to-wire 140 °C).', ev('D7', 17, '3.5.21'))
ap('DIESEL', dict(diesel=True, ht='tabF'), 'block', 'Diesel fuel exposure: silicone seals swell; tab housings with flange not permitted.', ev('D7', 18, '3.5.22 (**)', 'The use of tab housings with flange is not permitted'))
ap('CLIP', dict(mount='clip'), 'info', 'Raymond clip fixing only groups A/B/C, only chassis (not engine/gearbox); keep cable binding <100 mm; vibration resistance reduced.', ev('D6', 22, '3.6.1'), ev('D6', 23, '3.6.1.1'))
ap('IP69K', dict(ip='69K'), 'info', 'IP69K only with cover, or for tab housings with flange when mounting instructions are observed (axial seal on dry side).', ev('D7', 7, '3.3 D'), ev('D6', 26, '3.6.2.1'))
ap('COVER180', dict(cover='180'), 'info', '180° cover: cable exit must be fully filled with wires, otherwise IPX9K may fail; fix exiting cables within 100 mm.', ev('D6', 32, '3.7.1.1'), ev('D6', 31, '3.7.1'))
ap('LOAD', dict(), 'info', 'Mating and un-mating under load not permitted; voltage < 60 V DC.', ev('D7', 6, '3.3 A'), ev('D6', 22, '3.5.3'))
ap('PREMATE', dict(), 'info', 'Avoid extra matings (e.g. electrical test) before final mating; both secondary locks must be locked to mate (poka-yoke).', ev('D6', 19, '3.5.1'), ev('D6', 14, '3.2.1'))
ap('HEADERCAP', dict(ht='header'), 'info', 'Protection cap on tab header: user must provide a vent; contact TE.', ev('D6', 39, '3.8.5'))
ap('GROUPB-HB', dict(g=['B']), 'info', 'Covers for group B are UL94 HB (not V-0).', ev('D7', 19, '3.5.24'))
ap('TIN130', dict(tmax_gt=130, ht='rec'), 'warn', 'Tin-plated AMP MCP 1.5K receptacles rated to +130 °C; silver +140 °C; gold +150 °C (2011 catalogue).', ev('D9', 28, 'MCP 1.5K technical features'))

# ---------------- process data ----------------
def pr(param, val, unit, applies, cond, *evs): KB['pr'].append([param, val, unit, applies, cond, list(evs)])
for size, rows in (('1.5K', [('.22', '≥ 32'), ('.35', '≥ 50'), ('.50', '≥ 60'), ('.75', '≥ 85'), ('1.0', '≥ 108'), ('1.25', '≥ 135 (16 AWG)'), ('1.5', '≥ 135')]),
                   ('2.8', [('.22', '≥ 28'), ('.35', '≥ 50'), ('.50', '≥ 60'), ('.75', '≥ 85'), ('1.0', '≥ 108'), ('1.5', '≥ 150'), ('2.5', '≥ 200')]),
                   ('6.3/4.8K', [('.35', '≥ 50'), ('.50', '≥ 60'), ('.75', '≥ 85'), ('1.0', '≥ 108'), ('1.5', '≥ 150'), ('2.5', '≥ 200'), ('4.0', '≥ 310'), ('6.0', '≥ 450')])):
    for w, v in rows: pr(f'Crimp tensile strength {size} {w} mm²', v, 'N', [size], '', ev('D1', 19, f'Crimp tensile {size}'))
pr('Contact retention in receptacle housing (primary lock)', '1.5K min 40; 2.8 min 80; 6.3/4.8K min 80', 'N', ['rec'], '25 mm/min destructive', ev('D7', 10, '3.5.4'))
pr('Contact retention, primary + secondary lock', '1.5K 60; 2.8 80; 6.3/4.8K 80 (const. 10 s)', 'N', ['rec'], 'ISO 8092-2', ev('D7', 10, '3.5.4'))
pr('Contact retention in tab housing (primary lock)', 'Tab 1.6x0.6 40; 2.8x0.8 80; 5.8x0.8 80', 'N', ['tab'], '', ev('D7', 10, '3.5.5'))
pr('Contact retention catalogue', '1.5K 40/60; 2.8 80; 6.3/4.8K 80', 'N', [], '', ev('D1', 19, 'Contact retention'))
for g, lk, ul in (('A', 'max 50', '15-30'), ('B', 'max 55', '15-30'), ('C', 'max 75', '20-45'), ('D', 'max 80', '25-60'), ('E', 'max 100', '30-75')):
    pr(f'Slide operating force group {g}', f'locking {lk}; unlocking {ul}', 'N', [g], 'new condition, 10 cycles', ev('D7', 9, '3.5.3'))
for g, L, A, B in (('A', '20.0', '36.8', '28.8'), ('B', '22.5', '46.6', '38.6'), ('C', '26.0', '46.6', '38.6'), ('D', '35.5', '46.6', '38.6'), ('E', '45.0', '46.6', '38.6')):
    pr(f'Axial-seal support walls group {g} (optional, for hard ice-water-shock demands; NOT the panel cut-out)', f'wall length L {L} ±0.5; wall height H 4.0 ±0.1; outer A {A} +0.2; inner B {B} +0.2', 'mm', [g], 'Supporting wall / rib on the panel behind the axial seal; no burr permitted, radii or chamfer recommended', ev('D6', 30, 'Fig 3.6.3.3 table'), ev('D6', 29, '3.6.2.3 + Fig 3.6.3.1'))
pr('Panel cut-out group D 10 pos tab housing with flange 1564518 (symmetric)', '26 ±0.1 x 39 ±0.1, R5.2 ±0.1; sheet min 40 x min 53; thickness X ±0.1', 'mm', ['D'], 'Flatness within sheet tolerance ±0.1; sealing area free of burr/dents/scratches', D10E('CUT OFF (SYMMETRIC)'))
pr('Panel cut-out group D 10 pos tab housing with flange 1564518 (with polarisation)', 'as symmetric + bottom step 4.6 ±0.1, opening 19 ±0.1 / 16.9 ±0.1, R0.5 ±0.1, R1 ±0.1, 17° (-1°)', 'mm', ['D'], 'Housing fits one way only', D10E('CUT OFF WITH POLARISATION'))
pr('Fixing slide direction', 'Mountable from both directions (10 pos group D tab housing 1564518 J4); TE shows a PREFERRED direction in photo Fig 3.6.2.5 (not described in words)', '', ['CL', 'D'], 'Both sides allowed; follow Fig 3.6.2.5 when free to choose', ev('D10', 1, 'slide view', 'SLIDE FROM BOTH DIRECTIONS MOUNTABLE'), ev('D6', 26, '3.6.2.1 Fig 3.6.2.5', 'The preferred mounting direction of the fixing slide is shown in figure 3.6.2.5'))
pr('Flange / slide side of panel', 'If sealing is required: flange with axial seal on the DRY side; slide on the wet side (photo)', '', ['CL', 'tabF'], 'Protection against high-pressure water jet', ev('D6', 26, '3.6.2.1 Fig 3.6.2.4', 'the location of the flange with the axial seal must be in the dry side'))
pr('Cavity plug insertion depth', '1 +3', 'mm', ['CP'], 'Do not damage sealing lips', ev('D6', 16, '3.3'))
pr('Fixing slide mounting tilt', 'start max ±15°; after 5-10 mm max ±2°', '', ['CL'], 'Too much tilt cracks the slide', ev('D6', 27, '3.6.2.2'))
pr('Un-mating aid', 'screwdriver or wrench max size 8', '', ['H'], 'High force breaks the locking slide; clean dirty connectors first', ev('D6', 21, '3.5.2'))
pr('Cable fixing after cover / clip', '≤ 100', 'mm', ['CV'], 'Fix exiting cables/tube with cable tie or clamp', ev('D6', 31, '3.7.1'), ev('D6', 23, '3.6.1.1'))
pr('Corrugated tubes for covers', 'Schlemmer Polyflex Ultra Flat Wave PA6; Fränkische Soft Wave', '', ['CV'], '', ev('D6', 32, '3.7.1.1'))
pr('Contact insertion', 'Secondary lock in pre-lock; correct orientation; push until click; tug test; then lock secondary lock (DT-RT1 or screwdriver)', '', ['H'], '', ev('D1', 29, 'Contact insertion steps'), ev('D6', 12, '3.1.1'))
pr('Contact removal', 'Unlock secondary lock; insert extraction tool blades into the 2 slots until stop; pull wire (do not pull before unlocking)', '', ['H'], '', ev('D1', 29, 'Contact removal'), ev('D6', 17, '3.4.1'))
pr('Mating', 'Offer receptacle to counterpart until stop, hold, then close slide', '', ['H'], 'Slide cannot move without counterpart', ev('D6', 20, 'Fig 3.5.2'))
pr('Crimp height / strip length', 'NOT IN UPLOADED DOCS', '', ['T'], 'Needs 114-18386 / 114-18148-1 / 114-18388', ev('D6', 5, '1.5'))

# ---------------- conflicts (specs) ----------------
KB['cf'] += [
 ["Voltage rating", [["< 60 V DC (current: spec rev E 2017+)", [ev('D7', 6, '3.3 A'), ev('D1', 7, 'Voltage')]], ["Up to 42 V DC (2015/2016)", [ev('D3', 7, 'HDSCS performance'), ev('D4', 48, 'performance')]]]],
 ["High-pressure IP rating wording", [["IP69K with cover", [ev('D1', 7, 'Immersion'), ev('D7', 7, '3.3 D')]], ["IP6K9K (with cover / with backshell)", [ev('D1', 4, 'intro'), ev('D2', 7, 'Immersion'), ev('D3', 7, 'Immersion'), ev('D5', 1, '')]]]],
 ["Group E dimension F inch value", [["62.5 mm printed as (1.46\")", [ev('D1', 12, 'Dimensions F'), ev('D1', 13, 'Dimensions F')]]]],
 ["Contact system doc numbers (EN vs DE column)", [["108-18513-1, 114-18082-1, 108-18063-1", [ev('D6', 5, 'EN column'), ev('D7', 4, 'EN column')]], ["108-18513-0 / 108-18513, 114-18082, 108-18063", [ev('D6', 5, 'DE column'), ev('D7', 4, 'DE column')]]]],
]
KB['gap'] += [["D1", 12, "Group E F dimension: 62.5 mm vs printed 1.46\" (62.5 mm = 2.46\")"], ["D6", 10, "Cover photo marking unreadable (looks like 1670863-? / 1670803-?)"],
              ["D5", 1, "Item colour column: items 3/4 yellow, item 5 white read from text order; verify on drawing"]]
KB['q'] += [["Tab housings: catalogue tab part numbers (969028, 962915, 962917...) vs spec tab systems 1.6x0.6 / 2.8x0.8 / 5.8x0.8 - confirm on tab drawings 1355055 / 1355052 / 1241895", [ev('D6', 5, '1.5'), ev('D1', 20, 'tab contacts')]],
            ["Cavity plug part numbers per contact: 114-18756 says they are on the contact drawings (not uploaded)", [ev('D6', 16, '3.3', 'Part numbers of the cavity plugs are shown on the contact drawings')]],
            ["2.8 receptacle 968859/968877 (4.0 mm²) only in 2019 catalogue; removed in 2021 - status?", [ev('D2', 22, 'row 968859')]],
            ["2.8 receptacle 968882/968896 (0.35 mm²) only in 2015/2016 catalogues - status?", [ev('D4', 57, 'row 968882'), ev('D3', 134, 'row 1-968882-1')]],
            ["ACW0219 cable named for 140 °C seal 2287497-2: cable spec not uploaded", [ev('D7', 6, '3.3 C 3a')]],
            ["Crimp heights, strip lengths: need application specs 114-18386, 114-18148-1, 114-18388", [ev('D6', 5, '1.5')]]]


# 2287497-2 now in catalogue
PARTS['2287497-2']['k']['ins'] = '2.2-2.4'
attr('2287497-2', 'insulation Ø (mm)', '2.2-2.4', E11(25, 'MCP 1.5K wire seals', '2.2-2.4 Brown 2287497-2'))
attr('2287497-2', 'colour', 'Brown', E11(25, 'MCP 1.5K wire seals'))
attr('2287497-2', 'cavity size (mm)', '3.6', E11(25, 'MCP 1.5K wire seals'))
attr('2287497-2', 'temperature', 'Improved insertion performance & 140 °C temp limit (catalogue 2026; no cable type named)', E11(25, 'footnote †', '2287497-2 has improved insertion performance & 140°C temp limit'))
# ---------------- D11 rules, specs, conflicts ----------------
rule('AT-R-MCON 1.2', 'AT', dict(r='H', ht=['rec'], cs='MCON 1.2'), dict(r='T', ty='rec', cs='MCON 1.2'), 'TABLE', 'MCON 1.2 receptacle housing takes MCON 1.2 receptacle contacts; pick by wire size.', E11(33, 'MCON 1.2 contacts'), E11(8, 'Ordering 4p MCON 1.2'))
rule('AT-T-MCON 1.2', 'AT', dict(r='H', ht=['tabF', 'tabN'], cs='MCON 1.2'), dict(r='T', ty='tab', cs='MCON 1.2'), 'TABLE', 'MCON 1.2 tab housing takes MCON 1.2 tab contacts (no MCON tab housing listed yet: Coming Soon).', E11(33, 'MCON 1.2 contacts'))
rule('CP-MCON 1.2', 'CP', dict(r='H', cs='MCON 1.2'), dict(r='CP', cs='MCON 1.2'), 'STATED', 'Every unused cavity must be filled with an MCON 1.2 sealing plug of the cavity size.', E11(35, 'MCON 1.2 sealing plugs', 'any unused cavity must be filled with the appropriate size sealing plug'))
rule('RS-MCON 1.2', 'RS', dict(r='T', cs='MCON 1.2'), dict(r='WS', cs='MCON 1.2'), 'STATED', 'No MCON 1.2 wire seal listed in uploaded docs.', E11(35, 'MCON 1.2 section'))
rule('TB-TX-MCON 1.2-rec', 'TB', dict(r='T', cs='MCON 1.2', ty='rec'), dict(r='TX', pn=['1452426-1']), 'TABLE', 'Extraction tool for MCON 1.2 rec', E11(36, 'Extraction tools MCON 1.2'))
rule('TB-TX-MCON 1.2-tab', 'TB', dict(r='T', cs='MCON 1.2', ty='tab'), dict(r='TX', pn=['1452426-1']), 'TABLE', 'Extraction tool for MCON 1.2 tab', E11(36, 'Extraction tools MCON 1.2'))
spec("MCON 1.2 contact", "Current up to 17 A; retention min 40 N; durability 20 (tin) / 20 (silver) / 100 (gold) cycles", "", "Crimp tensile: .13-.22 ≥50 N; .35 ≥50; .5 ≥60; .75 ≥85; 1.0 ≥108; 1.5 ≥150", E11(33, 'MCON 1.2 contact performance'))
spec("PCB headers / potential distributors", "up to 60 V DC; distributors up to 15 A; -40 to +140 °C; IP67, IP69K (with cover)", "", "Header docs 108-94808 / 114-94684 / 2382043 not uploaded", E11(14, 'Potential distributors features'), E11(16, 'PCB header features'))
for i, s in enumerate(KB['spec']):
    if s[0] == 'Current':
        KB['spec'][i][1] = '1.5K up to 20 A; 2.8 up to 40 A (2021) / up to 30 A (2026 catalogue) - CONFLICT, see Gaps & conflicts; 6.3/4.8K up to 40 A; MCON 1.2 up to 17 A'
        KB['spec'][i][4] = KB['spec'][i][4] + [E11(23, 'Current Rating table', '2.8 Up to 30 A'), E11(33, 'MCON 1.2 current')]
    if s[0] == 'Positions':
        KB['spec'][i][1] = '2,3,4,6,7,8,10,12,13,15,16,18 (+ 2 pos MINI, 4 pos MCON 1.2)'; KB['spec'][i][3] = '13 pos now in catalogue (2358263)'
        KB['spec'][i][4] = KB['spec'][i][4] + [E11(13, 'Ordering 13p'), E11(8, 'Ordering 4p MCON / 2 Mini')]
KB["cf"].append(["AMP MCP 2.8 max current - PENDING YOUR OK (newest catalogue says 30 A)", [["Up to 30 A (catalogue 03-2026, newest)", [E11(23, 'Current Rating table', '2.8 Up to 30 A')]], ["Up to 40 A (catalogues 2015, 2016, 2019, 2021)", [ev('D1', 19, 'Current Rating table'), ev('D2', 19, 'Current Rating'), ev('D3', 7, 'HDSCS performance')]]], "PENDING USER OK: newest says 30 A; product spec 108-94020 gives derating curves only"])

# mark every curated part that appears in the 2026 catalogue
TXT11 = P['D11']
for n, p in PARTS.items():
    if any(e.startswith('D11:') for e in p['ev']): continue
    for i, pgt in enumerate(TXT11):
        if re.search(r'(?<![\w-])' + re.escape(p['d']) + r'(?![\w-])', pgt):
            p['ev'].append(ev('D11', i + 1, 'listed in 2026 catalogue', p['d'])); break


for n, p in PARTS.items():
    if p['r'] == 'H' and (p['k'].get('ht') in ('header', 'dist', 'split') or 'MCON 1.2' in (p['k'].get('cs') or [])):
        p['k']['nga'] = True
        attr(n, 'group accessories', 'Not linked: no document states that the group backshells / caps / slides fit this part', p['ev'][0])
# ---------------- superseded (D9) ----------------
for old, new in re.findall(r'Part No\. (\d{6,7}) is replaced by Part No\. (\d{6,7})', '\n'.join(P['D9'])):
    pg = next(i + 1 for i, p in enumerate(P['D9']) if f'{old} is replaced' in p)
    for pn in (old, new):
        if norm(pn) not in PARTS: part(pn, 'T', 'AMP MCP contact (base number), see D9', ev('D9', pg, 'contact table'), fam='mcp'); PARTS[pn]['st'] = 'l'
    PARTS[old]['st'] = 'o'
    rel(old, new, 'SB', 'STATED', 'Not for new application', ev('D9', pg, 'footnote', f'Part No. {old} is replaced by Part No. {new}'))

# ---------------- bulk inventory (all PN strings in D3, D4, D9 + others) ----------------
NUM = r'(?:\d{1,2}-)?\d{6,7}(?:-\d{1,2})?'; DEU = r'\d{4}-\d{2,3}-\d{4,5}'
ALN = r'[A-Z]{1,6}\d[A-Z0-9]*(?:-[A-Z0-9]+)+|W[A-Z]{0,2}-?\d{1,2}[PS][A-Z0-9]*(?:-[A-Z0-9]+)*'
TOK = re.compile(r'(?<![\w./-])(?:' + DEU + '|' + NUM + '|' + ALN + r')(?![\w/-])')
BAD = re.compile(r'^(IP\d|UL\d|J\d|ISO|SAE|AWG|NW|PAGE|SZ|EN\d|IEC|DIN|M\d+$|ECN|PCN|EGAT)', re.I)
DOCRE = re.compile(r'^(?:108|109|114|408|411|501|502|208)-\d')
seen = {}
STRINGS = {}
SER = ['AMPSEAL 16', 'AMPSEAL', 'Circular DIN', 'LEAVYSEAL', 'Superseal 1.0', 'STRIKE', 'HDSCS', 'DTHD', 'DTMH', 'DTCE', 'DTM', 'DTP', 'DTF', 'DTV', 'DT', 'DRB', 'DRC', 'HD10', 'HD30', 'HDP20', 'HDB', 'AEC', 'MCP']
def series(ctx, hdr):
    m = re.search(r'(?:Plug|Recept\.?|Receptacle|Header|Lock|Backshell|Cover|Cap|Seal|Wire seal|Boot|Tool|Housing|housing|Fixing slide|Cavity plug|Sealing plug|Wedge|Wedgelock|Pin|Socket|Tab|Mounting [a-z]+|Nut|Clip|Adapter|Strain relief|Dust cover)[^,]*, ([A-Za-z0-9 ./]+?)[,)]', ctx)
    if m:
        for sname in SER:
            if m.group(1).strip().startswith(sname): return sname
    for sname in SER:
        if sname in hdr: return sname
    return hdr[:28]
for doc in ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10', 'D11', 'D12', 'D13']:
    for i, pgt in enumerate(P[doc]):
        L = pgt.split('\n'); nz = [x.strip() for x in L if x.strip()]
        hdr = (nz[1] if doc == 'D9' and len(nz) > 1 else nz[0] if nz else '')[:50]
        for j, l in enumerate(L):
            toks = [m.group() for m in TOK.finditer(l) if not BAD.match(m.group())]
            for t in toks:
                STRINGS.setdefault((doc, t), i + 1)
            if doc not in ('D3', 'D4', 'D9'): continue
            ctx = ' '.join(l.split())
            # D3 explicit pairings: connector row -> wedge/TPA column; tooling row -> tool
            if doc == 'D3' and 17 <= i + 1 <= 98 and len(toks) >= 2 and re.search(r'(Plug|Recept)', ctx):
                h, w = toks[-2], toks[-1]
                if re.match(r'^W', w) and not DOCRE.match(norm(h)): KB.setdefault('xr', []).append([norm(h), norm(w), 'LK', 'TABLE', 'Wedgelock/TPA column of connector selector', [ev('D3', i + 1, 'connector row', ctx[:90])]])
            if doc == 'D3' and 142 <= i + 1 <= 148 and len(toks) >= 2 and 'Tool' in ctx:
                for c in toks[:-1]:
                    KB.setdefault('xr', []).append([norm(c), norm(toks[-1]), 'TB', 'TABLE', 'Crimp tooling table of connector selector', [ev('D3', i + 1, 'tooling row', ctx[:90])]])
            for t in toks:
                n = norm(t)
                if DOCRE.match(n) or n in PARTS: continue
                key = (n, doc)
                if key in seen: continue
                c2 = ctx if len(ctx) >= len(t) + 12 else ' '.join(' '.join(L[max(0, j - 1):j + 2]).split())
                seen[key] = 1
                KB['inv'].append([n, doc, i + 1, c2[:100], series(c2, hdr)])
for x in KB.pop('xr', []):
    rel(x[0], x[1], x[2], x[3], x[4], *x[5])
KB['_strings'] = len(STRINGS)
# audit: classify every PN-like string
refs = {norm(r[0]) for r in KB['ref']}
uncls = {norm(u[0]) for u in KB['un']}
invset = {x[0] for x in KB['inv']}
def classified(n):
    if n in PARTS or n in refs or n in uncls or n in invset or DOCRE.match(n): return True
    if any(n == p.get('k', {}).get('base_of') for p in ()): return True
    return False
bases = {re.sub(r'^\d-', '', k).rsplit('-', 1)[0] for k in PARTS} | {k for k in PARTS}
miss = sorted({(d, t) for (d, t) in STRINGS if not classified(norm(t)) and norm(t) not in bases and re.sub(r'^\d-', '', norm(t)).rsplit('-', 1)[0] not in bases})
KB['_audit'] = dict(strings=len(STRINGS), unclassified=len(miss))
for d, t in miss:
    KB['un'].append([t, [ev(d, STRINGS[(d, t)], 'text')], 'Found in curated doc text; not a catalogued part row (dimension, code, index page or base number)'])

KB['log'].append(["2026-12-08", "D1-D9", "Initial build: 595 curated parts, 876 relationships, 26 rules, 13 application rules, 5285 inventory rows, 86 conflicts"])
KB['log'].append(["2026-12-09", "D11 catalogue 03-2026, D12 1563110 G2, D13 1563111 G2", "ADD PDF: new housings (A (3)2 tabs, violet/red, MCON 1.2 4p, MINI full PNs, E 8p tabs, E 13p), current splitter, potential distributor, 30 PCB headers with stated counterparts, MCON 1.2 contacts/die sets/applicators/plugs/extraction tool, 2287497-2 catalogue data, covers group D stated for tab AND receptacle. Conflicts: 2.8 current 30 vs 40 A (pending OK), 13p contact layout, gray 8p flanged PN typo."])
KB['log'].append(["2026-12-09", "D10 1564518 J4", f"ADD PDF: 16 new attributes x 4 codes, counterpart 1564514 (note 9), covers 1563110/1563111 (note 13), seal 2287497-1 limit, slide table incl. 3.5 mm, both-direction slide, panel cut-outs. Fixes: D6 p30 table relabelled as axial-seal support walls (was wrongly 'panel cut-out', A tol +0.2); 140 °C seal rule limited to receptacles; new rules TAB16-WIRE, TAB16-T. Totals now {len(PARTS)} parts, {len(KB['r'])} relationships, {len(KB['ap'])} application rules. No document conflicts."])
json.dump(KB, open(os.path.join(ROOT, 'data', 'te-kb.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print('parts', len(PARTS), Counter(p['r'] for p in PARTS.values()))
print('rels', len(KB['r']), Counter(r[2] for r in KB['r']))
print('rules', len(KB['ru']), 'ap', len(KB['ap']), 'pr', len(KB['pr']), 'cf', len(KB['cf']), 'inv', len(KB['inv']), 'un', len(KB['un']), 'audit', KB['_audit'])
print('size KB', os.path.getsize(os.path.join(ROOT, 'data', 'te-kb.json')) // 1024)
