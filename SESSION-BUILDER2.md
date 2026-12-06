# SESSION-BUILDER2 — makefun-news-image-midday-20261206 (independent revision)

Second builder session, Sunday 6 December 2026 (WIB). Independent
verification + revision of builder 1's entry (HEAD eaa79b8). Builder 2
re-read the finished image at full size and in zoomed crops, re-checked
the facts against the web itself, and made real revisions in `render.py`
(never a copy of the morning news-image generator — this `render.py` was
written from scratch by builder 1 and only revised here).

## 1. Visual verification (full page + zoomed crops)

Checked at 1024x1024 and in 2x crops of the lead art, right column, map
and timeline. Masthead, kickers, headlines, body copy, sources, timeline
and footer are all readable; hierarchy (one lead + four smaller stories)
is clear; no body text is cut off or overlapping — except the defects
below.

### Findings (all fixed in this session)

1. **Drone boat invisible (lead art, worst defect).** The Saronic Corsair
   was drawn at `by = y0 + 168`, i.e. 4 px above the bottom of the art
   panel: its hull sat under the black caption bar and the rest was a
   white boat on the white page below the panel. The caption says "a drone
   boat reaches the pilot first" but no boat could be seen — the story's
   unique hook was missing from the picture. The sea's wave arcs also
   bled below the panel (rows at y0+150/+174), showing as faint arcs
   under the caption bar. FIX: boat moved into the sea band
   (`by = y0 + 132`, hull/cabin/mast/wake all between the sea top and the
   caption bar), white hull given a dark outline so it reads on the blue
   sea; wave rows moved to y0+118/+130/+142 so none leaves the panel.
2. **Map labels collided.** "Reko Diq, Pakistan" was offset dx=-118 from
   its marker, so it printed on top of "Banjul, The Gambia" — the two
   labels overlapped mid-word in the zoomed crop. FIX: Reko Diq label
   moved to below its marker (dx=-60, dy=+14); "Strait of Hormuz" nudged
   dx 9 -> 12 so it clears its dot. All five labels now read cleanly.
3. **Tunnel truck was a thin red strip.** The truck silhouette was 4 px
   tall and almost entirely hidden behind the caption bar, so the flames
   looked like they floated. FIX: truck thickened to 12 px
   (ty = y1-32), cab raised to match; it now reads as a burning truck
   under the flame tongues.
4. **US flag stripes started white.** The top stripe of the Fort Hood
   flag art was white; a US flag starts (and ends) with red. FIX:
   stripe parity inverted.
5. **Iran sentence was imprecise.** The page said "Iran denies any role
   and blames an American missile." Per WSJ (6 Dec), Iranian state media
   reported the jet was taken down by *another American F-16* — i.e.
   friendly fire, not a missile. FIX: "Iran says another American jet
   shot it down."
6. **Tunnel hospital figure was imprecise.** The page said "10 are in
   hospital." The reported breakdown is 22 dead at the scene + 4 died
   after reaching hospital = 26 dead, with 10 *other people injured*
   (People.com); "10 are in hospital" overstates who remains hospitalised.
   FIX: "10 others were injured."

README.md updated to match fixes 5 and 6. `main.py` untouched
(stdlib-only copier).

### Checked and left as-is

- World-map continents are heavily squashed (78 px tall panel, 140 deg
  latitude band) and read as stylised blobs rather than a real map, but
  every marker sits on roughly the right landmass and every label is now
  legible; a taller map would need a layout reflow the page has no room
  for, so this was not changed.
- Jet silhouette, red parachute, tanker smoke, flag canton (10 stars,
  stylised) all read fine at full size.

## 2. Independent date-check (web search, this session)

| Claim on the page | Verdict | Source checked |
|---|---|---|
| F-16 down Fri 4 Dec near Strait of Hormuz; pilot rescued by Saronic Corsair drone boat; CENTCOM confirmed 5 Dec; pilot in good condition | CORRECT | WSJ 6 Dec (crash Fri, Corsair rescue, CENTCOM statement); military.com (CENTCOM post: "rescued a U.S. Air Force F-16 pilot Dec. 4 ... pilot remains in good condition"); The Aviationist 5 Dec |
| Friendly-fire probe; Iran's claim | CORRECT after fix 5 | WSJ: "U.S. investigating whether friendly fire brought down F-16"; Iranian state media: jet "taken down by another American F-16" |
| Hasan executed Sat 5 Dec, pronounced dead 1:17 p.m. CST, first US military execution since 1961 | CORRECT | AP (WVLT): "pronounced dead at 1:17 p.m. CST"; CNN: 1:17 p.m. CT, first firing-squad use since WWII; People.com: "first U.S. military execution since 1961"; WSJ: shot 1:14 p.m., dead 1:17 p.m. |
| Jikeng tunnel fire, 26 dead, Fri 4 Dec ~11:50 p.m. | CORRECT after fix 6 | Reuters/CCTV via SRN News 5 Dec (26 dead, tyre fire late Fri); People.com (26 dead, "10 other people were injured"); Chiang Rai Times (22 dead at scene + 4 in hospital = 26) |
| Timeline 1 Dec "Five tankers hit mines" | CORRECT | Reuters 1 Dec ("three tankers hit naval mines"); Reuters 2 Dec: "The Guards said five tankers struck sea mines on Tuesday" (Tue = 1 Dec) |
| Timeline 3 Dec "Clipper Earth flyby" | CORRECT | NASA science.nasa.gov: Europa Clipper completed Earth gravity assist Thu 3 Dec, 3:14 p.m. EST, 2,006 miles altitude |
| "SUNDAY 6 DECEMBER 2026" masthead | CORRECT | 6 Dec 2026 is a Sunday (builder 1 verified; consistent with all 6 Dec datelines above) |

No date, name or death toll on the page was found wrong. The two
wording fixes (5, 6) came out of this date-check.

## 3. Results

- `entry.png`: 1024x1024, **163,765 bytes** (under the 1 MiB cap).
- Rehearsal from a fresh copy (`python3 -P -s main.py`, CWD copy,
  fresh `MAKEFUN_OUTPUT_DIR`): **exit 0, output byte-identical** to
  `entry.png` (`cmp` clean).
- `git ls-files | grep ^kit`: empty (kit gitignored, never committed).
- README badges: plain 200, rank 200, reward 200 (curl-checked).
- LICENSE: MIT present. `main.py` unchanged, stdlib-only (os/struct/sys),
  no Pillow.

## Blockers

None. No repo created on GitHub, nothing pushed, no About set, nothing
submitted — local build only, as instructed.
