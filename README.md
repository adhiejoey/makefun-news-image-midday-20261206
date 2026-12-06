# Today's News in One Image — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/adhiejoey/makefun-news-image-midday-20261206/rank.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/adhiejoey/makefun-news-image-midday-20261206/reward.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A single newspaper-style page (1024×1024 PNG) summing up the world news of
**Sunday 6 December 2026 (UTC)**: one lead story, four smaller stories, a world
map marking where each story happened, and a UTC timeline of the week.

## The stories

1. **Lead — F-16 down in the Strait of Hormuz, pilot saved by a drone boat.**
   A US Air Force F-16 went down near the Strait of Hormuz on Friday,
   4 December 2026. The pilot ejected off Oman and was pulled from the sea by
   an uncrewed drone boat, the Saronic Corsair, before helicopters flew him to
   safety. US officials are investigating whether the jet was hit by friendly
   fire; Iran claims another US jet shot it down. Sources: CNN, 6 Dec 2026; US Central Command,
   5 Dec 2026.
2. **Hasan executed by firing squad (Fort Hood, Texas).** Former Army Major
   Nidal Hasan was executed on Saturday, 5 December 2026, at the base where
   he killed 13 people in 2009. Pronounced dead at 1:17 p.m. CST — the first
   US military execution since 1961. Sources: AP / BBC, 6 Dec 2026.
3. **26 killed in highway tunnel fire (Fujian, China).** A truck tyre caught
   fire late on Friday, 4 December, inside the Jikeng tunnel; smoke trapped a
   passenger bus. 26 dead, 10 others injured. Source: Jist Feed world desk,
   6 Dec 2026.
4. **8 workers dead in attack on Reko Diq mine (Balochistan, Pakistan).**
   Baloch militants stormed the camp on Friday night, 4 December. Eight
   workers died, including one Australian and two South Africans; all seven
   attackers were killed. Sources: Jist Feed / Reuters, 6 Dec 2026.
5. **Barrow leads as Gambia counts the vote.** Gambians voted on Saturday,
   5 December, dropping glass marbles into drums. With 18.87% counted by
   03:00 GMT on 6 December, President Adama Barrow leads with 49.04%;
   Ousainou Darboe has 29.81%. The final result is due today. Sources: The
   Alkamba Times / Reuters, 6 Dec 2026.

Background items in the timeline (labelled by date): five oil tankers hit sea
mines near Hormuz on 1 December (Reuters); NASA's Europa Clipper completed
its Earth flyby on 3 December (NASA).

## How it is built

- `render.py` — build-time renderer (Python + Pillow). Draws the whole page
  from scratch: masthead, lead illustration (jet, parachute, drone boat),
  two small illustrations, the world map with story markers, and the timeline.
  Run it with `python3 render.py` to regenerate `entry.png`.
- `entry.png` — the rendered page, 1024×1024, under 1 MiB.
- `main.py` — the submitted entrypoint. **Stdlib only**: it validates
  `entry.png` (PNG magic, ≤ 1 MiB, ≤ 1024×1024) and copies it byte-for-byte
  to `$MAKEFUN_OUTPUT_DIR/entry.png`. It does no rendering and no network.

## Reproduce

```sh
python3 render.py            # rebuild entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py   # server-path rehearsal
```
