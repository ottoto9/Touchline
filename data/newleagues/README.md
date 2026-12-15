# Touchline 4.0 new leagues: Liga Portugal, Eredivisie, Belgian Pro League (2026-27)

Generated 14 Dec 2026 (ET). DATA ONLY; no touchline-v3.x HTML was edited. Same format and method as ../seriea/seriea_clubs.js.

## Files

- portugal_clubs.js (18 clubs, 467 players), plus portugal_clubs_wages_blank.js (same, but wage field blank except pinned Capology top earners, so the game wage estimate applies to everyone else).
- eredivisie_clubs.js (18 clubs, 459 players), plus eredivisie_clubs_wages_blank.js (same, but wage field blank except pinned Capology top earners, so the game wage estimate applies to everyone else).
- belgium_clubs.js (18 clubs, 467 players), plus belgium_clubs_wages_blank.js (same, but wage field blank except pinned Capology top earners, so the game wage estimate applies to everyone else).
- capology/club_headlines.json (parsed Capology club bills + top earners), futship/ (raw Futship pages), work/ (pipeline: parse.py, build.py, gen_all.py, corrections.json, consts.json, validate.js, stats.py).

## Counts, constants, cups

| League | Clubs | Players | Roster size | WAGEF | MONEYF | LREP | mod | Cup |
|---|---|---|---|---|---|---|---|---|
| Liga Portugal | 18 | 467 | 25-26 | 0.4 | 0.5 | -0.5 | 0 | Taça de Portugal |
| Eredivisie | 18 | 459 | 23-26 | 0.45 | 0.45 | -0.6 | 0 | KNVB Beker |
| Belgian Pro League | 18 | 467 | 25-26 | 0.6 | 0.4 | -0.8 | -1 | Belgian Cup |

**Belgium club count:** the brief said 16 clubs, but the 2026-27 Pro League has 18 on Futship and Wikipedia (including Beveren, Lommel SK and RAAL La Louvière), so the file has 18. The game calendar supports up to 20 league slots. If you need exactly 16, drop the last two rows (Lommel SK, RAAL La Louvière); rows are in prestige order so the cut is safe. Portugal and the Eredivisie are 18, as briefed.

Constants in the PORTUGAL_CONSTS / EREDIVISIE_CONSTS / BELGIUM_CONSTS blocks are SUGGESTIONS (judgement calls, not fitted by the game):

- MONEYF: scaled from mean top-3 club wage bill against the existing leagues (Ligue 1 .75 at ~2.2m EUR/wk top-3; Bundesliga .9 at ~3.0m; Serie A .85 at ~2.6m). Top-3 bills here: Portugal ~1.0m, Netherlands ~0.8m, Belgium ~0.6m EUR/wk, so .5 / .45 / .4.
- WAGEF: ratio of real Capology wages to the game's own wage estimate (club-calibrated k averages 0.55 PT, 0.62 NL, 0.82 BE; Serie A averaged ~1.2 with WAGEF .85), scaled the same way: .40 / .45 / .60.
- LREP: -0.5 / -0.6 / -0.8 (below Ligue 1; MLS-like leagues sit lower). mod: 0 / 0 / -1 (Serie A is 1, Ligue 1 is 0, MLS -2).
- VC (value regression, fitted per league on Transfermarkt-matched players) is included in each CONSTS block; fit RMSE (log value): PT 0.71, NL 0.53, BE 0.69.

## Source match rates (this build)

| Source | Portugal | Netherlands | Belgium |
|---|---|---|---|
| Ratings from FC 27 export (fc27_career_players.json) | 432/467 (93%) | 433/459 (94%) | 435/467 (93%) |
| Ratings from Futship only (not in export; Futship ovr/pot/attrs) | 34/467 (7%) | 23/459 (5%) | 32/467 (7%) |
| Ratings manual (CMTracker FC 27 page, Wikipedia-confirmed late signings) | 1 | 3 | 0 |
| Transfermarkt value matched (name + birth year, dcaribou players.csv) | 335/467 (72%) | 361/459 (79%) | 359/467 (77%) |
| ...of players rated 70+ | 148/167 (89%) | 146/152 (96%) | 130/137 (95%) |
| Value estimated by league regression (no TM match) | 132/467 (28%) | 98/459 (21%) | 108/467 (23%) |
| Capology 2026-27 club bill | 18/18 (100%) | 18/18 (100%) | 18/18 (100%) |
| Capology top earner with exact weekly amount (pinned) | 18/18 (100%) | 18/18 (100%) | 0/18 (0%) |
| Wikipedia squad cross-check (club squad table) | 18/18 clubs by script; 161 of 643 Wikipedia squad names absent from our list (75% agree) | 18/18 clubs by script; 61 of 383 Wikipedia squad names absent from our list (84% agree) | 17/18 clubs by script + 1 by hand; 168 of 511 Wikipedia squad names absent from our list (67% agree) |

Wikipedia cross-check: all 54 clubs checked against the current-squad table on the club's season or main page (squad dates 4-10 Sep 2026 and later). The raw agreement percentages UNDERSTATE agreement: many Wikipedia tables (Benfica, Genk, Rio Ave, Standard) include academy/reserve players, loan-out lists and transfer-table text that the script counted as squad names, and the name matcher misses variants (e.g. Samu Aghehowa = Samu, G. Okon-Engstler). Spot reading of the largest diffs showed reserve/academy names, not first-team players. Known unresolved: Club Brugge's Wikipedia table (31 Aug 2026) lists Gustaf Nilsson (ST) and Alejandro Granados, neither on Futship, so they are NOT in the Brugge file (Brugge's Futship list has 28 names, all kept up to the 26-man cut). Treat first-team completeness as ~verified, bench/academy completeness as not verified. Per-club detail: work/wiki_diff.json. Fixed by hand (work/corrections.json): Chris Smalling added to FC Porto, Yves Bissouma to Ajax, Hans Hateboer to FC Groningen, Alex Pozo to ADO Den Haag (all confirmed on Wikipedia + CMTracker, missing from Futship/export, ratings from CMTracker FC 27 pages); Bruma removed from Benfica (left; still on Futship). Union Saint-Gilloise was verified from the club main page: Futship matches its 4 Sep 2026 squad table, with 4 players Wikipedia lists as loaned/departed (Barry, Fuseini, David, Leysen) correctly absent.

## Young players (potential)

| | Portugal | Netherlands | Belgium |
|---|---|---|---|
| Players aged 21 or under | 91 | 121 | 134 |
| ...with potential above current ovr | 91 | 121 | 134 |
| ...with potential 85+ (wunderkid-eligible if under 21 in game) | 11 | 7 | 6 |

Potential comes straight from the FC 27 export (or Futship for non-export players), never capped at ovr. The pot field is stored as max(ovr, pot). Wunderkid tag fires for age<21 and pot>=85, so the u21 count above includes 21-year-olds who will not tag.

## Spot checks (top of each squad; ovr/pot, ages as of data date)

- **FC Porto** (prestige 5, 26 players, avg top-16 ovr 79.2, squad wages 951k EUR/wk): Diogo Costa GK 86/88 age 27; Jakub Kiwior CB 82/87 age 26; Jan Bednarek CB 82/82 age 30; Victor Froholdt CM 82/88 age 20; Alan Varela CDM 80/85 age 25; Gabri Veiga CM 80/86 age 24
- **Benfica** (prestige 5, 26 players, avg top-16 ovr 78.8, squad wages 987k EUR/wk): Palhinha CDM 82/85 age 31 (value est.); Vangelis Pavlidis ST 82/83 age 27; Fredrik Aursnes CM 81/81 age 30; Anatoliy Trubin GK 80/85 age 25; Andreas Schjelderup LW 80/86 age 22; Dodi Lukébakio RW 80/82 age 29
- **Sporting CP** (prestige 4, 26 players, avg top-16 ovr 77.4, squad wages 844k EUR/wk): Luis Javier Suárez ST 82/82 age 28 (value est.); Rodrigo Zalazar CAM 82/85 age 27; Maximiliano Araújo LW 81/82 age 26 (value est.); Rui Silva GK 81/81 age 32; Gonçalo Inácio CB 80/85 age 25; Geny Catamo RW 79/82 age 25
- **PSV** (prestige 5, 26 players, avg top-16 ovr 77.9, squad wages 738k EUR/wk): Ivan Perišić LW 81/86 age 37; Mauro Júnior LB 81/83 age 27; Jerdy Schouten CB 80/82 age 29; Sergiño Dest RB 79/82 age 25; Guus Til CAM 78/81 age 28; Lutsharel Geertruida CB 78/81 age 26
- **Ajax** (prestige 5, 26 players, avg top-16 ovr 77.5, squad wages 785k EUR/wk): Julian Brandt CAM 82/85 age 30; Marc-André ter Stegen GK 82/90 age 34; Sofyan Amrabat CDM 79/80 age 30; Marcos Leonardo ST 78/85 age 23; Viktor Tsygankov RW 78/83 age 28; Youri Baas CB 78/82 age 23
- **Feyenoord** (prestige 4, 26 players, avg top-16 ovr 75.2, squad wages 697k EUR/wk): Tsuyoshi Watanabe CB 78/79 age 29; Anis Hadj Moussa RW 77/83 age 24; Luciano Valente CM 77/84 age 23; Sem Steijn CAM 77/82 age 24; Givairo Read RB 76/88 age 20; Jordan Bos LB 76/83 age 23
- **Club Brugge** (prestige 5, 26 players, avg top-16 ovr 74.6, squad wages 657k EUR/wk): Yann Sommer GK 84/87 age 37; Hans Vanaken CAM 81/81 age 34; Brandon Mechele CB 78/78 age 33; Jan Virgili LW 76/86 age 20; Joel Ordoñez CB 76/86 age 22; Carlos Forbs RW 75/85 age 22
- **Anderlecht** (prestige 5, 26 players, avg top-16 ovr 72.4, squad wages 433k EUR/wk): Colin Coosemans GK 76/77 age 34; Adriano Bertaccini ST 75/79 age 26; Andrew Omobamidele CB 74/79 age 24; Ludwig Augustinsson LB 74/77 age 32; Enric Llansana CDM 73/80 age 25; Danylo Sikan ST 72/77 age 25
- **Genk** (prestige 4, 26 players, avg top-16 ovr 72.4, squad wages 491k EUR/wk): Bryan Heynen CDM 79/79 age 29; Junya Ito RW 76/78 age 33; Matte Smets CB 76/84 age 22; Joris Kayembe LB 75/75 age 32; Jeppe Erenbjerg CAM 74/77 age 26; Rafiu Durosinmi ST 74/80 age 23

## Wages

- Capology club weekly bills (EUR) for all 54 clubs are in capology/club_headlines.json. Per-club calibration: the game wage estimate is scaled (k) so the squad total is ~90% of the Capology bill (SHARE), each player capped at 0.97 x the top earner (or 25% of the club bill in Belgium).
- Exact top earners pinned: Portugal and Netherlands (Capology publishes amount). Belgium: Capology publishes the top earner NAME only, so no player is pinned; every Belgian wage is a calibrated estimate. Wages in the _wages_blank variants are blank except pinned top earners.
- Capology wage-bill table (club, bill kEUR/wk, our sum kEUR/wk, k, top earner):

**Liga Portugal**

| Club | Capology bill | Our sum | k | Top earner |
|---|---|---|---|---|
| FC Porto | 1056 | 951 | 0.67 | Santiago Gimenez |
| Benfica | 1097 | 987 | 0.8 | Jhon Durán |
| Sporting CP | 937 | 844 | 0.89 | Luis Suárez |
| Braga | 378 | 341 | 0.56 | Jonas Wind |
| Famalicão | 161 | 145 | 0.39 | Georgios Koutsias |
| Estoril | 132 | 119 | 0.51 | Rafik Guitane |
| Arouca | 98 | 89 | 0.32 | Fally Mayulu |
| Vitória Guimarães | 206 | 186 | 0.61 | Toni Borevković |
| Rio Ave | 191 | 172 | 0.61 | Pedro Amaral |
| Casa Pia | 100 | 90 | 0.35 | Henrique Araújo |
| Alverca | 129 | 116 | 0.46 | Matheus França |
| Gil Vicente | 105 | 95 | 0.44 | Héctor Hernández |
| Estrela da Amadora | 86 | 77 | 0.35 | Joan Jordán |
| Nacional | 70 | 63 | 0.27 | Miguel Baeza |
| Moreirense | 76 | 68 | 0.32 | Maracás |
| Marítimo | 144 | 130 | 0.68 | Rafael Fernandes |
| Santa Clara | 164 | 147 | 0.84 | Gonçalo Paciência |
| Académico de Viseu | 152 | 137 | 0.86 | André Clóvis |

**Eredivisie**

| Club | Capology bill | Our sum | k | Top earner |
|---|---|---|---|---|
| PSV | 819 | 738 | 0.69 | Lutsharel Geertruida |
| Ajax | 872 | 785 | 0.86 | Julian Brandt |
| Feyenoord | 775 | 697 | 0.87 | Reiss Nelson |
| AZ Alkmaar | 327 | 294 | 0.53 | Calvin Stengs |
| NEC Nijmegen | 207 | 186 | 0.48 | Dusan Tadic |
| FC Twente | 213 | 192 | 0.46 | Ramiz Zerrouki |
| FC Utrecht | 269 | 242 | 0.65 | Kevin Paredes |
| SC Heerenveen | 163 | 147 | 0.58 | Dylan Vente |
| Go Ahead Eagles | 99 | 91 | 0.42 | Kjetil Haug |
| FC Groningen | 144 | 130 | 0.51 | Pelle Clement |
| Sparta Rotterdam | 165 | 148 | 0.69 | Bruno Martins Indi |
| Fortuna Sittard | 129 | 116 | 0.63 | Edouard Michut |
| PEC Zwolle | 129 | 116 | 0.58 | Simon Graves |
| Willem II | 121 | 108 | 0.55 | Tonny Vilhena |
| ADO Den Haag | 178 | 160 | 0.83 | Daryl van Mieghem |
| Excelsior | 107 | 96 | 0.55 | Alireza Jahanbakhsh |
| Telstar | 63 | 57 | 0.43 | Marvin Peersman |
| Cambuur | 136 | 122 | 0.79 | Mathieu Maertens |

**Belgian Pro League**

| Club | Capology bill | Our sum | k | Top earner |
|---|---|---|---|---|
| Club Brugge | 730 | 657 | 1.03 | Hans Vanaken |
| Anderlecht | 482 | 433 | 0.96 | Ludwig Augustinsson |
| Genk | 546 | 492 | 1.09 | Rafiu Durosinmi |
| Union Saint-Gilloise | 234 | 210 | 0.45 | Adem Zorgane |
| Gent | 315 | 283 | 0.83 | Pieter Gerkens |
| KV Mechelen | 186 | 168 | 0.59 | Dennis Praet |
| Sint-Truiden | 180 | 162 | 0.59 | Arbnor Muja |
| Standard Liège | 327 | 294 | 0.97 | Marlon Fossey |
| Antwerp | 450 | 405 | 1.62 | Arthur Vermeeren |
| OH Leuven | 184 | 166 | 0.72 | Noë Dussenne |
| Cercle Brugge | 174 | 157 | 0.78 | Dante Vanzeir |
| Charleroi | 194 | 175 | 0.87 | Aurélien Scheidler |
| Kortrijk | 185 | 167 | 0.73 | Brecht Dejaegere |
| Westerlo | 198 | 178 | 0.79 | Botond Balogh |
| Zulte Waregem | 146 | 132 | 0.63 | Anosike Ementa |
| Beveren | 128 | 115 | 0.58 | Bruno Godeau |
| Lommel SK | 215 | 193 | 1.11 | Joey Pelupessy |
| RAAL La Louvière | 77 | 72 | 0.38 | Ismaila Coulibaly |

## Merge checklist (same as Serie A)

1. Paste each *_RAW block into the RAW object of the team-data script (add commas); mod values are in the blocks.
2. Append each *_CLUBS array to TT.CLUBS in order (lg indexes are 6 Portugal, 7 Netherlands, 8 Belgium; confirm they are free in the target version, Serie A uses 5). TT.CLUBS index = firstIndex + position.
3. Add each *_ROSTERS to ROSTERS in the same club order; format Name|NAT|age|POS|ovr|pot|pac.sho.pas.dri.def.phy|valueEURm|wageEURkPerWeek. Blank value = estimated by the game's value formula (see estimated list).
4. Wire each *_CONSTS (LGN, CUPN, WAGEF, MONEYF, LREP, VC) into the per-league tables the game keys by lg index; add the three domestic cups (CUPN).
5. Make sure new nationality codes exist in the game's flag/nation map (many Dutch/Belgian/Portuguese/African codes); the Serie A map covers most.
6. Check short codes do not clash: none of the 54 new club shorts collide with existing club shorts (checked against v3.5 RAW rows) nor with each other. (Nationality codes such as BEN/EST/MAR are separate.)
7. Decide on Belgium 18 vs 16 clubs (see above); decide which wages file to use (main = calibrated for all; _wages_blank = game estimate except top earners).
8. Re-run work/validate.js after merging a changed format (checks 9-field rows, 2+ GK, club count).

## Estimated / not sourced (honest list)

- Values: every player without a Transfermarkt match has a blank value (the game estimates it) and the wage calibration used the VC regression for him. Counts: Portugal 132, Netherlands 98, Belgium 108. Full list below.
- Wages: all except pinned top earners are calibrated estimates (the real per-player wages are paywalled/not reachable on Capology without login). Treat individual wages as approximate; the club totals are the real anchors.
- Ratings: 4 players from CMTracker pages (manual); 89 from Futship only (not in the export), which are real FC 27 ratings but from a Futship snapshot, not the export.
- Squads: Futship snapshot is authoritative with the Wikipedia fixes above; transfers after ~mid-Sep 2026 may be missing. Squads trimmed to 26 (23 minimum, GK rule: at least 2).
- Club colours/patterns and short codes are my own picks (not from a source). Prestige order is judgement: average ovr of top 16 combined with reputation; Anderlecht rates low on current ovr but is kept in the top tier on reputation.
- Belgian Pro League 18 clubs vs 16 in the brief (see above).

### Players with estimated (non-Transfermarkt) value

**Liga Portugal** (132): FC Porto - Samu (80, age 22); Benfica - Palhinha (82, age 31); Benfica - Rafa (80, age 33); Benfica - Gonçalo Moreira (66, age 20); Benfica - Jaden Umeh (63, age 18); Sporting CP - Luis Javier Suárez (82, age 28); Sporting CP - Maximiliano Araújo (81, age 26); Sporting CP - Altimira (77, age 25); Sporting CP - Fresneda (76, age 22); Sporting CP - Issa Doumbia (73, age 23); Sporting CP - Kaique (69, age 23); Sporting CP - Diego Calai (68, age 22); Sporting CP - Jesse Derry (68, age 19); Sporting CP - Flávio Gonçalves (66, age 19); Braga - Jean Baptiste Gorby (74, age 24); Braga - Tommy Marqués (63, age 19); Famalicão - Gustavo Garcia (70, age 24); Famalicão - Leonardo Realpe (69, age 25); Famalicão - Leny Meyer (65, age 22); Famalicão - Tamás Szücs (65, age 21); Famalicão - Mathis Jangéal (64, age 18); Famalicão - Rofino (64, age 23); Famalicão - Gabriel Cabral (62, age 23); Famalicão - Rafael Venâncio (61, age 20); Estoril - Ricard (71, age 26); Estoril - Xavi Sintes (68, age 24); Estoril - Milan Robin (66, age 26); Estoril - Medrano (65, age 26); Estoril - Luís Gomes (61, age 22); Arouca - Barbero (69, age 28); Arouca - Climent (68, age 24); Arouca - Gabrijel Rukavina (66, age 22); Arouca - Leo Shahar (60, age 19); Arouca - Park Si Hoo (56, age 19); Vitória Guimarães - Beni (72, age 24); Vitória Guimarães - Miguel Maga (70, age 23); Vitória Guimarães - Ahmed Sidibé (66, age 24); Vitória Guimarães - João Oliveira (62, age 24); Vitória Guimarães - Patrick Ouotro (61, age 21); Rio Ave - Malik Sellouki (68, age 26); Rio Ave - Vítor Hugo (67, age 24); Rio Ave - Roland Galčík (65, age 25); Casa Pia - Patrick Gilmar Sequeira (73, age 27); Casa Pia - Sebastián Pérez (70, age 33); Casa Pia - Mohamed Salah El Boukammiri (66, age 22); Casa Pia - Alassana Jatta (65, age 27); Casa Pia - Evans Maurin (63, age 25); Casa Pia - Khaly (63, age 22); Alverca - André Vidigal (66, age 28); Alverca - Rayan Lucas (66, age 21); Alverca - Vivaldo Semedo (66, age 21); Alverca - Mofe Jemide (63, age 19); Alverca - Toni Tamarit (63, age 20); Gil Vicente - Héctor (72, age 31); Gil Vicente - Bermejo (68, age 29); Gil Vicente - Martín Fernández Benítez (68, age 23); Gil Vicente - Espigares (66, age 22); Gil Vicente - Walace França (62, age 21); Gil Vicente - Andreas Sejr Lausen (61, age 24); Gil Vicente - Gui Beleza (60, age 19); Gil Vicente - Gui Freitas (60, age 20); Estrela da Amadora - Jeremy Arévalo Mera (66, age 21); Estrela da Amadora - Bénito Souza (63, age 23); Estrela da Amadora - Eddy Gueladan Doué (63, age 20); Estrela da Amadora - Rodrigo Dudok (62, age 18); Estrela da Amadora - Santiago Serra (62, age 19); Estrela da Amadora - Emerson Vanga (60, age 20); Nacional - Song Min Kyu (72, age 27); Nacional - Daniel de la Cruz (67, age 22); Nacional - Ulisses Wilson (67, age 27); Nacional - Williams Kokolo (66, age 26); Nacional - Daniel Júnior (65, age 24); Nacional - Francisco Gonçalves (64, age 22); Nacional - Njoya Abdel (63, age 22); Nacional - Wesley Gasolina (63, age 26); Moreirense - Gilberto (70, age 22); Moreirense - Aranha (68, age 21); Moreirense - Alexandre Parsemain (65, age 23); Moreirense - Leonardo Vonić (65, age 22); Moreirense - Yan Lincon (65, age 24); Moreirense - Manuel Mendonça (63, age 21); Moreirense - Tiago Andrade (62, age 20); Moreirense - Janderson (61, age 21); Moreirense - Michael Dacosta (60, age 21); Moreirense - Pedro Jesus (60, age 18); Marítimo - Nilton Varela (68, age 25); Marítimo - Raphael Guzzo (68, age 31); Marítimo - Simo Bouzaidi (68, age 26); Marítimo - Igor Julião (67, age 32); Marítimo - Paulo Henrique (67, age 29); Marítimo - Romain Correia (67, age 27); Marítimo - Vladan Danilović (67, age 27); Marítimo - Butzke (66, age 27); Marítimo - Mons Bassouamina (66, age 28); Marítimo - Enrique Peña Zauner (65, age 26); Marítimo - Gonçalo Tabuaço (64, age 25); Marítimo - Nathanael Ogbeta (64, age 25); Marítimo - Rodrigo Andrade (64, age 24); Marítimo - Maurice Boakye (63, age 22); Marítimo - Xico (62, age 22); Santa Clara - Matheus Nunes (69, age 25); Santa Clara - Djé Tavares (65, age 23); Santa Clara - Emanuel Moreira (64, age 23); Santa Clara - Tiago Ribeiro (64, age 24); Santa Clara - Cadu Neves (63, age 23); Santa Clara - Daniel Borges (63, age 23); Santa Clara - Tomé Sousa (63, age 19); Santa Clara - João Vasconcelos (62, age 21); Santa Clara - Kamika (61, age 22); Santa Clara - Léo Jacó (61, age 21); Santa Clara - Pedro Jesus (60, age 23); Santa Clara - Sorriso (60, age 20); Académico de Viseu - André Clóvis (72, age 28); Académico de Viseu - André Ceitil (68, age 31); Académico de Viseu - Valery (68, age 26); Académico de Viseu - Brau (67, age 24); Académico de Viseu - Cihan Kahraman (67, age 28); Académico de Viseu - Soufiane Messeguem (67, age 25); Académico de Viseu - Anthony Correia (66, age 27); Académico de Viseu - Mohamed Bouldini (64, age 30); Académico de Viseu - Mortimer (64, age 25); Académico de Viseu - Ewerton (63, age 28); Académico de Viseu - João Guilherme (63, age 25); Académico de Viseu - Marcos Lavín (63, age 30); Académico de Viseu - Nikolaos Michelis (63, age 25); Académico de Viseu - Robinho (63, age 29); Académico de Viseu - Gustavo Costa (62, age 21); Académico de Viseu - Mestanza (62, age 21); Académico de Viseu - Tomás Domingos (62, age 27); Académico de Viseu - Matheus Sampaio (61, age 22); Académico de Viseu - Pedro Barcelos (61, age 30); Académico de Viseu - Gohi Lorougnon (60, age 22)

**Eredivisie** (98): Ajax - Abdellah Ouazane (66, age 17); Feyenoord - F. Kastenmeier (72, age 29); Feyenoord - Tjark Ernst (72, age 23); AZ Alkmaar - Patati (72, age 23); AZ Alkmaar - Bendegúz Kovács (64, age 19); NEC Nijmegen - Willum Þór Willumsson (68, age 27); NEC Nijmegen - Adam Tahaui (66, age 21); NEC Nijmegen - Yassin Moslih (62, age 19); FC Twente - Filip Erik Thorvaldsen (64, age 20); FC Twente - Krzysztof Kurowski (62, age 20); FC Twente - Jordy Bawuah (61, age 19); FC Twente - Lucas Vennegoor of Hess. (61, age 20); FC Utrecht - Alarcón (71, age 22); FC Utrecht - Sergio Padt (70, age 36); SC Heerenveen - Darling Bladi (60, age 22); SC Heerenveen - Clayton Bonevacia (57, age 20); SC Heerenveen - Kirayno Schaken (57, age 17); Go Ahead Eagles - Stefán Ingi Sigurðarson (68, age 25); Go Ahead Eagles - Tomas Galvez (65, age 21); Go Ahead Eagles - Yassir Rahmouni (63, age 20); FC Groningen - Márk Csinger (69, age 23); FC Groningen - Nikolas Brandis (66, age 21); FC Groningen - Pelle Boevink (64, age 28); FC Groningen - Nils Eggens (63, age 21); FC Groningen - Alvin Nordin (61, age 18); FC Groningen - Ryan Metu (57, age 18); Sparta Rotterdam - Rik Suur (57, age 19); Fortuna Sittard - Nick de Groot (64, age 25); Fortuna Sittard - Sven Simons (64, age 22); Fortuna Sittard - K. Reitmaier (58, age 22); Fortuna Sittard - Moussa Gbemou (58, age 19); Fortuna Sittard - Kevin van Burgsteden (57, age 18); PEC Zwolle - Ibrahim Cissoko (67, age 23); PEC Zwolle - Gilles van der Wal (59, age 18); Willem II - Devin Haen (70, age 22); Willem II - Hidde ter Avest (67, age 29); Willem II - Thomas Verheydt (66, age 34); Willem II - Mats Lemmens (65, age 24); Willem II - Jari Schuurman (64, age 29); Willem II - Armin Ćulum (63, age 22); Willem II - Uriël van Aalst (63, age 20); Willem II - Per van Loon (62, age 21); Willem II - Anass Zarrouk (61, age 20); ADO Den Haag - Juho Kilo (68, age 24); ADO Den Haag - Kilian Nikiema (68, age 23); ADO Den Haag - Donát Bárány (67, age 26); ADO Den Haag - Daryl van Mieghem (66, age 36); ADO Den Haag - Evan Rottier (66, age 24); ADO Den Haag - Luka Reischl (66, age 22); ADO Den Haag - Matteo Waem (66, age 26); ADO Den Haag - Niclas Thiede (66, age 27); ADO Den Haag - Jesse Bal (65, age 20); ADO Den Haag - Lasse Wilhelm (65, age 23); ADO Den Haag - Pascal Mulder (65, age 27); ADO Den Haag - Milan Hokke (64, age 23); ADO Den Haag - Sekou Sylla (64, age 27); ADO Den Haag - Illaijh de Ruijter (61, age 20); ADO Den Haag - Jalen Hawkins (61, age 25); ADO Den Haag - Finn de Bruin (60, age 22); ADO Den Haag - Sanyika Bergtop (58, age 19); Excelsior - Celton Biai (67, age 26); Excelsior - Ilano Silva Timas (67, age 24); Excelsior - Jan Plug (66, age 21); Excelsior - Daniel van Vianen (65, age 23); Excelsior - Yacqub Finey (65, age 23); Excelsior - Ágúst Orri Þorsteinsson (63, age 21); Excelsior - Domi (62, age 22); Excelsior - Marlon van de Wetering (61, age 18); Excelsior - Osman Turay (61, age 18); Excelsior - David Garden (60, age 22); Excelsior - Guilliano Cairo (58, age 20); Telstar - Nökkvi Þórisson (65, age 27); Telstar - Sem Valk (64, age 24); Telstar - Abdelnour Soualhia (62, age 25); Telstar - Fabiano Rust (62, age 21); Telstar - Prince Aning (62, age 22); Telstar - Gabi Caschili (61, age 22); Telstar - Noach Shenkman (58, age 20); Telstar - Finn Mulder (55, age 18); Cambuur - Ismaël Baouf (69, age 20); Cambuur - Thijs Jansen (68, age 24); Cambuur - Devid Eugene Bouah (67, age 24); Cambuur - Jason Ceka (67, age 26); Cambuur - L. Plogmann (67, age 26); Cambuur - Ilyes Hamache (65, age 23); Cambuur - Rik Mulders (65, age 26); Cambuur - Iwan Henstra (64, age 20); Cambuur - Nicky Souren (64, age 26); Cambuur - Sami Bouhoudane (63, age 18); Cambuur - Nicolas Binder (62, age 24); Cambuur - Skye Vink (62, age 20); Cambuur - Daan Visser (61, age 21); Cambuur - Wiebe Kooistra (61, age 20); Cambuur - Fabian Kvam (60, age 21); Cambuur - Ethan Apkakou (59, age 20); Cambuur - Morgan Costarelli (58, age 21); Cambuur - Wiebe van der Heide (58, age 20); Cambuur - Danyello Look (57, age 19)

**Belgian Pro League** (108): Club Brugge - Argus Vanden Driessche (63, age 19); Club Brugge - Tian Nai Koren (63, age 17); Anderlecht - Tawfik Bentayeb (71, age 24); Anderlecht - Ilias Koutsoupias (70, age 25); Anderlecht - Marten Winkler (70, age 23); Anderlecht - Jayden Onia Seke (61, age 17); Union Saint-Gilloise - Nohim Chibani (65, age 23); Union Saint-Gilloise - Ilan Hurtevent (63, age 21); Union Saint-Gilloise - Sekou Keita (59, age 20); Union Saint-Gilloise - Keo Boets (58, age 22); Gent - Momodou Lamin Sonko (67, age 21); Gent - El Bachir Ngom (62, age 26); Gent - Lars Cooman (58, age 23); KV Mechelen - Maxim Kireev (62, age 22); KV Mechelen - Marco Decherf (57, age 19); Sint-Truiden - Frederic Soelle Soelle (61, age 20); Sint-Truiden - Rune Verheyden (60, age 19); Sint-Truiden - Jeremy Mbambi (56, age 18); Sint-Truiden - A. Abo Rasain (52, age 22); Standard Liège - Alexis Trouillet (67, age 25); Standard Liège - Laurens Goemaere (65, age 20); Standard Liège - Rayan Touzghar (65, age 22); Antwerp - Álvaro Cortés (66, age 21); Antwerp - Carlos Mejia (63, age 19); Antwerp - Snayder Porozo (62, age 19); Antwerp - Luca Schelfhout (59, age 19); Antwerp - Jeff Godelaine (58, age 19); Antwerp - Modibo Fofana (58, age 18); OH Leuven - Emmanuel Addai (70, age 25); OH Leuven - K. Vroman (67, age 22); Cercle Brugge - Babatunde Akinsola (67, age 23); Cercle Brugge - Joel Ndala (66, age 20); Cercle Brugge - Tayo Adaramola (66, age 22); Cercle Brugge - Erick (61, age 22); Cercle Brugge - Lukas Mondele (59, age 22); Cercle Brugge - Viggo Martens (55, age 19); Cercle Brugge - Yago Lincoln (55, age 23); Cercle Brugge - T. De Bel (52, age 19); Charleroi - Freddy Mbemba (64, age 23); Charleroi - Isaac Cissé (60, age 20); Charleroi - Yoann Cissé (59, age 21); Charleroi - Noah Solheid (57, age 23); Charleroi - Rafaël Teugels (54, age 20); Charleroi - Naël Piron (53, age 18); Charleroi - Arthur Cremer (52, age 26); Charleroi - Boubakar Dembaga (52, age 20); Kortrijk - Jellert Van Landschot (71, age 29); Kortrijk - Ken Masui (68, age 25); Kortrijk - Axel Drouhin (67, age 26); Kortrijk - Matthew Anderson (67, age 22); Kortrijk - Lenn De Smet (66, age 22); Kortrijk - Lennard Hens (65, age 30); Kortrijk - Liam De Smet (64, age 22); Kortrijk - Anthony Philips (61, age 17); Westerlo - Serhiy Sydorchuk (68, age 35); Westerlo - Norman Bassette (67, age 21); Westerlo - Reno Münz (67, age 21); Westerlo - Ibrahim Fofana (62, age 23); Westerlo - Felix Emmanuel Tsimba (60, age 20); Westerlo - Bill Lathouwers (59, age 27); Westerlo - Lucas Mbamba-Muanda (58, age 20); Westerlo - J. Wiegel (57, age 21); Zulte Waregem - Salim Diakité (69, age 26); Zulte Waregem - Zalán Átrok (64, age 20); Zulte Waregem - Hemsley Akpa-Chukwu (61, age 21); Zulte Waregem - Niko Horvat (60, age 17); Zulte Waregem - Franz Tangala (59, age 21); Zulte Waregem - Kewan Vemba (59, age 20); Beveren - Christian Brüls (71, age 38); Beveren - Johannes Schenk (70, age 23); Beveren - Jearl Margaritha (69, age 26); Beveren - Lennart Mertens (69, age 34); Beveren - Sieben Dewaele (68, age 27); Beveren - Viktor Boone (68, age 28); Beveren - Guillaume De Schryver (67, age 29); Beveren - Christophe Janssens (66, age 28); Beveren - Kurt Abrahams (66, age 29); Beveren - Ilyes Najim (64, age 24); Beveren - Ferre Slegers (63, age 21); Beveren - Maxim Deman (61, age 24); Beveren - Noah Mawete Kinsiona (60, age 21); Lommel SK - Ralf Seuntjens (69, age 37); Lommel SK - Dries Wouters (68, age 29); Lommel SK - Lucas Schoofs (68, age 29); Lommel SK - Nicolas Rommens (68, age 31); Lommel SK - Sam de Grand (65, age 22); Lommel SK - Jason van Duiven (64, age 21); Lommel SK - Jhon Banguera (64, age 22); Lommel SK - Stredair Appuah (64, age 22); Lommel SK - Djordje Gordic (63, age 21); Lommel SK - Henry Oware (63, age 22); Lommel SK - Isaiah Dada-Mascoll (63, age 20); Lommel SK - Jesper Tolinsson (63, age 23); Lommel SK - Nikola Ivezic (62, age 23); Lommel SK - Timothy Eyoma (62, age 26); Lommel SK - Elijah Odede (61, age 19); Lommel SK - Matthias Pieklak (61, age 20); Lommel SK - Rik Vercauteren (60, age 25); Lommel SK - Lars Beirinckx (57, age 18); Lommel SK - Emile Vandecraen (56, age 18); RAAL La Louvière - Shaquil Delos (69, age 27); RAAL La Louvière - Mame Ndiaga Wade (67, age 24); RAAL La Louvière - Patrick Nkoa (66, age 27); RAAL La Louvière - Siad Gourville (66, age 26); RAAL La Louvière - Norlan Gillot (61, age 23); RAAL La Louvière - Elias Filet (57, age 24); RAAL La Louvière - Léandro Rousseau (56, age 18); RAAL La Louvière - Mátyás Kovács (55, age 23)
