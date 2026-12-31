# Touchline

Single-file mobile soccer career game (4.8).

14 leagues: La Liga, Premier League, Bundesliga, Ligue 1, MLS, Serie A, Liga Portugal, Eredivisie and the Belgian Pro League, plus five second divisions (Championship, Segunda, 2. Bundesliga, Ligue 2, Serie B) with promotion, relegation and play-offs. The Champions Cup has 32 clubs.

## Saves

Careers are saved in this browser's IndexedDB (database `touchline`, gzip-compressed). A career from 3.x (`localStorage` key `touchline31.save`) moves across automatically the first time 4.0 opens, and the new leagues join at the start of the next season.

Club > Settings has **Export save code** and **Import save code** for backups or moving a career to another device. Safari on iPhone and iPad can clear site data after about a week without a visit, so export a code now and then.

## Data

Player data comes from the files under `data/` (see the README files there). `tools/merge_data_40.py` is the one-off script that merged them into `index.html`.

`data/photos.js` maps players to freely licensed Wikimedia Commons photos. Rebuild it with `python3 tools/build_photos.py`. The game still runs if that file is missing: every player then gets the same grey silhouette.

## Crest pack

Club > Settings > **Load crest pack** accepts a `.zip` or image files (PNG, SVG, WebP, JPG) from the device. Name each file with the club key from `tools/crest-pack-template.csv`, for example `liverpool.png`. A `manifest.json` may map club keys to filenames. **Download crest template** saves that list from the game.

The pack is stored only in this browser's IndexedDB. It survives reloads, stays out of career saves and save codes, and is never uploaded. **Remove crest pack** deletes it. Clubs without a matching file keep the original drawn crest.

## Home screen

Add to the home screen with `manifest.webmanifest`, `apple-touch-icon.png`, and `icon-512.png`.

## Drop in a new game build

Replace `index.html` with the new single-file build. Leave the manifest and icons where they are unless that build changes their names.
