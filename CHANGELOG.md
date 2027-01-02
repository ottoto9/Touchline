# Changelog

## 4.8

### Pictures and badges
- Real player photos where a freely licensed Wikimedia Commons image could be matched by name, age and nationality. Credits are on the player profile and in Club › Settings › Photo credits.
- Everyone else, including academy players and photos that fail to load, gets the same grey head-and-shoulders silhouette.
- Club badges are richer original drawings, still not official crests.
- Pictures show on the squad list, Starting XI, profiles, transfer search and negotiations. They do not reveal hidden scouting ratings.
- Club badges and player pictures now use an original Ultimate Team-style treatment: glossy badges in each club's colours, and shield cards whose bronze, silver, gold or elite tier follows only the overall the manager is allowed to see.
- Player cards use an original modern shield layout: rating and position, flag and crest, a large feathered photo or silhouette, a name band, and six stats in two columns. List rows use a small round portrait.
- Photo matching now treats Dutch nationality correctly, rejects a one-word name that only matches a nearby birth year, and uses a verified portrait of Alisson Becker.
- Club > Settings can load a crest pack from the device. The pack stays in this browser and is not part of save codes. `tools/crest-pack-template.csv` lists every club key.
- Player photos fade into the card colour on the left and under the name band, including on Starting XI mini-cards.

## 4.7.1

### Fixes
- Transfer search: on iPhone, tapping a filter box or dropdown no longer loses focus, so you can type a name and change filters again. The haptic tick from 4.7 was stealing focus; form fields no longer tick.
- Transfer search: the Pos dropdown now filters by position. It never worked before.

## 4.7

### Haptics
- A light haptic tick when you tap a button, tab or menu item, including the match screen.
- Works on Android phones, and on iPhone with iOS 18 or later (in Safari or as a Home Screen app).
- Turn it off in Club › Settings › Haptics. The setting is saved on your device.

## 4.6

### Scour for talent
- **Scour for talent** replaces the league sweep. You send your chief scout to a country, and he covers its top two divisions (about two-thirds of the finds come from the top flight). He files light reports on players you have no reports on.
- Pick what he looks for:
  - **Pure Prospects (15–19):** 12 players for 10 points. A mix of the country's best teenagers and plenty who will not make it: more busts than gems. The scout's read on a teenager's potential leans optimistic, especially for the weaker ones.
  - **Wunderkids (U23):** 6 high-potential players who are already decent (overall 68+), for 12 points. A higher floor, but fewer of them.
  - **Late Bloomers (U28):** 10 players aged 22–27 who have not peaked, for 10 points. Leans toward late developers, but not only them.
  - **Proven Talent (24–31):** 10 players at or near their peak, for 10 points. Better than most of your squad but not better than your best player.
- Reports list the players and link to the new **Discoveries** list.

### Discoveries
- Club Ops › Scouting has a **Discoveries** list of every player your scouts have reported on. Filter it by Scour for talent type and by position, and sort it by potential, overall, age or newest.
- Each row shows the player's report level and value, with a button to upgrade the report.

### More scouting fog
- **Unscouted players:** overall shows as a 10-point range. Value and potential are unknown.
- **Light report:** overall within a 4-point range, the scout's read on potential, value ±25%.
- **Half report:** exact overall, value ±10%. **Full report:** everything exact.
- **Famous players:** now come with a free light report. You no longer see their exact overall and value without scouting them.
- Light reports come only from Scour for talent. On a profile you can buy a half report (6 points) or a full report (8). If you already have a light report, they cost 2 and 4. Scouting in your own league is still cheaper.

## 4.5

### Club Ops
- New **Club Ops** tab in the bottom bar. It brings together everything you invest in off the pitch: Coaching, Training and Scouting.
- The overview shows each department's level, its points and what it costs compared with your usual staff. Tap a card to manage it.
- The scouting network and league sweeps moved here from Transfers › Scouts. The scouting-points bar on Transfers links straight to it.
- Club › Staff is gone; coaching and training now live in Club Ops.

### Mail on Home
- The Inbox tab is gone. Mail is now part of Home.
- **Needs you:** up to three messages waiting on a decision, each with a Respond button, plus a count of the rest.
- **Latest mail:** the four newest messages, with a link to all mail.
- All mail has filters: Needs you, Transfers, Scouting and Club.
- The unread badge sits on the Home tab. Sims that stop for a decision now open on Home.

## 4.4.1

### Match screen
- **Swipeable panels:** during a match the screen fits on one page. Swipe left and right (or tap the tabs) between Stats, Feed and Team while it's running. At half-time the panels are Team, Tactics, Stats and Feed.
- **Compact score bar** and stats rows, and the speed controls and Make a sub button on one row.
- **Floating bench:** tap any player in the Team panel and your bench slides up from the bottom as a sideways-scrolling row, best fit first, with position, rating and form. Tap a card to make the sub. Nothing on the page moves.
- Tapping a player while the match is running pauses it and opens the bench.
- Half-time tactics (formation, style, intensity, pressing) sit in their own panel, with the opponent's style and what beats it.
- Your panel and scroll position stay put while the match updates.

## 4.4

### Lineups
- **Your XI sticks:** the lineup you pick is now your preferred XI. If a starter is injured, only his position gets a stand-in (the best fit, with bench players preferred), and he goes straight back in when fit. Before, one injury replaced your whole lineup with an automatic pick for good.
- **Stand-ins are shown:** the Starting XI screen and the match-day screen list who is covering for whom, and when the missing player is due back.
- **No more surprise resets:** signings, loans and the start of a new season no longer reset your lineup. Players who leave are replaced in their position only.
- **Auto pick finds the best XI:** it counts secondary positions, uses form to break ties, and swaps players until no change makes the team stronger. For example, at Chelsea it now starts Cole Palmer, whom the old auto pick left out. AI clubs use it too.

### Injuries
- About 40% fewer injuries that cost playing time, roughly 10 to 16 a season for a top club (it was 19 to 27).
- Most knocks are now played through: the player stays available, slightly below his best for a match.
- Injured players in played matches are always replaced straight away by the best fit for the position. This no longer uses up your automatic subs.
- Quick-simmed matches can now have injuries during the match too. The best fit comes on, and the result screen shows who went off and who replaced him.

### Play styles
Mentality is replaced by six play styles plus a separate intensity setting.
- **Styles:** Possession, Counter-attacking, Catenaccio, Wing play, Direct and High press. Each one changes how many chances you create and how many you concede.
- **Style fit:** each style draws on different attributes in your XI, for example pace for Counter-attacking, passing and dribbling for Possession, and wingers plus a strong striker for Wing play. The Tactics screen shows a fit % for every style with your strength and weak spot. A good fit gives a small boost; a poor fit costs a little.
- **Matchups:** every style beats two others and loses to two. Possession beats Catenaccio and Wing play. Counter-attacking beats Possession and High press. Catenaccio beats Counter-attacking and Direct. Wing play beats Catenaccio and High press. Direct beats Counter-attacking and Wing play. High press beats Possession and Direct.
- **Opponents have styles:** every AI club picks a style that suits its squad and has its own identity. The next-match card and the match-day screen show how they play, which styles beat them, and let you switch style and intensity before kick-off.
- **Intensity:** Cautious, Balanced or Go for it, on the Tactics screen, before kick-off and at half-time.
- **Half-time:** change style as well as formation, intensity and pressing.
- **High press:** creates the most chances, but players tire after the break and pick up more knocks.
- **Familiarity:** a new style takes 3 to 4 matches to bed in. Styles you stop using fade slowly.
- **Recruitment:** scouted player profiles show which styles a player suits. Transfer search has a Style filter to show players who fit yours.
- Old saves: Defensive becomes Cautious, Attacking and All-out attack become Go for it, and your club starts on the style that best fits its XI.

### Transfers
- **Pull out of talks:** a new button in any transfer or pre-contract negotiation ends the talks after you confirm. The club or agent won't reopen talks for 7 days during the window.

## 4.3

### Transfer windows, day by day
The summer and January windows now run one day at a time.
- **Window first:** while a window is open, Home leads with a window panel. It shows the day (for example day 12 of 60), the days left to the deadline, your talks and the latest deals. The next match card sits below it.
- **Next day, Sim 1 week, To deadline day:** sims stop for replies, bids for your players, loan offers and your matches. On deadline day, **Shut the window** closes it.
- **Replies take time:** a bid to a club or a contract offer to an agent gets its answer one or two days later, delivered to your inbox. Board checks (budget, wage cap, spending rules) still answer straight away.
- **Several talks at once:** you can work on deals with several clubs at the same time. Each one keeps its own history, and the panel shows whose move it is.
- **Deadline:** on deadline day, answers come within hours. Offers still unanswered when the window shuts fall through.
- **Deadline-day rush:** AI clubs do extra business on the last day.
- The header date now moves day by day during the window.
- Contract renewals, and pre-contract talks outside the window, are still answered on the spot.

## 4.2

### Manager record
New card at the top of Club › Records:
- **Career totals:** seasons, clubs managed, trophies, league W-D-L, win rate and goals. It includes the current season so far.
- **Trophy cabinet:** every trophy grouped by competition, with the seasons you won it.
- **By club:** seasons, W-D-L, win rate, best finish and trophies for each club you've managed.
- **Season bests:** most points, most wins, best goal difference, longest unbeaten run, longest winning run and your current unbeaten run.
  - Runs count all competitions. In an existing save, they start from the most recent 80 matches.

### Contracts and free agents
- **AI clubs keep their key players:** renewal now depends on how important a player is.
  - Regular starters re-sign 98% of the time, rotation players 88% and fringe players 65%.
  - Older players are less likely to get a new deal, and young high-potential players more likely.
  - Before, every expiring contract was a flat 80% roll.
- **Pre-contracts:** most good players (78+) who do leave have already agreed a move when the summer window opens.
- **AI clubs sign free agents:** from week 2 of each window, AI clubs sign good free agents who would improve their squad and fit their wage budget. Bigger clubs get first pick.
- **Result:** in testing, the summer free-agent pool went from up to 80 players rated 80+ (including 90-rated stars) to 0–5. All of them were signed before the window closed.
- **Existing saves:** the backlog of free agents clears during your next transfer window.

### Pre-contracts
- **Opens in January:** AI clubs decide which expiring players to keep. Players they don't renew can sign a pre-contract with another club.
- **Your offers:** open a player's profile and tap **Pre-contract (free in summer)**. You only agree his wage and contract length, with no fee. He joins you when the summer window opens, and his wage starts then.
- **Willingness:** stars won't sign for a much smaller club. A ✍ marker shows players who have already agreed a move.
- **AI clubs:** they sign pre-contracts too, so the best players go quickly. Good players only move to clubs of similar stature or bigger.
- **Your own players:** from February, rival clubs can sign your expiring players on pre-contracts. You get an inbox warning in January listing them, so renew anyone you want to keep. If a player with a pre-contract is sold in January, the agreement is cancelled.

### Search
- **New Contract filter in Transfers › Search:** Ends this season, Ends next season, or Open to pre-contract.

### Youth development
- **Bell-curve potential:** academy prospects now get potential from a bell curve instead of tiers that handed out 90+ potential freely.
  - A better academy and a bigger club shift the curve up, but 85+ potential is rare.
  - Before, an elite academy at a top club gave 5% of prospects 90–94 potential and 10% 85–89.
- **Fewer gems, more busts:** the chance of a big potential jump is lower, and the jumps are smaller (+3 to +7). Stalls are more common.
- **Steadier growth:** playing time still raises potential, but more slowly.
- **AI youth players:** potential now builds on their current rating plus a bell curve, with more upside at bigger clubs. Before, it was their rating plus a flat 6–16, which created a lot of 90-rated youngsters.
- **Result (simulated, 14 seasons at Barça with an elite academy, every prospect taken):**
  - Academy graduates who become solid first-teamers (peak 80+) average about 82–83.
  - About 1–2 reach 85–89, and 90+ is very rare. Before, 9 reached 85+ and 3 reached 90+.
  - The world's elite stays about steady (11 players rated 90+, as at the start).
- **Existing saves:** current players keep their ratings. The new rules apply to future prospects and development.

### Contract renewals
- **Demands start from the current wage:** a player asks for his current wage plus part of the gap to his market rate. That's 60% of the gap normally and 80% in his final year, so renewing early is cheaper. He always asks for at least a 5% raise if his market rate is higher. Older players whose market rate has dropped can accept a small pay cut.
- **Realistic market rate:** renewals use the same wage formula as the rest of the game, which is fitted to real wages. The old formula rose steeply at the top end.
- **Loyalty discount:** players ask 2% less per season at the club, up to 12%. Academy graduates get another 3%.
- **Key players:** the board lets you go up to 5% over the wage budget to renew one of your top three players. The league wage cap still applies.
- **Example:** at the start of a Barça career, Pedri asks €310K a week instead of €362K. A 93-rated Pedri in his final year, after 6 seasons at the club, asks about €365K instead of about €515K.
- The renewal screen shows his current wage, any loyalty discount and the key-player allowance.

### Scouting and transfer fees
- **Scout reports come in three depths:** light (4 points), half (5) and full (8). They cost less for players in your own league and for free agents. Upgrading a report pays the difference.
  - **Light:** overall within a couple of points, a wide potential range, value within ±20%.
  - **Half:** exact overall, potential within a few points, rough attributes, value within ±10%.
  - **Full:** exact attributes, potential, value and asking price.
  - A 40-point lump covers about 5 full, 8 half or 10 light reports.
  - Reports stay valid for a season.
- **League sweep:** costs 10 points and gives light reports on six of the best under-25s in a league.
- **Values are hidden until you scout:** unscouted players show a ballpark value (±35%) and asking price. Well-known players' values are public.
- **Scouting pays off in negotiations:**
  - With a full report, the selling club asks about 5% less.
  - Without any report, it asks about 10% more. A light report means about 6% more, and a half report 3%.
  - For well-known players, value is public, but clubs still ask 3% more unless you have a full report.
- Search filters and value sorting use the estimate, so they don't reveal true values.

### Other
- Saves from 4.1 load automatically.
- The negotiation header no longer shows a player's true overall before he has been scouted.

## 4.1

### Secondary positions
- Players now have real alternate positions, taken from FC 26 data for about 5,700 players. Generated players get alternates based on their stats.
- A player in a secondary position plays at full strength, with no penalty.
- Alternate positions show on the player profile ("Also plays"), in the squad list and in the Starting XI.
- Suggested subs take secondary positions into account.

### Scouting
- **Hidden ratings:** other clubs' players show an estimated overall (e.g. "~80"). Their attributes and potential stay hidden until you scout them.
  - Famous players and well-known wonderkids are always visible.
  - Estimates are tighter for players in your own league.
- **Scouting points:**
  - A large lump sum arrives at the start of the summer window, and a smaller one in January.
  - A light weekly drop of 1 point comes in all season.
  - Weekly points stop building at 30. Anything above 30 is lost when a window closes, so spend your lump sums.
- **Scout reports:** one player costs 2–3 points. A league sweep costs 10 and reports on six under-25s.
  - A full report shows exact attributes and potential.
  - It stays valid for a season.
- **Scouting network:** an investment that sets the size of your lump sums. It goes Local → Regional → National → Continental → Global.
  - Upgrading is paid from the transfer budget, plus yearly upkeep.
  - Bigger clubs start at a higher level.

### Staff: Coaching and Training
Two new departments, found in Club › Staff:
- **Coaching (the whole squad):**
  - Passive growth bonus for the squad.
  - **Squad session:** a growth boost for every young player not yet at their potential, with a cooldown of about 6 weeks.
  - **Tactical drills:** +1 team strength for about 3 weeks. Useful before big matches.
- **Training (individual players):**
  - **Focus session:** a large growth boost for one player.
  - **Learn a position:** teach a player a new secondary position.
  - **Veteran care:** halves a player's age decline for the season.
- Each department earns its own weekly points. Higher levels give more points and a higher cap.
- **Costs:** upgrades are paid from the transfer budget. Upkeep is charged each summer, only for levels above your club's default.

### Other
- Saves from 4.0 load automatically.
- Fixed a layout bug where some buttons were stretched too wide.

### Balance (600 simulated seasons)
- Full staff investment is worth about +2.5 squad OVR compared with no investment, and it doesn't snowball over time.
- Scouting estimates are usually within 2 OVR of the true rating.
- About 1 in 8 scouted signings turns out to be a bust.
