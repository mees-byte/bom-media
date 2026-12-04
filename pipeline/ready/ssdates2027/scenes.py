# Money Under Fire — "Social Security Payment Schedule January 2027: Exact Dates for Your 3.6% Raise" (Fri 2026-12-04)
exec(open(os.path.join(ROOT, "common_kinds.py")).read())
exec(open(os.path.join(ROOT, "ckinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds2.py")).read())
exec(open(os.path.join(ROOT, "mkinds.py")).read())
exec(open(os.path.join(ROOT, "skinds.py")).read())
KTEXT = {
    "cal": "december 2026 january 2027 31st 31 13th 20th 27th 1st 3rd wednesday thursday birthday 1-10 11-20 21-31 ssi group 1 2",
    "raise": "average retired worker $2,095 $2,170 $75 more",
    "check": "my social security message center paper notice by mail in december cola notice",
}
exec(open(os.path.join(ROOT, "capskip.py")).read())
PX = lambda n: f"pxm:{n}"
def tw(p):
    c = _cursor[0]; v = at(p); _cursor[0] = c; return v

sc("Your first Social Security", "cal", PX("nye31"), ym=(2026, 12), hl=[(31, RED2, 1.6)], band="FOR SOME: JANUARY'S PAYMENT ARRIVES DEC 31", db=2.4, src="SSA payment rules · Jan 1 holiday, Jan 3 = Sunday")
sc("And if you get", "title", PX("wallet"), kicker="IF YOU'RE PAID DEC 31", lines=[("THE CATCH:", INK), ("NO PAYMENT IN JANUARY", WARN)], size=120)
sc("So when does your", "title", PX("clock"), lines=[("WHEN DOES YOUR", INK), ("RAISE ARRIVE?", GOLD)], size=140)
slam("First, the raise.", PX("money"), title="OCTOBER 14, 2026", gap=1.1, items=[
    dict(outlet="Fox Business", date="Oct 14, 2026", head="Social Security announces cost-of-living adjustment for 2027", y=250, w=1450, hl=["cost-of-living adjustment"]),
    dict(outlet="Newsweek", date="Oct 14, 2026", head="Social Security COLA revealed: What 3.6% increase means for retirees", y=490, w=1450, hl=["3.6% increase"]),
    dict(outlet="ABC News (via WDBO)", date="Oct 14, 2026", head="Social Security Administration says cost-of-living adjustment will rise 3.6% in 2027", y=730, w=1450, hl=["3.6% in 2027"])])
sc("For the average retired", "raise", PX("couple"))
_d0 = tw("Now the dates.")
sc("Now the dates.", "cal", PX("clock"), ym=(2027, 1), hc=(30, 60, 120), holidays=[1],
   hl=[(13, RED2, tw("Wednesday, January 13th") - _d0), (20, (30, 60, 120), tw("Wednesday, January 20th") - _d0), (27, GRN2, tw("Wednesday, January 27th") - _d0)],
   legend=[("BIRTHDAY 1st – 10th|Wednesday, Jan 13", RED2, tw("Wednesday, January 13th") - _d0), ("BIRTHDAY 11th – 20th|Wednesday, Jan 20", (30, 60, 120), tw("Wednesday, January 20th") - _d0),
           ("BIRTHDAY 21st – 31st|Wednesday, Jan 27", GRN2, tw("Wednesday, January 27th") - _d0)], src="SSA payment schedule (2nd, 3rd, 4th Wednesday)")
sc("But two groups are", "title", PX("dec31"), lines=[("2 GROUPS GET", INK), ("2 PAYMENTS IN DECEMBER", WARN)], size=120)
_g1 = tw("Group 1.")
sc("Group 1.", "cal", PX("check"), ym=(2026, 12), hl=[(1, RED2, tw("SSI is normally") - _g1), (31, RED2, tw("on Thursday, December 31st.") - _g1)],
   legend=[("GROUP 1: SSI|Dec 1 + Dec 31 (January's SSI)", RED2, tw("SSI is normally") - _g1)], band="JAN 1 = HOLIDAY → PAID THE BUSINESS DAY BEFORE", db=tw("January 1st is") - _g1, src="SSA press release Oct 14, 2026 · SSA FAQ KA-02531")
_g2 = tw("Group 2.")
sc("Group 2.", "cal", PX("mailbox"), ym=(2026, 12), hl=[(3, (30, 60, 120), tw("They're normally paid") - _g2), (31, RED2, tw("should also arrive") - _g2)],
   legend=[("GROUP 2|started before May 1997, or SS + SSI", (30, 60, 120), 0.6), ("Dec 3 + Dec 31*|*expected under SSA's rules", RED2, tw("should also arrive") - _g2)],
   band="JAN 3 = SUNDAY · JAN 1 = HOLIDAY → DEC 31", db=tw("January 3rd, 2027") - _g2, src="SSA FAQ KA-02531 (weekend/holiday rule) · Kiplinger 2027 schedule")
sc("So these people get", "title", PX("nye31"), lines=[("NOT A BONUS", WARN), ("JANUARY'S MONEY, PAID EARLY", GOLD)], size=120)
sc("For SSI, Social Security", "doc", PX("check"), head="SOCIAL SECURITY · ON TWO SSI PAYMENTS IN ONE MONTH",
   quote="\"It does not mean that you are receiving a duplicate payment.\" \"You will not get an SSI payment in January because you received it in December.\"",
   hl=["does not mean", "will not get an SSI payment in January"], dh=1.0, hs=2.5, cite="SSA blog, Dec 8, 2022 (the general rule for SSI)")
sc("When this happens, it's", "title", PX("pocket"), lines=[("JANUARY FEELS EMPTY", INK), ("DON'T SPEND IT TWICE", WARN)], size=120)
sc("So here's my question.", "title", PX("laptop"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("WHEN DOES YOUR", INK), ("PAYMENT ARRIVE?", GOLD)], size=130)
sc("Now the number that", "title", PX("case"), lines=[("HOW MUCH OF THE RAISE", INK), ("DO YOU KEEP?", GOLD)], size=120)
sc("If you're on Medicare,", "note", PX("hands"), kicker="MEDICARE PART B STANDARD PREMIUM, MONTHLY", big="$202.90 → $209.40", lines=["+$6.50 a month in 2027", "Usually deducted from your Social Security"], src="CMS (Federal Register, Nov 2026) · Medicare.gov", bcol=WARN)
sc("Some people pay more", "title", PX("couple"), kicker="YOUR NUMBER MAY DIFFER", lines=[("HIGHER INCOME: PAY MORE", INK), ("MEDICAID / STATE HELP", GOLD)], size=100)
_n0 = tw("Want to see your")
sc("Want to see your", "check", PX("laptop"), title="WHERE TO SEE YOUR 2027 COLA NOTICE", items=[("my Social Security → Message Center", tw("If you have a") - _n0), ("Not paperless? By mail in December", tw("If you haven't") - _n0)], src="SSA press release, Oct 14, 2026")
sc("This is general education,", "title", PX("mailbox"), lines=[("GENERAL EDUCATION", INK), ("NOT PERSONAL ADVICE", SOFT)], size=100)
sc("If someone you love", "title", PX("couple"), kicker="GETS SSI · OR STARTED BEFORE MAY 1997?", lines=[("SEND THEM THIS", GOLD)], size=120)
sc("3.6% December 31.", "bignum", PX("nye31"), kicker="2027 SOCIAL SECURITY COLA", val=3.6, fmt="+{:.1f}%", unit="", cd=0.5, sub="starting with January 2027 benefits", band="DEC 31 · AND FOR SOME, NO JANUARY PAYMENT", db=1.4, src="SSA, Oct 14, 2026")

import json as _json; _json.dump(SFX_T, open(os.path.join(ROOT, "sfx_times.json"), "w"))
OUTRO = 8.0
sc("", "outro", PX("money")); S[-1]["t0"] = AUDIO_END + 0.3
