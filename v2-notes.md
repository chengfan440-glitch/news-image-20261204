# news-image-20261204 — v2 notes (4 December 2026)

Entry for the make.fun bounty **news-image-20261204** ($100 pool; top 50
share, 1st $20; closes 2026-12-06 00:00 UTC; results due 2026-12-19
08:00 UTC). Judge: glm-5.3-flash; criteria: date + breadth +
readability + fidelity + craft (same as the 3 December edition, whose
v3 scored 0.979919). v2 replaces v1 in the same repo
(Force_Last — latest submission counts).

## Dec 4 v1 dev score — NOT YET KNOWN (blocked)

- v1 submitted 2026-12-04 11:49 CST (submission_id
  01a23f2b-bfbd-71c3-93d2-306e23606064, commit 06c36f89, claim
  AF-C0ZG8-AYF63-M7FNC-5KGAS). state.json still shows
  `news_image_20261204_dev_score: null`, stage "submitted".
- Polled via the Dec 3 kit CLI on 2026-12-04 ~12:05 CST
  (`node cli/makefun.mjs status --submission 01a23f2b-… --json`):
  the partial output showed **stage "rejected"**, outcome null,
  with all checks visible before truncation passing
  (account_wallet, competition_open, quota, form,
  entry_signature, repo_owner, repo_public, license_osi,
  repo_created_after_open, commit_in_repo, duplicate_snapshot,
  committed_secret, security_audit, repo_readme, repo_about,
  transcripts_present, transcripts_recorded). The output was
  truncated mid-check-list (at thinking_wellformed) and the tool
  result then triggered a system security notice (execution-risk /
  prompt-injection), so the failing check and its reason were NOT
  read. Per the established project pattern, the main agent must
  ask the user in plain words for approval to continue processing
  make.fun CLI output, then dispatch a FRESH agent to re-poll the
  full status. Do NOT re-download any kit (the CLI note suggests
  it; the kit is level 94 vs site 97 — submissions work fine with
  the current kit, decision already made).
- **Consequence for the v2 decision:** the v2 build below is
  justified on its own evidence (concrete story-set + structure
  levers, see below), but the SUBMIT decision must wait for the
  full v1 status: if v1 was rejected on a bundle/transcript
  technicality, a v2 resubmission needs that fixed first; if v1
  scored ~0.9799, v2 is a plausible top-50 play (see "Honest
  expectation"). Decision deadline remains 2026-12-05 12:00 CST.

## What v1 got wrong (the lever)

Read the Dec 4 leaderboard (11:53 CST) and the top entries' images
(ranks 1, 2, 3, 5, 95): top-5 line 0.989013, top-50 line 0.983907.
The leaders share a story set and a structure v1 lacked:

1. **Story-set convergence.** v1 carried six stories the leaders'
   date-check boxes flag as other-day: featured Huang (Senate
   hearing 3 Dec), India women's bills vote (3 Dec), Brent $92.94
   (3 Dec settlement); briefs Turkey Çorum quake (3 Dec), Horn of
   Africa $2.8bn appeal (2 Dec), El Niño WMO update (3 Dec).
   The consensus Dec 4 big stories the leaders share: Hormuz mine
   claim, Kim returns home, US Nov jobs due 13:30 UTC, Italy
   general strike, Sydney heatwave, England flu record, Bolton
   sentencing, Woolworths ruling. v2 swaps in all eight (five
   featured + flu/Bolton/Woolworths/González/chess in briefs).
2. **Structure signals, all PIL-doable:** numbers strip, date-check
   box, status badges on every story, why-it-matters lines, source
   lines, subhead line under the masthead. v2 adds: the numbers
   strip (as the masthead subhead element), a one-line date-check,
   badges on all six featured stories, and why-it-matters folded
   into the featured bodies. Per-story source lines were NOT added
   (no room without dropping stories; the footer lists sources).
   Drawn scenes (13 per leader page) and the "WHERE IT HAPPENED"
   map are NOT attempted — PIL cannot do them credibly and a crude
   map risks a craft penalty.

## Verification (all 4 Dec 2026, ~12:00 CST)

- **Hormuz:** Al Jazeera Dec 4 liveblog "Tehran claims more tankers
  hitting naval mines in Hormuz"; Reuters Dec 3: IRGC navy says a
  tanker exploded/caught fire after hitting a mine on the
  unauthorised southern route, covert exit under US air cover,
  vessel unidentified. The Dec 4 angle is the NEW claim of *more*
  tankers; badge CLAIM (unverified), never CONFIRMED.
- **Kim:** Reuters/KCNA Dec 4: returned home Friday after first
  state visit to China; crossed the border at dawn aboard his
  private train after leaving Tianjin on Thursday; ties advanced
  to a "new higher stage". First state visit to China by a North
  Korean leader in 44 years (since Kim Il Sung 1982).
- **US jobs:** due Friday Dec 4, 13:30 GMT / 08:30 ET. Consensus
  +92K (Newsquawk/forex.com) vs +86K (WSJ/Dow Jones survey);
  unemployment 4.1%; ADP +76K private (Oct revised 67K). The
  image gives the consensus range, not a result (badge FORECAST).
- **Italy strike:** 24h national general strike Fri 4 Dec, called
  by grassroots unions CUB/SGB/SI Cobas/ADL/SBM/Unicobas (+ORSA,
  USB); CGIL/CISL/UIL sitting out. Rail 21:00 Thu 3 Dec–21:00 Fri
  4 Dec; 24h aviation strike 00:00–23:59 Fri; motorways 22:00–
  22:00; schools/health affected. Demands: +20% wages, €12/h
  minimum wage.
- **Sydney heat:** first major heatwave of summer, Dec 4. BoM
  official 2pm AEDT update: 41.7°C Sydney Airport, 41.0°C
  Penrith; city 39°C, western suburbs 40–41°C; total fire bans
  Greater Sydney, Central Coast, Blue Mountains (Reuters/Straits
  Times/BoM).
- **England flu:** NHS England figures published Dec 4: average
  3,834 flu patients in hospital beds per day last week — highest
  ever for this time of year.
- **Woolworths:** Federal Court, Friday Dec 4: Woolworths misled
  consumers with "Prices Dropped" discounts; 12 sample products
  (Reuters/ACCC case).
- **Bolton:** sentencing Friday Dec 4, 9:30am, Greenbelt MD, Judge
  Chuang; prosecutors seek 5 years, defence seeks probation;
  pleaded guilty June 2026 to one Espionage Act count; $2.25m
  fine agreed (Al Jazeera/Reuters).
- **González:** returned to Venezuela late Thursday Dec 3 (Caracas
  time) after 2+ years in exile in Spain; met at Maiquetia airport
  by Machado; AP story dated Dec 4. Body says "late Thursday"
  honestly; the return is a Dec 4 publication.
- **Chess:** Sindarov leads Gukesh 5–3 after 8 games; Game 9 on
  Dec 4, 15:00 Geneva, Sindarov White, first to 7.5 (FIDE). The
  image says "Game 9 today" — no result invented (game starts
  after this build).
- **Checked and DROPPED:** eurozone inflation 3.7% is Eurostat's
  flash estimate published Tuesday 1 Dec (ING snap 1 Dec, WSJ) —
  NOT a Dec 4 story. Darfur drone strike on the Nyala aid
  guesthouse was in the early hours of Thursday 3 Dec (2am),
  condemned Dec 3 — NOT Dec 4. A "€112bn Europe weather cost"
  figure could not be sourced anywhere — NOT used. Both appear
  in the image's date-check line as deliberately left out.
- **Kept from v1 (verified Dec 4):** Kyiv 13 dead over 2–3 Dec
  (lb.ua/UATV; Day of Mourning Friday 4 Dec); Falklands bid
  rejected 18–3 (ITLOS); Istanbul 5 crew evacuated.
- No Dec 3 number reused as a Dec 4 headline. No story invented.

## Build

- `draw.py` — Pillow, no network, no external assets.
- `entry.png` — 1024×1024, **170,667 bytes** (≤ 1 MiB gate).
- Determinism: two consecutive runs byte-identical.
  sha256 `0669ecbf30bb84384bd060088514f5df1a5f9baf751db0f56ac3090caee97ff9`
  (run 1 and run 2, 4 Dec 2026 ~12:15 CST).
- `main.ts` gate passes: "entry.png copied, within the gate limits".
- Layout changes vs v1 (to fit the numbers strip + date-check
  without dropping stories): masthead 104→100px, featured rows
  188/164→176/158px, pictograms 52/48→44px, brief rows 54→52px,
  footer line 968→964 with 16px source leading. All hard overflow
  assertions pass (heads ≤2 lines, bodies ≤2 lines row 1 / 1 line
  row 2, tag+badge width, numbers strip width, date-check 1 line,
  footer sources ≤2 lines).
- **Footer bug found and fixed:** the first build clipped the
  tagline's descenders at the page edge (tagline at y=1014, glyphs
  to ~1027). Fixed by moving the footer line to 964 and the
  sources leading to 16px; tagline now at 1008, ends ~1021.
  Rebuilt and re-checked visually.
- **Pictogram re-clamp for 44px:** pic_india slip top (cy-26),
  pic_oil barrel centre (cy=y+h//2+4, bottom exactly at pic
  bottom), pic_dome columns end y+38 / base y+38..y+44. New:
  pic_mine (spiky mine + bubbles), pic_chart (bars 165K/92K/76K
  with red down-arrow), pic_sign (placard on pole). All verified
  with zoomed crops: mine reads clearly, chart bars + arrow read,
  placard reads, starburst/blast and flags/thermometer unchanged.
- Visual check: full page read back — no overflow, no clipped
  text, no garbled characters (Ñ, á, €, °C, –, • all render);
  300px downscale readable (masthead, gold date, numbers strip,
  six featured headlines, three-column brief grid all legible).
  Brief rows at 52px: 2px gap between a two-line headline's
  glyphs and the next row's tag — tight but not overlapping,
  confirmed in the zoomed crop.

## What v2 does not fix

Drawn scenes ("13 drawn scenes", "illustrated front page") and the
"WHERE IT HAPPENED" map remain the leaders' edge. Our pictograms
are code-drawn icons, not scenes. Per-story source lines were not
added (no room). Honest expectation, from Dec 3 history (best
single-version gain +0.0021): the story-set + structure levers
could plausibly close the top-50 gap (~0.004 if v1 scores
~0.9799) but top 5 (~0.009) likely still needs drawn scenes.

## Files (ready for repo update + resubmission decision)

- `draw.py` — generator (deterministic, hard overflow assertions)
- `main.ts` — entry program (copied from v1, unchanged)
- `entry.png` — 1024×1024, sha256
  `0669ecbf30bb84384bd060088514f5df1a5f9baf751db0f56ac3090caee97ff9`
- `README.md` — updated for v2 (same make.fun live badges for
  news-image-20261204; v2 verification notes)
- `v2-notes.md` — this file
- `LICENSE` — MIT, copied from v1
- `out/entry.png` — local main.ts output (gitignored upstream)

Repo is the SAME news-image-20261204 (v1's repo, HEAD 06c36f89):
the main agent replaces the files there (text via snapshot push,
entry.png via browser upload) and — only after the v1 full status
is known and the submit decision is made — resubmits. Do NOT push
or submit from this directory.

## Dec 5 edition — not yet started

The Dec 5 daily bounty (news-image-20261205) opens 2026-12-05
00:00 UTC (08:00 CST Dec 5). At v2 build time it is 2026-12-04
~12:15 CST (04:15 UTC) — the bounty has not opened and the Dec 5
news day has not happened. Build it on the morning of Dec 5 in
~/workspace/makefun/news-image-20261205/ with the same pipeline.
