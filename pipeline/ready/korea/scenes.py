# Money Under Fire — "South Korea's President Says Buy. His Market Just Crashed 44%." (Mon 2026-12-14, ~5:10)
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
    "twobar": "9,114 5,064 44% june 22nd record 6 times earnings 3.7% 2.4% msci korea emerging markets",
    "drops": "dow s&p 500 nasdaq nvidia 3.1% 2.9 3 5.5% 3% 5.5",
    "donut": "35% technology 53% ai-related bloomberg 9 of the top 10 holdings",
    "scale": "supporters critics cheap",
    "reason": "1 2 3 one two three",
}
exec(open(os.path.join(ROOT, "capskip.py")).read())
PX = lambda n: f"pxs:{n}"
def tw(p):
    c = _cursor[0]; v = at(p); _cursor[0] = c; return v
def rel(p, base): return tw(p) - base

# ---------- cold open ----------
slam("The president of South", PX("kflag"), title="CNBC · DECEMBER 13, 2026", d=[0.2, 3.6], items=[
    dict(outlet="CNBC", date="Dec 13, 2026", head="South Korea's president tells CNBC now may be the 'cheapest time' to buy the country's stocks", y=330, w=1450, hl=["'cheapest time' to buy"]),
    dict(outlet="SBS News", date="Dec 2026", head="President Lee: \"Our Stock Market Is Still Undervalued... It Is Now in a Correction Phase\"", y=680, w=1450, hl=["Still Undervalued"])])
SFX_T += [tw("What that quote doesn't"), tw("The Dow fell 3%")]
sc("What that quote doesn't", "bignum", PX("yeouido"), kicker="KOSPI vs. ITS JUNE RECORD", val=44, fmt="−{:.0f}", unit="%", cd=0.9, sub="Record: June 22, 2026 · less than 6 months ago", src="Seoul Economic Daily, Dec 14, 2026", hit=True)
sc("And in the days", "title", PX("wallst"), kicker="MEANWHILE ON WALL STREET", lines=[("ITS OWN SCARE", WARN)], size=150)
sc("The Dow fell 3%", "drops", PX("nyse"), items=[("DOW", 3.13, 0.1), ("NVIDIA", 5.5, rel("Nvidia fell 5.5.", tw("The Dow fell 3%")))], db=99)
sc("If you have a", "title", PX("couple"), kicker="401(k) · IRA · INDEX FUND", lines=[("THIS IS NOT ABOUT KOREA", INK), ("IT'S ABOUT YOU", GOLD)], size=120)
sc("Let me show you", "title", PX("seoul"), lines=[("STEP BY STEP", INK), ("REAL NUMBERS", GOLD)], size=150)

# ---------- the rise ----------
sc("First, the rise.", "reason", PX("wafer"), n=1, title="THE RISE")
sc("Artificial intelligence needs memory", "title", PX("wafer2"), kicker="AI NEEDS MEMORY CHIPS", lines=[("SAMSUNG ELECTRONICS", INK), ("SK HYNIX", GOLD)], size=120)
_r = tw("On June 22nd, the")
sc("On June 22nd, the", "bignum", PX("seoul"), kicker="KOSPI RECORD CLOSE · JUNE 22, 2026", val=9114, fmt="{:,.0f}", unit="", cd=1.0, sub="+116% since January", src="Seoul Economic Daily")
slam("It was the best", PX("krx"), title="JULY 2026", d=[0.2], items=[
    dict(outlet="CNBC", date="Jul 9, 2026", head="Why the world's best-performing stock market this year fell into bear territory", y=400, w=1450, hl=["world's best-performing stock market"])])
sc("Ordinary Koreans piled in.", "title", PX("seoul"), kicker="MANY BORROWED TO BUY", lines=[("MARGIN DEBT:", INK), ("RECORD IN JUNE", WARN)], size=130)

# ---------- the crash ----------
sc("Then, it broke.", "reason", PX("krx"), n=2, title="THE CRASH")
sc("In a matter of", "bignum", PX("krx"), kicker="MARKET VALUE LOST IN WEEKS (ESTIMATE)", val=2, fmt="${:.0f}", unit=" TRILLION+", cd=0.8, sub="Summer 2026", src="Future of Korea · Khaleej Times")
sc("Trading was halted again", "bignum", PX("krx"), kicker="MARKET-WIDE CIRCUIT BREAKERS IN 2026", val=7, fmt="{:.0f}", unit="", cd=0.6, sub="Trading halted again and again", src="Future of Korea")
_m = tw("Around 1.2 million Korean")
sc("And here's the part", "title", PX("yeouido"), lines=[("IF YOU INVEST WITH", INK), ("BORROWED MONEY…", WARN)], size=130)
sc("Around 1.2 million Korean", "bignum", PX("yeouido"), kicker="KOREAN RETAIL ACCOUNTS WITH MARGIN CALLS", val=1.2, fmt="{:.1f}", unit=" MILLION", cd=0.8, sub="Pay up now, or the broker sells for you", src="Future of Korea", hit=True)
_k = tw("Last Friday, the index")
sc("Last Friday, the index", "twobar", PX("seoul"), title="KOSPI CLOSE", bars=[("JUNE 22\nRECORD", 9114, "9,114", (150, 152, 160), 0.2), ("DEC 11\nLAST FRIDAY", 5064, "5,064", RED2, 1.0)], band="−44% FROM THE RECORD", db=rel("44% below that", _k), src="Seoul Economic Daily · Korea Times")
sc("So what went wrong?", "title", PX("wafer"), kicker="WHAT WENT WRONG?", lines=[("CONCENTRATION", WARN)], size=170)
sc("The Korean market had", "title", PX("wafer2"), lines=[("A GIANT BET ON", INK), ("TWO CHIP COMPANIES", GOLD)], size=120)
sc("Now hold that thought,", "title", PX("wallst"), kicker="HOLD THAT THOUGHT", lines=[("AMERICA LOOKS", INK), ("MORE LIKE THIS", WARN), ("THAN YOU THINK", INK)], size=110)

# ---------- wall street ----------
sc("Last Thursday, December 10th,", "reason", PX("nyse"), n=3, title="WALL STREET")
_u = tw("The Dow fell 3.1%.")
sc("The Dow fell 3.1%.", "drops", PX("nyse"), items=[("DOW", 3.13, 0.1), ("S&P 500", 2.91, rel("The S&P 500 fell", _u)), ("NASDAQ", 3.03, rel("The NASDAQ fell", _u)), ("NVIDIA", 5.5, rel("Nvidia dropped 5.5%.", _u))],
   band="ALL 11 S&P 500 SECTORS DOWN", db=rel("All 11 sectors", _u))
sc("According to the Wall", "note", PX("wallst"), kicker="WALL STREET JOURNAL", big="BIGGEST DOW DROP", lines=["on an inflation-report day", "since September 2022"], src="WSJ via Korea JoongAng Daily", bcol=WARN)
sc("Part of the reason?", "title", PX("wafer"), kicker="PART OF THE REASON", lines=[("AI MONEY", INK), ("RUNNING SHORT?", WARN)], size=150)
sc("The next morning, Korea", "bignum", PX("krx"), kicker="KOSPI · FRIDAY, DECEMBER 11", val=5.4, fmt="−{:.1f}", unit="%", cd=0.7, sub="Samsung −5.9% · SK hynix −8.1%", src="Korea Times, Dec 11, 2026", hit=True)
_s = tw("As of December 3rd,")
sc("Here's the number every", "title", PX("couple"), lines=[("THE NUMBER EVERY", INK), ("RETIREE SHOULD KNOW", GOLD)], size=120)
sc("As of December 3rd,", "donut", PX("wallst"), title="S&P 500 IN TECHNOLOGY STOCKS · DEC 3, 2026", pct=35, lines=[("9 of the top 10 holdings: tech", rel("9 of the top", _s)), ("AI-related: ~53% (Bloomberg, June)", rel("And a Bloomberg estimate", _s))], src="The Motley Fool, Dec 9, 2026 · Bloomberg estimate")
sc("So if you own", "title", PX("couple"), kicker="YOUR S&P 500 INDEX FUND", lines=[("A BIG BET ON", INK), ("THE SAME AI STORY", WARN)], size=120)

# ---------- rates ----------
sc("And there's a second", "title", PX("eccles"), kicker="SECOND PROBLEM", lines=[("INTEREST RATES", WARN)], size=160)
sc("On December 9th, the", "note", PX("eccles"), kicker="FEDERAL RESERVE · DECEMBER 9, 2026", big="4.00–4.25%", lines=["+0.25 point · 2nd hike this year", "17 of 18 top officials: at least +0.5 more in 2027"], src="Axios, Dec 9, 2026", bcol=WARN)
_f = tw("The Fed now expects")
sc("The Fed now expects", "twobar", PX("eccles"), title="FED'S INFLATION EXPECTATION FOR 2026", bars=[("A YEAR AGO", 2.4, "2.4%", (150, 152, 160), 0.2), ("NOW", 3.7, "3.7%", RED2, rel("A year ago,", _f) - 1.2)], src="Axios / Fed projections, Dec 9, 2026")
sc("Higher rates usually put", "title", PX("wallst"), lines=[("HIGHER RATES", INK), ("PRESSURE ON AI STOCKS", WARN)], size=120)

# ---------- the other side ----------
sc("So is the president", "title", PX("kflag"), kicker="IS HE RIGHT?", lines=[("\"CHEAPEST TIME", INK), ("TO BUY\"?", GOLD)], size=140)
_p = tw("At the end of")
sc("Here's the other side,", "twobar", PX("seoul"), title="PRICE / EARNINGS · NOV 30, 2026", bars=[("MSCI\nKOREA", 6.14, "6.1×", RED2, rel("At the end of", tw("Here's the other side,"))), ("MSCI EMERGING\nMARKETS", 12.05, "12.1×", (150, 152, 160), rel("roughly half the", tw("Here's the other side,")))], src="Aju Press, Dec 14, 2026")
sc("And Korea is expanding", "note", PX("kflag"), kicker="MARKET STABILIZATION FUND", big="BEING EXPANDED", lines=["First set up in 2020"], src="Seoul Economic Daily · Aju Press", bcol=GRN2)
sc("But a cheap market", "title", PX("yeouido"), lines=[("CHEAP CAN GET", INK), ("CHEAPER", WARN)], size=170)
_l = tw("Three lessons for your")
sc("Three lessons for your", "check", PX("couple"), title="3 LESSONS FOR YOUR RETIREMENT MONEY", items=[("Know what you really own (top 10)", rel("Know what you", _l)), ("Borrowed money turns a crash into a disaster", rel("Borrowed money turns", _l)), ("Money you need soon can't wait out −44%", rel("If you need", _l))], src="General education, not advice")
sc("None of this is", "title", PX("seoul"), kicker="NOT INVESTMENT ADVICE", lines=[("A CRASH FAR AWAY →", INK), ("YOUR STATEMENT", GOLD)], size=120)
sc("Now I want to", "title", PX("couple"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("CHECKED YOUR 401(k)", INK), ("SINCE THURSDAY?", GOLD)], size=120)
sc("And if you want", "title", PX("couple"), kicker="SOCIAL SECURITY · JANUARY 2027", lines=[("WATCH NEXT →", GOLD)], size=150)

import json as _json; _json.dump(SFX_T, open(os.path.join(ROOT, "sfx_times.json"), "w"))
OUTRO = 8.0
sc("", "outro", PX("seoul")); S[-1]["t0"] = AUDIO_END + 0.3
