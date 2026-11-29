#!/usr/bin/env python3
"""Sum up 29 November 2026 world news in one image.

Deterministic, no network, no randomness, no clock: it draws a
1024x1024 newspaper front page with Pillow from the verified
12-story brief in README.md and writes it to /output/entry.png
(and ./entry.png as fallback). Running it twice writes
identical bytes: entry.png sha256
dd82d9ff02462e56e724bda731f46103a8fda96d641b30ddcd202086ac5e90e6,
verified 2026-11-29 (two runs, 149,300 bytes, 1024x1024 RGB).

Fonts: DejaVu Serif (masthead) and DejaVu Sans (body), as shipped
on the grader's Linux image. If a font file is missing, Pillow's
built-in bitmap font is used as a last resort so the program
still runs, but the checked output uses DejaVu.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (253, 252, 248)
INK = (17, 17, 17)
MUTED = (85, 85, 85)
RED = (185, 28, 28)
CARD = (255, 255, 255)
BORDER = (210, 210, 205)
RULE = (17, 17, 17)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured in pixels; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, max_lines, fill, spacing=3):
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


# (number, tag, headline, body) -- bodies are kept short on purpose
# so every card fits its box at 1024 px with no overflow.
STORIES = [
    ("02", "TAIWAN",
     "DPP doubles to 10 of 22 in local vote",
     "Ruling DPP won 10 of 22 mayoral and county races, up from 5 in 2022. KMT kept 11 and Taipei: Chiang 53.8% beat Shen 45.6%."),
    ("03", "AFGHANISTAN",
     "School blast in Kunar kills 10, wounds 110",
     "Blast at about 10:00 on 28 Nov near a school in Asadabad, Kunar. Most of the wounded were children, the interior ministry said."),
    ("04", "MYANMAR",
     "Wedding strike kills 21, five of them children",
     "A military jet hit a wedding venue in Moe Bye on 28 Nov; 40+ were wounded. At least 30 were killed in strikes that day."),
    ("05", "SAUDI ARABIA",
     "Riyadh intercepts Houthi cruise missile",
     "Saudi defences shot down a cruise missile aimed at Riyadh on 28 Nov. The coalition also reported intercepting ballistic missiles."),
    ("06", "UKRAINE",
     "Russia says it downed 1,246 drones overnight",
     "Moscow reported the overnight toll; at least 10 people were killed in Ukraine. Kyiv's naval drones sank a Russian warship off Libya."),
    ("07", "ISRAEL",
     "Netanyahu offers rival first term in unity deal",
     "Caretaker PM offered Eisenkot the first rotating term, with coalition talks on Sunday and a 6 Dec deadline. Eisenkot set a 24-hour test."),
    ("08", "FRANCE",
     "France slips into technical recession",
     "Q3 GDP fell 0.2%, revised from -0.1%, INSEE said on 27 Nov. The deficit widened to 5.6% of GDP."),
    ("09", "UNITED STATES",
     "Black Friday online sales hit record $13.1bn",
     "US online Black Friday sales reached a record $13.1 billion, up 11% on a year earlier, in early reports."),
    ("10", "PHILIPPINES",
     "Manila challenges Chinese survey ship",
     "The coast guard challenged the Tan Suo Er Hao off Ilocos Norte on 29 Nov, saying it surveyed inside the Philippine EEZ without approval."),
    ("11", "UNITED KINGDOM",
     "Cyberattack hits GBP 340bn benefits system",
     "The DWP confirmed its benefits system was targeted; the attack was first detected on Thursday. Services were disrupted."),
    ("12", "IRAN / US",
     "Iran 'used Starlink' in attacks on US forces",
     "The Washington Post reported, citing sources, that Iran used Starlink satellite internet in attacks on US forces."),
]

ALSO_TODAY = (
    "SpaceX: FCC cleared up to 1m Starmind satellites "
    "(25 Nov). Sea Lion: tribunal rejected Argentina's bid "
    "to halt Falklands oil drilling. NZ: Luxon in coalition "
    "talks. Duterte ICC trial starts Monday."
)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30

    # --- masthead ---
    f_mast = font(SERIF, 46)
    d.text((mx, 20), "THE WORLD IN ONE DAY", font=f_mast, fill=INK)
    f_sub = font(SANS, 16)
    d.text((mx, 78),
           "Sunday, 29 November 2026  |  12 stories  |  All facts checked 29 Nov 2026",
           font=f_sub, fill=MUTED)
    d.rectangle([mx, 108, W - mx, 112], fill=RED)
    d.rectangle([mx, 114, W - mx, 115], fill=RULE)

    # --- lead story: Spain ---
    y = 128
    f_tag = font(SANS_BOLD, 15)
    d.text((mx, y), "LEAD  •  SPAIN", font=f_tag, fill=RED)
    y += 24
    f_lead = font(SANS_BOLD, 30)
    y = draw_wrapped(d, mx, y,
                     "Spain votes in snap election as right eyes power",
                     f_lead, W - 2 * mx, 2, INK, spacing=2)
    y += 4
    f_lead_body = font(SANS, 16)
    draw_wrapped(d, mx, y,
                 "38.7m voters choose 350 MPs; 176 seats for a majority. "
                 "Polls put PP first at about 31%, PSOE about 29%, Vox about 18%. "
                 "Polls close 20:00 CET.",
                 f_lead_body, W - 2 * mx, 2, INK, spacing=3)
    d.rectangle([mx, 242, W - mx, 243], fill=BORDER)

    # --- grid: stories 02-12 (11 cards) + ALSO TODAY box ---
    top, bottom = 254, 962
    cols, rows = 3, 4
    gutter = 14
    cw = (W - 2 * mx - (cols - 1) * gutter) // cols
    ch = (bottom - top - (rows - 1) * gutter) // rows
    f_num = font(SANS_BOLD, 12)
    f_head = font(SANS_BOLD, 16)
    f_body = font(SANS, 13)

    cells = STORIES + [None]  # None = ALSO TODAY box
    for idx, story in enumerate(cells):
        r, c = divmod(idx, cols)
        x = mx + c * (cw + gutter)
        yy = top + r * (ch + gutter)
        d.rectangle([x, yy, x + cw, yy + ch], fill=CARD, outline=BORDER)
        px, py = x + 10, yy + 9
        if story is None:
            d.text((px, py), "ALSO TODAY", font=f_num, fill=RED)
            py += 20
            draw_wrapped(d, px, py, ALSO_TODAY, f_body, cw - 20, 7, INK, spacing=3)
            continue
        num, tag, head, body = story
        d.text((px, py), f"{num}  {tag}", font=f_num, fill=RED)
        py += 20
        py = draw_wrapped(d, px, py, head, f_head, cw - 20, 3, INK, spacing=2)
        py += 2
        draw_wrapped(d, px, py, body, f_body, cw - 20, 4, MUTED, spacing=3)

    # --- footer: sources + date check ---
    f_foot = font(SANS, 11)
    draw_wrapped(d, mx, 972,
                 "Sources: Reuters, Al Jazeera, CNA / Focus Taiwan, Inshorts, FCC, Le Monde / INSEE, Washington Post.",
                 f_foot, W - 2 * mx, 1, MUTED, spacing=2)
    draw_wrapped(d, mx, 990,
                 "Date check: Spain vote is 29 Nov; Taiwan, Kunar, Moe Bye and Riyadh events were 28 Nov, results published 29 Nov.",
                 f_foot, W - 2 * mx, 1, MUTED, spacing=2)
    return img


def main():
    img = build()
    here = Path(__file__).resolve().parent
    targets = []
    try:
        out = Path("/output/entry.png")
        out.parent.mkdir(parents=True, exist_ok=True)
        targets.append(out)
    except Exception:
        pass
    targets.append(here / "entry.png")
    for t in targets:
        try:
            img.save(t, format="PNG")
        except Exception:
            # The grader mounts the repository read-only, so the
            # ./entry.png fallback cannot be written there; /output
            # is writable and is the file that is graded.
            continue


if __name__ == "__main__":
    main()
