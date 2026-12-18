# garnishment video kinds
def k_calc(img, t, dur, a):
    """offset math: rows [(label, value, color, delay)] on a paper card"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p)); oy = 30 * (1 - clamp(p))
    n = len(a["rows"]); y1 = 330 + n * 120
    pcard(d, [460, 190 + oy, 1460, y1 + oy], al, top=RED2)
    d.text((W / 2, 255 + oy), a["title"], font=F(fit(a["title"], 38, 900, "Black"), "Black"), fill=GRY + (al,), anchor="mm")
    for i, (lab, val, col, dl) in enumerate(a["rows"]):
        if t < dl: continue
        q = clamp((t - dl) / 0.3); y = 350 + i * 120 + oy; a2 = int(al * q)
        d.text((540, y), lab, font=F(fit(lab, 48, 520, "Bold"), "Bold"), fill=INK2 + (a2,), anchor="lm")
        d.text((1380, y), val, font=F(78), fill=col + (a2,), anchor="rm")
        if i < n - 1: d.line([(540, y + 60), (1380, y + 60)], fill=(222, 218, 208, a2), width=3)
    img.alpha_composite(l)
    if a.get("band") and t > a.get("db", 9): band(img, (W / 2, 930), a["band"], fit(a["band"], 52, 1600), t, a["db"], bgc=RED2, fg=(255, 255, 255))
    src(img, a.get("src", ""))
