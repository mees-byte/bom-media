# Buffett video (Wed 2026-12-02). exec after mkinds.py
def k_estate(img, t, dur, a):
    """$160B -> charitable trust (3 children, unanimous) -> 4 family foundations by Dec 31, 2034"""
    l, d = lay_()
    steps = [(330, "99.5% → TRUST", "his 2024 plan", RED2, 0.2),
             (960, "HIS 3 CHILDREN", "trustees · must agree unanimously", (30, 60, 120), a.get("d2", 1.2)),
             (1590, "4 FAMILY FOUNDATIONS", "remaining shares by Dec 31, 2034", GRN2, a.get("d3", 2.4))]
    for i, (cx, head, sub, col, dl) in enumerate(steps):
        q = back((t - dl) / 0.4)
        if q <= 0: continue
        al = int(255 * clamp(q)); oy = 30 * (1 - clamp(q))
        pcard(d, [cx - 270, 330 + oy, cx + 270, 590 + oy], al, top=col)
        d.text((cx, 430 + oy), head, font=F(fit(head, 70, 480)), fill=col + (al,), anchor="mm")
        d.text((cx, 515 + oy), sub, font=F(fit(sub, 32, 480, "Bold"), "Bold"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    if t > a.get("d3", 2.4) + 0.6: slide_text(img, (W / 2, 280), "Exact route of the shares not specified", 30, t, a.get("d3", 2.4) + 0.6, fill=(240, 242, 248), w="Bold")
    if a.get("names") and t > a.get("dn", 3.4):
        for j, nm in enumerate(["Susan Thompson Buffett Foundation", "Sherwood Foundation", "Howard G. Buffett Foundation", "NoVo Foundation"]):
            slide_text(img, (1590, 650 + j * 50), nm, 30, t, a.get("dn", 3.4) + j * 0.15, fill=(240, 242, 248), w="Bold")
    if a.get("kicker"): label(img, (W / 2, 200), a["kicker"], t, 0, bgc=INK2, size=36)
    src(img, a.get("src", "Buffett statements Jun 2024 & Jul 2026, via Fortune (Dec 1, 2026)"))

def k_split(img, t, dur, a):
    """99.5% vs 0.5% bar"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [260, 260, 1660, 760], al, top=RED2)
    d.text((W / 2, 330), a.get("kicker", "HIS 2024 PLAN FOR WHAT HE HAD LEFT"), font=F(38, "Black"), fill=GRY + (al,), anchor="mm")
    q = ease((t - 0.5) / 1.0); x0, x1 = 360, 1560; xm = x0 + (x1 - x0) * 0.995 * q
    d.rectangle([x0, 420, xm, 560], fill=GRN2 + (al,))
    if q >= 1: d.rectangle([xm + 2, 420, x1, 560], fill=RED2 + (al,))
    if q > 0.5: d.text((x0 + 40, 490), "99.5% → CHARITABLE TRUST", font=F(56), fill=(255, 255, 255, al), anchor="lm")
    if q >= 1:
        d.line([(x1 - 3, 565), (x1 - 3, 610)], fill=RED2 + (al,), width=4)
        d.text((x1, 650), "0.5%: not publicly specified", font=F(34, "Bold"), fill=RED2 + (al,), anchor="rm")
    img.alpha_composite(l)
    src(img, a.get("src", "Buffett, June 2024, via Fortune (Dec 1, 2026)"))

def k_gates(img, t, dur, a):
    """lifetime giving: $66B+ total, $47B+ to Gates; after death: $0"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [300, 200, 1620, 820], al, top=(30, 60, 120))
    d.text((W / 2, 270), "BUFFETT'S GIVING, 2006 – SUMMER 2026 (BERKSHIRE STOCK)", font=F(34, "Black"), fill=GRY + (al,), anchor="mm")
    base = 720; sc_ = 5.0
    for i, (lab, v, col, dl) in enumerate([("ALL GIFTS\n(AT LEAST)", 66, INK2, 0.4), ("OF WHICH: GATES\nFOUNDATION", 47, (30, 60, 120), 1.2), ("GATES AFTER\nHIS DEATH", 0, RED2, a.get("dz", 2.4))]):
        cx = 620 + i * 340; q = ease((t - dl) / 0.7)
        if q <= 0: continue
        h = max(6, v * sc_ * q)
        d.rectangle([cx - 100, base - h, cx + 100, base], fill=col + (al,))
        d.text((cx, base - h - 40), f"${v * q:.0f}B" + ("+" if v and q >= 1 else ""), font=F(54), fill=col + (al,), anchor="mm")
        for j, ln in enumerate(lab.split("\n")):
            d.text((cx, base + 30 + j * 32), ln, font=F(26, "Black"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    src(img, "AP (Dec 1, 2026) · Fortune (Dec 1, 2026) · AP (Jun 28, 2024)")

def k_9010(img, t, dur, a):
    """2013 letter: 90% S&P 500 index fund / 10% short-term government bonds"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [360, 180, 1560, 840], al, top=(30, 60, 120))
    d.text((W / 2, 250), "HIS INSTRUCTIONS FOR A TRUST FOR HIS WIFE (2013 LETTER)", font=F(fit("HIS INSTRUCTIONS FOR A TRUST FOR HIS WIFE (2013 LETTER)", 34, 1100, "Black"), "Black"), fill=GRY + (al,), anchor="mm")
    q = ease((t - 0.4) / 1.2); cx, cy, r = 740, 540, 220
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 216, 206, al))
    d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + 324 * q, fill=(30, 60, 120, al))
    if q >= 1: d.pieslice([cx - r, cy - r, cx + r, cy + r], 234, 270, fill=GRN2 + (al,))
    d.ellipse([cx - 110, cy - 110, cx + 110, cy + 110], fill=PW + (al,))
    if t > 1.0:
        d.text((1010, 470), "90%", font=F(110), fill=(30, 60, 120, al), anchor="lm")
        d.text((1015, 545), "very low-cost S&P 500 index fund", font=F(30, "Bold"), fill=GRY + (al,), anchor="lm")
    if t > 1.7:
        d.text((1010, 660), "10%", font=F(80), fill=GRN2 + (al,), anchor="lm")
        d.text((1015, 720), "short-term government bonds", font=F(30, "Bold"), fill=GRY + (al,), anchor="lm")
    img.alpha_composite(l)
    if t > 2.5: band(img, (W / 2, 860), "WHAT HE SAID · NOT ADVICE FOR YOU", 44, t, 2.5, bgc=INK2, fg=(255, 255, 255))
    src(img, "Berkshire Hathaway 2013 shareholder letter (Feb 2014)")
