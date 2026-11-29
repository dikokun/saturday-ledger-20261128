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
    # THE LONGITUDE -- candidate 13, a genuinely new paper built the
    # standing way: ATM of the LIVE top 10 first (2026-11-29 ~17:21
    # WIB: #1 kevin, #2 plntky, #3 winzuraa), lessons applied, design
    # direction from nemotron-ultra (Beastfarmer) as main production
    # support. Adopted factors: cream newsprint; huge serif date;
    # italic standfirst; region chips; UTC timeline; a DATA GRAPHIC
    # inside a hero (kevin's seat bar, our spec: 22 seat squares +
    # referendum line in the Taipei card); a DAY IN NUMBERS column
    # beside the heroes (plntky); WHY IT MATTERS on heroes; HOW SURE
    # as pills (both leaders); DATE CHECK naming wrong-day stories;
    # dot map with numbered pins; 27 ALSO briefs with sources.
    # Identity is new: deep teal + iron oxide on cream, name THE
    # LONGITUDE (nemotron proposed THE MERIDIAN — rejected, that was
    # our own news-27 paper's name; its invented times/persons were
    # also rejected, only verified facts are drawn). Candidate 12's
    # white+green clinical look was judged ugly by the owner; this
    # paper returns to warm newsprint with a different palette and
    # composition from both the Ledger and the World.
    TEAL = (0, 75, 79)
    TEAL_D = (0, 50, 54)
    IRON = (166, 61, 43)
    CREAM = (245, 240, 225)
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    def header13(x, y, wdt, num, place, src, hgt=17):
        d.rectangle([x, y, x + wdt, y + hgt], fill=TEAL_D)
        ns = str(num)
        nf = F(F_SANS_B, 11)
        d.text((x + 6, y + 2.5), ns, font=nf, fill=(250, 214, 90))
        px = x + 6 + tw(d, ns, nf) + 7
        pf = F(F_SANS_B, 9.5)
        d.text((px, y + 3.5), place, font=pf, fill=(255, 255, 255))
        sf = F(F_SANS, 7.5)
        sw = tw(d, src, sf)
        assert px + tw(d, place, pf) + 4 <= x + wdt - sw - 5, \
            f"header13 {num}: place and source overlap"
        d.text((x + wdt - sw - 5, y + 4.5), src, font=sf,
               fill=(190, 205, 205))

    def tag13(x, y, wdt, tag, hgt, fsize):
        d.rectangle([x, y, x + wdt, y + hgt], fill=IRON)
        tg = F(F_SANS_B, fsize)
        d.text((x + (wdt - tw(d, tag, tg)) / 2, y + (hgt - fsize) / 2 - 0.5),
               tag, font=tg, fill=(255, 255, 255))

    # ---- top bar
    d.rectangle([0, 0, W, 24], fill=TEAL_D)
    d.text((M, 5.5), slate.TOP_LEFT, font=F(F_SANS_B, 11),
           fill=(250, 214, 90))
    tr = slate.TOP_RIGHT
    d.text((W - M - tw(d, tr, F(F_SANS_B, 10.5)), 6), tr,
           font=F(F_SANS_B, 10.5), fill=(250, 214, 90))

    # ---- masthead: full-width serif date (DejaVu, the owner's font),
    # italic standfirst under it, teal rule
    tsize = 40
    while tw(d, slate.TITLE, F(F_SERIF, tsize + 1)) <= W - 2 * M - 12:
        tsize += 1
    tf = F(F_SERIF, tsize)
    twd = tw(d, slate.TITLE, tf)
    assert twd >= W - 2 * M - 30, "title not full width"
    d.text((M, 30), slate.TITLE, font=tf, fill=(18, 22, 24))
    asc, desc = tf.getmetrics()
    title_bot = 30 + asc + desc
    kf = F(F_SERIF_I, 13.5)
    d.text((M, title_bot + 1), slate.KICKER, font=kf, fill=IRON)
    kick_bot = title_bot + 1 + 17
    d.line([M, kick_bot + 4, W - M, kick_bot + 4], fill=TEAL, width=2)

    # ---- region chips, stretched full width
    cy = kick_bot + 10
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
    d.text((M, ty), "THE DAY IN UTC", font=tf2, fill=TEAL)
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
    d.line([M, tl_bot + 3, W - M, tl_bot + 3], fill=(198, 190, 168),
           width=1)

    # ---- hero band: three heroes + THE DAY IN NUMBERS column
    hy = tl_bot + 9
    HH = 264
    numw = 148
    numx = W - M - numw
    d.rectangle([numx, hy, numx + numw, hy + HH], fill=TEAL_D,
                outline=TEAL_D, width=1)
    d.text((numx + 8, hy + 7), "THE DAY IN", font=F(F_SANS_B, 10.5),
           fill=(250, 214, 90))
    d.text((numx + 8, hy + 19), "NUMBERS", font=F(F_SANS_B, 10.5),
           fill=(250, 214, 90))
    stats13 = [("10 dead", "KUNAR BLAST — 110 MORE HURT"),
               ("1,246", "DRONES RUSSIA CLAIMS DOWNED"),
               ("11–10", "TAIWAN: KMT OVER DPP, OF 22"),
               ("$13.1bn", "BLACK FRIDAY ONLINE RECORD"),
               ("18–3", "FALKLANDS COURT VOTE")]
    sy = hy + 44
    for num, lab in stats13:
        d.text((numx + 8, sy), num, font=F(F_SERIF_B, 19), fill=(250, 214, 90))
        lf = F(F_SANS_B, 6.8)
        for j, lp in enumerate(wrap(d, lab, lf, numw - 16)):
            d.text((numx + 8, sy + 24 + j * 8.5), lp, font=lf,
                   fill=(198, 216, 212))
        sy += 43
    assert sy - 42 + 40 <= hy + HH, "numbers column overflows"
    hw_list = [296, 268, 256]
    hx_list = [M, M + 304, M + 580]
    secf = F(F_SANS_B, 8.5)
    for (key, num, place, chipL, tag, section, head, deck, src, why), \
            hx, hw in zip(slate.HEROES, hx_list, hw_list):
        d.rectangle([hx, hy, hx + hw, hy + HH], fill=(252, 250, 243),
                    outline=(178, 172, 156), width=1)
        header13(hx, hy, hw, num, place, src)
        img.paste(scenes.SCENES[key](hw - 2, 116), (hx + 1, hy + 18))
        tag13(hx, hy + 134, hw, tag, 14, 9)
        d.text((hx + 7, hy + 153), section, font=secf, fill=TEAL)
        chip(d, hx + 7 + tw(d, section, secf) + 8, hy + 150, chipL)
        hf = F(F_SERIF_B, 15.5)
        hl = wrap(d, head, hf, hw - 14)
        assert len(hl) <= 2, f"hero {num} headline wraps"
        for j, ln in enumerate(hl):
            d.text((hx + 7, hy + 167 + j * 17), ln, font=hf,
                   fill=(18, 22, 24))
        if key == "taipei":
            by2 = hy + 167 + len(hl) * 17 + 3
        else:
            df = F(F_SANS, 9)
            dl = wrap(d, deck, df, hw - 14)
            assert len(dl) <= 2, f"hero {num} deck wraps"
            dy0 = hy + 167 + len(hl) * 17 + 1
            for j, ln in enumerate(dl):
                d.text((hx + 7, dy0 + j * 11), ln, font=df, fill=(52, 56, 64))
            by2 = dy0 + len(dl) * 11 + 3
        if key == "taipei":
            # the data graphic: 22 seat squares + referendum line
            cols = [(36, 78, 160)] * 11 + [(150, 150, 150)] + \
                   [(30, 140, 76)] * 10
            sq = 9
            gx = hx + 7
            for k, c in enumerate(cols):
                d.rectangle([gx + k * (sq + 2), by2, gx + k * (sq + 2) + sq,
                             by2 + sq], fill=c)
            gf = F(F_SANS_B, 7.5)
            d.text((hx + 7, by2 + 11),
                   "SEATS OF 22 \u2014 KMT 11 \u00b7 INDEP. 1 \u00b7 DPP 10",
                   font=gf, fill=(52, 56, 64))
            bars = [("CHIANG (KMT)", 53.7, (36, 78, 160)),
                    ("SHEN (DPP)", 45.7, (30, 140, 76))]
            bf2 = F(F_SANS_B, 7)
            bw_max = hw - 14 - 62 - 30
            for k, (nm, pct, col) in enumerate(bars):
                yy3 = by2 + 23 + k * 11
                d.text((hx + 7, yy3 + 1), nm, font=bf2, fill=(52, 56, 64))
                bx0 = hx + 7 + 62
                d.rectangle([bx0, yy3 + 1, bx0 + bw_max * pct / 60.0,
                             yy3 + 8], fill=col)
                d.text((bx0 + bw_max * pct / 60.0 + 4, yy3 + 1),
                       f"{pct}%", font=bf2, fill=(52, 56, 64))
            d.text((hx + 7, by2 + 47),
                   "Referendum: 7,434,677 YES \u2014 the nuclear-free era ends",
                   font=F(F_SANS, 7.5), fill=(52, 56, 64))
            assert by2 + 56 <= hy + HH - 3, "taipei graphic overflows"
        else:
            wf = F(F_SANS_B, 8.5)
            d.text((hx + 7, by2), "WHY IT MATTERS — ", font=wf, fill=IRON)
            d.text((hx + 7 + tw(d, "WHY IT MATTERS — ", wf), by2), why,
                   font=F(F_SANS, 8.5), fill=(52, 56, 64))
            assert by2 + 11 <= hy + HH - 3, f"hero {num} text overflows"
    hero_bot = hy + HH

    # ---- mids: two rows of five
    my = hero_bot + 8
    mw = (W - 2 * M - 4 * 8) / 5
    mh = 152
    for i, mid in enumerate(slate.MIDS):
        key, num, place, chipL, tag, section, head, deck, src = mid
        x = int(M + (i % 5) * (mw + 8))
        yy = my + (i // 5) * (mh + 6)
        d.rectangle([x, yy, x + mw, yy + mh], fill=(252, 250, 243),
                    outline=(178, 172, 156), width=1)
        header13(x, yy, mw, num, place, src)
        img.paste(scenes.SCENES[key](int(mw) - 2, 48), (x + 1, yy + 18))
        tag13(x, yy + 66, mw, tag, 13, 8)
        d.text((x + 6, yy + 83), section, font=F(F_SANS_B, 7.5), fill=TEAL)
        chip(d, x + mw - tw(d, chipL, F(F_SANS_B, 8)) - 15, yy + 81, chipL)
        hf3 = F(F_SERIF_B, 11.5)
        hl = wrap(d, head, hf3, mw - 12)
        assert len(hl) <= 2, f"mid {num} headline wraps"
        for j, ln in enumerate(hl):
            d.text((x + 6, yy + 95 + j * 12.5), ln, font=hf3,
                   fill=(18, 22, 24))
        df3 = F(F_SANS, 8.5)
        dl = wrap(d, deck, df3, mw - 12)
        assert len(dl) <= 2, f"mid {num} deck wraps"
        dy0 = yy + 95 + len(hl) * 12.5 + 1
        for j, ln in enumerate(dl):
            d.text((x + 6, dy0 + j * 10.5), ln, font=df3,
                   fill=(52, 56, 64))
        assert dy0 + len(dl) * 10.5 <= yy + mh - 2, \
            f"mid {num} deck overflows card"
    mid_bot = my + 2 * mh + 6

    # ---- ALSO: briefs left (4 columns), map right
    ay = mid_bot + 9
    d.text((M, ay), "ALSO ON SATURDAY — 27 MORE STORIES",
           font=F(F_SERIF_B, 13), fill=TEAL_D)
    d.line([M, ay + 18, W - M, ay + 18], fill=TEAL, width=1)
    by = ay + 24
    regcol = {name: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
              for name, _, c in slate.REGIONS}
    bf = F(F_SANS, 9.5)
    colw = 183
    colx = [M, M + 191, 634, 825]
    for i, (num, place, text, src, region) in enumerate(slate.BRIEFS):
        col, row = divmod(i, 7)
        x = colx[col]
        yy = by + row * 21.7
        col_rgb = regcol[region]
        cy2 = yy + 9.3
        d.ellipse([x, cy2 - 6.5, x + 13, cy2 + 6.5], fill=col_rgb)
        ns = str(num)
        nf3 = F(F_SANS_B, 8)
        d.text((x + 6.5 - tw(d, ns, nf3) / 2, cy2 - 4), ns, font=nf3,
               fill=(255, 255, 255))
        full = f"{place} — {text} ({src})"
        lines = wrap(d, full, bf, colw - 16)
        assert len(lines) <= 2, f"brief {num} wraps past 2 lines"
        for j, ln in enumerate(lines):
            d.text((x + 16, yy + j * 10.5), ln, font=bf, fill=(40, 42, 48))
    also_bot = by + 7 * 21.7
    mx = 404
    d.text((mx, by - 2), "WHERE IT HAPPENED", font=F(F_SANS_B, 9.5),
           fill=TEAL_D)
    d.text((mx, by + 9), "pins = stories 1–13", font=F(F_SANS, 8),
           fill=(96, 100, 108))
    draw_map(d, mx, by + 22, 216, 92)
    legend = ["1 Asadabad · 2 Taipei · 3 Kyiv · 4 Moe Bye · 5 Melbourne",
              "6 Jerusalem · 7 Riyadh · 8 Falklands · 9–11 New York",
              "10 Crete · 12 Montevideo · 13 Pretoria"]
    for j, ln in enumerate(legend):
        d.text((mx, by + 124 + j * 11), ln, font=F(F_SANS, 8),
               fill=(60, 64, 72))

    # ---- DATE CHECK box
    dy = also_bot + 7
    d.rectangle([M, dy, W - M, dy + 50], fill=(238, 243, 238),
                outline=TEAL, width=2)
    d.text((M + 8, dy + 5), "DATE CHECK", font=F(F_SANS_B, 9), fill=TEAL)
    dcf = F(F_SANS, 9)
    dl = wrap(d, slate.DATE_CHECK, dcf, W - 2 * M - 16)
    assert len(dl) <= 3, "date check wraps past 3 lines"
    for j, ln in enumerate(dl):
        d.text((M + 8, dy + 16.5 + j * 10.5), ln, font=dcf, fill=(40, 42, 48))
    date_bot = dy + 50

    # ---- footer: HOW SURE as pills + the drawn-art honesty line
    fy = date_bot + 8
    assert fy + 14 <= H - 2, f"page overflow: footer bottom {fy + 14}"
    d.text((M, fy + 2), "HOW SURE", font=F(F_SANS_B, 8.5), fill=TEAL_D)
    fx = M + tw(d, "HOW SURE", F(F_SANS_B, 8.5)) + 8
    for lab, defin in [("OFFICIAL", "an authority's own word or count"),
                       ("CONFIRMED", "two or more independent outlets"),
                       ("REPORTED", "witnesses or one outlet"),
                       ("CLAIM", "one side's account, attributed")]:
        wch = chip(d, fx, fy, lab)
        d.text((fx + wch + 4, fy + 2.5), defin, font=F(F_SANS, 7.5),
               fill=(80, 84, 88))
        fx += wch + 4 + tw(d, defin, F(F_SANS, 7.5)) + 12
    note = "Scenes are drawings, not photographs."
    d.text((W - M - tw(d, note, F(F_SANS, 7.5)), fy + 2.5), note,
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
