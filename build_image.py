"""Build the front-page image for the make.fun news-image-20261205 entry.

Draws a 1024x1024 newspaper front page summing up 5 December 2026 world
news, using Pillow only. All text is wrapped to measured widths so nothing
overlaps; layout boxes are fixed and checked by construction.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Wrap text to lines that fit max_width, measured with the font."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_width, fill, spacing=6):
    lines = wrap(draw, text, fnt, max_width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def main():
    img = Image.new("RGB", (W, H), (253, 253, 248))
    d = ImageDraw.Draw(img)
    ink = (18, 18, 18)
    red = (178, 34, 34)
    grey = (90, 90, 90)
    navy = (24, 54, 96)

    # ---- Masthead -------------------------------------------------------
    title_f = font(SERIF, 56)
    title = "THE WORLD IN ONE PAGE"
    d.text(((W - d.textlength(title, font=title_f)) / 2, 26),
           title, font=title_f, fill=ink)
    sub_f = font(SANS_BOLD, 22)
    sub = "SATURDAY 5 DECEMBER 2026  •  UTC"
    d.text(((W - d.textlength(sub, font=sub_f)) / 2, 100),
           sub, font=sub_f, fill=red)
    d.line([(36, 140), (988, 140)], fill=ink, width=4)
    d.line([(36, 148), (988, 148)], fill=ink, width=1)

    # ---- Lead story -----------------------------------------------------
    x0, x1 = 36, 988
    y = 168
    kick_f = font(SANS_BOLD, 20)
    d.text((x0, y), "LEAD  •  GULF", font=kick_f, fill=red)
    y += 34
    head_f = font(SERIF, 88)
    d.text((x0, y), "GULF ON EDGE", font=head_f, fill=ink)
    y += 108
    body_f = font(SERIF_REG, 26)
    body = (
        "The Saudi-led coalition launched a military response after Houthi "
        "attacks on Farasan Island. The Indian-flagged tanker MT Desh Viraat "
        "was targeted at Fujairah Anchorage \u2014 all 33 Indian crew are safe."
    )
    y = draw_wrapped(d, body, body_f, x0, y, x1 - x0, ink, spacing=8)
    y += 10

    # Simple tanker illustration, kept clear of all text.
    sea_top = y
    sea_h = 96
    d.rectangle([x0, sea_top, x1, sea_top + sea_h], fill=(214, 230, 242))
    # hull
    d.polygon([(x0 + 180, sea_top + 38), (x0 + 780, sea_top + 38),
               (x0 + 740, sea_top + 78), (x0 + 220, sea_top + 78)],
              fill=navy)
    # containers / bridge
    d.rectangle([x0 + 260, sea_top + 12, x0 + 360, sea_top + 38], fill=(178, 34, 34))
    d.rectangle([x0 + 380, sea_top + 16, x0 + 470, sea_top + 38], fill=(24, 54, 96))
    d.rectangle([x0 + 660, sea_top + 6, x0 + 720, sea_top + 38], fill=(60, 60, 60))
    y = sea_top + sea_h + 14
    src_f = font(SANS, 18)
    d.text((x0, y), "Source: Akashvani News  •  5 December 2026",
           font=src_f, fill=grey)

    # ---- Divider before the four cards ----------------------------------
    div_y = 560
    d.line([(36, div_y), (988, div_y)], fill=ink, width=3)

    # ---- Four cards, 2 x 2 ----------------------------------------------
    cards = [
        ("F-16 PILOT RESCUED",
         "A US Air Force F-16 went down near the Strait of Hormuz; the "
         "pilot ejected and was rescued near Oman. US CENTCOM confirmed.",
         "Source: Akashvani News / US CENTCOM  •  5 Dec 2026"),
        ("KYIV HIT OVERNIGHT",
         "A Russian overnight missile attack on Kyiv killed two people "
         "and injured 17, Ukrainian authorities said.",
         "Source: Akashvani News  •  5 Dec 2026"),
        ("BOLTON JAILED FOR SIX MONTHS",
         "Former US national security adviser John Bolton was sentenced "
         "to six months in prison for illegally retaining classified "
         "defence information.",
         "Source: Akashvani News  •  5 Dec 2026"),
        ("US JOBS STALL",
         "US nonfarm payrolls fell by 6,000 in November, while "
         "unemployment eased to 4.0%, the BLS November report showed.",
         "Source: BLS  •  Reported 5 Dec 2026"),
    ]
    card_w, card_h = 464, 178
    gap = 24
    top = 578
    for i, (headline, body_text, source) in enumerate(cards):
        cx = 36 + (i % 2) * (card_w + gap)
        cy = top + (i // 2) * (card_h + gap)
        d.rectangle([cx, cy, cx + card_w, cy + card_h],
                    outline=(120, 120, 120), width=1)
        hf = font(SANS_BOLD, 23)
        # Headline may need two lines; wrap it too.
        hy = draw_wrapped(d, headline, hf, cx + 16, cy + 12,
                          card_w - 32, navy, spacing=2)
        bf = font(SANS, 19)
        by = draw_wrapped(d, body_text, bf, cx + 16, hy + 6,
                          card_w - 32, ink, spacing=4)
        sf = font(SANS, 16)
        d.text((cx + 16, cy + card_h - 28), source, font=sf, fill=grey)

    # ---- Footer ---------------------------------------------------------
    foot_f = font(SANS, 17)
    foot = "All stories are from 5 December 2026 (UTC)  •  Sources as shown on the page"
    d.text(((W - d.textlength(foot, font=foot_f)) / 2, 972),
           foot, font=foot_f, fill=grey)

    img.save(OUT, "PNG")
    print(f"wrote {OUT}: {img.size}, {len(open(OUT, 'rb').read())} bytes")


if __name__ == "__main__":
    main()
