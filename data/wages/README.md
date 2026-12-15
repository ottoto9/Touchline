# Touchline 4.0: real Capology wages (data only)

Generated 14 Dec 2026 (ET) from the 14 saved Capology league salary pages (2026-27 season; MLS is the 2026 season). **No touchline-v3.x HTML and nothing in /workspace/touchline-site was edited.** Only Capology figures are in the overrides; nothing was invented.

## Headline findings

1. **The game's wage unit is EUR thousands per week, gross fixed salary (bonuses excluded).** Roster field 9 (`wageEURkPerWeek`) is read with `p.wg = Math.max(1, Math.round(+f[8]))`, and it is what `wageFor/wageEst` produce, in the same unit. See "How the unit was confirmed".
2. **Five leagues are fully paywalled on Capology: Belgian Pro League, Segunda División, 2. Bundesliga, Ligue 2 and Serie B.** Every salary, bonus, total and release figure in those five saved pages is the text "Locked" (Belgium 523 of 523 rows, Segunda 574/574, 2. Bundesliga 515/515, Ligue 2 472/472, Serie B 572/572). Name, club, age, position, country, status and contract dates are present, so those players are matched and listed, but **no override can be written for them**: they keep the game's own estimate (already calibrated to ~90% of the real Capology club-page bill by the league builders). I did not try to get around the paywall.
3. Nine leagues have real per-player figures: Premier League, La Liga, Bundesliga, Ligue 1, MLS, Serie A, Liga Portugal, Eredivisie and the Championship.
4. **La Liga, Bundesliga, Ligue 1 and Premier League already hold real Capology wages**: the overrides reproduce the current game numbers to within rounding (median change 0.0% to 0.1%), except the Premier League at about 4% (the game used an older GBP to EUR rate; Capology's 2026-27 page converts at about 1.197 EUR per GBP) and MLS (median 6%, see MLS caveat).
5. **Serie A, Liga Portugal, the Eredivisie and the Championship were club-calibrated estimates (only the top earner was real), and the real figures differ a lot**: median per-player change of 28% to 34%, and 24 (Serie A), 29 (Portugal), 52 (Netherlands) and 52 (Championship) players change by more than 2x. Applying the overrides is worthwhile there.
6. Capology's per-player rows sum to roughly the club-page weekly bill, so the club-page bills the league builders used are consistent with the player data (Serie A 23,684 vs 24,573 EUR k/wk, Portugal 5,222 vs 5,284). The game's current totals are about 0.90 of the bills in the calibrated leagues by design (the builders used a 90% share). After applying overrides, those leagues' totals will sit at about 1.0 of Capology player rows, so **WAGEF/MONEYF for Serie A, Portugal, Netherlands and the Championship (all fitted to the 90% share) can be left or nudged up about 8 to 10%**; this is a judgement call for the coder.

## Files

| File | What |
|---|---|
| csv/<league>.csv (14 files) | Parsed Capology rows, all statuses (Active, Loan, Inactive). Columns in order: player, club, position, age, country, gross_fixed_per_week_eur, gross_fixed_per_year_eur, gross_total_per_year_eur_incl_bonus, contract_expiry, status; then extras: gross_bonus_per_year_eur, position_detail, signed, capology_verified, wage_locked (1 = Locked, figures blank), capology_player_path, gross_fixed_per_week_local, local_currency (the page's own currency: GBP for PL/Championship, USD for MLS, EUR otherwise) |
| wage_overrides.json | The overrides (see format below). 4402 entries |
| matches.csv | Every game player with its Capology match, match stage, confidence and Capology fixed wage (audit trail) |
| unmatched.csv | Game players with no Capology match at their club (210); includes a hint if the name exists at another club |
| moved_club.csv | Game players whose name appears (age within 1) at a different Capology club or league. **Flagged only, not in the overrides** |
| capology_only.csv | Capology players (Active or Loan, not matched to any game player) earning at least EUR 2M a year (fixed or total) in the eight leagues with figures. Use for the roster check |
| capology_only_locked_leagues.csv | Same idea for the five locked leagues; no money column exists, so it lists every unmatched Active or Loan Capology player there |
| club_wage_compare.csv | Per club: game wage total vs Capology player-row total and club-page bill |
| work/ | parse.mjs, loadgame.mjs, match.mjs, build.mjs, cmp.mjs, readme.mjs (re-runnable: `node build.mjs && node cmp.mjs && node readme.mjs` from work/) |

## How the unit was confirmed

- Roster row format (seriea/newleagues/seconddiv READMEs and v3.4 `ROSTERS`): `Name|NAT|age|POS|ovr|pot|pac.sho.pas.dri.def.phy|valueEURm|wageEURkPerWeek`. The game loader (v3.4 line 1585) does `p.wg = f[8] ? Math.max(1, Math.round(+f[8])) : estimate` and flags `p.rw = 1` for real wages.
- Known stars in the game vs the saved Capology page: Mbappé 601.0 vs 601.0 EUR k/wk, Bellingham 440.8 vs 441, Yamal 440.8 vs 441, Rodri 520.8 vs 521, Lautaro 320.6 vs 320.6, Dembélé 349.6 vs 349.6, Kane 544.2 vs 544.2, Musiala 439.0 vs 439.0. So game value = Capology **gross fixed salary per week in EUR, divided by 1,000** (not the bonus-inclusive total; game / (total incl. bonus per week) is about 0.80 across La Liga, Bundesliga, Ligue 1 and Serie A, game / fixed is 1.00).
- Capology's weekly figure is the annual fixed figure divided by 52 (e.g. Rice: 18,669,146 / 52 = 359,022).
- Conversion in the overrides: `wage = round(weekly_gross_fixed_EUR / 100) / 10`, i.e. EUR k/wk with one decimal (the game rounds to an integer on load and floors at 1; a handful of youth rows are below EUR 1k a week and will become 1).

## Parser

- Source is the inline `var data = [...]` array in each `league_*.html` (evaluated in a sandbox with stubbed `accounting.formatMoney` and `moment`), not the visible table. HTML tags and entities are stripped from name, club, country and status. Row counts: PL 693, La Liga 531, Serie A 650, Bundesliga 530, Ligue 1 490, MLS 873, Portugal 548, Eredivisie 486, Belgium 523, Championship 691, Segunda 574, 2. Bundesliga 515, Ligue 2 472, Serie B 572.
- **Arsenal verification:** the hand-read capology_arsenal.txt has 27 lines (26 players plus a TOTAL row). 26 of 26 parsed Arsenal rows equal the hand-read row on weekly fixed, yearly fixed, yearly bonus, yearly total and age (tolerance 1 EUR); mismatches: 0; players missing from the parse: none; extra players in the parse: none.
- Position letters in Capology are F/M/D/K (K = goalkeeper); the CSVs write GK for K.

## Matching

Clubs are mapped first (manual alias table in work/match.mjs; every one of the 272 game clubs resolved to exactly one Capology club). Players are then matched within the club only, in stages, each stage only claims a Capology row once and refuses ambiguous cases:

| Stage | Players |
|---|---|
| exact (accent-stripped, case-folded full name) | 6294 |
| tokenset (same words in another order, e.g. Korean names written family-name first) | 22 |
| subset (game short name or extra middle name vs Capology name, age within 1) | 354 |
| prefix (nicknames and shortenings such as Vini Jr. to Vinicius Junior, Dani to Daniel, age within 1) | 45 |
| surname + age (age within 1, position group compatible) | 39 |
| initial (J. Surname form) | 19 |
| fuzzy (Levenshtein ratio at least 0.8, age within 1) | 13 |
| manual (Danny Namaso = Danny Loader, Savinho = Sávio) | 2 |

I reviewed every non-exact match by hand (the age-equal subset matches only by sampling) and rejected five wrong surname-only pairs (listed in work/match.mjs: Mbow, Herrera, Ngom, Yussi Diarra, López-Pinto); a few remaining medium-confidence ones are nickname truncations in Segunda (Morci, Mada, Bomba, Capa, Capde, Gorrotxa, Cala, Alti), which fall in a locked league and therefore produce no wage anyway. Confidence in the overrides: **high** = exact, tokenset, manual or an age-equal subset; **medium** = anything else; **low** = matched only to an Inactive Capology row (1 player, Serie A).

Cross-club matches are never used for wages. Players whose name appears at another Capology club are in moved_club.csv (5 game players; e.g. Mohamed Touré of Sochaux appears at Venezia, Yassine Benhattab of Montpellier at Nantes).

### Match rates (per league)

| League | Game players | Matched to a Capology row | Rated 75+ matched | Capology wage figure available | Overrides written (high / medium / low conf) |
|---|---|---|---|---|---|
| La Liga | 515 | 493 (95.7%) | 266/266 (100%) | 493 (95.7%) | 493 (469 / 24 / 0) |
| Premier League | 510 | 502 (98.4%) | 385/385 (100%) | 501 (98.2%) | 501 (489 / 12 / 0) |
| Bundesliga | 467 | 460 (98.5%) | 190/190 (100%) | 460 (98.5%) | 460 (456 / 4 / 0) |
| Ligue 1 | 463 | 441 (95.2%) | 154/155 (99.4%) | 441 (95.2%) | 441 (433 / 8 / 0) |
| MLS | 502 | 501 (99.8%) | 38/38 (100%) | 501 (99.8%) | 501 (491 / 10 / 0) |
| Serie A | 513 | 507 (98.8%) | 243/244 (99.6%) | 507 (98.8%) | 507 (499 / 7 / 1) |
| Liga Portugal | 467 | 448 (95.9%) | 63/64 (98.4%) | 448 (95.9%) | 448 (432 / 16 / 0) |
| Eredivisie | 459 | 450 (98%) | 55/56 (98.2%) | 450 (98%) | 450 (442 / 8 / 0) |
| Belgian Pro League | 467 | 456 (97.6%) | 25/25 (100%) | **0 (all rows Locked)** | 0 |
| Championship | 617 | 601 (97.4%) | 37/39 (94.9%) | 601 (97.4%) | 601 (589 / 12 / 0) |
| Segunda División | 571 | 527 (92.3%) | 20/20 (100%) | **0 (all rows Locked)** | 0 |
| 2. Bundesliga | 468 | 462 (98.7%) | 12/12 (100%) | **0 (all rows Locked)** | 0 |
| Ligue 2 | 465 | 433 (93.1%) | 1/1 (100%) | **0 (all rows Locked)** | 0 |
| Serie B | 514 | 507 (98.6%) | 8/8 (100%) | **0 (all rows Locked)** | 0 |
| **All** | 6998 | 6788 (97.0%) | 1497/1503 (99.6%) | | 4402 |

Overall 97.0% of game players (and 99.6% of those rated 75+) have a Capology row at their game club. The remaining 210 are mostly teenage academy/placeholder players and some veterans or free agents Capology does not list (for example Vardy, Antonio, Bissouma, Hateboer, Petagna, Ehizibue). Unmatched rated 75+: Ligue 1 / Paris FC / Moustapha Mbow (75); Serie A / Lazio / Diogo Leite (76); Liga Portugal / FC Porto / Francisco Moura (76); Eredivisie / Ajax / Yves Bissouma (77); Championship / Burnley / Jamie Vardy (75); Championship / Watford / Michail Antonio (75).

## Club wage-bill comparison (game vs Capology)

"Game wage total" is the sum of the roster wage field for the club's players in the files listed in the brief (v3.4 rosters plus the Serie A, newleagues and seconddiv packs). "Capology player-row total" sums the fixed weekly EUR of that club's Active and Loan rows (Inactive rows, players loaned out, are excluded). For the five locked leagues only the club-page weekly bill from the earlier scrapes (newleagues/capology/club_headlines.json, seriea/capology/club_headlines.json, seconddiv/work/cap.json) exists; the Championship bills there are in GBP and were converted at Capology's own rate in the saved page (about 1.197 EUR per GBP). The ratio column uses the player-row total where it exists, otherwise the club-page bill.

| League | Clubs | Game wage total (EUR k/wk) | Capology player-row total, Active+Loan (EUR k/wk) | Capology club-page bill (EUR k/wk) | Game / Capology |
|---|---|---|---|---|---|
| La Liga | 20 | 27,849 | 28,060 | n/a | 0.99 |
| Premier League | 20 | 51,216 | 54,444 | n/a | 0.94 |
| Bundesliga | 18 | 21,125 | 21,498 | n/a | 0.98 |
| Ligue 1 | 18 | 15,747 | 16,024 | n/a | 0.98 |
| MLS | 20 | 7,718 | 7,565 | n/a | 1.02 |
| Serie A | 20 | 22,019 | 23,684 | 24,573 | 0.93 |
| Liga Portugal | 18 | 4,756 | 5,222 | 5,284 | 0.91 |
| Eredivisie | 18 | 4,425 | 4,903 | 4,707 (17 clubs) | 0.90 |
| Belgian Pro League | 18 | 4,457 | locked | 4,950 | 0.90 |
| Championship | 24 | 10,611 | 12,029 | 12,270 | 0.88 |
| Segunda División | 22 | 3,339 | locked | 3,711 | 0.90 |
| 2. Bundesliga | 18 | 4,842 | locked | 5,380 | 0.90 |
| Ligue 2 | 18 | 2,920 | locked | 3,246 | 0.90 |
| Serie B | 20 | 3,668 | locked | 4,077 | 0.90 |

Per club figures are in club_wage_compare.csv. The only club-page bill not matched to a game club is NEC Nijmegen (a name-form difference). The Premier League sits at 0.94 because of the exchange rate, not because wages are missing.

Size of the change if overrides are applied (matched players with a Capology figure, versus the wage currently in the game):

| League | Players | Median change | Changes > 10% | Changes > 2x |
|---|---|---|---|---|
| La Liga | 492 | 0.0% | 1 | 0 |
| Premier League | 500 | 4.1% | 0 | 0 |
| Bundesliga | 458 | 0.1% | 0 | 0 |
| Ligue 1 | 439 | 0.1% | 0 | 0 |
| MLS | 499 | 6.4% | 106 | 1 |
| Serie A | 507 | 30.6% | 427 | 24 |
| Liga Portugal | 448 | 28.2% | 346 | 29 |
| Eredivisie | 450 | 30.1% | 359 | 52 |
| Championship | 601 | 33.6% | 491 | 52 |

## 10 spot checks

| League | Club | Player | Game wage now (EUR k/wk) | Capology fixed (EUR k/wk) | Capology fixed (EUR/yr) | Capology total incl. bonus (EUR/yr) | Status |
|---|---|---|---|---|---|---|---|
| La Liga | Real Madrid | Kylian Mbappé | 601 | 601 | 31,250,000 | 71,670,000 | Active |
| Premier League | Manchester City | Erling Haaland | 603.8 | 628.3 | 32,671,005 | 54,451,675 | Active |
| MLS | Inter Miami CF | Lionel Messi | 468.59 | 441.3 | 22,948,908 | 26,008,762 | Active |
| Serie A | Inter Milan | Lautaro Martínez | 320.6 | 320.6 | 16,670,000 | 20,370,000 | Active |
| Ligue 1 | Paris Saint-Germain | Ousmane Dembélé | 349.6 | 349.6 | 18,180,000 | 27,270,000 | Active |
| Bundesliga | Bayern Munich | Harry Kane | 544.2 | 544.2 | 28,300,000 | 35,380,000 | Active |
| Liga Portugal | Benfica | Jhon Durán | 92.5 | 92.5 | 4,810,000 | 6,730,000 | Loan |
| Liga Portugal | FC Porto | Diogo Costa | 89.7 | 92.5 | 4,810,000 | 5,770,000 | Active |
| Eredivisie | Ajax | Julian Brandt | 75.4 | 75.4 | 3,920,000 | 5,490,000 | Active |
| Championship | West Ham United | Jarrod Bowen | 83.6 | 89.8 | 4,667,286 | 5,834,108 | Active |
| Belgian Pro League | Club Brugge | Hans Vanaken | 55.3 | Locked (no figure) | Locked | Locked | Active |

Haaland's gap is the exchange rate. Messi differs by about 6%: the game's MLS wages were converted on a different basis than Capology's EUR column (cause not verified). Jhon Durán's Capology row at Benfica is a Loan row (EUR 92.5k a week), which equals the pinned top earner the Portugal builder used.

## Parsing caveats

- **Locked data** (above): 5 leagues have no figures at all. In the other nine leagues only 0 to 32 rows each are Locked, almost all Inactive rows (Premier League 32, Serie A 28, Bundesliga 6, Ligue 1 7, Championship 8). The only matched game player with a Locked row in those nine leagues is Savinho (Tottenham, Capology name Sávio), who therefore keeps the game's estimate.
- **MLS:** the page is the 2026 season, not 2026-27 (the MLS calendar year). Capology's EUR columns are its own conversion of USD figures (Messi: USD 25,000,000 a year = EUR 22,948,908). The per-week figure is the fixed (guaranteed base) salary divided by 52; MLS guaranteed compensation (which includes some bonus-type items) shows up as the separate bonus column. The CSV has gross_fixed_per_week_local in USD for reference. The Capology list has 30 clubs; the game has 20 (the other 10 appear only in capology_only.csv).
- **Bonuses:** the overrides use fixed pay only (matching the game's unit). `total_per_year_eur` (fixed + estimated bonus) is stored in each override entry if the coder wants to model bonuses. Capology bonuses are estimates, not official.
- **Inactive rows:** Capology keeps a player on his parent club's page as Inactive while he is on loan; these rows can carry a different (often stale or partial) figure than the loan row (for example Marmoush at Man City Inactive vs at Tottenham on Loan). The matcher prefers Active, then Loan, then Inactive at the game club. Inactive rows are excluded from the club totals above.
- **Loan rows:** a Loan row sits at the host club with the salary Capology lists there. Game players on loan at their game club match that row (44 La Liga, 83 Serie A etc. rows exist in the saved pages).
- **Estimates:** every Capology figure is described by Capology itself as an estimate ("verified" green tick vs grey in the CSV column capology_verified).
- Youth and rounding: some rows are below EUR 1k a week (for example Kabia, 0.6); they are in the overrides unchanged and the game's floor of 1 applies on load.
- Capology ages are as of the page date; the game's ages come from the data packs. Age differences of 1 are common; the matcher tolerates 1.
- Names: HTML entities were decoded (Cote d'Ivoire etc.).

## Merge instructions for the coder

1. Read wage_overrides.json. Structure: `{ "_meta": {...}, "<league label>": { "<game club name>": { "<game player name>": { "wage": 359.0, "capology": "Declan Rice", "conf": "high|medium|low", "match": "exact|subset|...", "status": "Active|Loan|Inactive", "total_per_year_eur": 24269889, "fixed_per_year_eur": 18669146, "expiry": "2031-06-30", "capology_club": "Arsenal" } } } }`. League labels are the game labels: Premier League, La Liga, Bundesliga, Ligue 1, MLS, Serie A, Liga Portugal, Eredivisie, Belgian Pro League, Championship, Segunda División, 2. Bundesliga, Ligue 2, Serie B (only the first eight and the Championship have entries).
2. The `wage` value is already in the roster unit (EUR thousands per week, gross fixed). Replace field 9 of the roster string `Name|NAT|age|POS|ovr|pot|stats|valueEURm|wage` for each matching (league, club, name). Apply **high and medium**; skip **low** if you want to be conservative (1 entry). Keep the player name and club exactly as in the roster string; keys use those exact strings.
3. Players with no entry (unmatched, moved club, or in a locked league) **keep the game's own estimate**. Do not zero them and do not copy a wage from another club.
4. Minimal Node snippet (roster strings are `;`-separated per club):

```js
const ov = require('./wage_overrides.json');
function applyWages(leagueLabel, clubName, rosterStr) {
  const o = (ov[leagueLabel] || {})[clubName] || {};
  return rosterStr.split(';').map(r => {
    const f = r.split('|'); const hit = o[f[0]];
    if (hit && hit.conf !== 'low') f[8] = hit.wage.toFixed(1);
    return f.join('|');
  }).join(';');
}
```

5. Optional: after applying, the AI wage-formula constants WAGEF for Serie A (0.85), Portugal (0.40), Netherlands (0.45) and the Championship (0.71) were fitted to the 90% share, so the real totals are about 8 to 10% higher; consider scaling those up by about 1.1 so new signings and renewals stay in line with the real scale. The five locked leagues keep their current constants.
6. `p.rw=1` (the real-wage flag) will now apply to the overridden players because field 9 is non-empty; that was already true for those packs, which wrote a calibrated value in field 9 (the pinned top earners are the only truly real ones there).

## Surprises worth knowing

- Five of 14 leagues are paywalled on Capology (see top). The earlier README claims that per-player wages are "not reachable" are therefore right for those five but not for Serie A, Portugal, Netherlands and the Championship, where the saved pages do carry full figures.
- Capology lists some star players at clubs the game puts elsewhere or omits entirely; see capology_only.csv (for example Breel Embolo at Atlanta United, Allan Saint-Maximin at Charlotte, Thomas Müller at Vancouver, Alexis Sánchez at Montreal, Timo Werner at San Jose, Alessio Romagnoli and Patric at Lazio, David Alaba at Udinese, Ben Davies at Tottenham, Max Dowman at Arsenal, Gabriel Slonina at Chelsea). MLS and the Italian clubs account for most of the roster gaps.
- Game MLS wages are about 6% off Capology's on average and 22 players are off by more than 25%.
