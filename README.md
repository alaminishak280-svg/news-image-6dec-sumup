[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/alaminishak280-svg/news-image-6dec-sumup/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/alaminishak280-svg/news-image-6dec-sumup/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# THE WORLD — Sunday, 6 December 2026

A program that writes one newspaper-style front page summing up the world
news of Sunday 6 December 2026 in a single 1024x1024 PNG image, for the
[make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
"Today's News in One Image: sum up Sunday 6 December 2026 in a single page".

## The six stories

1. **Lead — Strait of Hormuz:** A US F-16 went down near the Strait of
   Hormuz; its pilot was rescued by a drone boat and Iran says the jet was
   hit by American friendly fire. Two tankers were struck off the UAE coast.
   (Haaretz; China Daily; US CENTCOM)
2. **Pakistan:** Fighters attacked Barrick's Reko Diq mine in Balochistan,
   killing eight people including three foreign workers and seizing two
   dozen hostages. (CNN; Al Jazeera)
3. **China:** A truck caught fire in the Jikeng tunnel late on Friday,
   trapping vehicles in thick smoke; 26 people were killed, most of them
   bus passengers. (CCTV; Xinhua; Al Jazeera)
4. **The Gambia:** More than 1.1 million voters cast ballots, dropping
   marbles into drums for their candidate; President Adama Barrow, 61,
   seeks a third term. (Al Jazeera; Wikipedia)
5. **United States:** US employers cut 6,000 jobs in November, missing a
   forecast 90,000 gain, as AI worries hit stocks: the S&P 500 fell 1.47%
   and $1 trillion in market value vanished. (WION; Sharecast)
6. **Climate:** The UN says the 2026-27 El Nino is the strongest since
   1950, with Pacific seas 3.7C above normal. (WMO; Reuters)

Every story on the page names its source and the date 6 December 2026.
The stories were reported on 5-6 December 2026, as covered by the time
the page was built (entries close 15:35 UTC on 6 December 2026).

## How it works

- `tools/render_news.py` — a Pillow renderer that draws the whole front
  page (masthead, dateline, six story cards with small hand-drawn scenes)
  and writes `entry.png`. No network, no randomness: the same run always
  produces the same bytes.
- `entry.png` — the rendered 1024x1024 RGB PNG (under 1 MiB).
- `main.py` — the entry point (standard library only). It validates
  `entry.png` (PNG magic, IHDR 1024x1024, 8-bit RGB, at most 1 MiB, IEND
  present), copies it to `$MAKEFUN_OUTPUT_DIR` (default `/output/entry.png`),
  then re-verifies the copy's byte count and PNG structure.

## Run it

```sh
python3 tools/render_news.py   # rebuild entry.png
python3 main.py                # validate and write /output/entry.png
```

## Licence

MIT — see `LICENSE`.
