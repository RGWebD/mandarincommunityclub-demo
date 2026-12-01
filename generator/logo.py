#!/usr/bin/env python3
"""Redraw the MCC schoolhouse lockup from their original mark."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

GEN = Path(__file__).resolve().parent
ROOT = GEN.parent
BRAND = ROOT / "brand"
IMG = ROOT / "img"
BRAND.mkdir(exist_ok=True)
IMG.mkdir(exist_ok=True)

INK = (26, 31, 26, 255)
RED = (196, 69, 58, 255)
IVORY = (245, 243, 236, 255)
GRAY = (110, 120, 124, 255)
CREAM = (245, 243, 236, 255)

HOUSE = Path("/workspace/web10-research/site/assets/schoolhouse-8x.png")
FONT_B = GEN / "fonts" / "Spectral-Bold.ttf"
FONT_S = GEN / "fonts" / "Spectral-SemiBold.ttf"
FONT_R = GEN / "fonts" / "Spectral-Regular.ttf"

def font(path, size):
    return ImageFont.truetype(str(path), size)

def paste_house(canvas, box_h, x, y, color=INK):
    h = Image.open(HOUSE).convert("RGBA")
    # recolor ink
    px = h.load()
    w0, h0 = h.size
    for i in range(w0):
        for j in range(h0):
            r, g, b, a = px[i, j]
            if a:
                px[i, j] = (*color[:3], a)
    ratio = box_h / h0
    h = h.resize((int(w0 * ratio), box_h), Image.Resampling.LANCZOS)
    canvas.alpha_composite(h, (x, y))
    return h.size

def lockup_horiz(bg, fg, sub_color, w=1600, h=420):
    im = Image.new("RGBA", (w, h), bg)
    d = ImageDraw.Draw(im)
    hh = 320
    hw, hh2 = paste_house(im, hh, 40, (h - hh) // 2, fg)
    x = 40 + hw + 48
    f1 = font(FONT_B, 92)
    f2 = font(FONT_S, 54)
    f3 = font(FONT_R, 22)
    d.text((x, 70), "MANDARIN", font=f1, fill=fg)
    d.text((x, 168), "Community Club", font=f2, fill=fg)
    # door-red rule
    tw = d.textlength("MANDARIN", font=f1)
    d.rectangle((x, 248, x + int(tw), 252), fill=RED)
    d.text((x, 268), "ESTABLISHED 1923  ·  JACKSONVILLE, FLORIDA", font=f3, fill=sub_color)
    return im

def lockup_stack(bg, fg, sub_color, w=900, h=1100):
    im = Image.new("RGBA", (w, h), bg)
    d = ImageDraw.Draw(im)
    hh = 420
    hw, _ = paste_house(im, hh, (w - int(552 * hh / 784)) // 2, 60, fg)
    f1 = font(FONT_B, 86)
    f2 = font(FONT_S, 48)
    f3 = font(FONT_R, 22)
    def cx(text, fn, y, fill):
        tw = d.textlength(text, font=fn)
        d.text(((w - tw) / 2, y), text, font=fn, fill=fill)
        return tw
    tw = cx("MANDARIN", f1, 520, fg)
    cx("Community Club", f2, 620, fg)
    d.rectangle(((w - tw) / 2, 690, (w + tw) / 2, 694), fill=RED)
    cx("ESTABLISHED 1923", f3, 720, sub_color)
    return im

def emblem(bg, fg, size=512):
    im = Image.new("RGBA", (size, size), bg)
    # slightly padded house
    margin = 40
    paste_house(im, size - margin * 2, margin + 20, margin, fg)
    return im

def main():
    orig = Image.open("/workspace/web10-research/site/assets/logo.png").convert("RGBA")
    # canvas behind original
    o = Image.new("RGBA", (orig.width + 40, orig.height + 40), IVORY)
    o.paste(orig, (20, 20), orig)
    o.save(BRAND / "original-logo.png")

    horiz = lockup_horiz(IVORY, INK, GRAY)
    horiz.save(BRAND / "lockup-horiz.png")
    horiz.save(IMG / "lockup-horiz.png")

    horiz_d = lockup_horiz((26, 31, 26, 255), IVORY, (184, 188, 168, 255))
    horiz_d.save(BRAND / "lockup-horiz-dark.png")
    horiz_d.save(IMG / "lockup-on-dark.png")

    stack = lockup_stack(IVORY, INK, GRAY)
    stack.save(BRAND / "lockup-stacked.png")
    stack.save(IMG / "lockup-stacked.png")

    em = emblem((0, 0, 0, 0), INK)
    em.save(BRAND / "emblem.png")
    em.save(IMG / "emblem.png")
    em_i = emblem(IVORY, INK)
    em_i.save(BRAND / "emblem-on-ivory.png")
    em_g = emblem((110, 120, 124, 255), IVORY)
    em_g.save(BRAND / "emblem-on-gray.png")
    em_g.save(IMG / "emblem-on-gray.png")

    # favicons from emblem
    def ico(src, s, path, bg=None):
        im = Image.new("RGBA", (s, s), bg or (0, 0, 0, 0))
        src2 = src.resize((s, s), Image.Resampling.LANCZOS)
        im.alpha_composite(src2)
        im.save(path)

    ico(em, 32, ROOT / "favicon-32.png")
    ico(em_i, 180, ROOT / "apple-touch-icon.png", IVORY)
    ico(em_i, 512, ROOT / "icon-512.png", IVORY)
    # ico multi
    ico(em, 32, BRAND / "favicon-src.png")
    # simple ico
    em32 = em.resize((32, 32), Image.Resampling.LANCZOS)
    em16 = em.resize((16, 16), Image.Resampling.LANCZOS)
    em32.save(ROOT / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32)])

    # svg favicon - simple
    (ROOT / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect fill="#F5F3EC" width="32" height="32"/><text x="16" y="22" text-anchor="middle" font-size="14" font-family="Georgia" fill="#1A1F1A">MCC</text></svg>\n'
    )

    # logo sheet
    sheet = Image.new("RGB", (1600, 2000), (245, 243, 236))
    d = ImageDraw.Draw(sheet)
    fH = font(FONT_B, 42)
    fS = font(FONT_R, 18)
    fC = font(FONT_R, 14)
    d.text((60, 40), "Mandarin Community Club", font=fH, fill=INK[:3])
    d.text((60, 100), "Brand sheet — schoolhouse redrawn from their original mark  ·  palette from the gray clapboard, red doors, and live oaks", font=fS, fill=GRAY[:3])
    # swatches
    sw = [
        ("Clapboard", "#6E787C", (110, 120, 124)),
        ("Door red", "#C4453A", (196, 69, 58)),
        ("Oak ink", "#1A1F1A", (26, 31, 26)),
        ("Picket ivory", "#F5F3EC", (245, 243, 236)),
        ("Moss", "#B8BCA8", (184, 188, 168)),
        ("Hedge", "#2A3328", (42, 51, 40)),
        ("Sky", "#C9D6DE", (201, 214, 222)),
    ]
    for i, (name, hex_, rgb) in enumerate(sw):
        x = 60 + i * 210
        d.rectangle((x, 160, x + 190, 300), fill=rgb, outline=(26, 31, 26) if name == "Picket ivory" else rgb)
        d.text((x, 312), name, font=fC, fill=INK[:3])
        d.text((x, 332), hex_, font=fC, fill=GRAY[:3])
    # original vs redraw
    o = Image.open(BRAND / "original-logo.png").convert("RGBA")
    o.thumbnail((480, 200))
    sheet.paste(Image.new("RGB", (o.width + 20, o.height + 20), (255, 255, 255)), (50, 400))
    sheet.paste(o, (60, 410), o)
    d.text((60, 400 + o.height + 30), "Original (their site, 330×100)", font=fC, fill=GRAY[:3])
    st = stack.resize((int(stack.width * 0.42), int(stack.height * 0.42)), Image.Resampling.LANCZOS)
    sheet.paste(st.convert("RGB"), (700, 380))
    d.text((700, 380 + st.height + 8), "Redrawn stacked lockup", font=fC, fill=GRAY[:3])
    hx = horiz.resize((1100, int(1100 * horiz.height / horiz.width)), Image.Resampling.LANCZOS)
    sheet.paste(hx.convert("RGB"), (60, 1100))
    d.text((60, 1100 + hx.height + 8), "Horizontal lockup (nav / footer)", font=fC, fill=GRAY[:3])
    eg = em_g.resize((280, 280), Image.Resampling.LANCZOS)
    sheet.paste(eg.convert("RGB"), (1240, 1100))
    d.text((60, 1480), "Type: Spectral for the wordmark and headings. Public Sans for UI. Door red is a keyline only.", font=fC, fill=GRAY[:3])
    d.text((60, 1510), "Palette is taken from the schoolhouse, the picket fence, and the live oaks — not from the current website’s green-on-white layout.", font=fC, fill=GRAY[:3])
    sheet.save(BRAND / "logo-sheet.png")
    # og
    og = Image.new("RGB", (1200, 630), (26, 31, 26))
    # hero crop behind
    hero = Image.open(ROOT / "img" / "hero-picket.jpg").convert("RGB")
    hero = hero.resize((1200, int(1200 * hero.height / hero.width)), Image.Resampling.LANCZOS)
    # center crop 630
    top = max(0, (hero.height - 630) // 2)
    hero = hero.crop((0, top, 1200, top + 630))
    og.paste(hero, (0, 0))
    # dark veil
    veil = Image.new("RGBA", (1200, 630), (26, 31, 26, 90))
    og = og.convert("RGBA")
    og.alpha_composite(veil)
    mark = horiz_d.resize((900, int(900 * horiz_d.height / horiz_d.width)), Image.Resampling.LANCZOS)
    og.alpha_composite(mark, (60, 160))
    og.convert("RGB").save(ROOT / "og.png", quality=88)
    og.convert("RGB").save(IMG / "og.png", quality=88)
    print("logo sheet written")
    print("logo done")

if __name__ == "__main__":
    main()
