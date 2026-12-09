# Curated HDSCS facts, hand-transcribed from the uploaded TE documents.
# Every row keeps its source page so build_kb.py can attach evidence.
# Page numbers = PDF page index.

DOCS = {
 "D1": dict(no="ict-hdscs-cat-a4-1-1773971-7-en", t="Heavy Duty Sealed Connector Series (catalogue)", rev="06-2021", date="2021-06", type="catalogue", pg=32, f="ENG_CS_ict-hdscs-cat-a4-1-1773971-7-en_A.pdf", rank=3),
 "D2": dict(no="1-1773971-7", t="HDSCS Connector Series (catalogue)", rev="02/19 Original", date="2019-02", type="catalogue", pg=32, f="ENG_DS_1-1773971-7_A.pdf", rank=3),
 "D3": dict(no="TS-ICT-CONSEL", t="ICT Connector Selector (multi-series)", rev="06/16 Original", date="2016-06", type="catalogue", pg=164, f="ENG_DS_1-1773962-8_A.pdf", rank=3),
 "D4": dict(no="TS-ICT-T&CCAT", t="ICT Terminals and Connectors catalogue (multi-series)", rev="08/15 Original", date="2015-08", type="catalogue", pg=256, f="ENG_DS_1-1773950-7_A.pdf", rank=3),
 "D5": dict(no="1564514", t="Customer drawing 10pos AMP MCP 2.8/1.5K receptacle housing assy, group D", rev="J5", date="2022-03-16", type="customer_drawing", pg=1, f="ENG_CD_1564514_J5.pdf", rank=2),
 "D6": dict(no="114-18756", t="Application spec HDSCS 2-18 pos for AMP MCP", rev="F1", date="2021-12-02", type="application_spec", pg=41, f="ENG_SS_114-18756_F1.pdf", rank=2),
 "D7": dict(no="108-94020", t="Product spec HDSCS 2-18 pos for AMP MCP", rev="E2", date="2023-10-26", type="product_spec", pg=24, f="ENG_SS_108-94020_E2.pdf", rank=1),
 "D8": dict(no="1563709", t="Product group drawing HDSCS (groups MINI, A-E)", rev="C15", date="2024-06-21", type="group_drawing", pg=3, f="ENG_CD_1563709_C15.pdf", rank=2),
 "D10": dict(no="1564518", t="Customer drawing 10pos tab housing assy with flange, TAB 2.8x0.8/1.6x0.6, group D", rev="J4", date="2022-03-21", type="customer_drawing", pg=1, f="ENG_CD_1564518_J4.pdf", rank=2),
 "D11": dict(no="ict-hdscs-cat-a4-en (1-1773971-7)", t="Heavy Duty Sealed Connector Series catalogue (adds MCON 1.2, MINI, PCB headers, current splitter, potential distributors)", rev="03-2026", date="2026-03", type="catalogue", pg=38, f="ict-hdscs-cat-a4-en.pdf", rank=3),
 "D12": dict(no="1563110", t="Customer drawing cover 90° HDSCS group D", rev="G2", date="2017-11-28", type="customer_drawing", pg=1, f="ENG_CD_1563110_G2.pdf", rank=2),
 "D13": dict(no="1563111", t="Customer drawing cover 180° HDSCS group D", rev="G2", date="2016-08-11", type="customer_drawing", pg=1, f="ENG_CD_1563111_G2.pdf", rank=2),
 "D9": dict(no="1307998-3", t="AMP MCP Interconnection System catalogue (automotive, multi-series)", rev="Revised 7-2011", date="2011-07", type="catalogue", pg=188, f="1307998-3-amp-mcp-interconnection-system.pdf", rank=3),
}

COL = {"Black": "1", "Gray": "2", "Green": "3", "Blue": "4"}
KEY = {"Black": "A", "Gray": "B", "Green": "C", "Blue": "D"}

# housing rows: group, D1 page, positions label, positions, contacts, rec base, flanged base, flangeless base, missing {color:[rec?,fl?,nf?]}, D3 page, D4 page, D8 sheet
# a base of None = '*' in D1 (other configs on request)
HROWS = [
 ("A", 8, "2", 2, "(2x) 2.8", "1418483-1", "1703841-1", "1703839-1", {}, 23, 51, 1),
 ("A", 8, "(3) 2", 2, "(2x) 1.5K, (1x) blank", "1418448-2", None, None, {}, 23, 51, 1),
 ("A", 8, "3", 3, "(3x) 1.5K", "1418448-1", "1703843-1", "1670730-1", {}, 27, 51, 1),
 ("B", 9, "4", 4, "(4x) 2.8", "1418390-1", "1703808-1", "1703818-1", {}, 31, 51, 1),
 ("B", 9, "6", 6, "(6x) 1.5K", "1418469-1", "1703820-1", "1703773-1", {}, 36, 51, 1),
 ("C", 10, "2", 2, "(2x) 6.3/4.8K", "1564542-1", "1564546-1", "1564544-1", {}, 23, 51, 1),
 ("C", 10, "6", 6, "(6x) 2.8", "1418437-1", None, None, {}, 36, 51, 1),
 ("C", 10, "7", 7, "(4x) 1.5K, (3x) 2.8", "1418480-1", "1670214-1", "1703648-1", {}, 37, 51, 1),
 ("C", 10, "8", 8, "(8x) 1.5K", "1418479-1", "1564416-1", "1564512-1", {}, 43, 52, 1),
 ("D", 11, "4", 4, "(2x) 1.5K, (2x) 6.3/4.8K", "2208157-1", None, None, {"Black": [1, 0, 0]}, None, None, 2),
 ("D", 11, "8", 8, "(8x) 2.8", "1670894-1", None, "1564522-1", {}, 43, 52, 2),
 ("D", 11, "10", 10, "(6x) 1.5K, (4x) 2.8", "1564514-1", "1564518-1", "1564516-1", {}, 48, 52, 2),
 ("D", 11, "12", 12, "(12x) 1.5K", "1703639-1", "1564520-1", "1564414-1", {}, 56, 52, 2),
 ("E", 12, "4", 4, "(4x) 6.3/4.8K", "1564330-1", "1564536-1", "1564534-1", {"Green": [0, 1, 0], "Blue": [0, 1, 0]}, 32, 51, 2),
 ("E", 12, "(8) 6", 6, "(4x) 2.8, (2x) 6.3/4.8K, (2x) blank", "2299782-2", None, None, {}, None, None, 2),
 ("E", 12, "8", 8, "(6x) 2.8, (2x) 6.3/4.8K", "2299782-1", None, None, {}, None, None, 2),
 ("E", 12, "12", 12, "(12x) 2.8", "1670901-1", None, None, {}, 57, 52, 2),
 ("E", 13, "15", 15, "(9x) 1.5K, (6x) 2.8", "1563878-1", "1564532-1", "1564530-1", {}, 62, 52, 2),
 ("E", 13, "16", 16, "(12x) 1.5K, (4x) 2.8", "1564337-1", "1564407-1", "1564528-1", {}, 64, 52, 2),
 ("E", 13, "18", 18, "(18x) 1.5K", "1563759-1", "1564526-1", "1564412-1", {}, 68, 52, 2),
]

# Group dimension table per D1 page: A..I (mm)
DIMS = {
 8: ["30.75-31.25", "18.5", "26.0", "47.05-48.1", "29.8", "37.5", "47.05-48.1", "19.0", "27.6"],
 9: ["31.3", "25.7", "30.2", "47.05-48.1", "39.8", "37.5", "47.05-48.1", "27.0", "27.6"],
 10: ["31.3", "25.7", "31.2", "47.05-50.6", "39.8", "42.5", "47.05-50.6", "27.0", "32.6"],
 11: ["31.3", "25.7", "39.2", "47.05-48.1", "39.8", "50.5", "47.05-48.1", "27.0", "40.6"],
 12: ["31.3", "25.7", "51.2", "50.6", "39.8", "62.5", "47.1", "27.0", "52.6"],
 13: ["31.3", "25.7", "51.2", "47.1-48.1", "39.8", "62.5", "47.1-48.1", "27.0", "52.6"],
}

# Product group drawing D8: extra / differing housings (not in D1 tables)
D8_EXTRA = [
 # pn, role, desc, group, positions, contacts text, sheet, location
 ("2382278", "H", "Receptacle housing, MINI group, 2 pos, AMP MCP 1.5K (basic PN)", "MINI", 2, "(2x) 1.5K", 1, "sheet 1, group MINI, receptacle row"),
 ("2382274", "H", "Tab housing without flange, MINI group, 2 pos, tab 1.6x0.6 (basic PN)", "MINI", 2, "(2x) 1.6x0.6 tab", 1, "sheet 1, group MINI, flangeless tab row"),
 ("2358263", "H", "Receptacle housing, group E, 13 pos, AMP MCP 1.5/2.8/6.3 mix (basic PN)", "E", 13, "1.5K/2.8/6.3 mix", 2, "sheet 2, group E, 13 pos receptacle"),
 ("2383510", "H", "Tab housing with flange, group E, 8 pos, tab 2.8x0.8 + 5.8x0.8 (basic PN)", "E", 8, "2.8x0.8 + 5.8x0.8 tabs", 2, "sheet 2, group E, 8 pos flanged tab row"),
 ("2383519", "H", "Tab housing without flange, group E, 8 pos, tab 2.8x0.8 + 5.8x0.8 (basic PN)", "E", 8, "2.8x0.8 + 5.8x0.8 tabs", 2, "sheet 2, group E, 8 pos flangeless tab row"),
]
D8_MATES = [  # rec base -> tab base (same column of group drawing), ht
 ("2382278", "2382274", "tabN", 1, "MINI 2 pos column"),
 ("2299782", "2383510", "tabF", 2, "group E 8 pos column"),
 ("2299782", "2383519", "tabN", 2, "group E 8 pos column"),
]
GROUP_IF = {"MINI": "208-18158", "A": "114-18743-1", "B": "114-18739-1", "C": "114-18740-1", "D": "114-18807-1", "E": "114-18799-1"}

# Accessories (D1) — backshells p16: group, desc, pn, D8 exit/NW
BACKSHELLS = [
 ("A", "Vertical adapter for NW 8.5 mm corrugated tubing", "1670365-1", "180", "NW 8.5"),
 ("A", "Right-angle adapter for NW 8.5 mm corrugated tubing", "1670150-1", "90", "NW 8.5"),
 ("B", "Right-angle adapter with universal clamp", "965576-1", "90", ""),
 ("B", "Vertical adapter with universal clamp", "965784-1", "180", ""),
 ("B", "Right-angle adapter for NW 7.5 mm corrugated tubing", "185793-1", "90", "NW 7.5"),
 ("B", "Right-angle adapter for NW 8.5 mm corrugated tubing", "965577-1", "90", "NW 8.5"),
 ("B", "Right-angle adapter for NW 10 mm corrugated tubing", "965783-1", "90", "NW 10"),
 ("B", "Vertical adapter for NW 7.5 mm corrugated tubing", "185792-1", "180", "NW 7.5"),
 ("B", "Vertical adapter for NW 8.5 mm corrugated tubing", "965785-1", "180", "NW 8.5"),
 ("B", "Vertical adapter for NW 10 mm corrugated tubing", "965786-1", "180", "NW 10"),
 ("B", "Right-angle adapter 4/7 position for hose", "1534789-1", "90", "hose"),
 ("B", "Vertical adapter 4/7 position for hose", "1534791-1", "180", "hose"),
 ("B", "Vertical adapter 4/7 position for jacketed cable 5.2-6.5 mm", "1418916-1", "180", "cable 5.2-6.5"),
 ("B", "Vertical adapter 4/7 position for jacketed cable 6.0-9.5 mm", "1418917-1", "180", "cable 6.0-9.5"),
 ("B", "Right-angle adapter 4/7 position for jacketed cable 5.2-6.5 mm", "1418918-1", "90", "cable 5.2-6.5"),
 ("B", "Right-angle adapter 4/7 position for jacketed cable 6.0-9.5 mm", "1418919-1", "90", "cable 6.0-9.5"),
 ("C", "Vertical adapter for NW 13 mm corrugated tubing", "1670364-1", "180", "NW 13"),
 ("C", "Right-angle adapter for NW 13 mm corrugated tubing", "1670057-1", "90", "NW 13"),
 ("D", "Vertical adapter for NW 13 mm corrugated tubing", "1563111-1", "180", "NW 13"),
 ("D", "Right-angle adapter for NW 13 mm corrugated tubing", "1563110-1", "90", "NW 13"),
 ("E", "Vertical adapter for NW 17 mm corrugated tubing and hose", "1670866-1", "180", "NW 17"),
 ("E", "Right-angle adapter for NW 17 mm corrugated tubing and hose", "1670865-1", "90", "NW 17"),
]
D8_COVERS_MINI = [("MINI", "Cover 90 deg, NW 8.5 corrugated tube", "2409554-1", "90", "NW 8.5"),
                  ("MINI", "Cover 180 deg, NW 8.5 corrugated tube", "2409553-1", "180", "NW 8.5")]

SLIDES = [  # group, color, thickness, pn, D1 p17 (D2 lacks the -8 rows)
 ("A", "Red", "2.50", "1703838-2"), ("A", "Yellow", "3.00", "1703838-1"), ("A", "Gray", "3.50", "1703838-6"),
 ("B", "Red", "2.50", "1703810-2"), ("B", "Yellow", "3.00", "1703810-1"), ("B", "Gray", "3.50", "1703810-6"),
 ("C", "Gray", "1.50", "1670720-5"), ("C", "Green", "1.60", "1670720-8"), ("C", "Red", "2.50", "1670720-2"), ("C", "Yellow", "3.00", "1670720-1"), ("C", "Gray", "3.50", "1670720-6"),
 ("D", "Natural", "1.00", "1564562-4"), ("D", "Orange", "1.20", "2317070-1"), ("D", "Gray", "1.50", "1564562-5"), ("D", "Red", "2.50", "1564562-2"), ("D", "Yellow", "3.00", "1564562-1"), ("D", "Gray", "3.50", "1564562-6"),
 ("E", "Orange", "1.20", "2316939-1"), ("E", "Gray", "1.50", "1564411-5"), ("E", "Green", "1.60", "1564411-8"), ("E", "Violett", "2.00", "1564411-7"), ("E", "Red", "2.50", "1564411-2"), ("E", "Yellow", "3.00", "1564411-1"), ("E", "Gray", "3.50", "1564411-6"),
]
D8_SLIDE_RESTRICTED = [("C", "2208002", "4mm sheetmetal"), ("D", "2317070", "1.2mm sheet metal"), ("E", "2316939", "1.2mm sheet metal"), ("E", "2208003", "4mm sheet metal")]

CAPS = [("A", "rec", "2112299-1"), ("A", "tab", "2112289-1"), ("B", "rec", "2112300-1"), ("B", "tab", "2112291-1"),
        ("C", "rec", "2112301-1"), ("C", "tab", "2112293-1"), ("D", "rec", "2112302-1"), ("D", "tab", "2112295-1"),
        ("E", "rec", "2112303-1"), ("E", "tab", "2112297-1")]

# Contacts D1: size, type, strip, loose, wire, ins, codes, page
CONTACTS = [
 ("1.5K", "rec", "1564324", "1564325", "0.2-0.35", "1.1-1.4", ["-1", "-2", "-3"], 20),
 ("1.5K", "rec", "1241380", "1241381", "0.5-1.0", "1.4-2.1", ["-1", "-2", "-3", "1-x-2*"], 20),
 ("1.5K", "rec", "1418884", "1418885", ">1.0-1.5", "1.9-2.4", ["-1", "-3"], 20),
 ("1.5K", "tab", "969028", "969029", "0.2-0.5", "1.15-1.6", ["-2", "-3", "-5"], 20),
 ("1.5K", "tab", "963902", "963903", "0.2-0.5", "1.15-1.6", ["-1", "-2", "-3"], 20),
 ("1.5K", "tab", "2141884", "2141885", "0.35", "1.15-1.6", ["-2", "-3", "-5", "2-x-2*"], 20),
 ("1.5K", "tab", "963904", "963905", "0.5-1.0", "1.4-2.1", ["-1", "-2", "-3"], 20),
 ("1.5K", "tab", "964269", "964270", "0.5-1.0", "1.4-2.1", ["-2", "-3", "-5", "2-x-2*"], 20),
 ("1.5K", "tab", "1703278", "1703279", "1.5", "1.95-2.4", ["-2", "-5"], 20),
 ("2.8", "rec", "2141859", None, "0.2-0.5", "1.2-1.4", ["1-x-1", "1-x-2", "1-x-3"], 22),
 ("2.8", "rec", "968855", "968875", "0.5-1.0", "1.4-2.1", ["1-x-1", "1-x-2", "1-x-3"], 22),
 ("2.8", "rec", "968857", "968876", "1.5-2.5", "2.2-3.0", ["1-x-1", "1-x-2*", "1-x-3", "2-x-3"], 22),
 ("2.8", "rec", "1719506", None, "12 AWG", "3.0-3.8", ["1-x-1", "1-x-3"], 22),
 ("2.8", "tab", "965982", "965983", "0.2-0.5", "max 2.1", ["1-x-1", "1-x-3"], 22),
 ("2.8", "tab", "962915", "963748", "0.5-1.0", "max 2.1", ["1-x-1", "1-x-2", "1-x-3", "2-x-1", "2-x-2", "2-x-3", "6-x-6*"], 22),
 ("2.8", "tab", "962916", "963749", ">1.0-2.5", "max 3.0", ["1-x-1", "1-x-2", "1-x-3", "2-x-1", "2-x-2", "2-x-3"], 22),
 ("2.8", "tab", "968947", "968966", ">2.5-4.0", "max 3.7", ["1-x-1", "1-x-2", "2-x-1", "2-x-2", "3-x-1"], 22),
 ("2.8", "tab", "1719504", "1719503", "12 AWG", "max 3.0", ["1-x-1", "1-x-2"], 22),
 ("6.3/4.8K", "rec", "1241410", "1241411", "0.35-0.5", "1.2-2.3", ["-1", "-3*", "5-x-1*", "5-x-3*"], 24),
 ("6.3/4.8K", "rec", "1241412", "1241413", "0.5-1.0", "1.4-2.7", ["-1", "-3"], 24),
 ("6.3/4.8K", "rec", "1241414", "1241415", ">1.0-2.5", "2.2-3.7", ["-1", "-3"], 24),
 ("6.3/4.8K", "rec", "1241416", "1241417", ">2.5-4.0", "3.4-4.5", ["-1", "-3"], 24),
 ("6.3/4.8K", "rec", "1241418", "1241419", "4.0-6.0", "3.4-4.3", ["-4", "1-x-3", "2-x-3*"], 24),
 ("6.3/4.8K", "tab", "962917", "963742", "0.5-1.0", "1.4-2.1", ["1-x-1", "1-x-2", "2-x-1"], 24),
 ("6.3/4.8K", "tab", "962918", "963743", ">1.0-2.5", "2.2-3.0", ["1-x-1", "1-x-2", "2-x-1", "2-x-2"], 24),
 ("6.3/4.8K", "tab", "962919", "963744", "4.0", "2.7-3.7", ["1-x-1", "1-x-2", "2-x-2"], 24),
 ("6.3/4.8K", "tab", "2112966", "2112965", "6.0, 10 AWG", "4.0-4.3", ["2-x-2"], 24),
]
D2_ONLY_CONTACT = ("2.8", "rec", "968859", "968877", "4.0", "3.4-3.7", ["1-x-1", "1-x-3", "2-x-3"], 22)
D4_ONLY_CONTACT = ("2.8", "rec", "968882", "968896", "0.35", "1.2-1.4", ["1-x-1", "1-x-3"], 57)

# finish code tables D1 (material, plating); None = '*' (not defined)
FIN_D1 = {
 ("1.5K", "rec"): {"-1": ("CuNiSi", "Pre-Tin"), "-2": ("CuNiSi", "Select Gold"), "-3": ("CuNiSi", "Select Silver"), "-5": None, "1-x-2": ("CuNiSi", "1.27um Select Gold"), "2-x-2": None},
 ("1.5K", "tab"): {"-2": ("CuSn4", "Pre-Tin"), "-3": ("CuFe2", "Pre-Tin"), "-5": ("CuSn4", "Select Gold"), "1-x-1": ("CuSn4", "Select Silver"), "1-x-2": ("CuFe2", "Select Silver"), "1-x-3": ("CuFe2", "Select Silver")},
 ("2.8", "rec"): {"1-x-1": ("CuNiSi", "Pre-Tin"), "1-x-2": ("CuNiSi", "Select Gold"), "1-x-3": ("CuNiSi", "Select Silver"), "2-x-1": None, "2-x-2": None, "2-x-3": ("CuNiSi", "Select Silver"), "3-x-1": None, "6-x-6": None},
 ("2.8", "tab"): {"1-x-1": ("CuSn4", "Pre-Tin"), "1-x-2": ("CuSn4", "Select Silver"), "1-x-3": ("CuSn4", "Select Gold"), "2-x-1": ("CuFe", "Pre-Tin"), "2-x-2": ("CuFe", "Select Silver"), "2-x-3": ("CuFe", "Select Gold"), "3-x-1": ("CuSn 0.20", "Pre-Tin"), "6-x-6": ("CuSn4", "Select Gold")},
 ("6.3/4.8K", "rec"): {"-1": ("CuNiSi", "Pre-Tin"), "-3": ("CuNiSi", "Select Silver"), "-4": ("CuNiSi", "Pre-Tin"), "1-x-1": None, "1-x-2": None, "1-x-3": ("CuNiSi", "Select Silver"), "2-x-1": None, "2-x-2": None, "2-x-3": ("CuNiSi", "Select Silver"), "5-x-1": ("CuNiSi", "Pre-Tin"), "5-x-3": ("CuNiSi", "Select Silver")},
 ("6.3/4.8K", "tab"): {"-1": None, "-3": None, "-4": None, "1-x-1": ("CuSn4", "Pre-Tin"), "1-x-2": ("CuSn4", "Select Silver"), "1-x-3": None, "2-x-1": ("CuFe2", "Pre-Tin"), "2-x-2": ("CuFe2", "Select Silver"), "2-x-3": None, "5-x-1": None, "5-x-3": None},
}
FIN_D1_PAGE = {"1.5K": 20, "2.8": 22, "6.3/4.8K": 24}
# D4 code tables (p56 tab, p57 rec)
FIN_D4 = {
 "tab": {"-2": ("CuFe2", "pre-tin"), "-3": ("CuSn4", "gold"), "-5": ("CuSn4", "selective silver"), "1-x-1": ("CuSn", "pre-tin"), "1-x-2": ("CuSn", "selective silver"), "1-x-3": ("CuSn", "selective gold"), "2-x-1": ("CuFe", "pre-tin"), "2-x-2": ("CuFe", "selective silver"), "2-x-3": ("CuFe", "selective gold")},
 "rec": {"-1": ("CuNiSi", "pre-tin"), "-2": ("CuNiSi", "selective gold"), "-3": ("CuNiSi", "selective silver"), "-4": ("CuNiSi", "tin-silver pre-plated"), "1-x-1": ("CuNiSi", "pre-tin"), "1-x-2": ("CuNiSi", "selective gold"), "1-x-3": ("CuNiSi", "selective silver")},
}
# D4 per-base contact rows (p56 tabs, p57 recs): base: (wire, ins, codes, page, strip qty)
D4_CONTACTS = {
 "969028": ("0.2-0.5", "1.2-1.6", ["-2", "-3"], 56, "4000"), "964269": ("0.5-1.0", "1.4-2.1", ["-2", "-3", "-5"], 56, "4000"),
 "1703278": ("1.5", "1.9-2.4", ["-2", "-5"], 56, "4000"), "965982": ("0.2-0.5", "max 2.1", ["1-x-1", "1-x-3"], 56, "3500"),
 "962915": ("0.5-1.0", "max 2.1", ["1-x-1", "1-x-2", "1-x-3", "2-x-1", "2-x-2", "2-x-3"], 56, "3500"),
 "962916": ("1.5-2.5", "max 3.0", ["1-x-1", "1-x-2", "1-x-3", "2-x-1", "2-x-2", "2-x-3"], 56, "3300"),
 "1719504": ("12 TXL", "max 3.2", ["1-x-1", "1-x-2"], 56, "3200"),
 "962917": ("0.5-1.0", "1.4-2.1", ["1-x-1", "1-x-2", "2-x-1", "2-x-2"], 56, "1500"),
 "962918": ("1.5-2.5", "2.2-3.0", ["1-x-1", "1-x-2", "2-x-1", "2-x-2"], 56, "1500"),
 "962919": (">2.5-4.0", "2.7-3.7", ["1-x-1", "1-x-2", "2-x-1", "2-x-2"], 56, "1500"),
 "1564324": ("0.22-0.35", "FLR 1.1-1.4", ["-1", "-2", "-3"], 57, "4500"),
 "1241380": ("0.5-1.0", "FLR 1.4-2.1", ["-1", "-2", "-3", "1-x-2*"], 57, "4500"),
 "1418884": (">1.0-1.5", "FLR 2.2-2.4", ["-1", "-3"], 57, "4500"),
 "968882": ("0.35", "FLR 1.2-1.4", ["1-x-1", "1-x-3"], 57, "4500"),
 "968855": ("0.5-1.0", "FLR 1.4-2.1", ["1-x-1", "1-x-2", "1-x-3"], 57, "3500"),
 "968857": (">1.0-2.5", "FLR 2.2-3.0", ["1-x-1", "1-x-3"], 57, "4000"),
 "1241410": ("0.35-0.5", "FLK 1.3-2.3 / FLR 1.2-1.6", ["-1", "-3"], 57, "1500"),
 "1241412": ("0.5-1.0", "FLK 2.0-2.7 / FLR 1.4-2.1", ["-1", "-3"], 57, "1500"),
 "1241414": (">1.0-2.5", "FLK 2.7-3.7 / FLR 2.2-3.0", ["-1", "-3"], 57, "1500"),
 "1241416": (">2.5-4.0", "FLK 4.1-4.5 / FLR 3.4-3.7", ["-1", "-3"], 57, "1500"),
 "1241418": ("4.0-6.0", "FLR 3.4-4.3", ["-4", "1-x-3", "2-x-3"], 57, "1500"),
}

SEALS = [  # size, ins, cavity, color, pn, page (D1)
 ("1.5K", "0.9-1.2", "3.6", "Green", "1718705-1", 21), ("1.5K", "0.9-1.2", "3.6", "Red", "1718705-2", 21),
 ("1.5K", "1.2-1.6", "3.6", "Red", "964971-1", 21), ("1.5K", "1.2-1.6", "3.6", "Blue", "1394133-1", 21),
 ("1.5K", "1.4-1.9", "3.6", "Green", "963530-1", 21), ("1.5K", "1.9-2.4", "3.6", "Yellow", "964972-1", 21),
 ("1.5K", "2.2-2.4", "3.6", "Orange", "2112323-1", 21), ("1.5K", "2.2-2.4", "3.6", "Green", "2287497-1", 21),
 ("2.8", "1.2-2.1", "5.6", "Light Blue", "828904-1", 23), ("2.8", "1.2-2.1", "5.6", "Light Blue", "828904-2", 23),
 ("2.8", "1.2-2.1", "5.6", "Light Blue", "828904-3", 23), ("2.8", "2.2-3.0", "5.6", "White", "828905-1", 23),
 ("6.3/4.8K", "1.4-2.0", "8.5", "Yellow", "2177018-1", 25), ("6.3/4.8K", "2.0-2.7", "8.5", "White", "1394511-1", 25),
 ("6.3/4.8K", "2.7-3.0", "8.5", "Red-Brown", "1823111-1", 25), ("6.3/4.8K", "3.4-3.7", "8.5", "Blue", "1394512-1", 25),
 ("6.3/4.8K", "4.0-4.5", "8.5", "Green", "1719043-1", 25),
]
# D3 p128 / D4 p58 seal values (ins, color) where they differ is computed in build
SEALS_D3 = {"1718705-1": ("0.9-1.2", "green"), "964971-1": ("1.2-1.6", "red"), "1394133-1": ("1.2-1.6", "blue"), "963530-1": ("1.4-1.9", "gray"),
            "964972-1": ("1.9-2.1", "yellow"), "2112323-1": ("1.9-2.4", "orange"), "828904-1": ("1.2-2.1", "blue"), "828904-2": ("1.2-2.1", "blue"),
            "828905-1": ("2.2-3.0", "white"), "2177018-1": ("1.4-2.0", "yellow"), "1394511-1": ("2.0-2.7", "white"), "1823111-1": ("2.7-2.9", "red brown"),
            "1394512-1": ("3.4-3.7", "blue"), "1719043-1": ("4.0-4.5", "green")}
PLUGS = [("1.5K", "3.6", "White", "963531-1", 21), ("1.5K", "3.6", "Natural", "1394132-1", 21),
         ("2.8", "5.4", "Natural", "828922-1", 23), ("2.8", "5.4", "Green", "828922-2", 23),
         ("6.3/4.8K", "8.5", "Transparent", "967652-1", 25)]

# Hand tool D1 p26: strip base -> (hand tool, die)
HAND = {"1564324": ("539635-1", "4-1579016-0"), "1241380": ("539635-1", "539950-2"), "1418884": ("539635-1", "5-1579001-3"),
        "969028": ("539635-1", "539663-2"), "963902": ("539635-1", "539651-2"), "2141884": ("539635-1", "539663-2"),
        "963904": ("539635-1", "539651-2"), "964269": ("539635-1", "539663-2"),
        "968855": ("539635-1", "539726-2"), "968857": ("539635-1", "539727-2"),
        "965982": ("539635-1", "539737-2"), "962915": ("539635-1", "539758-2"), "962916": ("539635-1", "539758-2"), "968947": ("539635-1", "539727-2"),
        "1241410": ("539635-1", "539955-2"), "1241412": ("539635-1", "539955-2"), "1241414": ("539635-1", "539956-2"), "1241416": ("539635-1", "539956-2"),
        "1241418": ("539635-1", "3-1579021-7"), "962917": ("539635-1", "539757-2"), "962918": ("539635-1", "539757-2"), "962919": ("539635-1", "539757-2")}
HAND_NONE = ["1703278", "2141859", "1719506", "1719504", "2112966"]
HAND_D4 = {"1703278": "539663-2", "964269": "539663-2", "969028": "539663-2", "1418884": "5-1579001-3", "1564324": "4-1579016-0",
           "962915": "539758-2", "962916": "539758-2", "965982": "539737-2", "968882": "539725-2",
           "962917": "539757-2", "962918": "539757-2", "962919": "539757-2", "1241410": "539955-2", "1241412": "539955-2",
           "1241416": "539956-2", "1241414": "539956-2", "1241418": "3-1579021-7"}
# Applicators D1 p27-28 (OCEAN 2.0, side feed): base -> [(type, pn)]
APP_D1 = {
 "1564324": [("Mechanical", "2151469-1"), ("Pneumatic", "2151469-2")], "1241380": [("Mechanical", "2151064-1"), ("Pneumatic", "2151064-2")],
 "1418884": [("Mechanical", "2151424-1"), ("Pneumatic", "2151424-2")], "969028": [("Mechanical", "2151056-1"), ("Pneumatic", "2151056-2")],
 "963902": [("Mechanical", "2151167-1"), ("Pneumatic", "2151167-2")], "2141884": [("Mechanical", "2151056-1"), ("Pneumatic", "2151056-2")],
 "963904": [("Mechanical", "2151170-1"), ("Pneumatic", "2151170-2")], "964269": [("Mechanical", "2151057-1"), ("Pneumatic", "2151057-2")],
 "1703278": [("Mechanical", "2151701-1"), ("Pneumatic", "2151701-2")],
 "968855": [("Mechanical", "2151227-1"), ("Pneumatic", "2151227-2")], "968857": [("Mechanical", "2151346-1"), ("Pneumatic", "2151346-2")],
 "1719506": [("Mechanical", "2836789-1"), ("Pneumatic", "2836789-2")], "965982": [("Mechanical", "2151840-1"), ("Pneumatic", "2151840-2")],
 "962915": [("Mechanical", "2151181-1"), ("Pneumatic", "2151181-2")], "962916": [("Mechanical", "2151260-1"), ("Pneumatic", "2151260-2")],
 "968947": [("Mechanical", "2151173-1"), ("Pneumatic", "2151173-2")], "1719504": [("Mechanical", "2836092-1"), ("Pneumatic", "2836092-2")],
 "1241410": [("Pneumatic", "2151695-2")], "1241412": [("Pneumatic", "2151234-2")], "1241414": [("Pneumatic", "2151177-2")],
 "1241416": [("Pneumatic", "2151151-2")], "1241418": [("Mechanical", "2151466-1"), ("Pneumatic", "2151466-2")],
 "962917": [("Pneumatic", "2266535-2")], "962918": [("Pneumatic", "2151783-2")], "962919": [("Pneumatic", "2151782-2")], "2112966": [("Pneumatic", "2151841-2")],
}
APP_D4 = {  # OCEAN end feed, p60-61
 "969028": "2151056", "964269": "2151935", "1703278": "2266180", "1418884": "2266179", "1564324": "2151469",
 "962915": "2151181", "962916": "2151260", "965982": "2151840", "968882": "2151559",
 "962917": "2266535", "962918": "2151783", "962919": "2151782", "1241410": "2151695", "1241412": "2151234",
 "1241416": "2151151", "1241414": "2266490", "1241418": "2151466",
}
# Insertion / extraction D1 p28: (size, type, tool kind, pn)
XTOOLS = [("1.5K", "rec", "TI", "5-1579018-6"), ("1.5K", "rec", "TX", "1-1579007-1"), ("1.5K", "tab", "TX", "539960-1"),
          ("2.8", "rec", "TI", "519609-1"), ("2.8", "rec", "TX", "1579007-1"), ("2.8", "tab", "TX", "1-1579007-6"),
          ("6.3/4.8K", "rec", "TI", "6-1579018-3"), ("6.3/4.8K", "rec", "TX", "1-1579007-3"), ("6.3/4.8K", "tab", "TX", "1-1579007-6")]
