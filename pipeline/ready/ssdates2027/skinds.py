# Social Security payment dates Jan 2027 (Fri 2026-12-04). exec after mkinds.py
def k_cal(img, t, dur, a):
    """paper month calendar; a['hl'] = [(day, color, delay)], a['legend'] = [(text, color, delay)]"""
    import calendar as _c
    y_, m_ = a["ym"]; l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p)); oy = 30 * (1 - clamp(p))
    x0, y0, cw, ch = a.get("x0", 260), 150 + oy, 100, 92
    pcard(d, [x0, y0, x0 + 7 * cw + 60, y0 + 160 + 6 * ch], al, top=None)
    d.rectangle([x0, y0, x0 + 7 * cw + 60, y0 + 100], fill=a.get("hc", RED2) + (al,))
    d.text((x0 + (7 * cw + 60) / 2, y0 + 50), a.get("title", f"{_c.month_name[m_].upper()} {y_}"), font=F(50), fill=(255, 255, 255, al), anchor="mm")
    for i, nm in enumerate(["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]):
        d.text((x0 + 30 + cw / 2 + i * cw, y0 + 130), nm, font=F(24, "Black"), fill=(RED2 if nm == "WED" else GRY) + (al,), anchor="mm")
    hl = {dd: (c, dl) for dd, c, dl in a.get("hl", [])}
    first = _c.weekday(y_, m_, 1); ndays = _c.monthrange(y_, m_)[1]
    for day in range(1, ndays + 1):
        wd = _c.weekday(y_, m_, day); wk = (day + first - 1) // 7
        cx = x0 + 30 + cw / 2 + wd * cw; cy = y0 + 190 + wk * ch
        on = False
        if day in hl:
            c, dl = hl[day]; q = back((t - dl) / 0.35)
            if q > 0:
                r = 40 * clamp(q); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (al,)); on = q > 0.5
        hol = day in a.get("holidays", [])
        d.text((cx, cy), str(day), font=F(40, "Bold"), fill=((255, 255, 255) if on else ((170, 170, 176) if hol else INK2)) + (al,), anchor="mm")
        if hol and not on: d.line([(cx - 26, cy + 26), (cx + 26, cy - 26)], fill=(200, 196, 186, al), width=3)
    img.alpha_composite(l)
    lx = x0 + 7 * cw + 120
    for j, (txt, c, dl) in enumerate(a.get("legend", [])):
        if t < dl: continue
        q = ease((t - dl) / 0.35); ll, dd = lay_(); yy = 230 + j * 120
        dd.ellipse([lx, yy - 26, lx + 52, yy + 26], fill=c + (int(255 * q),))
        f = F(fit(txt.split("|")[0], 46, 1820 - lx - 80))
        dd.text((lx + 80, yy - 14), txt.split("|")[0], font=f, fill=(255, 255, 255, int(255 * q)), anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0, int(255 * q)))
        if "|" in txt: dd.text((lx + 80, yy + 30), txt.split("|")[1], font=F(30, "Bold"), fill=(225, 228, 236, int(255 * q)), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0, int(255 * q)))
        img.alpha_composite(ll)
    if a.get("band") and t > a.get("db", 9): band(img, (W / 2, 890), a["band"], fit(a["band"], 50, 1700), t, a["db"], bgc=a.get("bandc", MARK), fg=(255, 255, 255) if a.get("bandc") == RED2 else INK2)
    src(img, a.get("src", "SSA payment schedule · SSA FAQ KA-02531 (weekend/holiday rule)"))

def k_raise(img, t, dur, a):
    """avg benefit before -> after"""
    l, d = lay_(); p = back(t / 0.4); al = int(255 * clamp(p))
    pcard(d, [300, 230, 1620, 780], al, top=GRN2)
    d.text((W / 2, 300), "AVERAGE RETIRED WORKER, MONTHLY (SSA ESTIMATE)", font=F(36, "Black"), fill=GRY + (al,), anchor="mm")
    d.text((620, 470), "$2,095", font=F(130), fill=(150, 152, 160, al), anchor="mm")
    d.text((620, 570), "before", font=F(36, "Bold"), fill=GRY + (al,), anchor="mm")
    q = ease((t - 1.0) / 0.6)
    if q > 0:
        d.text((960, 470), "→", font=F(110), fill=INK2 + (int(al * q),), anchor="mm")
        v = 2095 + 75 * q
        d.text((1300, 470), f"${v:,.0f}", font=F(130), fill=GRN2 + (al,), anchor="mm")
        d.text((1300, 570), "January 2027", font=F(36, "Bold"), fill=GRY + (al,), anchor="mm")
    if t > 1.8: d.text((W / 2, 690), "≈ +$75 a month · your amount will differ", font=F(44, "Black"), fill=INK2 + (al,), anchor="mm")
    img.alpha_composite(l)
    src(img, "SSA 2027 COLA fact sheet")
