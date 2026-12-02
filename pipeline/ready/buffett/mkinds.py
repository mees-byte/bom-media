# Medicare Advantage $76B (Mon 2026-11-30). Editorial look: exec after common_kinds, ckinds, pkinds, pkinds2.
def k_bignum(img, t, dur, a):
    """huge number counting up on a paper card"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p)); oy = 40 * (1 - clamp(p))
    pcard(d, [300, 230 + oy, 1620, 760 + oy], al, top=RED2)
    d.text((W / 2, 320 + oy), a["kicker"], font=F(fit(a["kicker"], 38, 1200, "Black"), "Black"), fill=GRY + (al,), anchor="mm")
    q = ease((t - 0.3) / a.get("cd", 1.2)); v = a["val"] * q
    s = a.get("fmt", "${:.0f}").format(v) + a.get("unit", "")
    d.text((W / 2, 490 + oy), s, font=F(fit(a.get("fmt", "${:.0f}").format(a["val"]) + a.get("unit", ""), 190, 1200)), fill=RED2 + (al,), anchor="mm")
    if a.get("sub"): d.text((W / 2, 650 + oy), a["sub"], font=F(fit(a["sub"], 42, 1200, "Bold"), "Bold"), fill=(60, 62, 70, al), anchor="mm")
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 1.8): band(img, (W / 2, 860), a["band"], fit(a["band"], 52, 1600), t, a.get("db", 1.8), bgc=a.get("bandc", MARK), fg=(255, 255, 255) if a.get("bandc") == RED2 else INK2)
    src(img, a.get("src", ""))
    if a.get("hit"):
        since = t - (0.3 + a.get("cd", 1.2))
        if 0 <= since < 0.09: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(130 * (1 - since / 0.09)))))
        if 0 <= since < 0.35:
            import random; rnd = random.Random(int(t * 1000)); sh = int((1 - since / 0.35) * 22)
            cp = img.copy(); img.paste((0, 0, 0, 255), (0, 0, W, H)); img.paste(cp, (rnd.randint(-1, 1) * sh, rnd.randint(-1, 1) * sh))

def k_bars(img, t, dur, a):
    """traditional Medicare = 100 vs MA = 114"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [360, 200, 1560, 840], al, top=RED2)
    d.text((W / 2, 270), "MEDICARE SPENDING PER ENROLLEE, 2026 (PROJECTED)", font=F(36, "Black"), fill=GRY + (al,), anchor="mm")
    base = 740; scale = 3.2
    for i, (lab, v, col, dl) in enumerate([("SAME PEOPLE IN\nTRADITIONAL MEDICARE", 100, (150, 152, 160), 0.3), ("MEDICARE\nADVANTAGE", 114, RED2, 1.0)]):
        cx = 760 + i * 400; q = ease((t - dl) / 0.8); h = v * scale * q
        if q <= 0: continue
        d.rectangle([cx - 110, base - h, cx + 110, base], fill=col + (al,))
        d.text((cx, base - h - 40), f"{v * q:.0f}", font=F(60), fill=INK2 + (al,), anchor="mm")
        for j, ln in enumerate(lab.split("\n")):
            d.text((cx, base + 32 + j * 34), ln, font=F(26, "Black"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    if t > a.get("db", 2.2): band(img, (W / 2, 135), "+14% · ≈ $76 BILLION", 52, t, a.get("db", 2.2), bgc=RED2, fg=(255, 255, 255))
    src(img, "MedPAC, March 2026 report to Congress")

def k_flow(img, t, dur, a):
    """how the money works: Medicare -> insurer, per member per month, sicker = more"""
    l, d = lay_()
    boxes = [(420, "MEDICARE", "pays a set amount", (30, 60, 120)), (1500, "PRIVATE INSURER", "per member, every month", RED2)]
    for i, (cx, lab, sub, col) in enumerate(boxes):
        q = back((t - 0.2 - i * 0.6) / 0.4)
        if q <= 0: continue
        al = int(255 * clamp(q)); pcard(d, [cx - 280, 300, cx + 280, 560], al, top=col)
        d.text((cx, 400), lab, font=F(fit(lab, 60, 500)), fill=col + (al,), anchor="mm")
        d.text((cx, 480), sub, font=F(34, "Bold"), fill=GRY + (al,), anchor="mm")
    q = ease((t - 0.9) / 0.6)
    if q > 0:
        x1 = 720 + (1200 - 720 - 20) * q
        d.rectangle([720, 418, x1, 442], fill=(255, 255, 255, 255)); d.polygon([(x1, 400), (x1 + 40, 430), (x1, 460)], fill=(255, 255, 255, 255))
        d.text((960, 380), "$ $ $", font=F(44), fill=(255, 255, 255, int(255 * q)), anchor="mm")
    img.alpha_composite(l)
    if t > a.get("ds", 2.0):
        label(img, (W / 2 - 330, 720), "LOOKS SICKER → MORE $", t, a.get("ds", 2.0), bgc=RED2, size=44)
        label(img, (W / 2 + 330, 720), "HEALTHIER → LESS $", t, a.get("ds", 2.0) + 0.5, bgc=GRN2, size=44)
    src(img, a.get("src", "How Medicare Advantage payment works (simplified)"))

def k_reason(img, t, dur, a):
    """numbered reason card"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p)); oy = 40 * (1 - clamp(p))
    pcard(d, [380, 250 + oy, 1540, 740 + oy], al, top=RED2)
    d.ellipse([440, 290 + oy, 580, 430 + oy], fill=RED2 + (al,))
    d.text((510, 360 + oy), a["n"], font=F(90), fill=(255, 255, 255, al), anchor="mm")
    d.text((620, 360 + oy), a["head"], font=F(fit(a["head"], 80, 880)), fill=INK2 + (al,), anchor="lm")
    f = F(44, "Bold"); ys = 500 + oy
    for i, ln in enumerate(wrap(a["body"], f, 1020)):
        d.text((460, ys + i * 62), ln, font=f, fill=(60, 62, 70, al), anchor="lm")
    img.alpha_composite(l)
    src(img, a.get("src", "MedPAC, March 2026"))

def k_chart(img, t, dur, a):
    """ILLUSTRATION: same patient, more diagnoses on paper -> higher risk score"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    x0, y0 = 360, 190
    pcard(d, [x0, y0, x0 + 760, y0 + 680], al, top=(30, 60, 120))
    d.text((x0 + 50, y0 + 70), "PATIENT RECORD", font=F(40, "Black"), fill=INK2 + (al,), anchor="lm")
    d.text((x0 + 50, y0 + 115), "Same person · same visit", font=F(30, "Bold"), fill=GRY + (al,), anchor="lm")
    d.line([(x0 + 50, y0 + 150), (x0 + 710, y0 + 150)], fill=(222, 218, 208, al), width=3)
    rows = [("Diagnosis A", False), ("Diagnosis B", False), ("Diagnosis C", True), ("Diagnosis D", True), ("Diagnosis E", True)]
    for i, (dx, added) in enumerate(rows):
        dl = 0.4 + i * (0.25 if not added else 0.55)
        if t < dl: continue
        y = y0 + 210 + i * 90
        d.text((x0 + 60, y), "☐  " + dx if False else dx, font=F(40, "Bold"), fill=INK2 + (al,), anchor="lm")
        if added:
            d.rectangle([x0 + 450, y - 26, x0 + 690, y + 26], outline=RED2 + (al,), width=4)
            d.text((x0 + 570, y), "+ ADDED", font=F(32, "Black"), fill=RED2 + (al,), anchor="mm")
    # risk meter
    n_add = sum(1 for i, (_, ad) in enumerate(rows) if ad and t >= 0.4 + i * 0.55)
    mx = 1250; d.rectangle([mx, 260, mx + 300, 820], fill=(250, 249, 244, int(al * .95)))
    d.text((mx + 150, 300), "PAYMENT", font=F(36, "Black"), fill=GRY + (al,), anchor="mm")
    h = 100 + n_add * 90
    d.rectangle([mx + 80, 780 - h, mx + 220, 780], fill=(RED2 if n_add else (150, 152, 160)) + (al,))
    d.text((mx + 150, 780 - h - 34), "$" * (1 + n_add), font=F(44), fill=INK2 + (al,), anchor="mm")
    img.alpha_composite(l)
    label(img, (W / 2, 120), "ILLUSTRATION · \"SICKER ON PAPER\"", t, 0, bgc=INK2, size=30)
    src(img, "Simplified illustration of coding intensity (MedPAC)")

def k_bill(img, t, dur, a):
    """Part B premium: $11B higher -> $175/yr -> $14.61/mo"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p)); oy = 40 * (1 - clamp(p))
    pcard(d, [440, 160 + oy, 1480, 860 + oy], al, top=RED2)
    d.text((W / 2, 240 + oy), "PART B PREMIUM · 2026", font=F(44, "Black"), fill=INK2 + (al,), anchor="mm")
    d.text((W / 2, 290 + oy), "Extra cost from higher MA payments (MedPAC)", font=F(28, "Bold"), fill=GRY + (al,), anchor="mm")
    rows = [("ALL PART B PAYERS", "≈ $11 BILLION", a.get("d", [0.4, 2.0, 3.4])[0]), ("PER PERSON, PER YEAR", "≈ $175", a.get("d", [0.4, 2.0, 3.4])[1]), ("PER MONTH", "≈ $14.61", a.get("d", [0.4, 2.0, 3.4])[2])]
    for i, (lab, v, dl) in enumerate(rows):
        if t < dl: continue
        q = ease((t - dl) / 0.35); y = 400 + i * 150 + oy
        d.line([(520, y - 60), (1400, y - 60)], fill=(222, 218, 208, al), width=2)
        d.text((530, y), lab, font=F(32, "Black"), fill=GRY + (int(al * q),), anchor="lm")
        d.text((1390, y), v, font=F(fit(v, 72, 420)), fill=(RED2 if i == 2 else INK2) + (int(al * q),), anchor="rm")
    img.alpha_composite(l)
    src(img, "MedPAC, March 2026 report to Congress, ch. 12")

def k_check(img, t, dur, a):
    """what members get: checklist"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p)); oy = 40 * (1 - clamp(p))
    pcard(d, [460, 190 + oy, 1460, 830 + oy], al, top=GRN2)
    d.text((W / 2, 260 + oy), a.get("title", "WHAT MANY MA MEMBERS GET, 2026"), font=F(38, "Black"), fill=GRY + (al,), anchor="mm")
    for i, (txt, dl) in enumerate(a["items"]):
        if t < dl: continue
        q = back((t - dl) / 0.3); y = 360 + i * 110 + oy
        d.ellipse([540, y - 34, 608, y + 34], fill=GRN2 + (int(al * clamp(q)),))
        d.text((574, y + 2), "✓", font=F(44), fill=(255, 255, 255, int(al * clamp(q))), anchor="mm")
        d.text((640, y), txt, font=F(fit(txt, 46, 780, "Bold"), "Bold"), fill=INK2 + (int(al * clamp(q)),), anchor="lm")
    if a.get("foot"): d.text((W / 2, 790 + oy), a["foot"], font=F(28, "Bold"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 9): band(img, (W / 2, a.get("by", 900)), a["band"], 54, t, a["db"], bgc=RED2, fg=(255, 255, 255))
    src(img, a.get("src", "KFF, Medicare Advantage in 2026 (Jun 2026)"))

def k_scale(img, t, dur, a):
    """two sides: who pays vs who gets"""
    l, d = lay_(); q = ease((t - 0.8) / 1.2); tilt = 60 * q
    d.rectangle([W / 2 - 8, 300, W / 2 + 8, 760], fill=(255, 255, 255, 255)); d.polygon([(W / 2 - 120, 780), (W / 2 + 120, 780), (W / 2, 730)], fill=(255, 255, 255, 255))
    lx, rx = W / 2 - 480, W / 2 + 480; ly, ry = 330 + tilt, 330 - tilt
    d.line([(lx, ly), (rx, ry)], fill=(255, 255, 255, 255), width=12)
    for cx, cy, head, sub, col in [(lx, ly) + tuple(a.get("L", ("TAXPAYERS & PART B", "≈ $76B more (MedPAC)"))) + (RED2,), (rx, ry) + tuple(a.get("R", ("MA MEMBERS", "extras + out-of-pocket cap"))) + (GRN2,)]:
        pcard(d, [cx - 260, cy + 40, cx + 260, cy + 230], 255, top=col)
        d.text((cx, cy + 115), head, font=F(fit(head, 46, 480)), fill=col + (255,), anchor="mm")
        d.text((cx, cy + 180), sub, font=F(fit(sub, 32, 480, "Bold"), "Bold"), fill=GRY + (255,), anchor="mm")
    img.alpha_composite(l)
    if t > 1.8: band(img, (W / 2, a.get("by", 880)), a.get("band", "WHO PAYS FOR THE DEAL?"), 60, t, 1.8)
    src(img, a.get("src", "MedPAC Mar 2026 · KFF Jun 2026"))

def k_coders(img, t, dur, a):
    """CMS coders 40 -> ~2,000"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [300, 200, 1620, 860], al, top=(30, 60, 120))
    d.text((W / 2, 270), "MEDICARE'S MEDICAL CODERS FOR AUDITS (CMS, MAY 2025)", font=F(fit("MEDICARE'S MEDICAL CODERS FOR AUDITS (CMS, MAY 2025)", 36, 1200, "Black"), "Black"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l); d = ImageDraw.Draw(img)
    # each icon = 20 coders: 2 then 100
    for i in range(100):
        r, c = divmod(i, 25); x = 420 + c * 44; y = 400 + r * 80
        dl = 0.3 if i < 2 else a.get("dg", 2.0) + i * 0.005
        if t < dl: continue
        col = (30, 60, 120) if i < 2 else RED2
        d.ellipse([x - 10, y - 32, x + 10, y - 12], fill=col); d.rounded_rectangle([x - 15, y - 8, x + 15, y + 28], 10, fill=col)
    slide_text(img, (W / 2 - 300, 760), "BEFORE: ~40", 50, t, 0.4, fill=(30, 60, 120))
    if t > a.get("dg", 2.0): slide_text(img, (W / 2 + 300, 760), "PLAN: ~2,000", 50, t, a.get("dg", 2.0), fill=RED2)
    d.text((1560, 830), "1 icon = 20 coders", font=F(24, "Bold"), fill=GRY, anchor="rm")
    if t > 0.8: label(img, (W / 2, 140), "PLAN: AUDIT EVERY ELIGIBLE MA CONTRACT, EVERY PAYMENT YEAR", t, 0.8, bgc=RED2, size=34)
    src(img, "CMS press release, May 21, 2025")

# ---------- headline SLAM: real headlines (verbatim) crash in one by one, with shake + flash + impact sfx ----------
SFX_T = []   # absolute voice-clock times, written to sfx_times.json by scenes.py
_hc = {}
def _card_img(it, hlon):
    k = (it["head"], hlon)
    if k not in _hc:
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        headline_card(c, W / 2, H / 2, it.get("w", 1250), it["outlet"], it["date"], it["head"], 255, hl=it.get("hl") if hlon else None, t=99, dh=0)
        _hc[k] = c.crop(c.getbbox())
    return _hc[k]

def k_slam(img, t, dur, a):
    img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, 105)))
    items = a["items"]; ds = a.get("d", [0.15 + 0.85 * i for i in range(len(items))])
    shake = 0.0
    for i, it in enumerate(items):
        dl = ds[i]
        if t < dl: continue
        q = clamp((t - dl) / 0.16); s = 1 + 1.3 * (1 - q) ** 2
        card_ = _card_img(it, t > dl + 0.45)
        if i < len(items) - 1 and any(t > x for x in ds[i + 1:]):   # older cards dim a bit
            card_ = card_.copy(); card_.putalpha(Image.eval(card_.getchannel("A"), lambda v: int(v * 0.85)))
        rot = it.get("rot", [-3, 2.5, -1.5, 3][i % 4])
        c2 = card_.resize((int(card_.width * s), int(card_.height * s)), Image.BILINEAR).rotate(rot, resample=Image.BICUBIC, expand=True)
        if q < 1: c2.putalpha(Image.eval(c2.getchannel("A"), lambda v, q=q: int(v * min(1, q * 2.5))))
        cx = W / 2 + it.get("dx", [-150, 140, -60, 90][i % 4]); cy = it.get("y", 300 + i * 150)
        img.alpha_composite(c2, (int(cx - c2.width / 2), int(cy - c2.height / 2)))
        since = t - dl - 0.16
        if 0 <= since < 0.35: shake = max(shake, (1 - since / 0.35) * 22)
        if 0 <= since < 0.09: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(120 * (1 - since / 0.09)))))
    if a.get("title"): label(img, (W / 2, 70), a["title"], t, 0, bgc=RED2, size=34)
    if a.get("band") and t > a.get("db", 99): band(img, (W / 2, 900), a["band"], 56, t, a["db"], bgc=RED2, fg=(255, 255, 255))
    ImageDraw.Draw(img).text((40, 1062), a.get("src", "Headlines quoted verbatim · outlet and date on each card"), font=F(22, "SemiBold"), fill=SOFT, anchor="ls", stroke_width=2, stroke_fill=(0, 0, 0))
    if shake > 0.5:
        import random; rnd = random.Random(int(t * 1000)); dx, dy = rnd.randint(-1, 1) * int(shake), rnd.randint(-1, 1) * int(shake * .7)
        cp = img.copy(); img.paste((0, 0, 0, 255), (0, 0, W, H)); img.paste(cp, (dx, dy))

def slam(phrase, bg, items, gap=0.85, d=None, **kw):
    """scene helper: registers impact sfx times for each card"""
    t0 = tw(phrase); ds = d or [0.15 + gap * i for i in range(len(items))]
    for x in ds: SFX_T.append(t0 + x + 0.14)
    sc(phrase, "slam", bg, items=items, d=ds, **kw)
