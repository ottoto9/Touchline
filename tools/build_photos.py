#!/usr/bin/env python3
"""Build a freely licensed player-photo map for Touchline.

Reads squad names from index.html, looks the players up on Wikidata, keeps only
Wikimedia Commons files under CC0, public domain, CC BY or CC BY-SA, and writes
data/photos.js for the game to load.

A match needs the same name (or a Wikidata alias), a birth year within one year
of the game age, and a matching nationality. If several people still fit, the
current club must agree. Ambiguous rows are dropped: a missing photo is better
than the wrong person.

Usage (from the repo root):
  python3 tools/build_photos.py
"""
from __future__ import annotations

import hashlib
import json
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
OUT = ROOT / "data" / "photos.js"
REPORT = ROOT / "data" / "photos_report.json"
CACHE = ROOT / "tools" / ".photo_cache"
UA = "TouchlinePhotoBot/1.0 (https://github.com/Ottoto9/touchline; freely licensed portraits)"
SEASON_YEAR = 2026

# FIFA-style codes used in the squad lists -> Wikidata country / nation items.
NAT_QIDS = {
    "ALB": ["Q222"], "ALG": ["Q262"], "AND": ["Q228"], "ANG": ["Q916"], "ARG": ["Q414"],
    "ARM": ["Q399"], "AUS": ["Q408"], "AUT": ["Q40"], "BAN": ["Q902"], "BDI": ["Q967"],
    "BEL": ["Q31"], "BEN": ["Q962"], "BFA": ["Q965"], "BIH": ["Q225"], "BLR": ["Q184"],
    "BOL": ["Q750"], "BRA": ["Q155"], "BRB": ["Q244"], "BUL": ["Q219"], "CAN": ["Q16"],
    "CGO": ["Q971"], "CHI": ["Q298"], "CIV": ["Q1008"], "CMR": ["Q1009"], "COD": ["Q974"],
    "COL": ["Q739"], "COM": ["Q970"], "CPV": ["Q1011"], "CRC": ["Q800"], "CRO": ["Q224"],
    "CTA": ["Q929"], "CUR": ["Q25279"], "CYP": ["Q229"], "CZE": ["Q213"], "DEN": ["Q35"],
    "DOM": ["Q786"], "ECU": ["Q736"], "EGY": ["Q79"], "ENG": ["Q21", "Q145"], "EQG": ["Q983"],
    "ESP": ["Q29"], "EST": ["Q191"], "FAR": ["Q4628"], "FIN": ["Q33"], "FRA": ["Q142"],
    "GAB": ["Q1000"], "GAM": ["Q1005"], "GEO": ["Q230"], "GER": ["Q183"], "GHA": ["Q117"],
    "GNB": ["Q1007"], "GRE": ["Q41"], "GUA": ["Q774"], "GUI": ["Q1006"], "HAI": ["Q790"],
    "HON": ["Q783"], "HUN": ["Q28"], "IDN": ["Q252"], "IRL": ["Q27"], "IRN": ["Q794"],
    "IRQ": ["Q796"], "ISL": ["Q189"], "ISR": ["Q801"], "ITA": ["Q38"], "JAM": ["Q766"],
    "JOR": ["Q810"], "JPN": ["Q17"], "KEN": ["Q114"], "KOR": ["Q884"], "KSA": ["Q851"],
    "KVX": ["Q1246"], "LBY": ["Q1016"], "LCA": ["Q760"], "LEB": ["Q822"], "LTU": ["Q37"],
    "LUX": ["Q32"], "LVA": ["Q211"], "MAD": ["Q1019"], "MAR": ["Q1028"], "MDA": ["Q217"],
    "MEX": ["Q96"], "MKD": ["Q221"], "MLI": ["Q912"], "MLT": ["Q233"], "MNE": ["Q236"],
    "MOZ": ["Q1029"], "MTN": ["Q1025"], "NED": ["Q55", "Q29999"], "NGA": ["Q1033"], "NIG": ["Q1032"],
    "NIR": ["Q26", "Q145"], "NOR": ["Q20"], "NZL": ["Q664"], "PAN": ["Q804"], "PAR": ["Q733"],
    "PER": ["Q419"], "PHI": ["Q928"], "PLE": ["Q219060", "Q23792"], "POL": ["Q36"],
    "POR": ["Q45"], "QAT": ["Q846"], "ROU": ["Q218"], "RSA": ["Q258"], "RUS": ["Q159"],
    "SCO": ["Q22", "Q145"], "SEN": ["Q1041"], "SKN": ["Q763"], "SLE": ["Q1044"],
    "SLV": ["Q792"], "SRB": ["Q403"], "SUI": ["Q39"], "SUR": ["Q730"], "SVK": ["Q214"],
    "SVN": ["Q215"], "SWE": ["Q34"], "SYR": ["Q858"], "TAN": ["Q924"], "THA": ["Q869"],
    "TOG": ["Q945"], "TRI": ["Q754"], "TUN": ["Q948"], "TUR": ["Q43"], "UAE": ["Q878"],
    "UGA": ["Q1036"], "UKR": ["Q212"], "URU": ["Q77"], "USA": ["Q30"], "UZB": ["Q265"],
    "VEN": ["Q717"], "WAL": ["Q25", "Q145"], "ZAM": ["Q953"], "ZIM": ["Q954"],
}

FREE_LICENSE = re.compile(
    r"^(cc0|cc-zero|public domain|pd|pdm|pdm-owner|cc by(?:-sa)?(?:[ -]?\d(?:\.\d)?)?(?:[ -][a-z]{2})?)$",
    re.I,
)
BLOCKED_LICENSE = re.compile(r"\b(nc|nd|fair use|copyright|all rights reserved|gfdl)\b", re.I)
BAD_FILE = re.compile(
    r"(logo|crest|badge|flag|coat[_ ]of[_ ]arms|stadium|kit[_ ]|jersey|signature|icon|volleyball|basketball|tennis|rugby|hockey|cricket|handball)",
    re.I,
)


def http_json(url, data=None, headers=None, timeout=120, retries=6):
    hdrs = {"User-Agent": UA, "Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers=hdrs)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(min(32, 2 ** i))
                continue
            raise
        except Exception as e:
            last = e
            time.sleep(min(16, 1.5 ** i))
    raise last


def sparql(query):
    data = urllib.parse.urlencode({"query": query, "format": "json"}).encode()
    return http_json(
        "https://query.wikidata.org/sparql",
        data=data,
        headers={"Accept": "application/sparql-results+json", "Content-Type": "application/x-www-form-urlencoded"},
        timeout=180,
    )


def cache_get(name):
    p = CACHE / name
    if p.exists():
        return json.loads(p.read_text())
    return None


def cache_put(name, obj):
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / name).write_text(json.dumps(obj))


def fold(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower().replace("'", "").replace("’", "").replace(".", " ")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def esc_sparql(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def qid(uri):
    return uri.rsplit("/", 1)[-1] if uri else ""


def file_from_image(uri):
    if not uri:
        return ""
    path = urllib.parse.unquote(uri)
    name = path.rsplit("/", 1)[-1]
    if name.startswith("Special:FilePath/"):
        name = name.split("/", 1)[-1]
    return name.replace("_", " ")


def extract_world():
    html = INDEX.read_text(encoding="utf-8")
    # Same league order the game uses when it builds CLUBS and ROSTERS.
    blocks = [
        ("spain", "La Liga"), ("england", "Premier League"), ("germany", "Bundesliga"),
        ("france", "Ligue 1"), ("usa", "MLS"), ("italy", "Serie A"),
        ("portugal", "Liga Portugal"), ("netherlands", "Eredivisie"),
        ("belgium", "Belgian Pro League"), ("england2", "Championship"),
        ("spain2", "Segunda"), ("germany2", "2. Bundesliga"),
        ("france2", "Ligue 2"), ("italy2", "Serie B"),
    ]
    clubs = []
    for key, lg in blocks:
        m = re.search(rf"{key}:\s*\{{.*?rows:\s*\[(.*?)\]\s*\}}", html, re.S)
        if not m:
            raise SystemExit(f"missing RAW block {key}")
        rows = re.findall(r"'([^']+\|[A-Z0-9]{2,4}\|#[0-9A-Fa-f]{6}\|[^']*)'", m.group(1))
        if not rows:
            raise SystemExit(f"no clubs in {key}")
        for row in rows:
            parts = row.split("|")
            clubs.append({"name": parts[0], "short": parts[1], "lg": lg})
    roster_vars = [
        "ROSTERS", "SERIEA_ROSTERS", "PORTUGAL_ROSTERS", "EREDIVISIE_ROSTERS",
        "BELGIUM_ROSTERS", "CHAMP_ROSTERS", "SEGUNDA_ROSTERS", "BUND2_ROSTERS",
        "LIGUE2_ROSTERS", "SERIEB_ROSTERS",
    ]
    chunks = []
    for var in roster_vars:
        m = re.search(rf"(?:const |^|\n){var}\s*=\s*\[(.*?)\];", html, re.S)
        if not m:
            raise SystemExit(f"missing roster array {var}")
        chunks.extend(re.findall(r'"([^"]+\|[A-Z]{3}\|\d{1,2}\|[A-Z]{2,3}\|[^"]*)"', m.group(1)))
    if len(chunks) != len(clubs):
        raise SystemExit(f"club/roster mismatch: {len(clubs)} clubs, {len(chunks)} rosters")
    players = []
    for club, chunk in zip(clubs, chunks):
        for row in chunk.split(";"):
            f = row.split("|")
            if len(f) < 4:
                continue
            players.append({
                "n": f[0], "nat": f[1], "a": int(f[2]), "pos": f[3],
                "club": club["name"], "short": club["short"], "lg": club["lg"],
            })
    return players


def batched(seq, n):
    for i in range(0, len(seq), n):
        yield seq[i:i + n]


def _slim_rows(rows, label_key="itemLabel"):
    slim = []
    for b in rows:
        slim.append({
            "id": qid(b["item"]["value"]),
            "label": b.get(label_key, {}).get("value", "") or b.get("itemLabel", {}).get("value", ""),
            "dob": (b.get("dob") or {}).get("value", "")[:10],
            "image": file_from_image((b.get("image") or {}).get("value", "")),
            "nat": qid((b.get("nat") or {}).get("value", "")),
            "club": (b.get("clubLabel") or {}).get("value", ""),
        })
    return slim


def lookup_recovery(names):
    """Catch players whose English Wikidata label is missing or differs from the game name."""
    found = []
    langs = ["es", "pt", "fr", "de", "it", "nl", "ca"]
    for bi, batch in enumerate(batched(names, 60)):
        cache_name = f"wiki_{bi}_{hashlib.sha1('|'.join(batch).encode()).hexdigest()[:12]}.json"
        cached = cache_get(cache_name)
        if cached is None:
            vals = " ".join(f'"{esc_sparql(n)}"@en' for n in batch)
            q = f"""
            SELECT ?item ?wikiName ?dob ?image ?nat ?clubLabel WHERE {{
              VALUES ?wikiName {{ {vals} }}
              ?article schema:about ?item; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?wikiName.
              ?item wdt:P106 wd:Q937857.
              ?item wdt:P18 ?image.
              OPTIONAL {{ ?item wdt:P21 ?sex }}
              FILTER(!BOUND(?sex) || ?sex = wd:Q6581097)
              OPTIONAL {{ ?item wdt:P569 ?dob }}
              OPTIONAL {{ ?item wdt:P27 ?nat }}
              OPTIONAL {{
                ?item p:P54 ?st.
                ?st ps:P54 ?club.
                FILTER NOT EXISTS {{ ?st pq:P582 ?ended }}
              }}
              SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
            }}
            """
            print(f"  wiki batch {bi + 1}: {len(batch)} names", flush=True)
            cached = _slim_rows(sparql(q)["results"]["bindings"], "wikiName")
            cache_put(cache_name, cached)
            time.sleep(0.35)
        found.extend(cached)

    # Aliases and labels in the languages most squad names come from.
    for lang in langs:
        for bi, batch in enumerate(batched(names, 60)):
            cache_name = f"ml_{lang}_{bi}_{hashlib.sha1('|'.join(batch).encode()).hexdigest()[:12]}.json"
            cached = cache_get(cache_name)
            if cached is None:
                vals = " ".join(f'"{esc_sparql(n)}"@{lang}' for n in batch)
                q = f"""
                SELECT ?item ?itemLabel ?dob ?image ?nat ?clubLabel WHERE {{
                  VALUES ?itemLabel {{ {vals} }}
                  {{ ?item rdfs:label ?itemLabel. }} UNION {{ ?item skos:altLabel ?itemLabel. }}
                  ?item wdt:P106 wd:Q937857.
                  ?item wdt:P18 ?image.
                  OPTIONAL {{ ?item wdt:P21 ?sex }}
                  FILTER(!BOUND(?sex) || ?sex = wd:Q6581097)
                  OPTIONAL {{ ?item wdt:P569 ?dob }}
                  OPTIONAL {{ ?item wdt:P27 ?nat }}
                  OPTIONAL {{
                    ?item p:P54 ?st.
                    ?st ps:P54 ?club.
                    FILTER NOT EXISTS {{ ?st pq:P582 ?ended }}
                  }}
                  SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
                }}
                """
                print(f"  {lang} alias batch {bi + 1}: {len(batch)} names", flush=True)
                cached = _slim_rows(sparql(q)["results"]["bindings"])
                cache_put(cache_name, cached)
                time.sleep(0.3)
            found.extend(cached)
    return found


def lookup_names(names, mode):
    """mode is 'label' or 'alias'."""
    found = []
    tag = "label" if mode == "label" else "alias"
    for bi, batch in enumerate(batched(names, 80)):
        cache_name = f"{tag}_{bi}_{hashlib.sha1('|'.join(batch).encode()).hexdigest()[:12]}.json"
        cached = cache_get(cache_name)
        if cached is not None:
            found.extend(cached)
            continue
        vals = " ".join(f'"{esc_sparql(n)}"@en' for n in batch)
        if mode == "label":
            bind = f"VALUES ?itemLabel {{ {vals} }} ?item rdfs:label ?itemLabel."
        else:
            bind = f"VALUES ?alias {{ {vals} }} ?item skos:altLabel ?alias. BIND(?alias AS ?itemLabel)"
        q = f"""
        SELECT ?item ?itemLabel ?dob ?image ?nat ?clubLabel WHERE {{
          {bind}
          ?item wdt:P106 wd:Q937857.
          ?item wdt:P18 ?image.
          OPTIONAL {{ ?item wdt:P21 ?sex }}
          FILTER(!BOUND(?sex) || ?sex = wd:Q6581097)
          OPTIONAL {{ ?item wdt:P569 ?dob }}
          OPTIONAL {{ ?item wdt:P27 ?nat }}
          OPTIONAL {{
            ?item p:P54 ?st.
            ?st ps:P54 ?club.
            FILTER NOT EXISTS {{ ?st pq:P582 ?ended }}
          }}
          SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
        }}
        """
        print(f"  {tag} batch {bi + 1}: {len(batch)} names", flush=True)
        rows = sparql(q)["results"]["bindings"]
        slim = []
        for b in rows:
            slim.append({
                "id": qid(b["item"]["value"]),
                "label": b.get("itemLabel", {}).get("value", ""),
                "dob": (b.get("dob") or {}).get("value", "")[:10],
                "image": file_from_image((b.get("image") or {}).get("value", "")),
                "nat": qid((b.get("nat") or {}).get("value", "")),
                "club": (b.get("clubLabel") or {}).get("value", ""),
            })
        cache_put(cache_name, slim)
        found.extend(slim)
        time.sleep(0.4)
    return found


def group_people(rows):
    people = {}
    for r in rows:
        p = people.setdefault(r["id"], {
            "id": r["id"], "labels": set(), "dob": r["dob"], "images": set(),
            "nats": set(), "clubs": set(),
        })
        if r["label"]:
            p["labels"].add(r["label"])
        if r["dob"] and not p["dob"]:
            p["dob"] = r["dob"]
        if r["image"]:
            p["images"].add(r["image"])
        if r["nat"]:
            p["nats"].add(r["nat"])
        if r["club"] and not r["club"].startswith("Q"):
            p["clubs"].add(r["club"])
    return people


def year_of(dob):
    if not dob or len(dob) < 4 or not dob[:4].isdigit():
        return None
    return int(dob[:4])


def nat_ok(player, person):
    wanted = NAT_QIDS.get(player["nat"])
    if not wanted:
        return True
    if not person["nats"]:
        return False
    return any(q in person["nats"] for q in wanted)


def club_ok(player, person):
    if not person["clubs"]:
        return False
    pc = fold(player["club"])
    ps = fold(player["short"])
    for c in person["clubs"]:
        fc = fold(c)
        if not fc:
            continue
        if pc in fc or fc in pc or ps == fc:
            return True
        # Drop common prefixes so "FC Barcelona" matches "Barcelona".
        a = re.sub(r"^(fc|cf|afc|sc|ac|as|ssc|ud|cd|rcd|real|club)\s+", "", pc)
        b = re.sub(r"^(fc|cf|afc|sc|ac|as|ssc|ud|cd|rcd|real|club)\s+", "", fc)
        if a and b and (a in b or b in a):
            return True
    return False


def pick_image(person, player_name):
    images = [im for im in person["images"] if im and not BAD_FILE.search(im)]
    if not images:
        return ""
    tokens = [t for t in fold(player_name).split() if len(t) > 2]
    scored = []
    for im in images:
        fi = fold(im)
        score = sum(1 for t in tokens if t in fi)
        scored.append((score, -len(im), im))
    scored.sort(reverse=True)
    return scored[0][2]


def match_players(players, people):
    by_name = defaultdict(set)
    for pid, person in people.items():
        for lab in person["labels"]:
            by_name[fold(lab)].add(pid)
        # also index last-first? no
    matches = {}
    skipped = []
    for pl in players:
        key_name = fold(pl["n"])
        cands = [people[i] for i in by_name.get(key_name, ())]
        # Mononym or short name: also try last token only if the game name is one word.
        if not cands and " " not in key_name:
            for pid, person in people.items():
                for lab in person["labels"]:
                    toks = fold(lab).split()
                    if toks and toks[-1] == key_name:
                        cands.append(person)
                        break
        byear = SEASON_YEAR - pl["a"]
        fitted = []
        for person in cands:
            y = year_of(person["dob"])
            if y is None or abs(y - byear) > 1:
                continue
            if not nat_ok(pl, person):
                continue
            fitted.append(person)
        # Unique id
        uniq = {p["id"]: p for p in fitted}
        fitted = list(uniq.values())
        # Prefer an exact birth year. A one-year miss is accepted only when the
        # current club also agrees, so a same-name player of a nearby age cannot win.
        exact = [p for p in fitted if year_of(p["dob"]) == byear]
        if exact:
            fitted = exact
        elif " " not in pl["n"].strip():
            # A one-word name plus a one-year age miss is too easy to attach to the wrong person.
            fitted = [p for p in fitted if club_ok(pl, p)]
        if len(fitted) > 1:
            clubbed = [p for p in fitted if club_ok(pl, p)]
            if len(clubbed) == 1:
                fitted = clubbed
        if len(fitted) != 1:
            skipped.append({"n": pl["n"], "nat": pl["nat"], "a": pl["a"], "club": pl["club"], "why": "no unique match", "cands": len(fitted)})
            continue
        person = fitted[0]
        image = pick_image(person, pl["n"])
        if not image:
            skipped.append({"n": pl["n"], "why": "no usable image"})
            continue
        matches[pl["n"] + "|" + pl["nat"] + "|" + str(pl["a"])] = {
            "player": pl, "person": person, "file": image,
        }
    return matches, skipped


def strip_html(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = urllib.parse.unquote(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def license_ok(short, usage):
    text = (short or "").strip()
    blob = f"{short or ''} {usage or ''}"
    if BLOCKED_LICENSE.search(blob) and not re.search(r"public domain", blob, re.I):
        return False
    compact = re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()
    compact = compact.replace("creative commons", "cc").replace("attribution sharealike", "by sa")
    compact = compact.replace("attribution", "by").replace("share alike", "sa").replace("sharealike", "sa")
    compact = re.sub(r"\s+", " ", compact)
    if FREE_LICENSE.match(text.replace("_", " ")):
        return True
    if compact in {"cc0", "cc zero", "public domain", "pd", "cc by", "cc by sa"}:
        return True
    if re.match(r"^cc by( sa)?( \d( \d)?)?( [a-z]{2})?$", compact):
        return True
    if compact in {"pdm owner", "pdm", "public domain mark"}:
        return True
    if "public domain" in compact or compact.startswith("pd "):
        return True
    return False


def commons_info(files):
    info = {}
    files = list(files)
    for bi, batch in enumerate(batched(files, 40)):
        cache_name = f"commons_{bi}_{hashlib.sha1('|'.join(batch).encode()).hexdigest()[:12]}.json"
        cached = cache_get(cache_name)
        if cached is not None:
            info.update(cached)
            continue
        titles = "|".join("File:" + f for f in batch)
        q = urllib.parse.urlencode({
            "action": "query", "format": "json", "prop": "imageinfo",
            "iiprop": "extmetadata|url", "titles": titles, "redirects": 1,
        })
        print(f"  commons batch {bi + 1}: {len(batch)} files", flush=True)
        data = http_json("https://commons.wikimedia.org/w/api.php?" + q, timeout=90)
        pages = (data.get("query") or {}).get("pages") or {}
        got = {}
        for page in pages.values():
            title = page.get("title") or ""
            if not title.startswith("File:"):
                continue
            fname = title[5:]
            ii = (page.get("imageinfo") or [{}])[0]
            meta = ii.get("extmetadata") or {}
            def mv(k):
                return (meta.get(k) or {}).get("value") or ""
            rec = {
                "file": fname,
                "license": strip_html(mv("LicenseShortName") or mv("License")),
                "usage": strip_html(mv("UsageTerms")),
                "author": strip_html(mv("Artist") or mv("Credit") or mv("Attribution")),
                "page": ii.get("descriptionurl") or ("https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(fname.replace(" ", "_"))),
            }
            got[fname] = rec
            got[fname.replace("_", " ")] = rec
        cache_put(cache_name, got)
        info.update(got)
        time.sleep(0.3)
    return info


def main():
    players = extract_world()
    print(f"players {len(players)} clubs {len({p['club'] for p in players})}", flush=True)
    names = sorted({p["n"] for p in players})
    print(f"unique names {len(names)}", flush=True)
    rows = lookup_names(names, "label")
    people = group_people(rows)
    print(f"label hits {len(people)}", flush=True)

    matched_names = set()
    # provisional name coverage
    labels = set()
    for person in people.values():
        for lab in person["labels"]:
            labels.add(fold(lab))
    unmatched = [n for n in names if fold(n) not in labels]
    print(f"unmatched names after labels {len(unmatched)}", flush=True)
    if unmatched:
        rows2 = lookup_names(unmatched, "alias")
        people2 = group_people(rows2)
        for pid, person in people2.items():
            if pid in people:
                people[pid]["labels"] |= person["labels"]
                people[pid]["images"] |= person["images"]
                people[pid]["nats"] |= person["nats"]
                people[pid]["clubs"] |= person["clubs"]
                if not people[pid]["dob"]:
                    people[pid]["dob"] = person["dob"]
            else:
                people[pid] = person
        print(f"people after aliases {len(people)}", flush=True)

    labels = set()
    for person in people.values():
        for lab in person["labels"]:
            labels.add(fold(lab))
    still = [n for n in names if fold(n) not in labels]
    print(f"unmatched names before recovery {len(still)}", flush=True)
    if still:
        rows3 = lookup_recovery(still)
        people3 = group_people(rows3)
        for pid, person in people3.items():
            # Keep the game-facing name as a label so matching can see it.
            if pid in people:
                people[pid]["labels"] |= person["labels"]
                people[pid]["images"] |= person["images"]
                people[pid]["nats"] |= person["nats"]
                people[pid]["clubs"] |= person["clubs"]
                if not people[pid]["dob"]:
                    people[pid]["dob"] = person["dob"]
            else:
                people[pid] = person
        # Also attach the queried game names that recovered a unique person later via labels.
        print(f"people after recovery {len(people)}", flush=True)

    matches, skipped = match_players(players, people)
    # Game mononym "Alisson" is the Liverpool keeper. The bare Wikidata label
    # "Alisson" belongs to a different Brazilian player born a year later.
    for pl in players:
        key = pl["n"] + "|" + pl["nat"] + "|" + str(pl["a"])
        if key != "Alisson|BRA|34":
            continue
        matches[key] = {
            "player": pl,
            "person": {"id": "Q18237361"},
            "file": "Alisson Becker Brazil V Morocco 13 June 2026-117 (cropped).jpg",
        }
        skipped = [s for s in skipped if not (s.get("n") == "Alisson" and s.get("nat") == "BRA" and s.get("a") == 34)]
    # Two current players can share name, nationality and age. A photo keyed that way
    # would show the same face for both, so those keys are dropped.
    key_counts = {}
    for pl in players:
        k = pl["n"] + "|" + pl["nat"] + "|" + str(pl["a"])
        key_counts[k] = key_counts.get(k, 0) + 1
    for k in list(matches):
        if key_counts.get(k, 0) > 1:
            skipped.append({"n": matches[k]["player"]["n"], "why": "duplicate name/nat/age"})
            del matches[k]
    print(f"identity matches {len(matches)} skipped {len(skipped)}", flush=True)
    files = {m["file"] for m in matches.values()}
    meta = commons_info(files)

    photos = {}
    rejected_license = []
    by_league = defaultdict(lambda: {"players": 0, "photos": 0})
    for pl in players:
        by_league[pl["lg"]]["players"] += 1
    for key, m in matches.items():
        rec = meta.get(m["file"]) or meta.get(m["file"].replace("_", " "))
        if not rec:
            rejected_license.append({"n": m["player"]["n"], "file": m["file"], "why": "no commons metadata"})
            continue
        if not license_ok(rec["license"], rec["usage"]):
            rejected_license.append({"n": m["player"]["n"], "file": m["file"], "license": rec["license"], "why": "license"})
            continue
        author = rec["author"] or "Unknown author"
        if len(author) > 80:
            author = author[:77] + "..."
        photos[key] = {
            "f": rec["file"],
            "a": author,
            "l": rec["license"] or "Free licence",
            "u": rec["page"],
            "q": m["person"]["id"],
        }
        by_league[m["player"]["lg"]]["photos"] += 1

    # Compact JS: key -> [file, author, license, page]
    compact = {k: [v["f"], v["a"], v["l"], v["u"]] for k, v in photos.items()}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        "/* Freely licensed player photos from Wikimedia Commons, built by tools/build_photos.py.\n"
        "   Keys are name|nat|age at the 2026-27 squad freeze. Each value is [file, author, licence, source]. */\n"
        "window.TL_PHOTOS=" + json.dumps(compact, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    report = {
        "players": len(players),
        "photos": len(photos),
        "by_league": by_league,
        "rejected_license": rejected_license[:200],
        "rejected_license_count": len(rejected_license),
        "skipped_identity": len(skipped),
    }
    REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"photos": len(photos), "by_league": by_league, "rejected_license": len(rejected_license)}, indent=2), flush=True)
    print("wrote", OUT, flush=True)


if __name__ == "__main__":
    main()
