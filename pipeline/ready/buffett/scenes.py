# Money Under Fire — "Warren Buffett Died With $160 Billion. Almost None of It Goes to His Kids." (Wed 2026-12-02)
exec(open(os.path.join(ROOT, "common_kinds.py")).read())
exec(open(os.path.join(ROOT, "ckinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds2.py")).read())
exec(open(os.path.join(ROOT, "mkinds.py")).read())
exec(open(os.path.join(ROOT, "bkinds.py")).read())
KTEXT = {
    "bignum": "$160 billion a hundred and sixty warren buffett's fortune bloomberg berkshire stock",
    "estate": "$160b charitable trust his 3 children three unanimous 4 four family foundations by december 31st 2034 remaining shares donated",
    "split": "99.5% charitable trust remaining wealth his 2024 plan",
    "gates": "66 billion 47 billion gates foundation 2006 2026 berkshire stock at least",
    "9010": "90% 10% very low-cost s&p 500 index fund short-term government bonds trust for his wife 2013 letter",
    "check": "70 and a half qualified charitable distribution $111,000 2026 not counted as taxable income required minimum distribution straight from the ira to the charity",
}
exec(open(os.path.join(ROOT, "capskip.py")).read())
PX = lambda n: f"pxm:{n}"
def tw(p):
    c = _cursor[0]; v = at(p); _cursor[0] = c; return v

sc("A hundred and sixty", "bignum", "br:br_ticker", kicker="WARREN BUFFETT'S FORTUNE AT DEATH (BLOOMBERG EST.)", val=160, unit=" BILLION", cd=1.0, hit=True, sub="almost all of it in Berkshire Hathaway stock", src="Bloomberg Billionaires Index, via Fortune (Dec 1, 2026)")
SFX_T.append(1.3)
sc("And almost none of", "title", PX("table"), kicker="TO KEEP", lines=[("ALMOST NONE OF IT", INK), ("GOES TO HIS 3 KIDS", GOLD)], size=120)
sc("But that's not the", "title", PX("seal"), lines=[("HIS KIDS ARE IN CHARGE OF GIVING IT AWAY", INK), ("DEADLINE: 2034", WARN)], size=100)
sc("And one expert estimates", "title", PX("case"), kicker="ONE EXPERT'S ESTIMATE", lines=[("TENS OF BILLIONS", GOLD), ("IN TAXES AVOIDED?", INK)], size=120)
sc("So was this the", "scale", PX("handsmoney"), L=("SMARTEST TAX PLAN?", "estate + capital-gains tax avoided (one estimate)"), R=("MOST GENEROUS GOODBYE?", "99%+ to charity"), band="BOTH SIDES · YOU DECIDE", by=820, src="Fortune, Dec 1 & Jul 30, 2026")
slam("On Tuesday, Berkshire Hathaway", "br:br_candle", title="TUESDAY, DECEMBER 1, 2026", gap=1.1, items=[
    dict(outlet="Berkshire Hathaway (Business Wire)", date="Dec 1, 2026", head="Berkshire Hathaway Announces the Passing of Warren E. Buffett, its Chairman Emeritus", y=250, w=1450, hl=["the Passing of Warren E. Buffett"]),
    dict(outlet="ABC News", date="Dec 1, 2026", head="Warren Buffett, legendary investor and philanthropist, dies at 96", y=490, w=1450, hl=["dies at 96"]),
    dict(outlet="Fox Business", date="Dec 1, 2026", head="Warren Buffett, billionaire investor who built Berkshire Hathaway, dies at 96", y=730, w=1450)])
slam("He built Berkshire into", "br:br_ticker", title="HOW THE NEWS REPORTED IT", gap=1.2, items=[
    dict(outlet="AP", date="Dec 1, 2026", head="Warren Buffett, Berkshire Hathaway's 'Oracle of Omaha' and billionaire philanthropist, dies at 96", y=330, w=1450, hl=["billionaire philanthropist"]),
    dict(outlet="Reuters", date="Dec 1, 2026", head="Warren Buffett, investing titan who appealed to the masses, dies at 96", y=620, w=1450, hl=["investing titan"])])
sc("In 2010, he signed", "doc", PX("heart"), head="THE GIVING PLEDGE · WARREN BUFFETT'S LETTER, 2010",
   quote="\"More than 99% of my wealth will go to philanthropy during my lifetime or at death.\"", hl=["More than 99% of my wealth"], dh=1.4, hs=1.2, cite="givingpledge.org")
sc("And he kept giving.", "gates", PX("globe"), dz=tw("More than 47") - tw("And he kept giving.") + 1.6)
sc("But in 2024,", "doc", PX("wax"), head="AP · JUNE 28, 2024",
   quote="\"The Gates Foundation has no money coming after my death.\"", hl=["no money coming after my death."], dh=1.0, hs=1.2, cite="Warren Buffett, quoted by the Associated Press, Jun 28, 2024 · Gates Foundation left out of his 2026 gifts (AP, Fortune)")
sc("So where does the", "split", PX("will"))
sc("In July, he set", "estate", PX("seal"), kicker="JULY 2026: THE DEADLINE", d2=0.6, d3=1.4, names=True, dn=2.2)
sc("And the kids themselves?", "note", PX("table"), kicker="EACH CHILD, WHEN YOUNG", big="≈ $90,000", lines=["in Berkshire stock", "Peter spent his on recording equipment"], src="Fortune, Dec 1, 2026", bcol=INK)
sc("Buffett once said he", "doc", PX("crossword"), head="WARREN BUFFETT TO FORTUNE · 1986",
   quote="Leave his children \"enough money so that they would feel they could do anything, but not so much that they could do nothing.\"", hl=["not so much that they could do nothing."], dh=2.5, hs=1.5, cite="As reported by Fortune, Dec 1, 2026")
sc("So here's the first", "title", PX("heart"), kicker="SIDE 1", lines=[("NO DYNASTY", INK), ("NEARLY ALL TO CHARITY", GOLD)], size=120)
sc("Now the other side.", "title", PX("seal"), kicker="SIDE 2", lines=[("HIS KIDS STEER IT", INK), ("AND THE TAXES?", WARN)], size=120)
sc("Under federal law, money", "note", PX("stocks"), kicker="FEDERAL ESTATE TAX, 2026", big="40% TOP RATE", lines=["$15M exemption per person (2026); tax only above it", "Money left to charity: deductible"], src="IRS 2026 estate tax figures · IRC §2055 (charitable deduction)", bcol=WARN)
SFX_T.append(tw("A law professor quoted") + 0.35)
sc("A law professor quoted", "bignum", PX("case"), kicker="A LAW PROFESSOR'S ESTIMATE (VIA FORTUNE, JUL 30, 2026)", val=56, fmt="$33B – ${:.0f}B", unit="", cd=0.05, hit=True,
   sub="estate + capital-gains taxes avoided by moving his fortune into family foundations", src="Fortune, Jul 30, 2026")
sc("Buffett spent years defending", "doc", PX("papers"), head="BUFFETT TO SENATORS · NOV 14, 2007",
   quote="\"The resources of society, I don't think, should pass along in terms of an aristocratic dynasty of wealth.\"", hl=["aristocratic dynasty of wealth."], dh=tw("he told senators") - tw("Buffett spent years defending") + 1.0, hs=1.5, cite="Senate testimony, via CBS News / AP, Nov 14, 2007")
sc("That professor said avoiding", "scale", PX("bundles"), L=("LAW PROFESSOR", "\"undercuts the reform he says he wants\""), R=("SUPPORTERS", "giving it all away ≠ a dynasty"), band="EITHER WAY: LEGAL TAX TOOLS", by=820, src="Fortune, Jul 30, 2026")
sc("So here's my question.", "title", PX("table"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("LEAVE YOUR KIDS EVERYTHING?", INK), ("OR ALMOST NOTHING?", GOLD)], size=100)
sc("Now, two things from", "title", "br:br_ticker", lines=[("2 THINGS YOU", INK), ("CAN ACTUALLY USE", GOLD)], size=130)
sc("In his 2013 letter", "9010", PX("crossword"))
_q0 = tw("Two, give like Buffett")
sc("Two, give like Buffett", "check", PX("handsmoney"), title="QUALIFIED CHARITABLE DISTRIBUTION (QCD), 2026", items=[("Age 70½ or older, from your IRA", tw("If you're 70") - _q0),
   ("Up to $111,000 in 2026", tw("In 2026, you") - _q0), ("Not counted as taxable income", tw("It isn't counted") - _q0), ("Can count toward your RMD", tw("toward your required") - _q0)],
   band="STRAIGHT FROM THE IRA TO THE CHARITY", by=860, db=tw("The money has to") - _q0, src="IRS Notice 2025-67 · Congressional Research Service (Jan 2026)")
sc("This is general education,", "title", PX("papers"), lines=[("GENERAL EDUCATION", INK), ("NOT TAX OR INVESTMENT ADVICE", SOFT)], size=100)
sc("If someone you love", "title", PX("rose"), kicker="PLANNING WHAT TO LEAVE BEHIND?", lines=[("SEND THEM THIS", GOLD)], size=120)
sc("$160 billion and almost", "bignum", "br:br_ticker", kicker="WARREN BUFFETT'S FORTUNE (BLOOMBERG EST.)", val=160, unit=" BILLION", cd=0.6, sub="almost none of it goes to his kids to keep", band="GENEROSITY OR THE SMARTEST TAX PLAN EVER? YOU DECIDE.", db=1.6, src="Fortune, Dec 1, 2026")

import json as _json; _json.dump(SFX_T, open(os.path.join(ROOT, "sfx_times.json"), "w"))
OUTRO = 8.0
sc("", "outro", PX("stocks")); S[-1]["t0"] = AUDIO_END + 0.3
