# Jan 2027 long video (Mon 2026-12-07). exec after skinds.py
def k_chap(img, t, dur, a):
    """change N of 9: big number + title, with a 9-dot progress tracker"""
    n = a["n"]; l, d = lay_()
    q = back(t / 0.35)
    d.text((W / 2, 300), f"#{n}", font=F(int(260 * (0.7 + 0.3 * clamp(q)))), fill=(255, 214, 0, int(255 * clamp(q))), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0, int(255 * clamp(q))))
    img.alpha_composite(l)
    band(img, (W / 2, 520), a["title"], fit(a["title"], 80, 1600), t, 0.35, bgc=a.get("bc", RED2), fg=(255, 255, 255))
    if a.get("sub"): shadow_text(img, (W / 2, 640), a["sub"], fit(a["sub"], 46, 1500, "Bold"), t, 0.7, w="Bold")
    l, d = lay_(); x0 = W / 2 - 8 * 60 / 2 - 22
    for i in range(1, 10):
        x = W / 2 + (i - 5) * 66; c = (255, 214, 0) if i == n else ((255, 255, 255) if i < n else (90, 92, 100))
        d.ellipse([x - 22, 780 - 22, x + 22, 780 + 22], fill=c + (255,), outline=(0, 0, 0, 255), width=3)
        d.text((x, 780), str(i), font=F(24, "Black"), fill=(0, 0, 0, 255) if i <= n else (200, 200, 205, 255), anchor="mm")
    img.alpha_composite(l)
    since = t - 0.16
    if 0 <= since < 0.09: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(110 * (1 - since / 0.09)))))

def k_table(img, t, dur, a):
    """paper table: rows of (left, right, delay, highlight)"""
    rows = a["rows"]; l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    h = 150 + len(rows) * 82
    y0 = max(150, 520 - h / 2)
    pcard(d, [300, y0, 1620, y0 + h], al, top=RED2)
    d.text((W / 2, y0 + 60), a["title"], font=F(fit(a["title"], 36, 1200, "Black"), "Black"), fill=GRY + (al,), anchor="mm")
    if a.get("hdr"):
        d.text((360, y0 + 112), a["hdr"][0], font=F(26, "Black"), fill=GRY + (al,), anchor="lm"); d.text((1560, y0 + 112), a["hdr"][1], font=F(26, "Black"), fill=GRY + (al,), anchor="rm")
    for i, (lt, rt, dl, hl) in enumerate(rows):
        if t < dl: continue
        q = ease((t - dl) / 0.3); y = y0 + 170 + i * 82; aa = int(al * q)
        if hl: d.rectangle([320, y - 36, 1600, y + 36], fill=(255, 226, 120, aa))
        d.line([(340, y - 41), (1580, y - 41)], fill=(222, 218, 208, aa), width=2)
        d.text((360, y), lt, font=F(fit(lt, 36, 820, "Bold"), "Bold"), fill=INK2 + (aa,), anchor="lm")
        d.text((1560, y), rt, font=F(fit(rt, 46, 520)), fill=(RED2 if hl else INK2) + (aa,), anchor="rm")
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 99): band(img, (W / 2, 905), a["band"], fit(a["band"], 48, 1700), t, a["db"], bgc=a.get("bandc", MARK), fg=(255, 255, 255) if a.get("bandc") == RED2 else INK2)
    src(img, a.get("src", ""))

def k_bars3(img, t, dur, a):
    """claiming age bars: 62 / 67 / 70 with % and $"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [300, 170, 1620, 860], al, top=(30, 60, 120))
    d.text((W / 2, 235), a.get("title", "FULL RETIREMENT AGE 67 (BORN 1960 OR LATER)"), font=F(36, "Black"), fill=GRY + (al,), anchor="mm")
    base = 760; sc_ = 2.9
    for i, (age, pct, money, col, dl) in enumerate(a["bars"]):
        cx = 620 + i * 340; q = ease((t - dl) / 0.6)
        if q <= 0: continue
        hgt = pct * sc_ * q
        d.rectangle([cx - 100, base - hgt, cx + 100, base], fill=col + (al,))
        d.text((cx, base - hgt - 70), f"{pct * q:.0f}%", font=F(60), fill=col + (al,), anchor="mm")
        if money and q >= 1: d.text((cx, base - hgt - 25), money, font=F(32, "Bold"), fill=INK2 + (al,), anchor="mm")
        d.text((cx, base + 40), f"CLAIM AT {age}", font=F(32, "Black"), fill=GRY + (al,), anchor="mm")
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 99): band(img, (W / 2, 905), a["band"], fit(a["band"], 48, 1700), t, a["db"])
    src(img, a.get("src", "SSA Benefits Planner (born 1960) · SSA delayed retirement credits"))
