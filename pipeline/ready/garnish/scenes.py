# Money Under Fire — "They Can Take 15% of Your Social Security for a Student Loan" (Fri 2026-12-18, ~5:45)
for _k in ["common_kinds", "ckinds", "pkinds", "pkinds2", "mkinds", "skinds", "jkinds", "ekinds", "krkinds", "gkinds"]:
    exec(open(os.path.join(ROOT, _k + ".py")).read())
KTEXT = {
    "calc": "1,600 15% 240 1,360 850 127 100 750",
    "check": "studentaid.gov rehabilitation consolidation disability discharge scams gift cards",
    "timeline": "2025 2026 january 16 pandemic paused",
    "twobar": "2001 2019 6,200 192,000",
}
exec(open(os.path.join(ROOT, "capskip.py")).read())
PX = lambda n: f"pxs:{n}"
def tw(p):
    c = _cursor[0]; v = at(p); _cursor[0] = c; return v
def rel(p, base): return tw(p) - base

# ---------- cold open ----------
SFX_T += [tw("The federal government can")]
sc("The federal government can", "bignum", PX("sscard"), kicker="OF YOUR SOCIAL SECURITY CHECK · UP TO", val=15, fmt="{:.0f}", unit="%", cd=0.7, sub="Can be taken for a defaulted federal student loan", src="CFPB, Jan 2025", hit=True)
sc("Not for taxes, for", "title", PX("form1040"), lines=[("NOT FOR TAXES.", INK), ("FOR A STUDENT LOAN.", WARN)], size=130)
sc("maybe one you took", "title", PX("worried2"), lines=[("DECADES OLD…", INK), ("OR A PARENT PLUS LOAN", GOLD), ("FOR YOUR CHILD", INK)], size=110)
SFX_T += [tw("In 2019, about 192,000")]
sc("In 2019, about 192,000", "bignum", PX("check"), kicker="SOCIAL SECURITY RECIPIENTS WITH CHECKS REDUCED · 2019", val=192000, fmt="{:,.0f}", unit="", cd=0.9, sub="Average: about $180 taken per month", src="CFPB, Jan 2025", hit=True)
sc("Right now, it's paused,", "title", PX("dec31"), kicker="RIGHT NOW", lines=[("PAUSED", GOLD), ("NO END DATE", WARN)], size=150)
slam("And more than 11", PX("papers"), title="DECEMBER 16, 2026", d=[0.3], items=[
    dict(outlet="Forbes", date="Dec 16, 2026", head="11 Million Student Loan Borrowers In Danger As Education Department Hedges On Wage Garnishment", y=420, w=1450, hl=["11 Million"])])
sc("So in this video,", "title", PX("magnify"), lines=[("HOW IT WORKS", INK), ("HOW MUCH THEY CAN TAKE", GOLD), ("WHAT YOU CAN DO", INK)], size=110)

# ---------- 1: the rule ----------
sc("Here's the rule. If", "reason", PX("treasury"), n=1, title="THE RULE")
sc("the Treasury can take", "title", PX("treasury_sign"), kicker="TREASURY OFFSET PROGRAM", lines=[("TAX REFUNDS", INK), ("+ SOCIAL SECURITY", WARN)], size=130)
sc("They can take up", "note", PX("sscard"), kicker="THE LIMITS", big="15% MAX", lines=["…but they must leave you at least", "$750 a month"], src="CFPB · Treasury Offset Program", bcol=WARN)
_a = tw("Let's do the math.")
sc("Let's do the math.", "calc", PX("calc"), title="EXAMPLE 1 · ILLUSTRATION", rows=[("Monthly check", "$1,600", INK2, rel("Say your check", _a)), ("15% taken", "−$240", RED2, rel("15% is $240.", _a)), ("You keep", "$1,360", GRN2, rel("You'd still have", _a))], band="THEY TAKE THE FULL $240 · EVERY MONTH", db=rel("So they can take", _a), src="Rule: 15% max, $750 a month protected")
_b = tw("Now say your check")
sc("Now say your check", "calc", PX("calc"), title="EXAMPLE 2 · ILLUSTRATION", rows=[("Monthly check", "$850", INK2, 0.3), ("15% would be", "$127", GRY, rel("15% would be", _b)), ("Max they can take", "−$100", RED2, rel("So they can only", _b)), ("You keep", "$750", GRN2, rel("everything above $750.", _b))], src="Rule: 15% max, $750 a month protected")
_f = tw("And here's the part")
sc("And here's the part", "title", PX("worried"), kicker="THE PART THAT MAKES PEOPLE ANGRY", lines=[("$750 FLOOR", INK), ("SET IN 1996", WARN)], size=140)
sc("It has never been", "title", PX("worried"), lines=[("NEVER RAISED.", WARN), ("NOT ONCE.", INK)], size=150)
_g = tw("The Consumer Financial Protection")
sc("The Consumer Financial Protection", "twobar", PX("wallet"), title="PROTECTED AMOUNT PER MONTH", bars=[("TODAY\n(SET IN 1996)", 750, "$750", RED2, 0.2), ("IF IT HAD KEPT\nUP WITH PRICES", 1450, "$1,450", (150, 152, 160), 1.0)], band="$400 BELOW THE POVERTY LINE FOR ONE PERSON", db=rel("Today, $750 is", _g), src="CFPB, Jan 2025")
sc("Is this happening to", "title", PX("laptop"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("STUDENT LOANS", INK), ("IN RETIREMENT?", GOLD), ("YES OR NO", WARN)], size=120)

# ---------- 2: who ----------
sc("Now, how many people", "reason", PX("corridor"), n=2, title="WHO'S AT RISK")
sc("According to the CFPB,", "bignum", PX("shocked2"), kicker="BORROWERS 62+ IN DEFAULT · EARLY 2023", val=761000, fmt="{:,.0f}", unit="", cd=0.9, sub="", src="CFPB, Jan 2025")
SFX_T += [tw("and it estimates about")]
sc("and it estimates about", "bignum", PX("sscard"), kicker="OF THEM LIKELY GET SOCIAL SECURITY (CFPB ESTIMATE)", val=452000, fmt="~{:,.0f}", unit="", cd=0.9, src="CFPB, Jan 2025", hit=True)
_h = tw("Back in 2001, about")
sc("Back in 2001, about", "twobar", PX("check"), title="SOCIAL SECURITY RECIPIENTS WITH CHECKS REDUCED", bars=[("2001", 6200, "6,200", (150, 152, 160), 0.2), ("2019", 192300, "192,300", RED2, rel("By 2019, it", _h))], band="MORE THAN 30× AS MANY", db=rel("That's more than", _h), src="CFPB, Jan 2025")
SFX_T += [tw("The CFPB found that")]
sc("And where did the", "bignum", PX("money"), kicker="OF THE MONEY WENT TO INTEREST AND FEES", val=3, fmt="~{:.0f}", unit=" IN 4 DOLLARS", cd=0.6, sub="Not to paying down the loan", src="CFPB, Jan 2025")
sc("The Treasury charged up", "note", PX("treasury"), kicker="TREASURY FEE PER OFFSET (2016–2019)", big="UP TO $15", lines=["Taken every single time"], src="CFPB, Jan 2025", bcol=WARN)
sc("and half of the", "title", PX("steth"), kicker="CFPB", lines=[("HALF SKIPPED", INK), ("A DOCTOR'S VISIT", WARN)], size=130)

# ---------- 3: why paused / both sides ----------
sc("So why isn't it", "reason", PX("capitol"), n=3, title="WHY IT'S PAUSED")
_t = tw("During the pandemic, collections")
sc("During the pandemic, collections", "timeline", PX("papers"), title="STUDENT LOAN COLLECTIONS", items=[("2020", "Pandemic: collections stopped", 0.2, False), ("2025", "Collections restart", rel("They restarted in", _t), True), ("2025", "Social Security offsets paused", rel("A few weeks later,", _t), False), ("JAN 16, 2026", "Delayed again · no restart date", rel("Then, on January", _t), True)], src="Education Dept. · The Money Overview, Nov 2026")
sc("But on December 16,", "bignum", PX("papers"), kicker="FEDERAL BORROWERS IN DEFAULT OR LATE-STAGE DELINQUENCY", val=11, fmt="{:.0f}", unit=" MILLION+", cd=0.7, sub="Officials say they intend to resume collections", src="Forbes, Dec 16, 2026")
sc("When Congress asked for", "note", PX("capitol"), kicker="UNDER SECRETARY NICHOLAS KENT · TO CONGRESS", big="NO TIMELINE", lines=["\"Those conversations are ongoing and deliberative,", "so I'm not able to provide you that information today.\""], src="Forbes, Dec 16, 2026", bcol=WARN)
sc("So, the big question", "title", PX("sscard"), lines=[("WHEN DOES IT RESTART?", INK), ("SOCIAL SECURITY INCLUDED?", WARN)], size=110)
sc("Now, here's the honest", "title", PX("gavel"), lines=[("BOTH SIDES", GOLD)], size=170)
sc("Supporters of collections say", "note", PX("treasury"), kicker="SUPPORTERS OF COLLECTIONS", big="TAXPAYER MONEY", lines=["Borrowers agreed to repay", "If nobody collects, everyone else pays"], bcol=GRN2)
sc("And Kent also told", "note", PX("capitol"), kicker="UNDER SECRETARY KENT · TO CONGRESS", big="\"NOT TO TAKE\"", lines=["\"The goal of the administration is not to take", "tax returns or wages from borrowers.\""], src="Forbes, Dec 16, 2026", bcol=GRN2)
sc("Critics say a protection", "note", PX("worried2"), kicker="CRITICS", big="1996 ≠ 2026", lines=["Most money goes to interest and fees", "Many hit are older, low-income or disabled"], src="CFPB, Jan 2025", bcol=WARN)
slam("In August, a bill", PX("capitol"), title="AUGUST 2026", d=[0.3], items=[
    dict(outlet="24/7 Wall St.", date="Aug 19, 2026", head="450,000 Seniors Are at Risk of Losing Their Social Security to Old Student Loans. Proposed Bill Would Make Sure It Never Happens", y=420, w=1450, hl=["Losing Their Social Security"])])
sc("As of this fall,", "title", PX("capitol"), kicker="STOP SOCIAL SECURITY GARNISHMENT ACT", lines=[("NO COMMITTEE ACTION", WARN), ("SCHEDULED", INK)], size=120)

# ---------- what you can do ----------
sc("So what can you", "title", PX("laptop"), kicker="NOT LEGAL OR FINANCIAL ADVICE", lines=[("WHAT YOU CAN DO", GOLD)], size=150)
sc("One, find out where", "title", PX("laptop"), kicker="1", lines=[("LOG IN AT", INK), ("STUDENTAID.GOV", GOLD), ("ANY LOAN IN DEFAULT?", INK)], size=110)
sc("Two, if they are,", "title", PX("papers"), kicker="2 · CALL YOUR LOAN SERVICER", lines=[("REHABILITATION", INK), ("OR CONSOLIDATION", GOLD)], size=120)
sc("Ask what each option", "title", PX("calc"), lines=[("ASK WHAT IT COSTS YOU", INK), ("FORGIVENESS CREDIT?", WARN)], size=120)
sc("Three, if you get", "title", PX("steth"), kicker="3", lines=[("ON SS DISABILITY?", INK), ("ASK ABOUT A DISCHARGE", GOLD)], size=120)
sc("And four, watch for", "title", PX("hands"), kicker="4", lines=[("WATCH FOR SCAMS", WARN)], size=150)
sc("Real collectors won't ask", "title", PX("hands"), kicker="SCAM ALERT", lines=[("NO GIFT CARDS", WARN), ("NEVER PAY FOR HELP", INK)], size=130)
sc("So here's my question", "title", PX("sscard"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("SOCIAL SECURITY FOR", INK), ("STUDENT LOANS?", GOLD), ("YES OR NO", WARN)], size=120)

import json as _json; _json.dump(SFX_T, open(os.path.join(ROOT, "sfx_times.json"), "w"))
OUTRO = 8.0
sc("", "outro", PX("treasury")); S[-1]["t0"] = AUDIO_END + 0.3
