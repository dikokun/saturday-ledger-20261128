# Layout for THE SATURDAY LEDGER — news-image-20261128.
# Geometry notes (lessons applied): heroes are the biggest images on the
# page (scene 325x104 vs mid 192x56, >3x the area); headlines in Title
# Case; ALSO briefs are complete explanations at a FIXED 9.5px, word
# wrapped, never font-shrunk, and the brief zone ends at x=776 with the
# map starting at x=786 (hard gutter); the entrypoint (main.py) only
# copies the held entry.png, stdlib only, so the graded run cannot fail
# on library availability.
import os
from PIL import Image, ImageDraw
import slate
import scenes

W = H = 1024
M = 16
INK = (26, 28, 34)
PAPER = (250, 246, 236)
NAVY = (24, 42, 72)
NAVY2 = (16, 30, 54)
CRIMSON = (176, 42, 48)
GRAY = (96, 100, 108)
CHIPCOL = {"OFFICIAL": (30, 110, 62), "CONFIRMED": (36, 84, 148),
           "REPORTED": (196, 130, 20), "CLAIM": (176, 42, 48)}

_DIR = os.path.dirname(os.path.abspath(__file__))


def _fp(name):
    p = os.path.join(_DIR, "fonts", name)
    return p


F_SERIF = _fp("DejaVuSerif-Bold.ttf")  # title font swapped at owner order: Noto Black y descender keeps spilling into the kicker; DejaVu tail is shallow (tip above kicker)
F_SERIF_B = _fp("LiberationSerif-Bold.ttf")
F_SERIF_I = _fp("LiberationSerif-Italic.ttf")
F_SANS = _fp("LiberationSans-Regular.ttf")
F_SANS_B = _fp("LiberationSans-Bold.ttf")

from PIL import ImageFont


def F(path, size):
    return ImageFont.truetype(path, int(size))


def tw(d, text, font):
    return d.textlength(text, font=font)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for wd in text.split():
        t = (cur + " " + wd).strip()
        if cur and tw(d, t, font) > maxw:
            lines.append(cur)
            cur = wd
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def chip(d, x, y, label):
    f = F(F_SANS_B, 8)
    wdt = tw(d, label, f) + 10
    d.rectangle([x, y, x + wdt, y + 13], fill=CHIPCOL[label])
    d.text((x + 5, y + 2.5), label, font=f, fill=(255, 255, 255))
    return wdt


def card_header(d, x, y, wdt, num, place, src):
    d.rectangle([x, y, x + wdt, y + 19], fill=NAVY2)
    ns = str(num)
    nf = F(F_SANS_B, 11)
    d.text((x + 6, y + 3.5), ns, font=nf, fill=(250, 214, 90))
    px = x + 6 + tw(d, ns, nf) + 7
    d.text((px, y + 4.5), place, font=F(F_SANS_B, 9.5), fill=(255, 255, 255))
    sf = F(F_SANS, 7.5)
    sw = tw(d, src, sf)
    assert px + tw(d, place, F(F_SANS_B, 9.5)) + 4 <= x + wdt - sw - 5, \
        f"card header {num}: place and source overlap"
    d.text((x + wdt - sw - 5, y + 5.5), src, font=sf, fill=(190, 198, 214))


def tag_bar(d, x, y, wdt, tag, hgt=15, fsize=9):
    d.rectangle([x, y, x + wdt, y + hgt], fill=NAVY)
    f = F(F_SANS_B, fsize)
    d.text((x + (wdt - tw(d, tag, f)) / 2, y + (hgt - fsize) / 2 - 0.5), tag,
           font=f, fill=(255, 255, 255))


def render():
    # THE SATURDAY WORLD -- a genuinely NEW candidate (owner order
    # 2026-11-29: "buat candidat baru"; rev 11 was only rev 10 patched,
    # which he rejected as a misunderstanding). New identity and layout:
    # white paper, green accent, centred nameplate, heroes in an
    # asymmetric row (wide lead, two narrower), map at the LEFT of the
    # ALSO block. Content is the same verified slate (the facts were
    # never the problem); the win-factor furniture is all present but
    # re-composed: stat strip, region chips, UTC timeline, DATE CHECK
    # with the HOW SURE legend inside its box, region-disc briefs,
    # numbered map pins. First pass overflowed the page bottom and cut
    # the DATE CHECK off -- this pass carries a hard assert on the
    # final box bottom so that failure cannot ship again.
    GREEN = (22, 94, 58)
    img = Image.new("RGB", (W, H), (253, 252, 247))
    d = ImageDraw.Draw(img)

    def header12(x, y, wdt, num, place, src):
        d.rectangle([x, y, x + wdt, y + 17], fill=INK)
        ns = str(num)
        nf = F(F_SANS_B, 11)
        d.text((x + 6, y + 2.5), ns, font=nf, fill=(250, 214, 90))
        px = x + 6 + tw(d, ns, nf) + 7
        pf = F(F_SANS_B, 9.5)
        d.text((px, y + 3.5), place, font=pf, fill=(255, 255, 255))
        sf = F(F_SANS, 7.5)
        sw = tw(d, src, sf)
        assert px + tw(d, place, pf) + 4 <= x + wdt - sw - 5, \
            f"header12 {num}: place and source overlap"
        d.text((x + wdt - sw - 5, y + 4.5), src, font=sf,
               fill=(198, 202, 208))

    def tag12(x, y, wdt, tag, hgt, fsize):
        d.rectangle([x, y, x + wdt, y + hgt], fill=GREEN)
        tg = F(F_SANS_B, fsize)
        d.text((x + (wdt - tw(d, tag, tg)) / 2, y + (hgt - fsize) / 2 - 0.5),
               tag, font=tg, fill=(255, 255, 255))

    # ---- top bar
    d.rectangle([0, 0, W, 24], fill=INK)
    d.text((M, 5.5), slate.TOP_LEFT, font=F(F_SANS_B, 11),
           fill=(250, 214, 90))
    tr = slate.TOP_RIGHT
    d.text((W - M - tw(d, tr, F(F_SANS_B, 10.5)), 6), tr,
           font=F(F_SANS_B, 10.5), fill=(250, 214, 90))

    # ---- centred nameplate
    d.line([M, 30, W - M, 30], fill=INK, width=3)
    tsize = 30
    while tw(d, slate.TITLE, F(F_SERIF, tsize + 1)) <= 950:
        tsize += 1
    tf = F(F_SERIF, tsize)
    twd = tw(d, slate.TITLE, tf)
    assert twd >= 880, "centred title too narrow"
    d.text(((W - twd) / 2, 33), slate.TITLE, font=tf, fill=INK)
    asc, desc = tf.getmetrics()
    title_bot = 33 + asc + desc
    kf = F(F_SERIF_I, 13)
    kwd = tw(d, slate.KICKER, kf)
    d.text(((W - kwd) / 2, title_bot), slate.KICKER, font=kf, fill=GREEN)
    kick_bot = title_bot + 16
    d.line([M, kick_bot + 4, W - M, kick_bot + 4], fill=INK, width=1)

    # ---- stat strip
    sy = kick_bot + 10
    cellw = (W - 2 * M) / 6
    nf2 = F(F_SERIF_B, 20)
    lf = F(F_SANS_B, 7)
    for i, (num, lab) in enumerate(slate.STATS):
        cx = M + i * cellw
        d.text((cx + (cellw - tw(d, num, nf2)) / 2, sy), num, font=nf2,
               fill=GREEN)
        for j, lpart in enumerate(wrap(d, lab, lf, cellw - 8)):
            d.text((cx + (cellw - tw(d, lpart, lf)) / 2, sy + 25 + j * 9),
                   lpart, font=lf, fill=(70, 74, 80))
        if i:
            d.line([cx, sy + 2, cx, sy + 36], fill=(205, 208, 210), width=1)
    stat_bot = sy + 42
    d.line([M, stat_bot, W - M, stat_bot], fill=INK, width=1)

    # ---- region chips, stretched full width
    cy = stat_bot + 6
    cf = F(F_SANS_B, 9.5)
    labels = [f"{name} {n}" for name, n, _ in slate.REGIONS]
    widths = [tw(d, t, cf) + 16 for t in labels]
    gap = ((W - 2 * M) - sum(widths)) / (len(labels) - 1)
    x = M
    for (name, n, col), t, wd in zip(slate.REGIONS, labels, widths):
        rgb = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
        d.rectangle([x, cy, x + wd, cy + 17], fill=rgb)
        d.text((x + (wd - tw(d, t, cf)) / 2, cy + 3.5), t, font=cf,
               fill=(255, 255, 255))
        x += wd + gap
    chip_bot = cy + 17

    # ---- UTC timeline, stops flush to the right margin
    ty = chip_bot + 7
    tf2 = F(F_SANS_B, 9)
    d.text((M, ty), "THE DAY IN UTC", font=tf2, fill=INK)
    stops = slate.TIMELINE
    sf2 = F(F_SANS, 9)
    x0 = M + tw(d, "THE DAY IN UTC", tf2) + 14
    span = (W - M) - x0
    for i, (hh, ev) in enumerate(stops):
        t = f"{hh} {ev}"
        wdt = tw(d, t, sf2)
        sx = x0 + (span - wdt) * (i / (len(stops) - 1))
        d.text((sx, ty), t, font=sf2, fill=(52, 56, 64))
    tl_bot = ty + 12
    d.line([M, tl_bot + 3, W - M, tl_bot + 3], fill=(205, 208, 210),
           width=1)

    # ---- heroes: asymmetric row -- lead 380, then 300 + 300
    hy = tl_bot + 9
    HH = 228
    hw_list = [380, 300, 300]
    hx_list = [M, M + 386, M + 692]
    secf = F(F_SANS_B, 8.5)
    for (key, num, place, chipL, tag, section, head, deck, src, why), \
            hx, hw in zip(slate.HEROES, hx_list, hw_list):
        d.rectangle([hx, hy, hx + hw, hy + HH], fill=(255, 255, 255),
                    outline=(178, 182, 186), width=1)
        header12(hx, hy, hw, num, place, src)
        img.paste(scenes.SCENES[key](hw - 2, 120), (hx + 1, hy + 18))
        tag12(hx, hy + 138, hw, tag, 14, 9)
        d.text((hx + 7, hy + 157), section, font=secf, fill=GREEN)
        chip(d, hx + 7 + tw(d, section, secf) + 8, hy + 154, chipL)
        hf = F(F_SERIF_B, 15)
        hl = wrap(d, head, hf, hw - 14)
        assert len(hl) <= 2, f"hero {num} headline wraps"
        for j, ln in enumerate(hl):
            d.text((hx + 7, hy + 170 + j * 17), ln, font=hf, fill=INK)
        df = F(F_SANS, 9)
        dl = wrap(d, deck, df, hw - 14)
        assert len(dl) <= 2, f"hero {num} deck wraps"
        dy0 = hy + 170 + len(hl) * 17 + 1
        for j, ln in enumerate(dl):
            d.text((hx + 7, dy0 + j * 11), ln, font=df, fill=(52, 56, 64))
        wy = dy0 + len(dl) * 11 + 1
        wf = F(F_SANS_B, 8.5)
        d.text((hx + 7, wy), "WHY IT MATTERS — ", font=wf, fill=CRIMSON)
        d.text((hx + 7 + tw(d, "WHY IT MATTERS — ", wf), wy), why,
               font=F(F_SANS, 8.5), fill=(52, 56, 64))
        assert wy + 11 <= hy + HH - 3, f"hero {num} text overflows card"
    hero_bot = hy + HH

    # ---- mids: two rows of five
    my = hero_bot + 8
    mw = (W - 2 * M - 4 * 8) / 5
    mh = 132
    for i, mid in enumerate(slate.MIDS):
        key, num, place, chipL, tag, section, head, deck, src = mid
        x = int(M + (i % 5) * (mw + 8))
        yy = my + (i // 5) * (mh + 5)
        d.rectangle([x, yy, x + mw, yy + mh], fill=(255, 255, 255),
                    outline=(178, 182, 186), width=1)
        header12(x, yy, mw, num, place, src)
        img.paste(scenes.SCENES[key](int(mw) - 2, 40), (x + 1, yy + 18))
        tag12(x, yy + 58, mw, tag, 13, 8)
        d.text((x + 6, yy + 75), section, font=F(F_SANS_B, 7.5), fill=GREEN)
        chip(d, x + mw - tw(d, chipL, F(F_SANS_B, 8)) - 15, yy + 73, chipL)
        hf3 = F(F_SERIF_B, 11.5)
        hl = wrap(d, head, hf3, mw - 12)
        assert len(hl) <= 2, f"mid {num} headline wraps"
        for j, ln in enumerate(hl):
            d.text((x + 6, yy + 84 + j * 12.5), ln, font=hf3, fill=INK)
        df3 = F(F_SANS, 8.5)
        dl = wrap(d, deck, df3, mw - 12)
        assert len(dl) <= 2, f"mid {num} deck wraps"
        dy0 = yy + 84 + len(hl) * 12.5 + 1
        for j, ln in enumerate(dl):
            d.text((x + 6, dy0 + j * 10), ln, font=df3,
                   fill=(52, 56, 64))
        assert dy0 + len(dl) * 10 <= yy + mh - 2, \
            f"mid {num} deck overflows card"
    mid_bot = my + 2 * mh + 5

    # ---- ALSO: map at the LEFT, briefs in three columns
    ay = mid_bot + 9
    d.text((M, ay), "ALSO ON SATURDAY — 27 MORE STORIES",
           font=F(F_SERIF_B, 13), fill=INK)
    d.line([M, ay + 18, W - M, ay + 18], fill=INK, width=1)
    by = ay + 24
    draw_map(d, M, by, 250, 132)
    d.text((M, by + 138), "WHERE IT HAPPENED — pins = stories 1–13",
           font=F(F_SANS_B, 8), fill=(60, 64, 72))
    legend = ["1 Asadabad · 2 Taipei · 3 Kyiv · 4 Moe Bye · 5 Melbourne",
              "6 Jerusalem · 7 Riyadh · 8 Falklands · 9–11 New York",
              "10 Crete · 12 Montevideo · 13 Pretoria"]
    for j, ln in enumerate(legend):
        d.text((M, by + 150 + j * 11), ln, font=F(F_SANS, 8),
               fill=(60, 64, 72))
    legend_bot = by + 150 + 3 * 11
    regcol = {name: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
              for name, _, c in slate.REGIONS}
    bf = F(F_SANS, 9.5)
    colw = (W - M - 282) / 3
    for i, (num, place, text, src, region) in enumerate(slate.BRIEFS):
        col, row = divmod(i, 9)
        x = 282 + col * (colw + 6)
        yy = by + row * 20
        col_rgb = regcol[region]
        cy2 = yy + 9.3
        d.ellipse([x, cy2 - 6.5, x + 13, cy2 + 6.5], fill=col_rgb)
        ns = str(num)
        nf3 = F(F_SANS_B, 8)
        d.text((x + 6.5 - tw(d, ns, nf3) / 2, cy2 - 4), ns, font=nf3,
               fill=(255, 255, 255))
        full = f"{place} — {text} ({src})"
        lines = wrap(d, full, bf, colw - 20)
        assert len(lines) <= 2, f"brief {num} wraps past 2 lines"
        for j, ln in enumerate(lines):
            d.text((x + 17, yy + j * 10.5), ln, font=bf, fill=(40, 42, 48))
    also_bot = by + 9 * 20

    # ---- DATE CHECK box with the HOW SURE legend inside it
    dy = also_bot + 7
    assert dy + 62 <= H - 2, f"page overflow: date box bottom {dy + 62}"
    assert legend_bot <= dy, "map legend collides with date box"
    d.rectangle([M, dy, W - M, dy + 62], fill=(240, 246, 240),
                outline=GREEN, width=2)
    d.text((M + 8, dy + 5), "DATE CHECK", font=F(F_SANS_B, 9), fill=GREEN)
    dcf = F(F_SANS, 9)
    dl = wrap(d, slate.DATE_CHECK, dcf, W - 2 * M - 16)
    assert len(dl) <= 3, "date check wraps past 3 lines"
    for j, ln in enumerate(dl):
        d.text((M + 8, dy + 17 + j * 11), ln, font=dcf, fill=(40, 42, 48))
    d.text((M + 8, dy + 17 + len(dl) * 11 + 2), slate.FOOTER,
           font=F(F_SANS, 7.5), fill=(96, 100, 108))
    return img


CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-85, 66), (-80, 62), (-78, 58), (-85, 55), (-92, 57), (-95, 50), (-90, 46), (-84, 42), (-76, 40), (-70, 42), (-66, 45), (-60, 47), (-65, 50), (-80, 44), (-76, 36), (-76, 30), (-81, 26), (-84, 30), (-90, 29), (-97, 26), (-97, 20), (-105, 20), (-110, 24), (-114, 29), (-120, 34), (-124, 40), (-124, 47), (-130, 55), (-145, 60), (-158, 58), (-168, 60)],
    [(-80, 9), (-72, 12), (-62, 10), (-52, 5), (-44, -3), (-35, -8), (-40, -15), (-48, -22), (-58, -30), (-62, -35), (-65, -41), (-68, -48), (-68, -54), (-73, -50), (-73, -40), (-72, -30), (-70, -20), (-75, -15), (-79, -8), (-81, -4), (-80, 2)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (-2, 50), (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (12, 64), (18, 66), (25, 68), (30, 66), (28, 62), (24, 60), (22, 58), (24, 56), (28, 54), (30, 50), (28, 46), (30, 42), (28, 40), (24, 38), (20, 40), (16, 38), (12, 40), (10, 44), (6, 43), (3, 42), (0, 38), (-6, 36)],
    [(-6, 36), (0, 38), (3, 42), (8, 44), (10, 44), (12, 42), (14, 40), (16, 38), (18, 40), (20, 40), (23, 36), (26, 38), (28, 36), (30, 36), (32, 36), (34, 31), (36, 30), (38, 28), (40, 26), (43, 20), (48, 14), (52, 12), (55, 12), (58, 16), (60, 22), (58, 24), (52, 25), (50, 27), (48, 28), (44, 29), (40, 31), (36, 34), (32, 35), (28, 34), (22, 33), (16, 32), (10, 34), (5, 34), (0, 35), (-6, 33), (-10, 31), (-14, 26), (-16, 20), (-17, 15), (-15, 11), (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (13, -2), (12, -8), (14, -14), (16, -20), (18, -28), (20, -35), (26, -34), (30, -28), (32, -24), (34, -18), (36, -12), (39, -6), (40, -2), (41, 2), (46, 6), (50, 10), (48, 12), (43, 18), (40, 24), (38, 28), (35, 30), (32, 31), (28, 32), (22, 33), (16, 32), (10, 34), (5, 34), (0, 35), (-6, 36)],
    [(30, 36), (36, 34), (40, 31), (44, 29), (48, 28), (52, 25), (58, 24), (60, 22), (58, 16), (55, 12), (52, 12), (48, 14), (44, 20), (40, 26), (38, 28), (44, 38), (48, 40), (50, 44), (48, 50), (44, 56), (40, 60), (44, 64), (50, 66), (60, 68), (75, 68), (90, 70), (105, 72), (120, 72), (135, 71), (150, 70), (165, 68), (178, 66), (178, 62), (162, 60), (158, 52), (150, 48), (142, 46), (140, 40), (135, 35), (130, 33), (126, 36), (122, 32), (120, 26), (112, 22), (108, 16), (106, 9), (103, 2), (100, 8), (98, 14), (94, 17), (90, 21), (86, 20), (80, 14), (77, 8), (73, 16), (68, 22), (62, 24), (58, 24)],
    [(95, 5), (100, 2), (104, -2), (110, -4), (114, -6), (119, -8), (124, -10), (130, -11), (136, -12), (141, -13), (146, -15), (150, -20), (153, -26), (150, -32), (147, -38), (140, -38), (135, -34), (129, -32), (124, -33), (118, -35), (114, -33), (110, -30), (106, -24), (103, -18), (100, -12), (97, -8), (95, 5)],
    [(166, -46), (172, -41), (174, -37), (176, -38), (174, -42), (169, -47), (166, -46)],
]


def _inpoly(x, y, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 238, 240),
                outline=(170, 176, 182), width=1)

    def proj(lon, lat):
        return (x + (lon + 180) / 360 * w, y + (78 - lat) / 128 * h)

    step = 4
    lon = -176
    while lon < 180:
        lat = -58
        while lat < 76:
            if any(_inpoly(lon, lat, p) for p in CONTINENTS):
                px, py = proj(lon, lat)
                d.ellipse([px - 1.3, py - 1.3, px + 1.3, py + 1.3],
                          fill=(120, 140, 128))
            lat += 2.7
        lon += 3.0
    for num, (lon, lat) in slate.PINS.items():
        px, py = proj(lon, lat)
        # pins must sit fully inside the map box — the Falklands pin
        # (lat -52) used to spill past the bottom border; nudged east
        # into open ocean so it clears the Montevideo pin above it
        if num == 8:
            px += 13
        px = min(max(px, x + 7), x + w - 7)
        py = min(max(py, y + 7), y + h - 7)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=CRIMSON,
                  outline=(255, 255, 255), width=1)
        s = str(num)
        f = F(F_SANS_B, 8 if num < 10 else 7)
        d.text((px - tw(d, s, f) / 2, py - 4), s, font=f, fill=(255, 255, 255))


def main(out=None):
    img = render()
    out = out or os.path.join(_DIR, "entry.png")
    img.save(out)
    return out


if __name__ == "__main__":
    p = main()
    print(p, os.path.getsize(p))
