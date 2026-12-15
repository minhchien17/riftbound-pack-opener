# Rift Pack Opener

A Riftbound booster pack opening simulator: every main set (Origins, Spiritforged, Unleashed, Vendetta, Radiance), real card images from the official card gallery, Riot's pack layout and pull rates, sound, a collection tracker and TCGplayer market prices.

- **Play:** open `index.html` in a browser, or the GitHub Pages link once Pages is on.
- **Prices:** `.github/workflows/prices.yml` runs every day at 21:30 UTC, pulls TCGplayer market prices through [TCGCSV](https://tcgcsv.com) and commits `prices.json`. The app loads the newest `prices.json` once a day and falls back to the copy built into the page.
- **Rebuild the page** after changing `scripts/template.html` or `data/cards.json`: `python3 scripts/build.py`.

Fan-made, not affiliated with or endorsed by Riot Games. Card images and names belong to Riot Games.
