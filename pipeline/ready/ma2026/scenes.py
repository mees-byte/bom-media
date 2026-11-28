# Money Under Fire — "Medicare Pays Private Insurers $76 Billion Extra. You Pay Part of It." (Mon 2026-11-30)
# Editorial look (STYLE 2026-11-27): photos + paper cards. Two sides: MedPAC vs industry.
exec(open(os.path.join(ROOT, "common_kinds.py")).read())
exec(open(os.path.join(ROOT, "ckinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds2.py")).read())
exec(open(os.path.join(ROOT, "mkinds.py")).read())
KTEXT = {
    "bignum": "$76 billion more for medicare advantage than traditional medicare 2026 projected medpac seventy-six",
    "bars": "this year put together medpac estimates medicare pays more for these enrollees medicare spending per enrollee 2026 traditional medicare 100 medicare advantage 114 14% $76 billion",
    "flow": "medicare pays a set amount private insurer per member every month looks sicker more healthier less",
    "reason": "favorable selection people who join tend to be healthier than the payment formula assumes 1 2",
    "chart": "patient record sicker on paper diagnoses added payment",
    "bill": "part b premium 2026 $11 billion higher $175 a year per person $14.61 a month",
    "check": "dental vision hearing almost all enrollees 3 in 4 individual plans no premium beyond part b yearly in-network out-of-pocket cap traditional medicare has no cap",
    "scale": "taxpayers part b ma members extras who pays",
    "coders": "medical coders 40 2,000 audit every eligible contract every payment year",
}
exec(open(os.path.join(ROOT, "capskip.py")).read())
PX = lambda n: f"pxm:{n}"
def tw(p):
    c = _cursor[0]; v = at(p); _cursor[0] = c; return v

sc("Seventy-six billion dollars!", "bignum", "br:br_money", kicker="MORE FOR MEDICARE ADVANTAGE THAN TRADITIONAL MEDICARE · 2026", val=76, unit=" BILLION", cd=1.0, sub="projected · same people, compared", src="MedPAC, March 2026 report to Congress")
sc("That estimate comes from", "title", PX("capitol"), kicker="THE SOURCE", lines=[("MEDPAC", INK), ("ADVISES CONGRESS ON MEDICARE", SOFT)], size=130)
sc("And you help pay", "title", PX("hundreds"), lines=[("AND YOU HELP PAY FOR IT", GOLD), ("EVEN IF YOU'VE NEVER BEEN IN A PLAN", WARN)], size=100)
sc("But more than 35", "note", PX("couple"), kicker="IN MEDICARE ADVANTAGE, 2026", big="35.2 MILLION", lines=["More than half of eligible Medicare beneficiaries"], src="KFF, 2026", bcol=INK)
sc("and the insurers say", "title", PX("gavel"), lines=[("INSURERS SAY", INK), ("THE NUMBER IS WRONG", GOLD)], size=120)
sc("So who's right?", "scale", PX("dome"), band="WHO'S RIGHT? BOTH SIDES", by=820)
sc("First, how the money", "flow", PX("desk"), ds=tw("Members who look") - tw("First, how the money"))
sc("MedPAC says this system", "title", PX("calc"), kicker="PER MEDPAC", lines=[("MEDICARE PAYS PLANS MORE", INK), ("FOR TWO REASONS", GOLD)], size=110)
sc("Reason one, the people", "reason", PX("couple2"), n="1", head="FAVORABLE SELECTION", body="People who join tend to be healthier than the payment formula assumes.")
sc("Reason two, coding.", "chart", PX("office"))
sc("Put together, MedPAC estimates", "bars", PX("dome"), db=tw("$76 billion this") - tw("Put together, MedPAC estimates"))
sc("Here's the part that", "title", PX("case"), lines=[("HERE'S WHERE IT", INK), ("HITS YOUR WALLET", WARN)], size=130)
sc("Part B premiums are set", "note", PX("steth"), kicker="HOW IT REACHES YOU", big="HIGHER PART B PREMIUMS", lines=["Part B premiums cover a share of Medicare's costs", "Nearly everyone on Part B, incl. people in MA"], src="MedPAC, March 2026", bcol=WARN)
_b0 = tw("MedPAC estimates Part B")
sc("MedPAC estimates Part B", "bill", PX("glasses"), d=[0.4, tw("That's roughly") - _b0, tw("about $14.60") - _b0])
sc("And there's a sharper", "news", PX("magnify"), title="A SHARPER ACCUSATION · WSJ ANALYSIS, PAYMENTS FOR 2018–2021", items=[dict(outlet="The Wall Street Journal", date="Jul 8, 2024",
   head="Insurers Pocketed $50 Billion From Medicare for Diseases No Doctor Treated", y=500, w=1400, hl=["$50 Billion"])])
sc("The Justice Department has", "note", PX("calc"), kicker="KAISER PERMANENTE AFFILIATES · DOJ, JAN 14, 2026", big="$556 MILLION", lines=["Settled allegations of pressuring doctors to add diagnoses", "No determination of liability"], src="U.S. Department of Justice, Jan 14, 2026", bcol=WARN)
sc("UnitedHealth, the biggest", "note", PX("corridor"), kicker="UNITEDHEALTH · LARGEST MEDICARE ADVANTAGE INSURER", big="COOPERATING", lines=["with federal investigations into its Medicare billing", "No charges announced"], src="UnitedHealth statements, Jul 2025 · 10-Q 2026", bcol=INK)
sc("Now the other side.", "title", PX("couple"), lines=[("NOW", INK), ("THE OTHER SIDE", GOLD)], size=150)
sc("Industry groups say", "doc", PX("desk"), head="BETTER MEDICARE ALLIANCE · VIA BECKER'S, MAR 12, 2026",
   quote="\"MedPAC estimates do not accurately reflect Medicare Advantage spending.\"", hl=["do not accurately reflect"], dh=tw("The Better Medicare") - tw("Industry groups say"), hs=1.5,
   cite="Industry group's response to MedPAC's March 2026 report")
_c0 = tw("And the extra money")
sc("And the extra money", "check", PX("dental"), items=[("Dental, vision & hearing: almost all", tw("almost all enrollees") - _c0),
   ("3 in 4*: no premium beyond Part B", tw("Among people in") - _c0), ("Yearly in-network out-of-pocket cap", tw("And every plan") - _c0)],
   foot="* among people in individual plans with drug coverage", band="TRADITIONAL MEDICARE: NO CAP", db=tw("Traditional Medicare has") - _c0)
sc("So for millions of", "scale", PX("hundreds"), band="WHO PAYS FOR THE DEAL?", by=820)
sc("So here's my question.", "title", PX("couple2"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("PAY THESE PLANS LESS?", INK), ("OR ARE THE EXTRAS WORTH IT?", GOLD)], size=100)
sc("So what's changing?", "title", "br:br_typing", lines=[("SO WHAT'S", INK), ("CHANGING?", GOLD)], size=150)
sc("In 2025, Medicare said", "coders", PX("magnify"), dg=tw("to about 2,000") - tw("In 2025, Medicare said"))
sc("And for 2027, Medicare", "note", PX("office"), kicker="2027 PAYMENT RULES · CMS, APR 6, 2026", big="NO LONGER COUNTED", lines=["Some diagnoses found only in chart reviews", "with no link to an actual visit"], src="CMS 2027 Rate Announcement", bcol=WARN)
sc("Plans still get a", "note", PX("case"), kicker="2027 MEDICARE ADVANTAGE PAYMENTS · CMS", big="+2.48% NET AVERAGE", lines=["Before changes in how sick members look on paper", "Rules on diagnoses get tighter"], src="CMS, Apr 6, 2026", bcol=INK)
sc("If you're in Medicare", "title", PX("couple"), kicker="OPEN ENROLLMENT ENDS DECEMBER 7", lines=[("IN MEDICARE ADVANTAGE?", INK), ("COMPARE YOUR OPTIONS", GOLD)], size=110)
sc("This is general education,", "title", PX("steth"), lines=[("GENERAL EDUCATION", INK), ("NOT PERSONAL ADVICE", SOFT)], size=100)
sc("If you know someone", "title", PX("couple2"), kicker="KNOW SOMEONE ON MEDICARE?", lines=[("SHARE THIS WITH THEM", GOLD)], size=110)
sc("$76 billion. Overpayment", "bignum", "br:br_money", kicker="MORE FOR MEDICARE ADVANTAGE ENROLLEES · 2026, PROJECTED (MEDPAC)", val=76, unit=" BILLION", cd=0.6, sub="vs. the same people in traditional Medicare", band="OVERPAYMENT OR BETTER BENEFITS? YOU DECIDE.", db=1.4, src="MedPAC, March 2026")

OUTRO = 8.0
sc("", "outro", PX("capitol")); S[-1]["t0"] = AUDIO_END + 0.3
