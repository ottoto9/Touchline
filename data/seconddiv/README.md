# Touchline 4.0: second-division data pack (2026-27, 5 leagues, 102 clubs)

DATA ONLY. No game file or /workspace/touchline-site file was touched. Generated Dec 14, 2026 (America/New_York). Same method as the Serie A pack (`seriea/README.md`).

## Files
- `championship_clubs.js` (EFL Championship, 24), `segunda_clubs.js` (Segunda División, 22), `bundesliga2_clubs.js` (2. Bundesliga, 18), `ligue2_clubs.js` (Ligue 2, 18), `serieb_clubs.js` (Serie B, 20).
- Each file defines `<PFX>_RAW` (team-data row block), `<PFX>_LG` (placeholder league index), `<PFX>_PRES`, `<PFX>_CLUBS` (game CLUBS objects), `<PFX>_ROSTERS` (one string per club, same order) and `<PFX>_CONSTS`. Prefixes: CHAMP, SEGUNDA, BUND2, LIGUE2, SERIEB. Roster string format is identical to Serie A: `Name|NAT|age|POS|ovr|pot|pac.sho.pas.dri.def.phy|valueEURm|wageEURkPerWeek` (';'-separated; blank value = the game estimates it).
- `work/`: scripts (`parse.py`, `build.py`, `gen.py`, `emit.py`, `stats2.py`, `dups.py`, `validate.js`, `readme.py`), `squads.json` (parsed Futship), `built.json`, `cap.json` (Capology club bills), `ea_vw.json` (Futship/EA value and wage per player), `wiki_check.json` (Wikipedia verification per club), `stats.json`, `clubcfg.json` (names, shorts, colours), `futship_only_players.json`, `no_tm_value_players.json`, `corrections.json`. `futship/` holds the 5 league + 102 club + 2,636 player pages scraped.
- All 5 files were loaded in node and validated: every roster entry has 9 fields, a 6-part face, and a wage.

## Promoted / relegated clubs used (checked against Wikipedia 2026-27 league pages; Futship's league lists match them exactly)

| League | Relegated from the top flight in 2025-26 (now in this league) | Promoted up to the top flight (not in this league) | Promoted in from the tier below |
|---|---|---|---|
| Championship (24) | West Ham United, Burnley, Wolverhampton Wanderers | Coventry City, Ipswich Town, Hull City (already in 3.5's Premier League) | Lincoln City, Cardiff City, Bolton Wanderers |
| Segunda División (22) | Mallorca, Girona, Real Oviedo | Racing Santander, Deportivo La Coruña, Málaga (already in 3.5's La Liga) | Tenerife, Eldense, Sabadell, Celta Fortuna |
| 2. Bundesliga (18) | VfL Wolfsburg, 1. FC Heidenheim, FC St. Pauli | Schalke 04, SV Elversberg, SC Paderborn 07 (already in 3.5's Bundesliga) | VfL Osnabrück, Energie Cottbus |
| Ligue 2 (18) | FC Metz, FC Nantes | Troyes, Le Mans (already in 3.5's Ligue 1) | Dijon, Sochaux |
| Serie B (20) | Cremonese, Hellas Verona, Pisa | Venezia, Frosinone, Monza (already in the Serie A pack) | Vicenza, Arezzo, Benevento, Ascoli |

Checked in code: none of the 102 club names or 3-letter shorts collides with the 116 clubs in touchline-v3.5.html, and no player appears twice across the 5 files, the Serie A pack and 3.5's rosters (see Morata, item 8 below).

## Merge checklist for the other worker

1. Team script: add one RAW entry per league (contents of `<PFX>_RAW`; keys england2, spain2, germany2, france2, italy2) after the last league entry.
2. `ROSTERS.push(...<PFX>_ROSTERS)` in the same order as the RAW entries, keeping club order inside each file. Club indices depend on what is already merged (Serie A is 96-115; Portugal/Netherlands/Belgium are being built separately), so compute them at merge time.
3. Set league indices: the files assume Portugal 6, Netherlands 7, Belgium 8, then Championship 9, Segunda 10, 2. Bundesliga 11, Ligue 2 12, Serie B 13. If the order differs, edit the single `<PFX>_LG` constant at the top of each file.
4. Per-league arrays (append in league-index order): `LGN`, `CUPN`, `WAGEF`, `MONEYF`, `LREP`, `VC` row (all in `<PFX>_CONSTS`, values in the table below). Anything else indexed by league needs a slot: `CR`/cup prize arrays, season builder loops, new-career league picker, scout league list, `rc` release clauses.
5. **Prestige**: 3.3-3.5 compute `pres: PRES[rowIndex]` from a 20-entry array and nothing beyond index 19. These leagues have 24/22/18/18/20 rows, so use each file's own `<PFX>_PRES` (it is already used in `<PFX>_CLUBS`). Second divisions use prestige 1-3 only (top 17% = 3, next 40% = 2, rest = 1), and LREP is 1.3 below the top flight's, so a second-division club does not out-rank a top-flight club of the same tier.
6. **Calendar**: the fixture builder is for at most 20 clubs per league. Championship has 24 clubs (46 rounds) and Segunda 22 (42 rounds); the other three have 18-20. The calendar needs a generalisation (not done here).
7. **Promotion/relegation** (4.0 feature) and the cups are not part of this data: each second division's `CUPN` names the national cup its clubs would join. Whether they share the top flight's cup draw or run a separate one is a game decision.
8. Morata: he is on loan Como -> Leganés (Wikipedia), but 3.5 and the Serie A pack already have him at Como, so he is excluded from Leganés' file to avoid a duplicate player.
9. 18 nationality codes are new to the game (display text only): AND, BAN, BRB, CUR, CYP, FAR, LCA, LEB, LUX, LVA, MAD, MDA, MLT, QAT, SKN, SYR, UAE, UGA.

## Suggested league constants

| League | LGN | CUPN | WAGEF | MONEYF | LREP | VC row (c0..c4) | VC fit |
|---|---|---|---|---|---|---|---|
| Championship | Championship | FA Cup | 0.71 | 0.57 | -0.8 | [-13.0009, 0.1975, 0.0824, -0.4233, 0.4772] | n=617, rmse 0.32 log units (on EA values) |
| Segunda División | Segunda División | Copa del Rey | 0.32 | 0.26 | -1.0 | [-12.4169, 0.1824, 0.0630, -0.3948, 0.2877] | n=571, rmse 0.29 log units (on EA values) |
| 2. Bundesliga | 2. Bundesliga | DFB-Pokal | 0.6 | 0.48 | -1.3 | [-13.1060, 0.1953, 0.0758, -0.4169, 0.2202] | n=468, rmse 0.31 log units (on EA values) |
| Ligue 2 | Ligue 2 | Coupe de France | 0.5 | 0.4 | -1.6 | [-11.6580, 0.1684, 0.0690, -0.4326, 0.4061] | n=465, rmse 0.27 log units (on EA values) |
| Serie B | Serie B | Coppa Italia | 0.4 | 0.32 | -1.15 | [-11.8480, 0.1676, 0.0762, -0.4090, 0.3095] | n=514, rmse 0.28 log units (on EA values) |

How they were set (all estimates, see the honest list below):
- **WAGEF**: the Serie A method. For each league I took 90% of every club's Capology 2026-27 weekly wage bill over the squad in the file, divided by what the game's `wageFor(ovr, 1)` gives for those same players, and anchored it to Serie A (0.85 = Serie A's ratio 0.855). Because `wageFor` is exponential in OVR and these squads sit several OVR below Serie A, the constants are low where bills are low (Segunda 0.32, Serie B 0.40, Ligue 2 0.50), while the Championship (0.71) and 2. Bundesliga (0.60) are higher because their bills are larger (average club bill: Championship EUR 491 k/wk, 2. Bundesliga 299 k, Serie B 204 k, Ligue 2 180 k, Segunda 169 k, versus Serie A 1229 k). In absolute terms a typical second-division player earns a fraction of a top-flight one.
- **MONEYF**: 0.8 x WAGEF (floor 0.15, never hit). Judgement, no source; it keeps transfer budgets proportional to wage bills as Serie A did (0.85/0.85), slightly tighter.
- **LREP**: top-flight LREP minus 1.3 (England 0.5, Spain 0.3, Germany 0, France -0.3, Italy 0.15). Judgement.
- **VC**: the Serie A regression form, fitted per league on every player's Futship/EA FC 27 "Value" (all 2635 players), because Transfermarkt has no second-tier players in the dcaribou dataset (see Sources). On the Transfermarkt-matched players the fit is unbiased in 4 leagues (mean log error vs TM: Championship +0.00, Segunda -0.06, 2. Bundesliga -0.09, Ligue 2 +0.09) but **Serie B is +0.63 log units (about x1.9) too low** against the 106 matched players, who are mostly ex-Serie A players. Consider adding about +0.3 to Serie B's c0 if you want its unmatched values closer to Transfermarkt.

## Counts and match rate per source, per league

| League | Clubs | Players | GKs (min/club) | Ratings from FC 27 export | Ratings from Futship page only | Transfermarkt value matched | Value blank (game estimates) | Capology club bill | Capology top-earner amount | Wikipedia surnames found |
|---|---|---|---|---|---|---|---|---|---|---|
| Championship | 24 | 617 | 59 (2) | 589 (95%) | 28 (5%) | 273 (44%) | 344 (56%) | 24/24 clubs | 24/24 clubs | 608/617 (99%) |
| Segunda División | 22 | 571 | 56 (2) | 542 (95%) | 29 (5%) | 119 (21%) | 452 (79%) | 22/22 clubs | 0/22 clubs | 557/571 (98%) |
| 2. Bundesliga | 18 | 468 | 49 (2) | 453 (97%) | 15 (3%) | 138 (29%) | 330 (71%) | 18/18 clubs | 0/18 clubs | 461/468 (99%) |
| Ligue 2 | 18 | 465 | 48 (2) | 418 (90%) | 47 (10%) | 83 (18%) | 382 (82%) | 18/18 clubs | 0/18 clubs | 450/465 (97%) |
| Serie B | 20 | 514 | 51 (2) | 458 (89%) | 56 (11%) | 106 (21%) | 408 (79%) | 20/20 clubs | 0/20 clubs | 510/514 (99%) |
| **Total** | 102 | 2635 | 263 | 2460 | 175 | 719 | 1916 | 102/102 | 24/102 | 2586/2635 |

Capology: **it does cover all five second tiers** (all 102 clubs have a 2026-27 page with a weekly wage bill and a top-earner name), so no club needed a fallback. What is missing is the same thing as for Serie A: the per-player table is JavaScript-loaded and not readable. The top earner's *amount* is only on the 24 Championship pages (in GBP); on the other 78 only his name is given, so no wage is pinned there.

## Clubs, prestige order and per-club counts

### Championship (CHAMP_PRES = [3,3,3,3,2,2,2,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1,1])

| # | Club | Short | Pres | Players (GK) | Avg top-16 OVR | TM values | Capology bill EUR k/wk | Our wage sum EUR k/wk | Wikipedia found |
|---|---|---|---|---|---|---|---|---|---|
| 1 | West Ham United | WHU | 3 | 26 (2) | 75.8 | 23/26 | 903 | 813 | 26/26 (season page) |
| 2 | Wolverhampton Wanderers | WOL | 3 | 26 (3) | 75.0 | 24/26 | 958 | 862 | 25/26 (season page) |
| 3 | Burnley | BUR | 3 | 26 (2) | 74.6 | 26/26 | 890 | 801 | 25/26 (season page) |
| 4 | Southampton | SOU | 3 | 26 (4) | 73.8 | 11/26 | 938 | 845 | 25/26 (season page) |
| 5 | Middlesbrough | MID | 2 | 26 (3) | 72.6 | 14/26 | 528 | 475 | 25/26 (season page) |
| 6 | Birmingham City | BIR | 2 | 26 (2) | 72.2 | 12/26 | 523 | 471 | 25/26 (season page) |
| 7 | Norwich City | NOR | 2 | 26 (2) | 71.1 | 9/26 | 606 | 545 | 26/26 (season page) |
| 8 | Sheffield United | SHU | 2 | 26 (2) | 71.1 | 10/26 | 600 | 540 | 26/26 (season page) |
| 9 | Wrexham | WRE | 2 | 26 (2) | 72.1 | 7/26 | 462 | 416 | 26/26 (club page) |
| 10 | Derby County | DER | 2 | 26 (2) | 71.4 | 9/26 | 434 | 390 | 25/26 (season page) |
| 11 | Swansea City | SWA | 2 | 26 (3) | 71.8 | 15/26 | 371 | 334 | 26/26 (club page) |
| 12 | Stoke City | STK | 2 | 26 (3) | 70.9 | 11/26 | 430 | 387 | 26/26 (season page) |
| 13 | Watford | WAT | 2 | 26 (3) | 71.2 | 13/26 | 390 | 352 | 26/26 (season page) |
| 14 | West Bromwich Albion | WBA | 2 | 22 (2) | 70.1 | 13/22 | 493 | 444 | 22/22 (season page) |
| 15 | Millwall | MIW | 1 | 26 (3) | 70.9 | 5/26 | 340 | 306 | 26/26 (season page) |
| 16 | Queens Park Rangers | QPR | 1 | 26 (2) | 70.8 | 11/26 | 334 | 300 | 26/26 (season page) |
| 17 | Bristol City | BRC | 1 | 26 (3) | 70.4 | 5/26 | 354 | 318 | 26/26 (season page) |
| 18 | Preston North End | PNE | 1 | 26 (2) | 70.3 | 8/26 | 347 | 312 | 26/26 (season page) |
| 19 | Cardiff City | CAR | 1 | 24 (3) | 68.6 | 7/24 | 459 | 414 | 21/24 (season page) |
| 20 | Blackburn Rovers | BLB | 1 | 26 (2) | 69.4 | 5/26 | 355 | 320 | 26/26 (season page) |
| 21 | Charlton Athletic | CHA | 1 | 26 (2) | 69.2 | 5/26 | 300 | 270 | 26/26 (season page) |
| 22 | Bolton Wanderers | BOW | 1 | 25 (3) | 68.5 | 11/25 | 325 | 293 | 25/25 (season page) |
| 23 | Portsmouth | POM | 1 | 26 (2) | 69.7 | 11/26 | 253 | 228 | 26/26 (season page) |
| 24 | Lincoln City | LIN | 1 | 26 (2) | 68.4 | 8/26 | 195 | 176 | 26/26 (season page) |

### Segunda División (SEGUNDA_PRES = [3,3,3,3,2,2,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1])

| # | Club | Short | Pres | Players (GK) | Avg top-16 OVR | TM values | Capology bill EUR k/wk | Our wage sum EUR k/wk | Wikipedia found |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Girona | GIR | 3 | 26 (3) | 74.4 | 17/26 | 383 | 345 | 26/26 (club page) |
| 2 | Mallorca | MLL | 3 | 26 (3) | 73.6 | 20/26 | 342 | 308 | 25/26 (club page) |
| 3 | Almería | ALM | 3 | 26 (3) | 72.8 | 3/26 | 245 | 220 | 25/26 (club page) |
| 4 | Las Palmas | LPA | 3 | 26 (2) | 71.8 | 5/26 | 236 | 212 | 26/26 (club page) |
| 5 | Real Oviedo | OVI | 2 | 26 (2) | 71.7 | 13/26 | 229 | 206 | 26/26 (club page) |
| 6 | Leganés | LEG | 2 | 26 (2) | 70.5 | 8/26 | 185 | 166 | 24/26 (club page) |
| 7 | Real Valladolid | VLL | 2 | 26 (2) | 68.6 | 6/26 | 258 | 232 | 25/26 (club page) |
| 8 | Granada | GRA | 2 | 26 (3) | 69.1 | 4/26 | 231 | 208 | 26/26 (club page) |
| 9 | Cádiz | CAD | 2 | 26 (3) | 69.1 | 6/26 | 223 | 200 | 26/26 (club page) |
| 10 | Sporting Gijón | SPG | 2 | 26 (2) | 70.1 | 5/26 | 163 | 147 | 26/26 (club page) |
| 11 | Castellón | CAS | 2 | 26 (2) | 69.8 | 5/26 | 154 | 138 | 26/26 (club page) |
| 12 | Eibar | EIB | 2 | 26 (3) | 69.1 | 0/26 | 131 | 117 | 25/26 (club page) |
| 13 | Burgos | BUG | 2 | 26 (3) | 69.3 | 4/26 | 103 | 93 | 25/26 (club page) |
| 14 | Albacete | ALB | 1 | 26 (2) | 69.6 | 1/26 | 96 | 86 | 26/26 (club page) |
| 15 | Tenerife | TEN | 1 | 26 (2) | 67.9 | 1/26 | 122 | 110 | 26/26 (club page) |
| 16 | Córdoba | COR | 1 | 26 (2) | 68.8 | 3/26 | 90 | 81 | 26/26 (club page) |
| 17 | FC Andorra | AND | 1 | 26 (3) | 67.4 | 5/26 | 88 | 79 | 25/26 (season page) |
| 18 | Ceuta | CEU | 1 | 26 (3) | 67.4 | 2/26 | 81 | 73 | 25/26 (club page) |
| 19 | Sabadell | SAB | 1 | 26 (3) | 67.1 | 4/26 | 83 | 75 | 25/26 (club page) |
| 20 | Eldense | ELD | 1 | 26 (2) | 67.1 | 2/26 | 82 | 74 | 25/26 (club page) |
| 21 | Real Sociedad B | RSB | 1 | 26 (3) | 65.2 | 4/26 | 102 | 91 | 25/26 (club page) |
| 22 | Celta Fortuna | CFO | 1 | 25 (3) | 64.8 | 1/25 | 85 | 77 | 23/25 (club page) |

### 2. Bundesliga (BUND2_PRES = [3,3,3,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1])

| # | Club | Short | Pres | Players (GK) | Avg top-16 OVR | TM values | Capology bill EUR k/wk | Our wage sum EUR k/wk | Wikipedia found |
|---|---|---|---|---|---|---|---|---|---|
| 1 | VfL Wolfsburg | WOB | 3 | 26 (2) | 74.6 | 21/26 | 1193 | 1074 | 25/26 (club page) |
| 2 | 1. FC Heidenheim | HDH | 3 | 26 (4) | 70.8 | 19/26 | 348 | 313 | 26/26 (club page) |
| 3 | FC St. Pauli | STP | 3 | 26 (3) | 70.3 | 23/26 | 385 | 346 | 26/26 (club page) |
| 4 | Hannover 96 | H96 | 2 | 26 (2) | 70.0 | 5/26 | 293 | 264 | 25/26 (season page) |
| 5 | VfL Bochum | BOC | 2 | 26 (3) | 70.1 | 8/26 | 277 | 249 | 24/26 (season page) |
| 6 | Darmstadt 98 | D98 | 2 | 26 (2) | 69.7 | 6/26 | 284 | 256 | 26/26 (club page) |
| 7 | Hertha BSC | HER | 2 | 26 (3) | 69.1 | 6/26 | 325 | 293 | 26/26 (club page) |
| 8 | 1. FC Kaiserslautern | KAI | 2 | 26 (3) | 69.9 | 6/26 | 223 | 200 | 26/26 (club page) |
| 9 | Holstein Kiel | KIE | 2 | 26 (3) | 68.9 | 9/26 | 236 | 212 | 26/26 (club page) |
| 10 | 1. FC Nürnberg | NUR | 2 | 26 (3) | 68.9 | 4/26 | 235 | 212 | 26/26 (season page) |
| 11 | Eintracht Braunschweig | EBR | 1 | 26 (2) | 67.9 | 5/26 | 235 | 211 | 26/26 (club page) |
| 12 | Greuther Fürth | FUR | 1 | 26 (3) | 67.3 | 5/26 | 268 | 241 | 24/26 (club page) |
| 13 | Karlsruher SC | KSC | 1 | 26 (3) | 68.4 | 5/26 | 196 | 176 | 26/26 (club page) |
| 14 | Dynamo Dresden | DDR | 1 | 26 (3) | 68.2 | 2/26 | 202 | 182 | 26/26 (club page) |
| 15 | 1. FC Magdeburg | MAG | 1 | 26 (2) | 68.2 | 4/26 | 196 | 177 | 26/26 (season page) |
| 16 | Arminia Bielefeld | BIE | 1 | 26 (3) | 68.1 | 1/26 | 173 | 156 | 26/26 (club page) |
| 17 | VfL Osnabrück | OSN | 1 | 26 (3) | 67.1 | 6/26 | 180 | 162 | 26/26 (club page) |
| 18 | Energie Cottbus | COT | 1 | 26 (2) | 66.6 | 3/26 | 131 | 118 | 25/26 (club page) |

### Ligue 2 (LIGUE2_PRES = [3,3,3,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1])

| # | Club | Short | Pres | Players (GK) | Avg top-16 OVR | TM values | Capology bill EUR k/wk | Our wage sum EUR k/wk | Wikipedia found |
|---|---|---|---|---|---|---|---|---|---|
| 1 | FC Nantes | NTS | 3 | 26 (2) | 71.2 | 17/26 | 465 | 418 | 24/26 (club page) |
| 2 | AS Saint-Étienne | ASE | 3 | 26 (3) | 70.9 | 12/26 | 308 | 277 | 25/26 (club page) |
| 3 | Stade de Reims | REI | 3 | 26 (3) | 68.8 | 7/26 | 315 | 284 | 25/26 (club page) |
| 4 | FC Metz | MTZ | 2 | 26 (3) | 68.6 | 15/26 | 272 | 245 | 26/26 (club page) |
| 5 | Montpellier HSC | MPL | 2 | 26 (4) | 67.9 | 2/26 | 253 | 228 | 23/26 (club page) |
| 6 | Red Star FC | RDS | 2 | 25 (2) | 67.4 | 4/25 | 132 | 118 | 25/25 (club page) |
| 7 | Grenoble Foot 38 | GRE | 2 | 26 (3) | 66.6 | 1/26 | 138 | 124 | 26/26 (club page) |
| 8 | EA Guingamp | GUI | 2 | 26 (3) | 66.1 | 1/26 | 142 | 128 | 23/26 (club page) |
| 9 | Pau FC | PAU | 2 | 26 (3) | 66.2 | 1/26 | 128 | 116 | 26/26 (club page) |
| 10 | AS Nancy-Lorraine | NAN | 2 | 26 (2) | 65.9 | 2/26 | 133 | 120 | 26/26 (club page) |
| 11 | Clermont Foot | CLE | 1 | 26 (2) | 65.3 | 1/26 | 146 | 131 | 24/26 (club page) |
| 12 | Stade Lavallois | LAV | 1 | 26 (2) | 65.6 | 2/26 | 137 | 123 | 25/26 (club page) |
| 13 | USL Dunkerque | DUN | 1 | 26 (3) | 65.8 | 6/26 | 121 | 108 | 26/26 (club page) |
| 14 | FC Sochaux-Montbéliard | SOC | 1 | 26 (2) | 64.5 | 5/26 | 152 | 137 | 26/26 (club page) |
| 15 | FC Annecy | ANN | 1 | 26 (3) | 65.8 | 2/26 | 101 | 91 | 25/26 (club page) |
| 16 | Dijon FCO | DIJ | 1 | 26 (2) | 64.4 | 1/26 | 130 | 117 | 25/26 (club page) |
| 17 | Rodez AF | ROD | 1 | 24 (3) | 65.2 | 3/24 | 102 | 92 | 24/24 (club page) |
| 18 | US Boulogne | BLG | 1 | 26 (3) | 64.6 | 1/26 | 70 | 63 | 26/26 (club page) |

### Serie B (SERIEB_PRES = [3,3,3,2,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1])

| # | Club | Short | Pres | Players (GK) | Avg top-16 OVR | TM values | Capology bill EUR k/wk | Our wage sum EUR k/wk | Wikipedia found |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Palermo | PLM | 3 | 25 (3) | 73.4 | 10/25 | 433 | 390 | 25/25 (club page) |
| 2 | Sampdoria | SAM | 3 | 26 (3) | 72.0 | 11/26 | 404 | 363 | 26/26 (club page) |
| 3 | Cremonese | CRE | 3 | 26 (3) | 71.4 | 13/26 | 385 | 346 | 26/26 (club page) |
| 4 | Hellas Verona | VER | 2 | 26 (2) | 71.2 | 22/26 | 326 | 293 | 26/26 (season page) |
| 5 | Pisa | PIS | 2 | 26 (3) | 70.6 | 15/26 | 336 | 303 | 26/26 (club page) |
| 6 | Modena | MOD | 2 | 26 (3) | 70.0 | 5/26 | 197 | 177 | 26/26 (club page) |
| 7 | Avellino | AVE | 2 | 26 (2) | 69.0 | 4/26 | 201 | 181 | 26/26 (club page) |
| 8 | Padova | PAD | 2 | 26 (2) | 69.4 | 2/26 | 173 | 156 | 25/26 (club page) |
| 9 | Catanzaro | CAT | 2 | 26 (3) | 69.2 | 3/26 | 140 | 126 | 26/26 (club page) |
| 10 | Benevento | BEN | 2 | 26 (2) | 67.9 | 2/26 | 183 | 164 | 25/26 (club page) |
| 11 | Mantova | MAN | 2 | 26 (2) | 67.7 | 1/26 | 161 | 145 | 25/26 (club page) |
| 12 | Empoli | EMP | 1 | 24 (2) | 67.9 | 0/24 | 142 | 128 | 24/24 (club page) |
| 13 | Südtirol | SUD | 1 | 26 (2) | 68.1 | 2/26 | 132 | 118 | 26/26 (club page) |
| 14 | Cesena | CES | 1 | 26 (3) | 67.6 | 3/26 | 145 | 130 | 26/26 (club page) |
| 15 | Vicenza | VIC | 1 | 26 (2) | 67.9 | 2/26 | 122 | 110 | 26/26 (club page) |
| 16 | Juve Stabia | JST | 1 | 26 (3) | 67.4 | 1/26 | 132 | 119 | 26/26 (club page) |
| 17 | Arezzo | ARZ | 1 | 26 (2) | 67.0 | 4/26 | 135 | 121 | 25/26 (club page) |
| 18 | Ascoli | ASC | 1 | 23 (3) | 67.7 | 2/23 | 108 | 97 | 23/23 (club page) |
| 19 | Virtus Entella | ENT | 1 | 26 (3) | 67.8 | 0/26 | 104 | 94 | 26/26 (club page) |
| 20 | Carrarese | CRR | 1 | 26 (3) | 67.2 | 4/26 | 118 | 106 | 26/26 (club page) |

Order inside each league = strength + size: the mean of the z-scores of (average top-16 OVR) and (log of the Capology wage bill). Prestige is then by row: top 17% of rows = 3, next 40% = 2, the rest 1. Fallen giants (West Ham, Wolves, Burnley, Wolfsburg, Girona, Mallorca, Palermo, Sampdoria) therefore sit at the top of their league. Leganés' Wikipedia count was taken before Morata was excluded.

## Spot checks (first 6 players by OVR)

- **West Ham United**: Jarrod Bowen (RW, ENG, OVR 83, age 29, EUR 30.0M, 83.6k/wk); Konstantinos Mavropanos (CB, GRE, OVR 78, age 28, EUR 18.0M, 53.0k/wk); Taty Castellanos (ST, ARG, OVR 78, age 28, EUR 28.0M, 59.4k/wk); Edson Álvarez (CDM, MEX, OVR 77, age 28, EUR 15.0M, 45.8k/wk); Joël Veltman (RB, NED, OVR 77, age 34, EUR 1.5M, 25.3k/wk); Kyle Walker-Peters (RB, ENG, OVR 76, age 29, EUR 12.0M, 39.1k/wk)
- **Wolverhampton Wanderers**: André (CDM, BRA, OVR 78, age 25, EUR 25.0M, 65.2k/wk); Ladislav Krejčí (CB, CZE, OVR 78, age 27, EUR 22.0M, 63.1k/wk); Raúl Jiménez (ST, MEX, OVR 78, age 35, EUR 3.0M, 92.0k/wk); Kieran Trippier (RB, ENG, OVR 77, age 36, EUR 1.5M, 28.6k/wk); Marshall Munetsi (CM, ZIM, OVR 76, age 30, EUR 15.0M, 46.9k/wk); Hugo Bueno (LB, ESP, OVR 75, age 24, EUR 12.0M, 40.1k/wk)
- **Southampton**: Aaron Ramsdale (GK, ENG, OVR 77, age 28, EUR 12.0M, 138.0k/wk); Keven Schlotterbeck (CB, GER, OVR 76, age 29, EUR 6.0M, 48.1k/wk); Cyle Larin (ST, CAN, OVR 75, age 31, EUR 3.5M, 37.9k/wk); Daniel Peretz (GK, ISR, OVR 75, age 26, EUR 4.0M, 39.2k/wk); Léo Scienza (LW, BRA, OVR 75, age 28, EUR 9.0M, 48.3k/wk); Finn Azaz (CAM, IRL, OVR 74, age 26, EUR 20.0M, 53.7k/wk)
- **Girona**: Abdul Mumin (CB, GHA, OVR 77, age 28, EUR 3.0M, 22.9k/wk); Fran Beltrán (CM, ESP, OVR 77, age 27, EUR 4.0M, 24.7k/wk); Paulo Gazzaniga (GK, ARG, OVR 77, age 34, EUR 1.8M, 20.1k/wk); Vladyslav Vanat (ST, UKR, OVR 77, age 24, EUR 15.0M, 34.7k/wk); Álex Moreno (LB, ESP, OVR 76, age 33, EUR 3.0M, 20.7k/wk); Bryan Gil (LW, ESP, OVR 75, age 25, EUR 8.0M, 24.2k/wk)
- **Mallorca**: Raíllo (CB, ESP, OVR 78, age 35, value est., 17.5k/wk); Sergi Darder (CM, ESP, OVR 78, age 32, EUR 3.0M, 24.9k/wk); Martin Valjent (CB, SVK, OVR 77, age 30, EUR 3.0M, 22.5k/wk); Alberto Moreno (LB, ESP, OVR 75, age 33, EUR 1.0M, 13.9k/wk); Arnau Tenas (GK, ESP, OVR 75, age 25, EUR 4.0M, 19.9k/wk); Manu Morlanes (CDM, ESP, OVR 75, age 27, EUR 2.4M, 17.4k/wk)
- **Real Oviedo**: Aarón Escandell (GK, ESP, OVR 78, age 31, EUR 3.0M, 21.2k/wk); David Costas (CB, ESP, OVR 74, age 31, EUR 1.2M, 11.2k/wk); Ilyas Chaira (LW, MAR, OVR 74, age 25, EUR 4.0M, 15.3k/wk); Alberto Reina (CAM, ESP, OVR 73, age 28, EUR 2.0M, 11.6k/wk); Carlos Domínguez (CB, ESP, OVR 73, age 25, EUR 2.0M, 11.6k/wk); Juan Cruz (LB, ESP, OVR 73, age 34, EUR 1.0M, 9.7k/wk)
- **VfL Wolfsburg**: Maximilian Arnold (CDM, GER, OVR 79, age 32, EUR 3.0M, 71.4k/wk); Christian Eriksen (CAM, DEN, OVR 77, age 34, EUR 2.5M, 55.8k/wk); Joakim Mæhle (LB, DEN, OVR 76, age 29, EUR 7.0M, 65.8k/wk); Mattias Svanberg (CM, SWE, OVR 76, age 27, EUR 8.0M, 68.1k/wk); Timon Wellenreuther (GK, GER, OVR 76, age 30, EUR 5.0M, 60.4k/wk); Fabian Reese (LW, GER, OVR 75, age 28, value est., 53.7k/wk)
- **FC St. Pauli**: Eric Smith (CB, SWE, OVR 74, age 29, EUR 5.0M, 29.9k/wk); Joel Chima Fujita (CAM, JPN, OVR 73, age 24, EUR 10.0M, 32.3k/wk); Mathias Rasmussen (CM, NOR, OVR 73, age 28, EUR 2.0M, 21.4k/wk); Martijn Kaars (ST, NED, OVR 72, age 27, EUR 3.0M, 21.5k/wk); Mathias Pereira Lage (ST, POR, OVR 72, age 29, EUR 2.5M, 20.5k/wk); Branimir Hrgota (CAM, SWE, OVR 71, age 33, value est., 12.3k/wk)
- **Hertha BSC**: Josip Brekalo (LW, CRO, OVR 73, age 28, EUR 2.5M, 25.0k/wk); Gustaf Nilsson (ST, SWE, OVR 72, age 29, EUR 1.8M, 20.8k/wk); Paul Seguin (CDM, GER, OVR 71, age 31, value est., 15.9k/wk); Jón Dagur Þorsteinsson (LW, ISL, OVR 70, age 27, value est., 16.9k/wk); Linus Gechter (CB, GER, OVR 70, age 22, value est., 19.8k/wk); Mads Pedersen (LB, DEN, OVR 70, age 30, EUR 0.8M, 13.8k/wk)
- **FC Nantes**: Ibrahima Sissoko (CDM, MLI, OVR 74, age 28, EUR 2.0M, 25.3k/wk); Maxime Dupé (GK, FRA, OVR 74, age 33, EUR 0.7M, 19.3k/wk); Frédéric Guilbert (RB, FRA, OVR 73, age 31, EUR 0.8M, 18.1k/wk); Johann Lepenant (CM, FRA, OVR 73, age 23, EUR 7.0M, 31.6k/wk); Fodé Doucouré (RW, MLI, OVR 71, age 25, EUR 2.0M, 18.8k/wk); Ignatius Ganago (ST, CMR, OVR 71, age 27, EUR 2.0M, 18.8k/wk)
- **FC Metz**: Téji Savanier (CAM, FRA, OVR 73, age 34, value est., 14.3k/wk); Jessy Deminguet (CDM, FRA, OVR 71, age 28, EUR 2.0M, 18.7k/wk); Jonathan Fischer (GK, DEN, OVR 71, age 24, EUR 2.0M, 18.7k/wk); Nampalys Mendy (CDM, SEN, OVR 71, age 34, EUR 0.7M, 14.3k/wk); Florian Miguel (LB, FRA, OVR 69, age 30, value est., 11.4k/wk); Maxime Colin (LB, FRA, OVR 69, age 34, EUR 0.25M, 9.0k/wk)
- **AS Saint-Étienne**: Jakob Breum (CAM, DEN, OVR 75, age 22, EUR 5.0M, 26.2k/wk); Zuriko Davitashvili (LW, GEO, OVR 74, age 25, EUR 12.0M, 29.7k/wk); Gautier Larsonneur (GK, FRA, OVR 73, age 29, value est., 16.7k/wk); Julien Le Cardinal (CB, FRA, OVR 73, age 29, EUR 1.5M, 15.8k/wk); Augustine Boakye (RW, GHA, OVR 72, age 25, value est., 14.5k/wk); Irvin Cardona (RW, MLT, OVR 72, age 29, EUR 2.5M, 16.3k/wk)
- **Palermo**: Gabriel Strefezza (RW, BRA, OVR 76, age 29, EUR 6.5M, 35.6k/wk); Joel Pohjanpalo (ST, FIN, OVR 76, age 32, EUR 3.5M, 30.4k/wk); Mattia Perin (GK, ITA, OVR 76, age 33, EUR 2.0M, 26.3k/wk); Antonio Palumbo (CAM, ITA, OVR 75, age 30, value est., 21.6k/wk); Hernani (CDM, BRA, OVR 74, age 32, EUR 1.5M, 20.0k/wk); Jesse Joronen (GK, FIN, OVR 74, age 33, EUR 0.5M, 15.1k/wk)
- **Sampdoria**: Lorenzo Insigne (CAM, ITA, OVR 74, age 35, value est., 12.4k/wk); Peter Vindahl (GK, DEN, OVR 74, age 28, EUR 2.0M, 22.3k/wk); Salvatore Esposito (CDM, ITA, OVR 74, age 26, value est., 21.5k/wk); Tobias Lauritsen (ST, NOR, OVR 74, age 29, EUR 3.5M, 25.8k/wk); Yari Verschaeren (CAM, BEL, OVR 74, age 24, EUR 3.0M, 24.8k/wk); Björn Meijer (LB, NED, OVR 73, age 23, EUR 3.0M, 22.4k/wk)
- **Cremonese**: Federico Baschirotto (CB, ITA, OVR 75, age 30, EUR 3.5M, 27.7k/wk); Sebastiano Luperto (CB, ITA, OVR 75, age 30, EUR 4.0M, 28.7k/wk); Andrea Fulignati (GK, ITA, OVR 72, age 31, value est., 12.8k/wk); Federico Bonazzoli (ST, ITA, OVR 72, age 29, EUR 2.5M, 18.9k/wk); Giuseppe Pezzella (LW, ITA, OVR 72, age 28, EUR 2.0M, 17.8k/wk); Jari Vandeputte (CM, BEL, OVR 72, age 30, EUR 3.0M, 19.8k/wk)

OVR distribution: 82% of Championship players are in the 55-72 band, 91% of Segunda, 95% of 2. Bundesliga and Serie B, 97% of Ligue 2 (the rest are almost all above 72). Best players: Jarrod Bowen (West Ham, 83), Maximilian Arnold (Wolfsburg, 79), then several 78s (Castellanos, Mavropanos, Darder, Raíllo, Jiménez, Krejčí, André and Escandell). Ligue 2's best is 75.

## Sources and method

- **Membership**: Futship FC 27 team pages (league ids 14, 54, 20, 17, 32; 102 club pages), top 26 by OVR with at least 2 GKs, exactly as the Serie A build (`parse.py`/`build.py` are the Serie A scripts adapted). Futship's league lists equal Wikipedia's 2026-27 team lists for all five leagues.
- **Ratings**: `ratings-dataset/fc27_career_players.json` by EA id (2,460 of 2,635 players). The other 175 (6.6%) are not in the export: 162 outfield players use their Futship FC 27 rating and face stats read from their Futship player page, and GKs get the same synthetic GK stats as 3.3. The list is `work/futship_only_players.json`. Potentials are the EA FC 27 potentials (never below OVR); the 528 players aged 21 or under average +13 over their OVR (max +25).
- **Values**: Transfermarkt via `v32work/data/players.csv` (dcaribou), matched by name + birth year (+/-1), only players with last_season >= 2025; 2 ambiguous multi-club matches left blank. **The dcaribou dataset contains no second-tier clubs** (competition ids GB2/ES2/L2/FR2/IT2 have 0 players), so only players whose record is still tied to a top-flight club match. Matched values for players who have since moved down can be stale. 1,916 of 2,635 values are blank (list in `work/no_tm_value_players.json`) and the game estimates them with the league's VC row.
- **Wages**: Capology 2026-27 club pages (the weekly-bill and top-earner text). Each club's wage list is the game's `wageEst` formula (value from TM or the VC row) scaled so the listed players sum to 90% of the Capology bill, as in Serie A. Championship bills are in GBP and were converted at **1.15 EUR/GBP (assumed)**; each Championship club's top earner is pinned at his exact Capology weekly wage x 1.15 (all 24 are in the files), and nobody else at that club is above 97% of it. Capology cut West Ham's roster salaries 50% on relegation (note dated 2 Oct 2026), so its bill is already post-cut. Cross-check: Futship's own EA "Wage" field, summed, is 0.77 (Championship), 0.60 (Segunda), 0.54 (2. Bundesliga), 0.27 (Ligue 2) and 0.22 (Serie B) of the Capology bill; EA wages were not used.
- **Squad verification**: for every one of the 102 clubs I opened the English Wikipedia 2026-27 season page (32 clubs) or the club article with its current squad (70) and checked each listed player's surname on it: 2,586 of 2,635 players found (98.1%). The 49 misses are in `work/wiki_check.json` (at most 3 per club; likely loans, recent moves or spelling differences). It is a presence check, not a full transfer In/Out comparison like the one done for 7 Serie A clubs. About 350 players (13% of those in the export) show a different club in the Oct 19 export than on Futship (moves after that date, loans); Futship is the authority for membership.
- **Colours**: hand-entered approximations of each club's kit colours, as for the other leagues. Crests are generated from colours and initials.

## Honest list of everything estimated

- Every wage except the 24 Championship top earners: scaled game-formula estimates (Capology player-level wages unreadable). The 90% share and the 1.15 EUR/GBP rate are assumptions.
- 1,916 values (73%) are not from Transfermarkt: the game estimates them from the fitted VC row (itself fitted to Futship/EA values, not TM). The 719 matched values may be stale for players who changed clubs; Serie B's VC runs about 0.6 log units below TM on matched players.
- WAGEF, MONEYF, LREP, club order and prestige tiers: derived or judgement as described above.
- 175 players' ratings come from Futship pages instead of the export; GKs' six face stats are synthetic for everyone.
- Club colours and patterns (approximate), 3-letter shorts (chosen to be unique; Boulogne is BLG because BOU is Bournemouth, Mallorca is MLL because MAL is Málaga, Kaiserslautern is KAI because FCK is Köln).
- Nationality: derived from the export; collisions fixed by hand (St. Kitts/St. Lucia as SKN/LCA, UAE, Malawi/Malta, Barbados), and Dennis Cirkin is LVA from his Futship page.
- Clubs with fewer than 26 players have only that many on Futship (West Brom 22, Ascoli 23, Cardiff 24, Rodez 24, Empoli 24, Bolton 25, Celta Fortuna 25, Red Star 25, Palermo 25); nobody was invented. Leganés is 26 after Morata was dropped and the next player (Gift Siame) was added.
- Possible staleness: Futship lists can lag Wikipedia. Only the 49 Wikipedia misses were flagged; nothing was removed except Morata (duplicate with Como).
- No Transfermarkt web pages were used for squad membership.
