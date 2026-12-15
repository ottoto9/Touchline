#!/usr/bin/env python3
"""One-shot merge of the 4.0 data packs into the 3.5 index.html.

What it does (run once, from the repo root, on the 3.5 index.html):
  1. Inlines the eight league data files (data/newleagues, data/seconddiv) in a
     <script> placed before the team-data script. The *_CLUBS arrays are dropped
     because the team script builds CLUBS from the RAW rows.
  2. Adds the eight RAW entries to the team script (league indexes 6-13) and lets
     a league carry its own prestige array (second divisions have 18-24 clubs).
  3. Appends the eight roster arrays to ROSTERS in the same order.
  4. Writes real Capology wages (data/wages/wage_overrides.json) into the wage
     field of every matched roster entry, in every league that has figures.

Usage: python3 tools/merge_data_40.py index.html
"""
import json, re, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
html = open(SRC, encoding='utf-8').read()
if 'TOUCHLINE 4.0 DATA' in html:
    sys.exit('already merged')

PACKS = [  # (file, prefix, RAW key, prestige array or None)
    ('data/newleagues/portugal_clubs.js', 'PORTUGAL', 'portugal', None),
    ('data/newleagues/eredivisie_clubs.js', 'EREDIVISIE', 'netherlands', None),
    ('data/newleagues/belgium_clubs.js', 'BELGIUM', 'belgium', None),
    ('data/seconddiv/championship_clubs.js', 'CHAMP', 'england2', 'CHAMP_PRES'),
    ('data/seconddiv/segunda_clubs.js', 'SEGUNDA', 'spain2', 'SEGUNDA_PRES'),
    ('data/seconddiv/bundesliga2_clubs.js', 'BUND2', 'germany2', 'BUND2_PRES'),
    ('data/seconddiv/ligue2_clubs.js', 'LIGUE2', 'france2', 'LIGUE2_PRES'),
    ('data/seconddiv/serieb_clubs.js', 'SERIEB', 'italy2', 'SERIEB_PRES'),
]

wages = json.load(open('data/wages/wage_overrides.json', encoding='utf-8'))
wages.pop('_meta', None)
by_club = {}
for lg, clubs in wages.items():
    for club, players in clubs.items():
        by_club[(lg, club)] = {n: v['wage'] for n, v in players.items() if v.get('wage') is not None}

stats = {'matched': 0, 'changed': 0}

def fmt_w(w):
    return ('%.1f' % w).rstrip('0').rstrip('.') if w < 100 else '%.1f' % w

def apply_wages(roster, lg, club):
    table = by_club.get((lg, club))
    if not table:
        return roster
    out = []
    for e in roster.split(';'):
        f = e.split('|')
        if len(f) == 9 and f[0] in table:
            stats['matched'] += 1
            nw = '%.1f' % table[f[0]]
            if f[8] != nw:
                stats['changed'] += 1
            f[8] = nw
        out.append('|'.join(f))
    return ';'.join(out)

def rows_of(block):
    return re.findall(r"'([^'|]+)\|[A-Z0-9]{2,4}\|#", block)

def rewrite_strings(text, start_pat, clubs_with_lg):
    """Rewrite the double-quoted roster strings of the array that starts at start_pat."""
    m = re.search(start_pat, text)
    s = m.end()
    e = text.index('];', s)
    body = text[s:e]
    lits = list(re.finditer(r'"((?:[^"\\]|\\.)*)"', body))
    assert len(lits) == len(clubs_with_lg), (start_pat, len(lits), len(clubs_with_lg))
    parts, last = [], 0
    for lit, (lg, club) in zip(lits, clubs_with_lg):
        parts.append(body[last:lit.start(1)])
        parts.append(apply_wages(lit.group(1), lg, club))
        last = lit.end(1)
    parts.append(body[last:])
    return text[:s] + ''.join(parts) + text[e:]

# ---- clubs of the existing six leagues, in CLUBS order ----
base = []
for key, lg in [('spain', 'La Liga'), ('england', 'Premier League'), ('germany', 'Bundesliga'),
                ('france', 'Ligue 1'), ('usa', 'MLS')]:
    m = re.search(r"\n    %s: \{ n: '[^']*', lg: '[^']*'.*?\] \}" % key, html, re.S)
    base += [(lg, n) for n in rows_of(m.group(0))]
m = re.search(r"const SERIEA_RAW = \{.*?\] \} \};", html, re.S)
seriea = [('Serie A', n) for n in rows_of(m.group(0))]
assert len(base) == 96 and len(seriea) == 20, (len(base), len(seriea))

html = rewrite_strings(html, r'const ROSTERS=\[', base)
html = rewrite_strings(html, r'const SERIEA_ROSTERS = \[', seriea)

# ---- data packs ----
blocks = []
for path, pfx, key, pres in PACKS:
    t = open(path, encoding='utf-8').read()
    lg = re.search(r"lg: '([^']*)'", t).group(1)
    clubs = [(lg, n) for n in rows_of(re.search(r"const %s_RAW = \{.*?\] \} \};" % pfx, t, re.S).group(0))]
    t = rewrite_strings(t, r'const %s_ROSTERS = \[' % pfx, clubs)
    t = re.sub(r"\nconst %s_CLUBS = \[.*?\n\];" % pfx, '', t, flags=re.S)
    blocks.append(t.strip())
    print(f'{pfx:10} {lg:20} {len(clubs)} clubs')

data_script = ('<script>/* ===== TOUCHLINE 4.0 DATA: new leagues and second divisions (see the README files under data/) ===== */\n'
               + '\n'.join(blocks) + '\n</script>\n')
anchor = '<script>/* Touchline — real club data'
assert html.count(anchor) == 1
html = html.replace(anchor, data_script + anchor)

raw_add = 'RAW.italy=SERIEA_RAW.italy;\n' + ''.join(
    f"  RAW.{key}=Object.assign({{}},{pfx}_RAW.{key}{',{pres:'+pres+'}' if pres else ''});\n"
    for _, pfx, key, pres in PACKS)
assert html.count('RAW.italy=SERIEA_RAW.italy;') == 1
html = html.replace('RAW.italy=SERIEA_RAW.italy;', raw_add.rstrip('\n'))

old = "const LG = Object.keys(RAW).map(k => ({ key: k, n: RAW[k].n, lg: RAW[k].lg, mod: RAW[k].mod }));"
assert html.count(old) == 1
html = html.replace(old, "const LG = Object.keys(RAW).map(k => ({ key: k, n: RAW[k].n, lg: RAW[k].lg, mod: RAW[k].mod, tier: /2$/.test(k) ? 2 : 1 }));")
old = "return { name, short, c1, c2, c3: c3 || null, pat: pat || 'plain', lg: li, pres: PRES[i] };"
assert html.count(old) == 1
html = html.replace(old, "return { name, short, c1, c2, c3: c3 || null, pat: pat || 'plain', lg: li, pres: (RAW[k].pres || PRES)[i] };")

old = 'ROSTERS.push(...SERIEA_ROSTERS);'
assert html.count(old) == 1
html = html.replace(old, old + '\nROSTERS.push(' + ','.join(f'...{p}_ROSTERS' for _, p, _, _ in PACKS) + ');')

open(SRC, 'w', encoding='utf-8').write(html)
print('wages: %(matched)d roster entries matched, %(changed)d changed' % stats)
