# Money Under Fire — "11 Million Locked Out of Their 401(k) + Crypto/Private Equity Rule" (Wed 2026-12-16, ~7:05)
exec(open(os.path.join(ROOT, "common_kinds.py")).read())
exec(open(os.path.join(ROOT, "ckinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds2.py")).read())
exec(open(os.path.join(ROOT, "mkinds.py")).read())
exec(open(os.path.join(ROOT, "skinds.py")).read())
exec(open(os.path.join(ROOT, "jkinds.py")).read())
exec(open(os.path.join(ROOT, "ekinds.py")).read())
exec(open(os.path.join(ROOT, "krkinds.py")).read())
KTEXT = {
    "twobar": "bitcoin $126,080 $41,541 record october 2025 two-thirds",
    "donut": "nearly 70% vanguard professionally managed target-date",
    "check": "check balance transactions contact two-factor password scammers fact sheet hr old employer",
    "timeline": "december 2nd 3rd 14th 12 days",
}
exec(open(os.path.join(ROOT, "capskip.py")).read())
PX = lambda n: f"pxs:{n}"
def tw(p):
    c = _cursor[0]; v = at(p); _cursor[0] = c; return v
def rel(p, base): return tw(p) - base

# ---------- cold open ----------
sc("Imagine needing your retirement", "title", PX("worried"), kicker="THIS WEEK", lines=[("YOU NEED YOUR", INK), ("RETIREMENT MONEY", GOLD)], size=130)
sc("a required withdrawal before", "title", PX("dec31"), kicker="REQUIRED WITHDRAWAL", lines=[("DUE BY DECEMBER 31", GOLD)], size=130)
sc("You log in, and", "title", PX("laptop"), lines=[("YOU LOG IN…", INK), ("THE WEBSITE IS GONE", WARN)], size=130)
SFX_T += [tw("For up to 11.3"), tw("For 12 days this")]
sc("For up to 11.3", "bignum", PX("principal1"), kicker="UP TO · PEOPLE IN PRINCIPAL'S 401(k) PLANS", val=11.3, fmt="{:.1f}", unit=" MILLION", cd=0.8, sub="Locked out of their accounts in December", src="Kiplinger, citing Principal's annual report", hit=True)
sc("For 12 days this", "bignum", PX("servers"), kicker="NO ACCESS TO THEIR 401(k)", val=12, fmt="{:.0f}", unit=" DAYS", cd=0.7, sub="Couldn't see it · couldn't move it · couldn't take money out", src="Fortune · Kiplinger, Dec 2026", hit=True)
slam("And while they were", PX("papers"), title="DECEMBER 8, 2026", d=[0.3, 1.6], items=[
    dict(outlet="The Block", date="Dec 8, 2026", head="Department of Labor clears regulatory path for crypto in 401(k)s despite volatility concerns", y=330, w=1450, hl=["crypto in 401(k)s"]),
    dict(outlet="SHRM", date="Dec 8, 2026", head="DOL Issues Final Rule on 401(k) Alternative Assets", y=680, w=1450, hl=["Alternative Assets"])])
sc("Two things just happened", "title", PX("couple"), kicker="YOUR RETIREMENT ACCOUNT", lines=[("2 THINGS JUST HAPPENED", INK), ("NOBODY ASKED YOU", WARN)], size=120)
sc("Here's what happened, what's", "title", PX("magnify"), lines=[("WHAT HAPPENED", INK), ("WHAT'S STILL UNKNOWN", GOLD), ("BOTH SIDES", INK)], size=110)

# ---------- 1: locked out ----------
sc("It started on December", "reason", PX("principal1"), n=1, title="LOCKED OUT")
sc("Principal Financial Group, one", "note", PX("principal2"), kicker="PRINCIPAL FINANCIAL GROUP · DECEMBER 2, 2026", big="\"SUSPICIOUS ACTIVITY\"", lines=["spotted in its systems"], src="Fortune, Dec 14, 2026", bcol=WARN)
sc("The next day, it", "note", PX("servers"), kicker="DECEMBER 3, 2026", big="OFFLINE", lines=["Customer websites taken down", "\"out of an abundance of caution\""], src="Fortune, Dec 14, 2026", bcol=WARN)
sc("Principal runs about 42,000", "bignum", PX("principal1"), kicker="WORKPLACE RETIREMENT PLANS RUN BY PRINCIPAL", val=42000, fmt="{:,.0f}", unit="", cd=0.9, sub="Up to 11.3 million people in them", src="Kiplinger, citing Principal's annual report")
slam("Days passed, then a", PX("servers"), title="DECEMBER 14, 2026", d=[0.3], items=[
    dict(outlet="Fortune", date="Dec 14, 2026", head="Principal 401(k) customers can log in after 12-day outage impacts Fortune 500 companies like Amex", y=420, w=1450, hl=["12-day outage"])])
sc("American Express, Darden Restaurants,", "title", PX("wallst"), kicker="SEC FILINGS · 401(k) BLACKOUT NOTICES", lines=[("AMERICAN EXPRESS · DARDEN", INK), ("STANLEY BLACK & DECKER", INK), ("McCORMICK", INK)], size=96)
SFX_T += [tw("Principal's stock fell nearly")]
sc("Principal's stock fell nearly", "bignum", PX("stocks"), kicker="PRINCIPAL STOCK · ONE DAY · NEARLY", val=9, fmt="−{:.0f}", unit="%", cd=0.6, sub="Fell nearly 9% in a single day", src="East Idaho News · Business Insurance", hit=True)
sc("At least one class-action", "title", PX("gavel"), kicker="ERISA CLASS-ACTION LAWSUIT", lines=[("LAWSUIT FILED", INK), ("+ LABOR DEPT. INVESTIGATION", WARN)], size=110)
_d = tw("On Monday evening, December")
sc("On Monday evening, December", "timeline", PX("laptop"), title="PRINCIPAL OUTAGE · DECEMBER 2026", items=[("DEC 2", "Suspicious activity spotted", 0.2, True), ("DEC 3", "Customer websites offline", 0.6, True), ("DEC 14", "Customers can log in again", 1.0, False)], src="Fortune · Kiplinger")
sc("Principal's CEO, Deanna Strable,", "note", PX("principal2"), kicker="PRINCIPAL CEO DEANNA STRABLE · LETTER TO CUSTOMERS", big="\"SECURE\"", lines=["\"Your retirement savings are secure", "and remain invested.\""], src="Principal.com, letter from the CEO", bcol=GRN2)
sc("But here's what we", "title", PX("magnify"), kicker="STILL UNKNOWN", lines=[("WHAT WAS IT?", INK), ("RANSOMWARE?", WARN)], size=130)
sc("and it says it", "title", PX("laptop"), kicker="PRINCIPAL SAYS", lines=[("PERSONAL INFO AFFECTED?", INK), ("IT WILL CONTACT YOU", GOLD)], size=110)
sc("Is your 401(k) or", "title", PX("couple"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("WITH PRINCIPAL?", INK), ("YES OR NO", GOLD)], size=130)
sc("You might think, not", "title", PX("worried"), lines=[("NOT MY COMPANY,", INK), ("NOT MY PROBLEM?", WARN)], size=130)
sc("Your money was invested", "title", PX("stocks"), lines=[("INVESTED THE WHOLE TIME", INK), ("YOU COULDN'T TOUCH IT", WARN)], size=110)
sc("For many retirees, December", "note", PX("dec31"), kicker="REQUIRED MINIMUM DISTRIBUTION · THIS YEAR", big="DEC 31", lines=["Miss it, and the IRS can charge a penalty"], src="IRS", bcol=WARN)
sc("Kiplinger told affected savers", "title", PX("dec31"), kicker="KIPLINGER'S ADVICE TO AFFECTED SAVERS", lines=[("CONTACT PRINCIPAL NOW", INK), ("DOCUMENT EVERY ATTEMPT", GOLD)], size=110)
sc("And this is what", "note", PX("servers"), kicker="IOWA STATE PROFESSOR DOUG JACOBSON · TO FORTUNE", big="\"EVEN THE BEST\"", lines=["\"Even the best companies are going to be", "potentially facing something like this.\""], src="Fortune, Dec 14, 2026", bcol=WARN)
_l = tw("So what can you")
sc("So what can you", "check", PX("laptop"), title="4 SAFETY STEPS · NOT INVESTMENT ADVICE", items=[("Check balance, transactions, contact info", rel("One, log in", _l)), ("Turn on two-factor + account alerts", rel("Two, turn on", _l)), ("A password used nowhere else", rel("Three, use a", _l)), ("Watch for scammers", rel("And four, watch", _l))], src="Kiplinger, Dec 2026")
sc("Legitimate firms won't ask", "title", PX("laptop"), kicker="SCAM ALERT", lines=[("REAL FIRMS DON'T ASK FOR", INK), ("PASSWORD · SSN · CODES", WARN)], size=110)

# ---------- 2: the new rule ----------
sc("Now, the second story,", "reason", PX("capitol"), n=2, title="THE NEW RULE")
sc("On December 8th, the", "note", PX("papers"), kicker="U.S. LABOR DEPARTMENT · FINAL RULE · DEC 8, 2026", big="SAFE HARBOR", lines=["\"Fiduciary Duties in Selecting", "Designated Investment Alternatives\""], src="SHRM · U.S. Department of Labor", bcol=WARN)
sc("It gives employers a", "title", PX("wallst"), kicker="EASIER TO ADD TO 401(k) PLANS", lines=[("PRIVATE EQUITY · PRIVATE CREDIT", INK), ("REAL ESTATE · CRYPTO", WARN)], size=100)
sc("Employers don't have to", "note", PX("gavel"), kicker="OPTIONAL · LEGAL PROTECTION IF EMPLOYERS WEIGH", big="6 FACTORS", lines=["Performance · Fees · Liquidity", "Valuation · Benchmarks · Complexity"], src="SHRM, Dec 8, 2026", bcol=INK2)
sc("Here's the part most", "title", PX("magnify"), kicker="THE PART MOST PEOPLE MISS", lines=[("TARGET-DATE FUNDS", WARN), ("THE DEFAULT OPTION", INK)], size=130)
sc("According to Vanguard, nearly", "donut", PX("couple"), title="VANGUARD PLAN PARTICIPANTS IN A PROFESSIONALLY MANAGED OPTION", pct=70, lines=[("Nearly 70%", 1.4), ("e.g. a target-date fund", 2.2)], src="Vanguard, How America Saves 2026")
sc("So, private equity could", "title", PX("couple"), lines=[("PRIVATE EQUITY IN YOUR ACCOUNT", INK), ("WITHOUT YOU CHOOSING?", WARN)], size=100)
slam("24/7 Wall Street put", PX("papers"), title="DECEMBER 11, 2026", d=[0.3], items=[
    dict(outlet="24/7 Wall St.", date="Dec 11, 2026", head="90 Million 401(k) Savers Just Got a New Rule. Most Will Never Be Asked If They Want Private Equity", y=420, w=1450, hl=["Never Be Asked"])])
sc("The rule takes effect", "bignum", PX("dec31"), kicker="RULE TAKES EFFECT AFTER PUBLICATION (DEC 10)", val=65, fmt="{:.0f}", unit=" DAYS", cd=0.7, sub="→ mid-February 2027", src="SHRM · Federal Register")
slam("Meanwhile, in early December,", PX("bitcoin"), title="EARLY DECEMBER 2026", d=[0.3], items=[
    dict(outlet="24/7 Wall St. via Yahoo Finance", date="Dec 5, 2026", head="Bitcoin Plunges Below $42,000: How Far Below Its Realized Price Has Bitcoin Fallen in Past Crashes?", y=420, w=1450, hl=["Below $42,000"])])
_b = tw("Its record in October")
sc("Its record in October", "twobar", PX("bitcoin"), title="BITCOIN PRICE", bars=[("RECORD\nOCT 6, 2025", 126080, "$126,080", (150, 152, 160), 0.2), ("DEC 5\n2026", 41541, "$41,541", RED2, 1.2)], band="ABOUT TWO-THIRDS LOWER", db=rel("That's a drop", _b), src="24/7 Wall St. via Yahoo Finance, Dec 5, 2026")
sc("And there's the fight", "bignum", PX("papers"), kicker="PUBLIC COMMENTS ON THE PROPOSED RULE", val=47000, fmt="{:,.0f}", unit="+", cd=0.9, src="SHRM, Dec 8, 2026")
SFX_T += [tw("Bloomberg reported that nearly")]
sc("Bloomberg reported that nearly", "bignum", PX("laptop"), kicker="SUPPORTING COMMENTS THAT MAY HAVE BEEN MANUFACTURED", val=12000, fmt="~{:,.0f}", unit="", cd=0.8, sub="As reported by Bloomberg", src="Bloomberg, via Senate Banking Committee (minority), Sep 29, 2026", hit=True)
sc("One had died five", "title", PX("magnify"), kicker="REPORTED BY BLOOMBERG", lines=[("ONE \"COMMENTER\"", INK), ("HAD DIED 5 MONTHS EARLIER", WARN)], size=110)
sc("Two senators pressed the", "title", PX("capitol"), lines=[("LAWMAKERS:", INK), ("INVESTIGATE", WARN)], size=150)

# ---------- 3: both sides + what to watch ----------
sc("So, who's right? Here's", "reason", PX("nyse"), n=3, title="BOTH SIDES")
sc("Supporters, including the Labor", "note", PX("wallst"), kicker="SUPPORTERS · LABOR DEPT. · FUND INDUSTRY", big="SAME ACCESS", lines=["Pensions & the wealthy have had it for decades", "Ordinary workers deserve the same chance"], src="SHRM · U.S. Department of Labor", bcol=GRN2)
sc("The Investment Company Institute", "note", PX("wallst"), kicker="INVESTMENT COMPANY INSTITUTE · ITS OWN MODELING", big="HIGHER BALANCE", lines=["Median retirement balance with private assets", "vs. public markets alone"], src="ICI, via 24/7 Wall St. · InvestmentNews", bcol=GRN2)
sc("Critics, including the CFA", "note", PX("nyse"), kicker="CRITICS · CFA INSTITUTE · MEMBERS OF CONGRESS", big="ACCESS ≠ RESULTS", lines=["\"Access is not the same", "as better results\""], src="24/7 Wall St. · InvestmentNews", bcol=WARN)
sc("Private investments are harder", "title", PX("stocks"), kicker="CRITICS SAY", lines=[("HARDER TO VALUE", INK), ("HARDER TO SELL", INK), ("USUALLY HIGHER FEES", WARN)], size=110)
sc("Even Vestwell's CEO told", "note", PX("stocks"), kicker="VESTWELL CEO · TO INVESTMENTNEWS", big="\"THE FEES HAVE TO COME DOWN\"", lines=["Even a 401(k) industry CEO says it"], src="InvestmentNews", bcol=WARN)
sc("Crypto has also been", "title", PX("bitcoin"), lines=[("CRYPTO IN 2026:", INK), ("ESPECIALLY VOLATILE", WARN)], size=130)
sc("So, here's what to", "title", PX("couple"), kicker="NOT INVESTMENT ADVICE", lines=[("WHAT TO WATCH", GOLD)], size=150)
sc("First, if you're in", "title", PX("papers"), kicker="1", lines=[("READ YOUR FUND'S", INK), ("FACT SHEET ONCE A YEAR", GOLD)], size=110)
sc("Look for new words", "title", PX("magnify"), lines=[("\"PRIVATE MARKETS\"", WARN), ("\"ALTERNATIVES\"", WARN), ("FEES VS. LAST YEAR", INK)], size=110)
sc("Second, you can ask", "title", PX("principal2"), kicker="2 · ASK HR", lines=[("ADDING ALTERNATIVE", INK), ("ASSETS TO OUR PLAN?", GOLD)], size=110)
sc("And third, if your", "title", PX("servers"), kicker="3", lines=[("KNOW WHO HOLDS", INK), ("YOUR OLD PLAN", GOLD)], size=130)
sc("Two stories, one lesson.", "title", PX("couple"), lines=[("2 STORIES", INK), ("1 LESSON", GOLD)], size=150)
sc("It's your money and", "title", PX("laptop"), lines=[("KNOW WHO DECIDES", INK), ("ABOUT YOUR MONEY", GOLD)], size=130)
sc("So, should private equity", "title", PX("bitcoin"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("PRIVATE EQUITY & CRYPTO", INK), ("IN DEFAULT FUNDS?", GOLD), ("YES OR NO", WARN)], size=110)

import json as _json; _json.dump(SFX_T, open(os.path.join(ROOT, "sfx_times.json"), "w"))
OUTRO = 8.0
sc("", "outro", PX("principal1")); S[-1]["t0"] = AUDIO_END + 0.3
