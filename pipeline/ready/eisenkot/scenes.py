# Money Under Fire — "Israel's New Leader: What It Means for Your Wallet" (Fri 2026-12-11, ~6.7 min)
exec(open(os.path.join(ROOT, "common_kinds.py")).read())
exec(open(os.path.join(ROOT, "ckinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds2.py")).read())
exec(open(os.path.join(ROOT, "mkinds.py")).read())
exec(open(os.path.join(ROOT, "skinds.py")).read())
exec(open(os.path.join(ROOT, "jkinds.py")).read())
exec(open(os.path.join(ROOT, "ekinds.py")).read())
KTEXT = {
    "reason": "reason one two three 1 2 3 gas your social security raise tax dollars",
    "timeline": "1960 1978 2015 2019 2023 2024 2025 born drafted golani chief of staff war cabinet son gal killed gaza left yashar party",
    "vote": "58 50 12 abstained majority 61 120",
    "brent": "brent crude $78 $118 $89 march 2nd",
    "pump": "$4.50 $3.50 may december national average",
    "cola2": "2.6 2.8% 3.6 3.6% forecast",
    "scale": "dahiya doctrine supporters critics deterrence collective punishment white house coalition",
    "aid": "$38 billion 2019 2028 $3.3 billion half a billion missile defense $11 per person per year 2016",
}
exec(open(os.path.join(ROOT, "capskip.py")).read())
PX = lambda n: f"pxs:{n}"
def tw(p):
    c = _cursor[0]; v = at(p); _cursor[0] = c; return v
def rel(p, base): return tw(p) - base

# ---------- cold open: tension, no explanation ----------
slam("On Thursday night, Benjamin", PX("plenum2"), title="THURSDAY, DECEMBER 10", d=[0.15, rel("By the next morning,", tw("On Thursday night, Benjamin"))], items=[
    dict(outlet="AP (via OPB)", date="Dec 10, 2026", head="Gadi Eisenkot wins vote to become Israel's prime minister, unseating Benjamin Netanyahu", y=330, w=1450, hl=["unseating Benjamin Netanyahu"]),
    dict(outlet="CNBC / Reuters", date="Dec 11, 2026", head="Oil falls after U.S. House vote to curb Iran war, Netanyahu ouster", y=690, w=1450, hl=["Oil falls"])])
SFX_T += [tw("He buried his own"), tw("And he won the")]
sc("The man who replaced", "title", PX("golani"), kicker="THE MAN WHO REPLACED HIM", lines=[("ISRAEL'S FORMER", INK), ("TOP GENERAL", GOLD)], size=140)
sc("He buried his own", "title", PX("flag"), lines=[("LOST HIS SON", INK), ("IN GAZA", WARN)], size=170)
sc("And he won the", "bignum", PX("plenum5"), kicker="HIS MARGIN IN PARLIAMENT", val=8, fmt="{:.0f}", unit=" VOTES", cd=0.8, sub="58 for · 50 against", src="Times of Israel · AP, Dec 10, 2026", hit=True)
slam("Five weeks earlier, President", PX("capitol"), title="NOVEMBER 3, 2026", d=[0.2], items=[
    dict(outlet="The War Zone (TWZ)", date="Nov 3, 2026", head="What Trump's Drastic Reduction Of U.S. Military Aid To Israel Could Mean", y=420, w=1450, hl=["Drastic Reduction"])],
    band="≈ $4 BILLION A YEAR · \"WE'RE STOPPING\"", db=rel("would stop.", tw("Five weeks earlier, President")) - 0.6)
_w = tw("What happens next could")
sc("So here's what nobody", "title", PX("tanker"), lines=[("WHAT NOBODY", INK), ("IS EXPLAINING", GOLD)], size=150)
sc("What happens next could", "check", PX("refinery"), title="WHAT THIS CAN CHANGE FOR YOU", items=[("What you pay at the pump", rel("what you pay", _w)), ("Your next Social Security raise", rel("the size of", _w)), ("Where your tax dollars go", rel("and where billions", _w))], src="Sources in the description")

# ---------- who is he ----------
sc("First, who is he?", "title", PX("flag"), kicker="ISRAEL'S NEW LEADER", lines=[("GADI EISENKOT", GOLD)], size=150)
sc("And one quick correction", "title", PX("menorah"), kicker="QUICK CORRECTION", lines=[("NOT THE NEW PRESIDENT", WARN)], size=120)
sc("The president is mostly", "note", PX("plenum4"), kicker="PRESIDENT vs PRIME MINISTER", big="PRIME MINISTER", lines=["Runs the government", "The president's role is mostly ceremonial"], src="Israel's system of government", bcol=GRN2)
_b = tw("He was born in")
sc("He was born in", "timeline", PX("golani"), title="GADI EISENKOT · PART 1", items=[("1960", "Born in Tiberias · Moroccan immigrant parents", 0.2, False), ("1978", "Drafted · Golani infantry brigade", rel("At 18, he", _b), False), ("2015–19", "Chief of staff: Israel's top general", rel("Almost 40 years", _b), True)], src="Wikipedia: Gadi Eisenkot")
_d = tw("His name is also")
sc("His name is also", "scale", PX("flag_tangle"), L=("SUPPORTERS", "\"deterrence\""), R=("CRITICS", "\"collective punishment\""), band="THE DAHIYA DOCTRINE", src="Wikipedia: Dahiya doctrine")
sc("Either way, this is", "title", PX("golani"), lines=[("NOT KNOWN FOR", INK), ("BEING SOFT", WARN)], size=150)
_c = tw("Then came October 7th,")
sc("Then came October 7th,", "timeline", PX("flag"), title="GADI EISENKOT · PART 2", items=[("OCT 2023", "Joins Netanyahu's war cabinet", rel("Eisenkot joined Netanyahu's", _c), False), ("DEC 2023", "Son Gal, 25, killed in Gaza", rel("Two months later,", _c), True),
   ("JUN 2024", "Walks out, accuses Netanyahu of politics", rel("In June 2024,", _c), False), ("SEP 2025", "Starts his own party: Yashar", rel("In September 2025,", _c), False)], src="Wikipedia · AP")

# ---------- how he got the job ----------
sc("Now, how did he", "title", PX("plenum2"), lines=[("HOW DID HE", INK), ("GET THE JOB?", GOLD)], size=150)
sc("Israel held an election", "note", PX("plenum4"), kicker="ELECTION · OCTOBER 27, 2026", big="NO MAJORITY", lines=["120 seats · 61 needed to govern", "Early November: Eisenkot asked to form a government"], src="AP · Wikipedia", bcol=WARN)
_v = tw("On Thursday, December 10th,")
sc("On Thursday, December 10th,", "vote", PX("plenum5"), band="ISRAEL'S 15TH PRIME MINISTER", db=rel("Eisenkot became Israel's", _v))
sc("But here's the part", "title", PX("plenum2"), kicker="THE PART THAT MATTERS", lines=[("A MINORITY", INK), ("GOVERNMENT", WARN)], size=150)
_s = tw("It survives because an")
sc("It survives because an", "check", PX("plenum4"), title="WHAT KEEPS IT ALIVE", items=[("Arab-led party backs it from outside", 0.4), ("Last-minute deal with ultra-Orthodox party", rel("and because of", _s))], src="Times of Israel · AP, Dec 10, 2026")
sc("Netanyahu called it, quote,", "note", PX("flag_tangle"), kicker="NETANYAHU ON THE NEW GOVERNMENT", big="\"EVIL, LEFTIST AND DANGEROUS\"", lines=["Promised to bring it down"], src="AP, Dec 10, 2026", bcol=WARN)
sc("President Trump said, quote,", "note", PX("capitol"), kicker="PRESIDENT TRUMP ON EISENKOT", big="\"I THINK HE'LL BE EXCELLENT\"", lines=[], src="AP, Dec 10, 2026", bcol=GRN2)
sc("So you have a", "scale", PX("knesset"), L=("THE WHITE HOUSE", "warm words"), R=("THE COALITION", "could fall any day"), band="NEW LEADER · FRAGILE GOVERNMENT", src="AP · Times of Israel")

# ---------- why you care ----------
sc("So why should someone", "title", PX("refinery"), kicker="OHIO? FLORIDA?", lines=[("3 REASONS", GOLD), ("ALL IN YOUR WALLET", INK)], size=140)
sc("Reason one, gas.", "reason", PX("tanker"), n=1, title="GAS")
sc("Since late February, the", "note", PX("hormuz"), kicker="SINCE LATE FEBRUARY 2026", big="U.S. + ISRAEL vs IRAN", lines=["An on-and-off war", "A spring ceasefire later broke down"], src="Wikipedia: 2026 Iran war fuel crisis", bcol=WARN)
sc("The Strait of Hormuz,", "title", PX("hormuz_night"), kicker="STRAIT OF HORMUZ (NASA PHOTO)", lines=[("≈ 1/5 OF THE WORLD'S OIL", INK), ("LARGELY SHUT DOWN", WARN)], size=110)
_o = tw("Brent Crude went from")
sc("Brent Crude went from", "brent", PX("refinery"), d=[0.3, rel("to around $118", _o), 999])
_g = tw("Gas in the United")
sc("Gas in the United", "pump", PX("refinery"), d2=rel("By the start of", _g), db=rel("had fallen below", _g))
_t = tw("Then, on the morning")
sc("Then, on the morning", "brent", PX("tanker"), d=[0.0, 0.0, 0.6])
sc("Reuters reported he may", "note", PX("hormuz"), kicker="REUTERS, DEC 11, 2026", big="MAY STEP BACK", lines=["from Netanyahu's frequent calls", "to renew strikes on Iran"], src="Reuters", bcol=GRN2)
sc("The same week, the", "note", PX("capitol"), kicker="U.S. HOUSE · NARROW VOTE", big="STOP THE IRAN WAR", lines=["unless Congress authorizes it"], src="Reuters, Dec 11, 2026", bcol=INK)
sc("As one market analyst", "note", PX("stocks"), kicker="MARKET ANALYST TO REUTERS", big="\"THE POSSIBILITY OF PEACE, NOT PEACE ITSELF\"", lines=[], src="Reuters, Dec 11, 2026", bcol=WARN)
sc("Nothing yet guarantees that", "title", PX("hormuz_night"), lines=[("IF THIS GOVERNMENT FALLS…", INK), ("THAT HOPE CAN DISAPPEAR", WARN)], size=110)

sc("Reason two, your social", "reason", PX("sscard"), n=2, title="YOUR SOCIAL SECURITY RAISE")
_r = tw("Before the war, forecasts")
sc("Before the war, forecasts", "cola2", PX("sscard"), d2=rel("It came in", _r), band="WHY? WAR-DRIVEN ENERGY PRICES", db=rel("Because the raise", _r))
sc("So here's the uncomfortable", "title", PX("wallet"), kicker="THE UNCOMFORTABLE TRUTH", lines=[("A BIGGER RAISE", GOLD), ("BECAUSE EVERYTHING", INK), ("GOT MORE EXPENSIVE", WARN)], size=110)
sc("And if oil keeps", "note", PX("refinery"), kicker="IF OIL KEEPS FALLING", big="CHEAPER GAS", lines=["but likely a smaller next raise", "The COLA follows inflation"], src="SSA: COLA is based on CPI-W", bcol=GRN2)

sc("Reason three, your tax", "reason", PX("capitol"), n=3, title="YOUR TAX DOLLARS")
_a = tw("In 2016, the U.S.")
sc("In 2016, the U.S.", "aid", PX("flag_oldcity"), d3=rel("Spread across every", _a))
slam("On November 3rd, President", PX("capitol"), title="FOX & FRIENDS · NOVEMBER 3, 2026", d=[0.2], items=[
    dict(outlet="The War Zone (TWZ)", date="Nov 3, 2026", head="What Trump's Drastic Reduction Of U.S. Military Aid To Israel Could Mean", y=380, w=1450, hl=["Drastic Reduction"])],
    band="\"WE MADE A DEAL MONTHS AGO THAT WE'RE STOPPING\"", db=1.6)
_n = tw("But it's not that")
sc("But it's not that", "check", PX("dome"), title="IT'S NOT THAT SIMPLE", items=[("The agreement isn't legally binding", rel("The agreement isn't", _n)), ("Congress decides every year", rel("Congress decides every", _n)),
   ("New deal talks since June: \"based on trade\"", rel("Talks on a new", _n)), ("Israel also wants to phase out aid", rel("Israel's own government", _n))], src="TWZ · U.S.-Israel MOU talks (Huckabee, June 2026)")
sc("Here's the part most", "title", PX("hundreds"), kicker="THE PART MOST PEOPLE MISS", lines=[("MOST OF THE MONEY BUYS", INK), ("AMERICAN-MADE WEAPONS", GOLD)], size=100)
sc("So the plan being", "note", PX("hundreds"), kicker="THE PLAN BEING DISCUSSED", big="ISRAEL PAYS MORE ITSELF", lines=["Not: the weapons sales stop"], src="TWZ · U.S. ambassador Huckabee", bcol=INK)
sc("Supporters of the aid", "scale", PX("flag_oldcity"), L=("SUPPORTERS", "protects an ally · U.S. jobs"), R=("CRITICS", "U.S. tax money, foreign military"), band="BOTH SIDES HAVE A POINT", src="")
sc("And so far, Eisenkot", "note", PX("knesset"), kicker="EISENKOT ON U.S. AID", big="NO NUMBER YET", lines=["\"Judge us by our actions\""], src="Washington Examiner via Yahoo, Dec 10, 2026", bcol=INK)

# ---------- what to watch ----------
_x = tw("So what should you")
sc("So what should you", "check", PX("tanker"), title="WHAT TO WATCH", items=[("1 · Gas prices: they react first", rel("One, gas prices.", _x)), ("2 · Does the government survive?", rel("Two, whether this", _x)), ("3 · The next aid deal + Congress", rel("Three, the next", _x))], src="")
sc("None of this is", "title", PX("flag"), kicker="NOT INVESTMENT ADVICE", lines=[("A VOTE IN JERUSALEM", INK), ("→ YOUR WALLET", GOLD)], size=120)
sc("Now I want to", "title", PX("plenum2"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("KEEP SENDING", INK), ("MILITARY AID?", GOLD), ("YES OR NO", WARN)], size=120)
sc("And if you want", "title", PX("sscard"), kicker="YOUR JANUARY CHECK", lines=[("+3.6%: THE FULL BREAKDOWN", GOLD), ("WATCH NEXT →", INK)], size=100)

import json as _json; _json.dump(SFX_T, open(os.path.join(ROOT, "sfx_times.json"), "w"))
OUTRO = 8.0
sc("", "outro", PX("money")); S[-1]["t0"] = AUDIO_END + 0.3
