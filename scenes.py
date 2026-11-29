# Scene illustrations for THE SATURDAY LEDGER (news-image-20261128).
# Each scene is drawn layered (sky / far / mid / foreground / detail) on a
# 2x canvas and downscaled, so edges stay clean at judging size.
from PIL import Image, ImageDraw

SS = 2


def canvas(w, h):
    img = Image.new("RGB", (w * SS, h * SS), (240, 235, 220))
    return img, ImageDraw.Draw(img)


def sky(d, w, h, top, bottom, split=0.62):
    """Two-band sky with a soft horizon glow."""
    W, H = w * SS, h * SS
    for i in range(int(H * split)):
        t = i / max(1, int(H * split))
        c = tuple(int(top[j] + (bottom[j] - top[j]) * t) for j in range(3))
        d.line([(0, i), (W, i)], fill=c)


def sun(d, cx, cy, r, col=(250, 214, 120)):
    d.ellipse([cx * SS - r * SS, cy * SS - r * SS, cx * SS + r * SS,
               cy * SS + r * SS], fill=col)


def hills(d, w, h, base, col):
    W, H = w * SS, h * SS
    pts = [(0, H), (0, int(H * base))]
    for i, f in enumerate([0.94, 1.0, 0.9, 0.98, 0.92, 1.0, 0.95]):
        pts.append((int(W * (i + 1) / 7), int(H * base * f)))
    pts.append((W, H))
    d.polygon(pts, fill=col)


def tower_block(d, x, y, w, h, col, win=(250, 230, 150)):
    d.rectangle([x * SS, y * SS, (x + w) * SS, (y + h) * SS], fill=col)
    step = 7
    for wy in range(int(y) + 5, int(y + h) - 3, step):
        for wx in range(int(x) + 3, int(x + w) - 3, 6):
            d.rectangle([wx * SS, wy * SS, (wx + 2.4) * SS, (wy + 2.6) * SS],
                        fill=win)


def burst(d, cx, cy, r, col=(255, 176, 66), core=(255, 240, 190)):
    import math
    for k in range(12):
        a = k * math.pi / 6
        x2 = cx + r * 1.5 * math.cos(a)
        y2 = cy + r * 1.5 * math.sin(a)
        d.line([(cx * SS, cy * SS), (x2 * SS, y2 * SS)], fill=col,
               width=max(2, SS * 2))
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
              fill=core)


def smoke(d, cx, cy, col=(70, 66, 70)):
    for dx, dy, r in [(0, 0, 7), (7, -6, 9), (15, -10, 11), (24, -13, 13)]:
        d.ellipse([(cx + dx - r) * SS, (cy + dy - r) * SS,
                   (cx + dx + r) * SS, (cy + dy + r) * SS], fill=col)


def drone(d, cx, cy, s, col=(205, 212, 228)):
    d.line([(cx - s) * SS, (cy - s * 0.6) * SS, (cx + s) * SS,
            (cy + s * 0.6) * SS], fill=col, width=SS * 2)
    d.line([(cx - s) * SS, (cy + s * 0.6) * SS, (cx + s) * SS,
            (cy - s * 0.6) * SS], fill=col, width=SS * 2)
    d.ellipse([(cx - s * 0.38) * SS, (cy - s * 0.32) * SS,
               (cx + s * 0.38) * SS, (cy + s * 0.32) * SS], fill=col)


# ---------------------------------------------------------------- scenes
def s_kunar(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (168, 196, 224), (238, 226, 196))
    sun(d, w * 0.82, h * 0.2, 13)
    hills(d, w, h, 0.52, (128, 148, 128))
    hills(d, w, h, 0.66, (96, 118, 96))
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(172, 156, 120))
    # school: long block, blue roof, flag
    sx, sy, sw, sh = w * 0.06, gy - h * 0.30, w * 0.44, h * 0.30
    d.rectangle([sx * SS, sy * SS, (sx + sw) * SS, gy * SS], fill=(238, 230, 208))
    d.polygon([(sx - 4) * SS, sy * SS, (sx + sw + 4) * SS, sy * SS,
               (sx + sw * 0.72) * SS, (sy - h * 0.10) * SS,
               (sx + sw * 0.28) * SS, (sy - h * 0.10) * SS], fill=(44, 84, 148))
    for i in range(5):
        wx = sx + 8 + i * (sw - 14) / 5
        d.rectangle([wx * SS, (sy + sh * 0.3) * SS, (wx + 9) * SS,
                     (sy + sh * 0.62) * SS], fill=(70, 96, 128))
    d.line([(sx + sw * 0.5) * SS, (sy - h * 0.10) * SS,
            (sx + sw * 0.5) * SS, (sy - h * 0.24) * SS], fill=(40, 40, 40), width=SS * 2)
    d.polygon([(sx + sw * 0.5) * SS, (sy - h * 0.24) * SS,
               (sx + sw * 0.5 + 13) * SS, (sy - h * 0.20) * SS,
               (sx + sw * 0.5) * SS, (sy - h * 0.16) * SS], fill=(190, 40, 44))
    d.text((sx + 6 * SS / SS, (sy + sh * 0.72) * SS), "", fill=(0, 0, 0))
    # depot with blast
    dx0, dy0 = w * 0.60, gy - h * 0.20
    d.rectangle([dx0 * SS, dy0 * SS, (dx0 + w * 0.20) * SS, gy * SS],
                fill=(150, 138, 116))
    d.polygon([(dx0 - 3) * SS, dy0 * SS, (dx0 + w * 0.20 + 3) * SS, dy0 * SS,
               (dx0 + w * 0.10) * SS, (dy0 - h * 0.08) * SS], fill=(96, 88, 74))
    burst(d, dx0 + w * 0.10, dy0 - h * 0.06, 11)
    smoke(d, dx0 + w * 0.13, dy0 - h * 0.16, (88, 82, 84))
    # ambulance foreground
    ax, ay = w * 0.60, gy + h * 0.02
    d.rectangle([ax * SS, ay * SS, (ax + w * 0.30) * SS, (ay + h * 0.10) * SS],
                fill=(246, 246, 244), outline=(150, 150, 150), width=SS)
    d.rectangle([(ax + w * 0.02) * SS, (ay - h * 0.055) * SS,
                 (ax + w * 0.13) * SS, ay * SS], fill=(246, 246, 244),
                outline=(150, 150, 150), width=SS)
    d.rectangle([(ax + w * 0.145) * SS, (ay + h * 0.028) * SS,
                 (ax + w * 0.175) * SS, (ay + h * 0.075) * SS], fill=(200, 40, 44))
    d.rectangle([(ax + w * 0.155) * SS, (ay + h * 0.018) * SS,
                 (ax + w * 0.165) * SS, (ay + h * 0.085) * SS], fill=(200, 40, 44))
    for wx in (ax + w * 0.06, ax + w * 0.24):
        d.ellipse([(wx - 5) * SS, (ay + h * 0.085) * SS, (wx + 5) * SS,
                   (ay + h * 0.135) * SS], fill=(40, 40, 44))
    return img.resize((w, h), Image.LANCZOS)


def s_taipei(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (150, 188, 228), (240, 230, 200))
    sun(d, w * 0.12, h * 0.18, 12)
    hills(d, w, h, 0.60, (140, 164, 140))
    gy = h * 0.88
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(196, 188, 168))
    # skyline
    for x, bw, bh, c in [(0.03, 0.10, 0.34, (104, 122, 148)),
                         (0.16, 0.08, 0.26, (122, 138, 160)),
                         (0.68, 0.09, 0.30, (110, 128, 152)),
                         (0.80, 0.11, 0.38, (96, 116, 144)),
                         (0.93, 0.06, 0.24, (122, 138, 160))]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, c)
    # Taipei 101: stacked tiers + spire
    cx = w * 0.52
    base = gy
    tierw = w * 0.085
    for i in range(5):
        th = h * 0.075
        tw_ = tierw * (1 - i * 0.07)
        d.rectangle([(cx - tw_ / 2) * SS, (base - th * (i + 1)) * SS,
                     (cx + tw_ / 2) * SS, (base - th * i) * SS],
                    fill=(88, 128, 116), outline=(60, 92, 84), width=SS)
    d.line([cx * SS, (base - h * 0.375) * SS, cx * SS, (base - h * 0.52) * SS],
           fill=(60, 92, 84), width=SS * 2)
    # ballot box foreground with check slip
    bx, by, bw, bh = w * 0.08, gy - h * 0.02, w * 0.30, h * 0.16
    d.rectangle([bx * SS, by * SS, (bx + bw) * SS, (by + bh) * SS],
                fill=(176, 42, 48))
    d.rectangle([(bx + bw * 0.12) * SS, (by - h * 0.10) * SS,
                 (bx + bw * 0.88) * SS, by * SS], fill=(248, 246, 238),
                outline=(160, 160, 160), width=SS)
    d.line([(bx + bw * 0.30) * SS, (by - h * 0.055) * SS,
            (bx + bw * 0.46) * SS, (by - h * 0.015) * SS], fill=(30, 122, 62),
           width=SS * 3)
    d.line([(bx + bw * 0.46) * SS, (by - h * 0.015) * SS,
            (bx + bw * 0.74) * SS, (by - h * 0.095) * SS], fill=(30, 122, 62),
           width=SS * 3)
    d.text(((bx + bw * 0.30) * SS, (by + bh * 0.28) * SS), "", fill=(255, 255, 255))
    # bunting: blue and green flags
    for i, col in enumerate([(36, 78, 160), (30, 140, 76)] * 4):
        fx = w * (0.60 + i * 0.045)
        d.polygon([(fx) * SS, (h * 0.06) * SS, (fx + w * 0.035) * SS,
                   (h * 0.06) * SS, (fx + w * 0.017) * SS, (h * 0.16) * SS],
                  fill=col)
    d.line([w * 0.595 * SS, h * 0.055 * SS, w * 0.975 * SS, h * 0.055 * SS],
           fill=(90, 90, 90), width=SS)
    return img.resize((w, h), Image.LANCZOS)


def s_kyiv(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (16, 22, 44), (58, 62, 92), split=0.9)
    # stars
    for i in range(40):
        x = (i * 67) % int(w)
        y = (i * 37) % int(h * 0.5)
        d.point((x * SS, y * SS), fill=(220, 224, 240))
    gy = h * 0.84
    # city silhouette
    for x, bw, bh in [(0.0, 0.14, 0.22), (0.15, 0.10, 0.30), (0.27, 0.13, 0.18),
                      (0.62, 0.11, 0.26), (0.75, 0.10, 0.34), (0.87, 0.13, 0.22)]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, (24, 28, 46),
                    win=(250, 214, 130))
    # dome
    d.pieslice([(w * 0.44) * SS, (gy - h * 0.34) * SS, (w * 0.58) * SS,
                (gy - h * 0.10) * SS], 180, 360, fill=(30, 34, 54))
    d.rectangle([(w * 0.44) * SS, (gy - h * 0.22) * SS, (w * 0.58) * SS,
                 gy * SS], fill=(24, 28, 46))
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(14, 16, 28))
    # drone swarm + tracers
    for cx, cy, s in [(0.15, 0.22, 13), (0.31, 0.14, 10), (0.45, 0.26, 14),
                      (0.61, 0.16, 10), (0.75, 0.24, 12), (0.88, 0.13, 9)]:
        drone(d, w * cx, h * cy, s, (200, 206, 224))
    for x0, x1 in [(0.06, 0.30), (0.55, 0.74), (0.80, 0.44)]:
        d.line([(w * x0) * SS, gy * SS, (w * x1) * SS, h * 0.22 * SS],
               fill=(255, 196, 90), width=SS * 2)
    burst(d, w * 0.30, h * 0.22, 7, col=(255, 170, 80))
    burst(d, w * 0.74, h * 0.24, 6, col=(255, 170, 80))
    return img.resize((w, h), Image.LANCZOS)


def s_moebye(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (240, 205, 160), (250, 236, 205))
    sun(d, w * 0.85, h * 0.22, 13, (250, 190, 110))
    hills(d, w, h, 0.55, (150, 156, 116))
    gy = h * 0.85
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(188, 170, 128))
    # village houses
    for x, hw_, hh_ in [(0.05, 0.16, 0.20), (0.66, 0.15, 0.18), (0.83, 0.13, 0.15)]:
        d.rectangle([(w * x) * SS, (gy - h * hh_) * SS, (w * (x + hw_)) * SS,
                     gy * SS], fill=(232, 220, 192))
        d.polygon([(w * (x - 0.015)) * SS, (gy - h * hh_) * SS,
                   (w * (x + hw_ + 0.015)) * SS, (gy - h * hh_) * SS,
                   (w * (x + hw_ / 2)) * SS, (gy - h * (hh_ + 0.09)) * SS],
                  fill=(150, 96, 60))
    # wedding arch with flowers
    ax = w * 0.40
    for lx in (ax, ax + w * 0.20):
        d.line([lx * SS, gy * SS, lx * SS, (gy - h * 0.34) * SS],
               fill=(110, 84, 52), width=SS * 3)
    d.line([ax * SS, (gy - h * 0.34) * SS, (ax + w * 0.20) * SS,
            (gy - h * 0.34) * SS], fill=(110, 84, 52), width=SS * 3)
    for i in range(7):
        fx = ax + i * w * 0.033
        col = (216, 84, 110) if i % 2 else (250, 240, 235)
        d.ellipse([(fx - 4) * SS, (gy - h * 0.36) * SS, (fx + 4) * SS,
                   (gy - h * 0.30) * SS], fill=col)
    # falling bomb + burst where the smoke rises
    bx2, by2 = w * 0.30, h * 0.13
    d.polygon([(bx2 - 3) * SS, (by2 - 9) * SS, (bx2 + 3) * SS, (by2 - 9) * SS,
               (bx2 + 3) * SS, (by2 + 5) * SS, (bx2) * SS, (by2 + 10) * SS,
               (bx2 - 3) * SS, (by2 + 5) * SS], fill=(52, 54, 62))
    d.polygon([(bx2 - 7) * SS, (by2 - 13) * SS, (bx2 + 7) * SS, (by2 - 13) * SS,
               (bx2 + 3) * SS, (by2 - 8) * SS, (bx2 - 3) * SS, (by2 - 8) * SS],
              fill=(52, 54, 62))
    d.line([(bx2 - 10) * SS, (by2 - 16) * SS, (bx2 + 14) * SS,
            (by2 + 14) * SS], fill=(200, 90, 60), width=SS)
    burst(d, w * 0.70, gy - h * 0.10, 6, col=(230, 120, 50))
    smoke(d, w * 0.76, gy - h * 0.18, (128, 122, 124))
    return img.resize((w, h), Image.LANCZOS)


def s_melbourne(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (158, 192, 226), (242, 232, 204))
    sun(d, w * 0.14, h * 0.18, 12)
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(178, 172, 158))
    for x, bw, bh, c in [(0.02, 0.10, 0.36, (108, 126, 150)),
                         (0.15, 0.08, 0.26, (126, 142, 162)),
                         (0.70, 0.09, 0.32, (102, 120, 146)),
                         (0.82, 0.12, 0.42, (94, 112, 140)),
                         (0.95, 0.05, 0.26, (126, 142, 162))]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, c)
    # parliament dome centre
    cx = w * 0.46
    d.rectangle([(cx - w * 0.11) * SS, (gy - h * 0.20) * SS,
                 (cx + w * 0.11) * SS, gy * SS], fill=(226, 214, 188))
    d.pieslice([(cx - w * 0.075) * SS, (gy - h * 0.40) * SS,
                (cx + w * 0.075) * SS, (gy - h * 0.16) * SS], 180, 360,
               fill=(64, 110, 92))
    d.rectangle([(cx - 2) * SS, (gy - h * 0.44) * SS, (cx + 2) * SS,
                 (gy - h * 0.36) * SS], fill=(64, 110, 92))
    for i in range(5):
        wx = cx - w * 0.09 + i * w * 0.04
        d.rectangle([wx * SS, (gy - h * 0.13) * SS, (wx + w * 0.018) * SS,
                     gy * SS], fill=(196, 184, 158))
    # blue wave foreground right
    pts = [(w * 0.60, gy + h * 0.10), (w * 0.70, gy - h * 0.02),
           (w * 0.80, gy + h * 0.08), (w * 0.90, gy - h * 0.03),
           (w * 1.0, gy + h * 0.06), (w * 1.0, h), (w * 0.60, h)]
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=(44, 92, 168))

    # ballot box with red X slip, foreground on the wave
    bx, by, bw, bh = w * 0.63, gy - h * 0.13, w * 0.27, h * 0.15
    d.rectangle([bx * SS, by * SS, (bx + bw) * SS, (by + bh) * SS],
                fill=(52, 92, 160))
    d.rectangle([(bx + bw * 0.14) * SS, (by - h * 0.11) * SS,
                 (bx + bw * 0.86) * SS, by * SS], fill=(248, 246, 238),
                outline=(160, 160, 160), width=SS)
    d.line([(bx + bw * 0.30) * SS, (by - h * 0.095) * SS,
            (bx + bw * 0.68) * SS, (by - h * 0.02) * SS], fill=(196, 40, 44),
           width=SS * 3)
    d.line([(bx + bw * 0.68) * SS, (by - h * 0.095) * SS,
            (bx + bw * 0.30) * SS, (by - h * 0.02) * SS], fill=(196, 40, 44),
           width=SS * 3)
    return img.resize((w, h), Image.LANCZOS)


def s_jerusalem(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (240, 214, 168), (250, 240, 214))
    sun(d, w * 0.5, h * 0.24, 14, (250, 200, 110))
    gy = h * 0.85
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(206, 188, 150))
    # old-city wall + dome
    d.rectangle([0, (gy - h * 0.16) * SS, w * SS, gy * SS], fill=(216, 198, 160))
    for i in range(12):
        d.rectangle([(i * w / 12 + 3) * SS, (gy - h * 0.20) * SS,
                     (i * w / 12 + 10) * SS, (gy - h * 0.16) * SS],
                    fill=(216, 198, 160))
    cx = w * 0.30
    d.pieslice([(cx - w * 0.09) * SS, (gy - h * 0.46) * SS,
                (cx + w * 0.09) * SS, (gy - h * 0.20) * SS], 180, 360,
               fill=(196, 164, 60))
    d.rectangle([(cx - w * 0.09) * SS, (gy - h * 0.33) * SS,
                 (cx + w * 0.09) * SS, (gy - h * 0.16) * SS], fill=(226, 208, 168))
    # two podiums + rotation arrows
    for px, col in [(0.60, (44, 84, 148)), (0.82, (120, 120, 128))]:
        d.rectangle([(w * px - w * 0.055) * SS, (gy - h * 0.20) * SS,
                     (w * px + w * 0.055) * SS, gy * SS], fill=col)
        d.ellipse([(w * px - 6) * SS, (gy - h * 0.30) * SS,
                   (w * px + 6) * SS, (gy - h * 0.215) * SS], fill=(232, 198, 164))
    import math
    acx, acy, ar = w * 0.71, gy - h * 0.42, w * 0.085
    for a0 in (200, 20):
        d.arc([(acx - ar) * SS, (acy - ar * 0.62) * SS, (acx + ar) * SS,
               (acy + ar * 0.62) * SS], a0, a0 + 130, fill=(150, 44, 48),
              width=SS * 3)
    for ang in (330, 150):
        x = acx + ar * math.cos(math.radians(ang))
        y = acy + ar * 0.62 * math.sin(math.radians(ang))
        d.polygon([((x - 6) * SS, y * SS), ((x + 6) * SS, y * SS),
                   (x * SS, (y - 8) * SS)], fill=(150, 44, 48))
    return img.resize((w, h), Image.LANCZOS)


def s_riyadh(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (24, 30, 58), (84, 74, 84), split=0.9)
    for i in range(30):
        d.point((((i * 53) % int(w)) * SS, ((i * 29) % int(h * 0.45)) * SS),
                fill=(215, 220, 238))
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(120, 100, 78))
    for x, bw, bh in [(0.04, 0.09, 0.30), (0.16, 0.07, 0.22), (0.72, 0.08, 0.26),
                      (0.83, 0.11, 0.36)]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, (30, 34, 54),
                    win=(250, 220, 140))
    # Kingdom-Centre-like tower with arch
    cx = w * 0.48
    d.polygon([(cx - w * 0.07) * SS, gy * SS, (cx - w * 0.045) * SS,
               (gy - h * 0.52) * SS, (cx + w * 0.045) * SS, (gy - h * 0.52) * SS,
               (cx + w * 0.07) * SS, gy * SS], fill=(34, 38, 60))
    d.pieslice([(cx - w * 0.038) * SS, (gy - h * 0.52) * SS,
                (cx + w * 0.038) * SS, (gy - h * 0.30) * SS], 0, 180,
               fill=(24, 30, 58))
    # missile trail + intercept burst
    d.line([(w * 0.06) * SS, (h * 0.10) * SS, (w * 0.40) * SS,
            (h * 0.34) * SS], fill=(255, 190, 100), width=SS * 2)
    d.line([(w * 0.88) * SS, gy * SS, (w * 0.46) * SS, (h * 0.38) * SS],
           fill=(170, 220, 255), width=SS * 2)
    burst(d, w * 0.43, h * 0.36, 10)
    return img.resize((w, h), Image.LANCZOS)


def s_falklands(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (170, 198, 224), (238, 234, 210), split=0.45)
    # sea
    d.rectangle([0, (h * 0.45) * SS, w * SS, h * SS], fill=(52, 104, 148))
    for i in range(9):
        y = h * (0.55 + i * 0.05)
        d.line([(w * (0.04 + (i % 3) * 0.06)) * SS, y * SS,
                (w * (0.30 + (i % 3) * 0.06)) * SS, y * SS],
               fill=(120, 176, 210), width=SS)
        d.line([(w * 0.62) * SS, y * SS, (w * 0.92) * SS, y * SS],
               fill=(120, 176, 210), width=SS)
    # oil rig centre
    cx, deck = w * 0.47, h * 0.52
    d.rectangle([(cx - w * 0.17) * SS, deck * SS, (cx + w * 0.17) * SS,
                 (deck + h * 0.05) * SS], fill=(60, 64, 72))
    for lx in (-0.14, -0.05, 0.05, 0.14):
        d.line([(cx + w * lx) * SS, (deck + h * 0.05) * SS,
                (cx + w * lx * 0.8) * SS, (h * 0.92) * SS],
               fill=(60, 64, 72), width=SS * 2)
    d.rectangle([(cx - w * 0.03) * SS, (deck - h * 0.24) * SS,
                 (cx + w * 0.03) * SS, deck * SS], fill=(80, 84, 94))
    d.polygon([(cx - w * 0.05) * SS, (deck - h * 0.24) * SS,
               (cx + w * 0.05) * SS, (deck - h * 0.24) * SS, cx * SS,
               (deck - h * 0.33) * SS], fill=(176, 42, 48))
    burst(d, cx, deck - h * 0.36, 5, col=(255, 150, 50))
    # gavel left foreground
    gx, gy2 = w * 0.13, h * 0.80
    d.line([(gx - 12) * SS, (gy2 - 12) * SS, (gx + 12) * SS, (gy2 + 12) * SS],
           fill=(120, 84, 44), width=SS * 5)
    d.rectangle([(gx + 4) * SS, (gy2 - 20) * SS, (gx + 18) * SS,
                 (gy2 - 6) * SS], fill=(150, 108, 56))
    d.rectangle([(w * 0.03) * SS, (h * 0.86) * SS, (w * 0.24) * SS,
                 (h * 0.90) * SS], fill=(120, 84, 44))
    return img.resize((w, h), Image.LANCZOS)


def s_blackfriday(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (206, 216, 232), (246, 240, 224), split=0.35)
    gy = h * 0.88
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(168, 160, 148))
    # storefront
    d.rectangle([(w * 0.05) * SS, (h * 0.22) * SS, (w * 0.62) * SS, gy * SS],
                fill=(238, 232, 216))
    d.polygon([(w * 0.03) * SS, (h * 0.22) * SS, (w * 0.64) * SS, (h * 0.22) * SS,
               (w * 0.58) * SS, (h * 0.12) * SS, (w * 0.09) * SS, (h * 0.12) * SS],
              fill=(176, 42, 48))
    for i in range(3):
        wx = w * (0.10 + i * 0.17)
        d.rectangle([wx * SS, (h * 0.34) * SS, (wx + w * 0.13) * SS,
                     (h * 0.62) * SS], fill=(120, 160, 196))
        d.rectangle([(wx + w * 0.035) * SS, (h * 0.42) * SS,
                     (wx + w * 0.095) * SS, (h * 0.54) * SS],
                    fill=(250, 214, 90), outline=(176, 42, 48), width=SS)
    # rising chart right
    pts = [(0.68, 0.78), (0.76, 0.66), (0.83, 0.70), (0.90, 0.50), (0.97, 0.34)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d.line([(w * x1) * SS, (h * y1) * SS, (w * x2) * SS, (h * y2) * SS],
               fill=(30, 122, 62), width=SS * 4)
    d.polygon([(w * 0.97) * SS, (h * 0.34) * SS, (w * 0.90) * SS,
               (h * 0.36) * SS, (w * 0.955) * SS, (h * 0.44) * SS],
              fill=(30, 122, 62))
    return img.resize((w, h), Image.LANCZOS)


def s_crete(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (168, 200, 228), (244, 236, 208), split=0.4)
    sun(d, w * 0.86, h * 0.16, 11)
    hills(d, w, h, 0.42, (168, 158, 128))
    d.rectangle([0, (h * 0.48) * SS, w * SS, h * SS], fill=(46, 102, 152))
    for i in range(8):
        y = h * (0.58 + i * 0.05)
        d.line([(w * (0.05 + (i % 4) * 0.05)) * SS, y * SS,
                (w * (0.26 + (i % 4) * 0.05)) * SS, y * SS],
               fill=(130, 184, 214), width=SS)
    # rescue boat
    bx, by = w * 0.34, h * 0.66
    d.polygon([(bx - w * 0.20) * SS, by * SS, (bx + w * 0.22) * SS, by * SS,
               (bx + w * 0.14) * SS, (by + h * 0.13) * SS,
               (bx - w * 0.12) * SS, (by + h * 0.13) * SS], fill=(240, 240, 238))
    d.rectangle([(bx - w * 0.20) * SS, by * SS, (bx + w * 0.22) * SS,
                 (by + h * 0.035) * SS], fill=(216, 84, 40))
    d.rectangle([(bx - w * 0.02) * SS, (by - h * 0.13) * SS,
                 (bx + w * 0.12) * SS, by * SS], fill=(248, 248, 246))
    d.rectangle([(bx + w * 0.005) * SS, (by - h * 0.105) * SS,
                 (bx + w * 0.06) * SS, (by - h * 0.05) * SS], fill=(90, 130, 170))
    d.line([(bx + w * 0.05) * SS, (by - h * 0.13) * SS,
            (bx + w * 0.05) * SS, (by - h * 0.22) * SS], fill=(70, 70, 70),
           width=SS * 2)
    d.polygon([(bx + w * 0.05) * SS, (by - h * 0.22) * SS,
               (bx + w * 0.11) * SS, (by - h * 0.19) * SS,
               (bx + w * 0.05) * SS, (by - h * 0.16) * SS], fill=(36, 84, 160))
    # life rings in water
    for cx, cy in [(0.16, 0.82), (0.80, 0.78)]:
        d.ellipse([(w * cx - 9) * SS, (h * cy - 9) * SS, (w * cx + 9) * SS,
                   (h * cy + 9) * SS], outline=(240, 240, 240), width=SS * 4)
        d.ellipse([(w * cx - 9) * SS, (h * cy - 9) * SS, (w * cx + 9) * SS,
                   (h * cy + 9) * SS], outline=(216, 60, 44), width=SS * 2)
    return img.resize((w, h), Image.LANCZOS)


def s_macys(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (164, 196, 228), (244, 238, 216), split=0.7)
    gy = h * 0.88
    for x, bw, bh, c in [(0.0, 0.10, 0.55, (130, 142, 160)),
                         (0.12, 0.08, 0.42, (146, 156, 172)),
                         (0.82, 0.09, 0.50, (124, 138, 156)),
                         (0.93, 0.07, 0.38, (146, 156, 172))]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, c)
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(150, 146, 140))
    # big balloon: round body + basket, smaller balloon behind
    cx, cy, r = w * 0.40, h * 0.34, h * 0.21
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
              fill=(216, 84, 40))
    d.pieslice([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
               200, 320, fill=(240, 160, 60))
    d.line([(cx - r * 0.5) * SS, (cy + r * 0.85) * SS, (cx - 6) * SS,
            (cy + r * 1.35) * SS], fill=(90, 80, 70), width=SS)
    d.line([(cx + r * 0.5) * SS, (cy + r * 0.85) * SS, (cx + 6) * SS,
            (cy + r * 1.35) * SS], fill=(90, 80, 70), width=SS)
    d.rectangle([(cx - 9) * SS, (cy + r * 1.35) * SS, (cx + 9) * SS,
                 (cy + r * 1.62) * SS], fill=(120, 84, 44))
    cx2, cy2, r2 = w * 0.68, h * 0.26, h * 0.13
    d.ellipse([(cx2 - r2) * SS, (cy2 - r2) * SS, (cx2 + r2) * SS,
               (cy2 + r2) * SS], fill=(64, 110, 180))
    d.rectangle([(cx2 - 6) * SS, (cy2 + r2 * 1.3) * SS, (cx2 + 6) * SS,
                 (cy2 + r2 * 1.55) * SS], fill=(120, 84, 44))
    # crowd dots along street
    for i in range(26):
        x = (i * 37) % int(w)
        y = gy + (i * 13) % int(h * 0.09)
        col = [(176, 42, 48), (36, 78, 160), (30, 140, 76), (230, 180, 60)][i % 4]
        d.ellipse([(x - 3) * SS, (y - 3) * SS, (x + 3) * SS, (y + 3) * SS],
                  fill=col)
    # 100 banner
    d.rectangle([(w * 0.60) * SS, (h * 0.62) * SS, (w * 0.80) * SS,
                 (h * 0.74) * SS], fill=(24, 42, 72))
    return img.resize((w, h), Image.LANCZOS)


def s_montevideo(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (30, 40, 74), (90, 84, 110), split=0.5)
    gy = h * 0.62
    # stadium bowl + floodlights
    d.pieslice([(w * 0.06) * SS, (gy - h * 0.30) * SS, (w * 0.94) * SS,
                (gy + h * 0.24) * SS], 0, 180, fill=(52, 58, 78))
    d.pieslice([(w * 0.13) * SS, (gy - h * 0.22) * SS, (w * 0.87) * SS,
                (gy + h * 0.20) * SS], 0, 180, fill=(70, 78, 100))
    for fx in (0.10, 0.90):
        d.line([(w * fx) * SS, (gy - h * 0.05) * SS, (w * fx) * SS,
                (gy - h * 0.42) * SS], fill=(200, 204, 214), width=SS * 2)
        for k in range(3):
            sun(d, w * fx + (k - 1) * 7, gy - h * 0.44, 3.4, (255, 244, 190))
    # pitch
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(34, 116, 62))
    d.rectangle([0, (gy + h * 0.10) * SS, w * SS, (gy + h * 0.13) * SS],
                fill=(44, 132, 72))
    d.line([(w * 0.5) * SS, gy * SS, (w * 0.5) * SS, h * SS],
           fill=(240, 240, 235), width=SS * 2)
    d.ellipse([(w * 0.5 - 16) * SS, (gy + h * 0.13) * SS,
               (w * 0.5 + 16) * SS, (gy + h * 0.33) * SS],
              outline=(240, 240, 235), width=SS * 2)
    # trophy centre
    tx, ty = w * 0.5, gy + h * 0.16
    d.polygon([(tx - 13) * SS, ty * SS, (tx + 13) * SS, ty * SS,
               (tx + 8) * SS, (ty + h * 0.13) * SS, (tx - 8) * SS,
               (ty + h * 0.13) * SS], fill=(240, 196, 60))
    d.arc([(tx - 22) * SS, (ty + 2) * SS, (tx - 4) * SS, (ty + h * 0.10) * SS],
          90, 270, fill=(240, 196, 60), width=SS * 3)
    d.arc([(tx + 4) * SS, (ty + 2) * SS, (tx + 22) * SS, (ty + h * 0.10) * SS],
          270, 90, fill=(240, 196, 60), width=SS * 3)
    d.rectangle([(tx - 3) * SS, (ty + h * 0.13) * SS, (tx + 3) * SS,
                 (ty + h * 0.19) * SS], fill=(240, 196, 60))
    d.rectangle([(tx - 11) * SS, (ty + h * 0.19) * SS, (tx + 11) * SS,
                 (ty + h * 0.225) * SS], fill=(200, 158, 44))
    # ball
    d.ellipse([(w * 0.80 - 8) * SS, (h * 0.84 - 8) * SS, (w * 0.80 + 8) * SS,
               (h * 0.84 + 8) * SS], fill=(246, 246, 244), outline=(60, 60, 60),
              width=SS)
    return img.resize((w, h), Image.LANCZOS)


def s_pretoria(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (172, 198, 226), (246, 238, 214))
    sun(d, w * 0.12, h * 0.16, 11)
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(186, 176, 152))
    # union-buildings-like block with two towers
    d.rectangle([(w * 0.16) * SS, (gy - h * 0.24) * SS, (w * 0.84) * SS,
                 gy * SS], fill=(228, 216, 190))
    for tx in (0.20, 0.74):
        d.rectangle([(w * tx) * SS, (gy - h * 0.40) * SS,
                     (w * (tx + 0.06)) * SS, gy * SS], fill=(220, 206, 176))
        d.pieslice([(w * tx) * SS, (gy - h * 0.50) * SS,
                    (w * (tx + 0.06)) * SS, (gy - h * 0.34) * SS], 180, 360,
                   fill=(150, 96, 60))
    for i in range(9):
        wx = w * (0.24 + i * 0.065)
        d.rectangle([wx * SS, (gy - h * 0.16) * SS, (wx + w * 0.02) * SS,
                     (gy - h * 0.04) * SS], fill=(110, 100, 84))
    # flag-draped coffin on steps, foreground
    sx0, sy0 = w * 0.30, gy + h * 0.015
    d.rectangle([(sx0 - w * 0.06) * SS, (sy0 + h * 0.075) * SS,
                 (sx0 + w * 0.46) * SS, (sy0 + h * 0.10) * SS], fill=(160, 148, 124))
    d.rectangle([sx0 * SS, sy0 * SS, (sx0 + w * 0.40) * SS,
                 (sy0 + h * 0.07) * SS], fill=(36, 110, 66))
    d.rectangle([sx0 * SS, (sy0 + h * 0.028) * SS, (sx0 + w * 0.40) * SS,
                 (sy0 + h * 0.045) * SS], fill=(250, 244, 230))
    d.polygon([sx0 * SS, sy0 * SS, (sx0 + w * 0.13) * SS, (sy0 + h * 0.035) * SS,
               sx0 * SS, (sy0 + h * 0.07) * SS], fill=(36, 78, 160))
    d.polygon([sx0 * SS, sy0 * SS, (sx0 + w * 0.13) * SS, (sy0 + h * 0.035) * SS,
               sx0 * SS, (sy0 + h * 0.07) * SS], outline=(240, 196, 60))
    # wreath
    d.ellipse([(w * 0.80 - 11) * SS, (gy - 11) * SS, (w * 0.80 + 11) * SS,
               (gy + 11) * SS], outline=(52, 110, 60), width=SS * 4)
    for i, col in enumerate([(216, 84, 110), (240, 196, 60), (250, 240, 235)]):
        d.ellipse([(w * 0.80 + (i - 1) * 8 - 3) * SS, (gy - 13) * SS,
                   (w * 0.80 + (i - 1) * 8 + 3) * SS, (gy - 7) * SS], fill=col)
    return img.resize((w, h), Image.LANCZOS)


SCENES = {"kunar": s_kunar, "taipei": s_taipei, "kyiv": s_kyiv,
          "moebye": s_moebye, "melbourne": s_melbourne,
          "jerusalem": s_jerusalem, "riyadh": s_riyadh,
          "falklands": s_falklands, "blackfriday": s_blackfriday,
          "crete": s_crete, "macys": s_macys, "montevideo": s_montevideo,
          "pretoria": s_pretoria}
