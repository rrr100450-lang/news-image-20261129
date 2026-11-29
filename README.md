# Sum up 29 November 2026 world news in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/rrr100450-lang/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/rrr100450-lang/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry prepared for make.fun bounty `news-image-20261129`
("Sum up 29 November's world news in one image").
$100 reward, 50 places paid, same split as the 27 Nov round:
1st $20, 2nd $12, 3rd $6, 4th-10th $2, 11th-50th $1.20.
Prize is USDC on Solana, from the bounty's own escrow.

## Deadline — verify on the live bounty page before submitting

- Search listings for this bounty say **"Closes Dec 1, 2026, $100"**.
- The daily pattern is consistent: the 27 Nov round ended
  Sun 29 Nov 00:00 UTC, the 28 Nov round ends Mon 30 Nov 00:00 UTC,
  so the 29 Nov round should end **Tue 1 Dec 2026 00:00 UTC /
  08:00 Beijing**. Some profile pages show "Closes Nov 30" (US date).
- **Do not rely on this note alone**: check the live page
  `make.fun/bounty/news-image-20261129` (via the make.fun board)
  immediately before submitting. This repo was prepared locally
  only — nothing has been submitted, pushed, or signed.

## What it does

`main.py` is deterministic, no network, no randomness, no clock.
It draws a 1024x1024 newspaper front page with Pillow
(DejaVu Serif / DejaVu Sans) and writes it to
`/output/entry.png` (and `./entry.png` as fallback).
`source.png` is a copy of the generated output, for preview only —
the program draws the image from scratch; there is no AI-generated
picture in this repo, so every word on the page is exactly the
verified text below.

## The 12 stories (all verified 29 Nov 2026)

1. **Spain — snap election votes.** 38.7m voters choose 350 MPs;
   176 seats for a majority. Polls put PP ~31%, PSOE ~29%,
   Vox ~18%; polls close 20:00 CET. No winner is claimed —
   voting was still under way at preparation time.
   Sources: Reuters live results; Al Jazeera, 29 Nov;
   Particle News roundup.
2. **Taiwan — DPP doubles to 10 of 22.** Ruling DPP won 10 of 22
   mayoral/county races (28 Nov vote, results 29 Nov), up from 5
   in 2022; KMT kept 11, independent 1. KMT retained Taipei:
   Chiang Wan-an 53.8% beat Puma Shen 45.6%.
   Sources: Al Jazeera, 29 Nov; CNA / Focus Taiwan; Channel News Asia.
3. **Afghanistan — Kunar school blast.** 10 killed, 110 wounded,
   most of them children, in a blast at about 10:00 on 28 Nov
   near a school in Asadabad, Kunar province.
   Sources: Ungated briefing 29 Nov (interior ministry spokesman
   Abdul Mateen Qani); Inshorts, 29 Nov.
4. **Myanmar — Moe Bye wedding strike.** 21 killed, five of them
   children, 40+ wounded, when a military jet hit a wedding venue
   in Moe Bye on 28 Nov; at least 30 killed in strikes that day.
   Sources: Al Jazeera, 28-29 Nov; Dawn, 29 Nov.
5. **Saudi Arabia — Riyadh intercepts Houthi missile.**
   Saudi defences shot down a Houthi cruise missile aimed at
   Riyadh on 28 Nov; the coalition also reported intercepting
   ballistic missiles.
   Sources: Ungated briefing 29 Nov; Daily Brief 29 Nov roundup.
6. **Ukraine — 1,246 drones.** Russia said its defences downed
   1,246 Ukrainian drones overnight; at least 10 people were
   killed in Ukraine. Ukrainian naval drones sank the Russian
   warship Merkury off Benghazi, Libya.
   Sources: Daily Brief 29 Nov; Inshorts, 29 Nov.
7. **Israel — unity offer.** Caretaker PM Netanyahu offered
   opposition leader Gadi Eisenkot the first term in a rotating
   unity government; coalition talks Sunday in Herzliya,
   6 Dec deadline; Eisenkot set a 24-hour test for Likud.
   Sources: Inshorts, 29 Nov; Daily Brief 29 Nov.
8. **France — technical recession.** Q3 GDP fell 0.2%, revised
   from -0.1%, INSEE said 27 Nov; deficit widened to 5.6% of GDP.
   Sources: Le Monde, 27 Nov; Xinhua, 27 Nov.
9. **United States — Black Friday record.** Online Black Friday
   sales reached a record $13.1 billion, up 11% on a year earlier.
   Sources: Daily Brief 29 Nov roundup; Finance Today, 28 Nov.
10. **Philippines — survey ship challenged.** Coast guard
    challenged the Chinese research vessel Tan Suo Er Hao off
    Ilocos Norte on 29 Nov, saying it surveyed inside the
    Philippine EEZ without approval.
    Sources: Reuters, 29 Nov.
11. **United Kingdom — benefits cyberattack.** DWP confirmed its
    £340bn benefits system was targeted; the attack was first
    detected on Thursday.
    Sources: Inshorts, 29 Nov.
12. **Iran / US — Starlink claim.** The Washington Post reported,
    citing sources, that Iran used Starlink satellite internet
    in attacks on US forces.
    Sources: Inshorts, 29 Nov (Washington Post report).

Also today (footer box on the page): SpaceX FCC clearance for up
to 1m Starmind orbital data-centre satellites (adopted 25 Nov);
ITLOS rejected Argentina's bid to halt Sea Lion oil drilling
near the Falklands; NZ PM Luxon in coalition talks with the
Opportunity Party; Duterte ICC trial starts Monday.

Date check printed on the image: Spain vote is 29 Nov; Taiwan,
Kunar, Moe Bye and Riyadh events were 28 Nov, with results
published 29 Nov. No result is claimed for the Spain vote.

## Run

```
python3 main.py
```

## Verification (local, 29 Nov 2026)

- Size: 1024x1024 PNG, under 1 MiB — see `verify.txt`.
- Two runs produce identical bytes (same sha256) — see `verify.txt`.

## Files

- `main.py` — entrypoint, Python 3.13 in the grader
- `entry.png` — generated output, for local preview
- `source.png` — copy of the generated output, for preview only
- `verify.txt` — local verification log
- `LICENSE` — MIT
- `.gitignore` — excludes `wallet/`, `output/`, `__pycache__/`

## Not done — needs the entrant (user)

- Create a **public GitHub repo under rrr100450-lang**, created
  after the competition opened, MIT license, with `main.py` in
  the root. **Not pushed in this task.**
- Submit via the entrant's own make.fun account, with the
  AI-agent transcripts, before the deadline above.
- If it places, claim USDC on Solana from escrow within 7 days
  using the entrant's own wallet — **no wallet signing was done
  here, and no private key was used**.
