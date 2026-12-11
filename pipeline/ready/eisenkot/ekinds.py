# Eisenkot / wallet video — story-specific kinds
def k_reason(img, t, dur, a):
    """REASON N OF 3 chapter card with a 3-dot tracker"""
    n = a["n"]; l, d = lay_(); q = back(t / 0.35)
    d.text((W / 2, 300), f"#{n}", font=F(int(260 * (0.7 + 0.3 * clamp(q)))), fill=(255, 214, 0, int(255 * clamp(q))), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0, int(255 * clamp(q))))
    img.alpha_composite(l)
    band(img, (W / 2, 520), a["title"], fit(a["title"], 84, 1600), t, 0.35, bgc=a.get("bc", RED2), fg=(255, 255, 255))
    if a.get("sub"): shadow_text(img, (W / 2, 640), a["sub"], fit(a["sub"], 46, 1500, "Bold"), t, 0.7, w="Bold")
    l, d = lay_()
    for i in range(1, 4):
        x = W / 2 + (i - 2) * 90; c = (255, 214, 0) if i == n else ((255, 255, 255) if i < n else (90, 92, 100))
        d.ellipse([x - 28, 780 - 28, x + 28, 780 + 28], fill=c + (255,), outline=(0, 0, 0, 255), width=3)
        d.text((x, 780), str(i), font=F(30, "Black"), fill=(0, 0, 0, 255) if i <= n else (200, 200, 205, 255), anchor="mm")
    img.alpha_composite(l)
    since = t - 0.16
    if 0 <= since < 0.09: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(110 * (1 - since / 0.09)))))

def k_timeline(img, t, dur, a):
    """vertical life timeline on a paper card: items = [(year, text, delay, hot)]"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p)); oy = 30 * (1 - clamp(p))
    x0, y0, x1 = 420, 150, 1500; n = len(a["items"]); rowh = min(110, 700 / max(1, n))
    pcard(d, [x0, y0 + oy, x1, y0 + 110 + n * rowh + oy], al, top=RED2)
    d.text((x0 + 50, y0 + 60 + oy), a.get("title", ""), font=F(fit(a.get("title", ""), 40, 1000, "Black"), "Black"), fill=GRY + (al,), anchor="lm")
    lx = x0 + 330
    d.line([(lx, y0 + 120 + oy), (lx, y0 + 90 + n * rowh + oy)], fill=(222, 218, 208, al), width=6)
    for i, (yr, txt, dl, hot) in enumerate(a["items"]):
        if t < dl: continue
        q = clamp((t - dl) / 0.3); y = y0 + 120 + rowh * (i + 0.5) + oy; a2 = int(al * q)
        col = RED2 if hot else (30, 60, 120)
        d.text((lx - 40, y), yr, font=F(fit(yr, 56, 280)), fill=col + (a2,), anchor="rm")
        d.ellipse([lx - 16, y - 16, lx + 16, y + 16], fill=col + (a2,))
        d.text((lx + 50 + 30 * (1 - q), y), txt, font=F(fit(txt, 44, x1 - lx - 100, "Bold"), "Bold"), fill=INK2 + (a2,), anchor="lm")
    img.alpha_composite(l); src(img, a.get("src", ""))

def k_vote(img, t, dur, a):
    """58 vs 50 bars + 12 abstain + 61 majority line"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [330, 180, 1590, 860], al, top=RED2)
    d.text((W / 2, 250), "KNESSET VOTE · DECEMBER 10, 2026", font=F(40, "Black"), fill=GRY + (al,), anchor="mm")
    base = 760; sc_ = 7.0
    d.line([(450, base - 61 * sc_), (1470, base - 61 * sc_)], fill=(30, 60, 120, al), width=4)
    if t > a.get("dm", 2.2):
        d.text((1470, base - 61 * sc_ - 26), "61 = MAJORITY OF 120", font=F(30, "Black"), fill=(30, 60, 120, al), anchor="rm")
    for i, (lab, v, col, dl) in enumerate([("FOR", 58, GRN2, 0.3), ("AGAINST", 50, RED2, 0.7), ("ABSTAINED / ABSENT", 12, (150, 152, 160), 1.1)]):
        cx = 640 + i * 320; q = ease((t - dl) / 0.7); h = v * sc_ * q
        if q <= 0: continue
        d.rectangle([cx - 100, base - h, cx + 100, base], fill=col + (al,))
        d.text((cx, base - h - 40), f"{v * q:.0f}", font=F(64), fill=INK2 + (al,), anchor="mm")
        d.text((cx, base + 40), lab, font=F(fit(lab, 30, 300, "Black"), "Black"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 2.8): band(img, (W / 2, 930), a["band"], 54, t, a.get("db", 2.8), bgc=RED2, fg=(255, 255, 255))
    src(img, "Times of Israel · AP, Dec 10, 2026")

def k_brent(img, t, dur, a):
    """three real Brent data points only (no invented curve)"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [300, 170, 1620, 860], al, top=RED2)
    d.text((W / 2, 235), "BRENT CRUDE, $ PER BARREL · 3 REPORTED PRICES", font=F(38, "Black"), fill=GRY + (al,), anchor="mm")
    pts = [("MAR 2", 78, a.get("d", [0.3, 1.0, 1.8])[0]), ("LATE MAR", 118, a.get("d", [0.3, 1.0, 1.8])[1]), ("DEC 11", 89, a.get("d", [0.3, 1.0, 1.8])[2])]
    xs = [520, 960, 1400]; ymap = lambda v: 730 - (v - 60) * 6.0
    prev = None
    for (lab, v, dl), x in zip(pts, xs):
        if t < dl: continue
        q = ease((t - dl) / 0.5); y = ymap(v)
        if prev:
            px_, py_ = prev; d.line([(px_, py_), (px_ + (x - px_) * q, py_ + (y - py_) * q)], fill=(150, 152, 160, al), width=6)
        if q > 0.6:
            col = RED2 if v > 100 else INK2
            d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=col + (al,))
            d.text((x, y - 60), f"${v}", font=F(70), fill=col + (al,), anchor="mm")
            d.text((x, 805), lab, font=F(34, "Black"), fill=GRY + (al,), anchor="mm")
        prev = (x, y)
    img.alpha_composite(l)
    src(img, "Wikipedia: 2026 Iran war fuel crisis · Reuters, Dec 11, 2026 · points joined for readability")

def k_pump(img, t, dur, a):
    """gas-station price sign: May peak -> early December"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    for i, (lab, v, dl, col) in enumerate([("PEAK · MAY 2026", 4.50, 0.2, RED2), ("EARLY DECEMBER", 3.48, a.get("d2", 1.4), GRN2)]):
        if t < dl: continue
        q = back((t - dl) / 0.4); cx = 600 + i * 720; a2 = int(255 * clamp(q))
        d.rounded_rectangle([cx - 300, 260, cx + 300, 760], 26, fill=(20, 22, 28, a2), outline=(255, 255, 255, a2), width=6)
        d.text((cx, 340), lab, font=F(40, "Black"), fill=(255, 255, 255, a2), anchor="mm")
        d.text((cx, 400), "U.S. AVERAGE · REGULAR", font=F(28, "Bold"), fill=(200, 202, 210, a2), anchor="mm")
        d.text((cx, 560), f"${v:.2f}", font=F(170), fill=(255, 214, 0, a2) if col == RED2 else (120, 230, 140, a2), anchor="mm")
        d.text((cx, 690), "PER GALLON", font=F(34, "Black"), fill=(200, 202, 210, a2), anchor="mm")
    img.alpha_composite(l)
    if t > a.get("db", 2.6): band(img, (W / 2, 880), a.get("band", "BELOW $3.50 FOR THE FIRST TIME SINCE THE WAR BEGAN"), 48, t, a.get("db", 2.6), bgc=MARK)
    src(img, "AAA via CNN, Dec 1, 2026 · \"around $4.50\" peak")

def k_cola2(img, t, dur, a):
    """COLA forecast before the war vs actual"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [360, 190, 1560, 850], al, top=RED2)
    d.text((W / 2, 255), "2027 SOCIAL SECURITY RAISE (COLA)", font=F(40, "Black"), fill=GRY + (al,), anchor="mm")
    base = 730; sc_ = 110
    for i, (lab, lo, hi, txt, col, dl) in enumerate([("FORECAST\nBEFORE THE WAR", 2.6, 2.8, "2.6–2.8%", (150, 152, 160), 0.3), ("ACTUAL", 3.6, 3.6, "3.6%", RED2, a.get("d2", 1.3))]):
        cx = 760 + i * 400; q = ease((t - dl) / 0.8)
        if q <= 0: continue
        h = hi * sc_ * q
        d.rectangle([cx - 120, base - h, cx + 120, base], fill=col + (al,))
        d.text((cx, base - h - 45), txt, font=F(64), fill=INK2 + (al,), anchor="mm")
        for j, ln in enumerate(lab.split("\n")):
            d.text((cx, base + 35 + j * 34), ln, font=F(28, "Black"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 2.6): band(img, (W / 2, 930), a["band"], 52, t, a.get("db", 2.6), bgc=RED2, fg=(255, 255, 255))
    src(img, "FedSmith, Apr 10, 2026 (forecasts) · SSA (3.6%)")

def k_aid(img, t, dur, a):
    """$3.8B a year = $3.3B FMF + $0.5B missile defense -> ~$11 per American"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [300, 170, 1620, 860], al, top=(30, 60, 120))
    d.text((W / 2, 235), "2016 AGREEMENT · $38 BILLION · 2019–2028", font=F(40, "Black"), fill=GRY + (al,), anchor="mm")
    x0, x1, y = 420, 1500, 400; q = ease((t - 0.4) / 0.9); split = x0 + (x1 - x0) * 3.3 / 3.8
    d.rectangle([x0, y, x0 + (split - x0) * q, y + 120], fill=(30, 60, 120, al))
    if q > 0.9:
        q2 = ease((t - 1.3) / 0.5); d.rectangle([split, y, split + (x1 - split) * q2, y + 120], fill=RED2 + (al,))
        d.text(((x0 + split) / 2, y + 60), "$3.3B MILITARY FINANCING", font=F(40, "Black"), fill=(255, 255, 255, al), anchor="mm")
        if q2 > 0.8: d.text(((split + x1) / 2, y + 175), "$0.5B MISSILE\nDEFENSE", font=F(30, "Black"), fill=RED2 + (al,), anchor="mm", align="center")
    d.text((x0, y - 40), "PER YEAR: ABOUT $3.8 BILLION", font=F(36, "Black"), fill=INK2 + (al,), anchor="lm")
    dl = a.get("d3", 2.6)
    if t > dl:
        q3 = ease((t - dl) / 1.0)
        d.text((W / 2, 690), f"≈ ${11 * q3:.0f}", font=F(150), fill=RED2 + (al,), anchor="mm")
        d.text((W / 2, 790), "PER AMERICAN, PER YEAR  ($3.8B ÷ ~341M PEOPLE)", font=F(34, "Black"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    src(img, "2016 U.S.-Israel MOU via TWZ · Census population estimate")
