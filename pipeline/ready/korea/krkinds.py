# Korea crash video kinds
def k_twobar(img, t, dur, a):
    """two bars: (label, value, text, color, delay)"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [360, 190, 1560, 860], al, top=RED2)
    d.text((W / 2, 255), a["title"], font=F(fit(a["title"], 40, 1100, "Black"), "Black"), fill=GRY + (al,), anchor="mm")
    base = 720; mx = max(b[1] for b in a["bars"]); sc_ = 320 / mx
    for i, (lab, v, txt, col, dl) in enumerate(a["bars"]):
        cx = 760 + i * 400; q = ease((t - dl) / 0.8)
        if q <= 0: continue
        h = v * sc_ * q
        d.rectangle([cx - 120, base - h, cx + 120, base], fill=col + (al,))
        d.text((cx, base - h - 45), txt, font=F(fit(txt, 64, 360)), fill=INK2 + (al,), anchor="mm")
        for j, ln in enumerate(lab.split("\n")):
            d.text((cx, base + 35 + j * 34), ln, font=F(28, "Black"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 2.4): band(img, (W / 2, 935), a["band"], 52, t, a.get("db", 2.4), bgc=RED2, fg=(255, 255, 255))
    src(img, a.get("src", ""))

def k_drops(img, t, dur, a):
    """downward red bars for one-day drops: items=[(label, pct, delay)]"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [260, 170, 1660, 860], al, top=RED2)
    d.text((W / 2, 235), a.get("title", "THURSDAY, DECEMBER 10, 2026 · ONE DAY"), font=F(40, "Black"), fill=GRY + (al,), anchor="mm")
    top = 330; n = len(a["items"]); sc_ = 70
    d.line([(340, top), (1580, top)], fill=(200, 196, 186, al), width=4)
    for i, (lab, v, dl) in enumerate(a["items"]):
        cx = 460 + i * (1120 / max(1, n - 1)) if n > 1 else W / 2
        q = ease((t - dl) / 0.6)
        if q <= 0: continue
        h = v * sc_ * q
        d.rectangle([cx - 95, top, cx + 95, top + h], fill=RED2 + (al,))
        d.text((cx, top + h + 50), f"−{v * q:.1f}%", font=F(58), fill=RED2 + (al,), anchor="mm")
        d.text((cx, top - 40), lab, font=F(fit(lab, 40, 260, "Black"), "Black"), fill=INK2 + (al,), anchor="mm")
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 3): band(img, (W / 2, 935), a["band"], 50, t, a.get("db", 3), bgc=RED2, fg=(255, 255, 255))
    src(img, a.get("src", "Korea JoongAng Daily / Korea Times, Dec 11, 2026"))

def k_donut(img, t, dur, a):
    """donut share: pct of S&P 500"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [300, 170, 1620, 860], al, top=RED2)
    d.text((W / 2, 235), a["title"], font=F(fit(a["title"], 38, 1200, "Black"), "Black"), fill=GRY + (al,), anchor="mm")
    cx, cy, r = 700, 540, 230
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(222, 218, 208, al))
    q = ease((t - 0.4) / 1.2); ang = 360 * a["pct"] / 100 * q
    d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + ang, fill=RED2 + (al,))
    d.ellipse([cx - r * 0.58, cy - r * 0.58, cx + r * 0.58, cy + r * 0.58], fill=(250, 249, 244, al))
    d.text((cx, cy), f"{a['pct'] * q:.0f}%", font=F(110), fill=RED2 + (al,), anchor="mm")
    for i, (txt, dl) in enumerate(a["lines"]):
        if t < dl: continue
        q2 = back((t - dl) / 0.35)
        d.text((1020, 400 + i * 110), txt, font=F(fit(txt, 46, 560, "Bold"), "Bold"), fill=INK2 + (int(al * clamp(q2)),), anchor="lm")
    img.alpha_composite(l)
    src(img, a.get("src", ""))
