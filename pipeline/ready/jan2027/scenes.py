# Money Under Fire — "Born in 1960 or Earlier? What Really Changes in Your January 2027 Check (One Group Gets Nothing)" (Mon 2026-12-07, ~13 min)
exec(open(os.path.join(ROOT, "common_kinds.py")).read())
exec(open(os.path.join(ROOT, "ckinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds.py")).read())
exec(open(os.path.join(ROOT, "pkinds2.py")).read())
exec(open(os.path.join(ROOT, "mkinds.py")).read())
exec(open(os.path.join(ROOT, "skinds.py")).read())
exec(open(os.path.join(ROOT, "jkinds.py")).read())
KTEXT = {
    "chap": "change number 1 2 3 4 5 6 7 8 9 one two three four five six seven eight nine the raise",
    "cal": "december 2026 january 2027 31st 31 13th 20th 27th 1st 3rd wednesday thursday birthday ssi group 1 2 one two",
    "raise": "average retired worker $2,095 $2,170 $75 more",
    "table": "single joint $25,000 $32,000 $34,000 $44,000 50% 85% $112,000 $224,000 $209.40 $293.10 $711.80 $230,000 $83.70 $2,000 $25,560 $67,920 $35,560 $10,000 $5,000",
    "bars3": "62 67 70 70% 100% 124% $2,000 1,400 2,480 $1,000",
    "check": "first second third open your social security notice irmaa ssa-44 december 31st my social security message center",
}
exec(open(os.path.join(ROOT, "capskip.py")).read())
PX = lambda n: f"pxm:{n}"
def tw(p):
    c = _cursor[0]; v = at(p); _cursor[0] = c; return v
def rel(p, base): return tw(p) - base

# ---------- cold open: tension first (3 voice clips from later in the video, owner 2026-12-07: "start met spanning, niet met uitleg") ----------
SFX_T += [0.05, tw("Many people think the"), tw("That December 31st money")]
sc("It's more than three", "title", PX("shocked2"), kicker="PART B, 2027", lines=[("MORE THAN 3× THE PREMIUM", WARN), ("BECAUSE OF YOUR 2025 INCOME", INK)], size=110)
sc("Many people think the", "title", PX("worried"), lines=[("\"GONE FOREVER\"?", WARN)], size=170)
sc("That December 31st money", "title", PX("nye31"), lines=[("DEC 31: NOT A BONUS", WARN), ("NOTHING IN JANUARY", GOLD)], size=130)
SFX_T.append(tw("If you were born"))
# ---------- hook ----------
sc("If you were born", "title", PX("shocked"), kicker="BORN IN 1960 OR EARLIER?", lines=[("YOUR JANUARY CHECK", INK), ("IS ABOUT TO CHANGE", GOLD)], size=120)
sc("Most of it is", "title", PX("worried"), lines=[("ONE GROUP GETS", INK), ("NOTHING IN JANUARY", WARN)], size=130)
sc("There are 9 changes", "title", PX("nye31"), kicker="JANUARY 2027", lines=[("9 CHANGES", GOLD), ("#7: THE COSTLY MISTAKE", WARN)], size=130)
sc("Before we start, tell", "title", PX("couple3"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("YOUR BIRTH YEAR?", GOLD)], size=150)

# ---------- 1 raise ----------
sc("Change number 1, the", "chap", PX("money"), n=1, title="THE RAISE")
slam("In October, Social Security", PX("money"), title="OCTOBER 14, 2026", gap=1.1, items=[
    dict(outlet="Fox Business", date="Oct 14, 2026", head="Social Security announces cost-of-living adjustment for 2027", y=250, w=1450, hl=["cost-of-living adjustment"]),
    dict(outlet="Newsweek", date="Oct 14, 2026", head="Social Security COLA revealed: What 3.6% increase means for retirees", y=490, w=1450, hl=["3.6% increase"]),
    dict(outlet="ABC News (via WDBO)", date="Oct 14, 2026", head="Social Security Administration says cost-of-living adjustment will rise 3.6% in 2027", y=730, w=1450, hl=["3.6% in 2027"])])
sc("For the average retired", "raise", PX("couple"))
sc("Where does 3.6 come", "note", PX("chart"), kicker="HOW THE COLA IS SET", big="CPI-W", lines=["Q3 2025 → Q3 2026", "Prices up → benefits up 3.6%"], src="SSA 2027 COLA fact sheet", bcol=INK)
_b = tw("But there's a catch")
sc("But there's a catch", "table", PX("form1040"), title="TAX ON SOCIAL SECURITY · COMBINED INCOME", hdr=("COMBINED INCOME", "UP TO … TAXABLE"),
   rows=[("Single over $25,000 · Joint over $32,000", "50%", rel("If your combined", _b), False), ("Single over $34,000 · Joint over $44,000", "85%", rel("Above $34,000", _b), True)],
   band="THESE LINES NEVER MOVE WITH INFLATION", db=rel("Those lines don't", _b), src="IRS Publication 915 · SSA")
sc("3.6% is more than", "title", PX("wallet"), lines=[("$75 IS AN AVERAGE", INK), ("BEFORE ANYTHING COMES OUT", WARN)], size=110)

# ---------- 2 part B ----------
sc("Change number 2. The", "chap", PX("hands"), n=2, title="THE BILL THAT COMES FIRST", sub="Medicare Part B")
sc("If you're on Medicare,", "note", PX("hands"), kicker="PART B STANDARD PREMIUM, MONTHLY", big="$202.90 → $209.40", lines=["+$6.50 a month in 2027", "Usually deducted from your Social Security"], src="CMS · Federal Register 2026-23601", bcol=WARN)
sc("So if you get", "bignum", PX("wallet"), kicker="AVERAGE RAISE AFTER THE PART B INCREASE (STANDARD PREMIUM)", val=68.5, fmt="+${:.2f}", unit="", cd=0.8, sub="$75 − $6.50 · your own numbers will differ", src="SSA fact sheet · CMS")
sc("And the Part B deductible", "note", PX("pills"), kicker="PART B DEDUCTIBLE, 2027", big="$292", lines=["You pay this first for covered Part B care"], src="CMS · Federal Register 2026-23601", bcol=INK)
sc("There's also a rule", "note", PX("check"), kicker="HOLD HARMLESS", big="USUALLY CAN'T SHRINK YOUR CHECK", lines=["Protects your check from going down", "Doesn't protect your raise"], src="SSA · CMS", bcol=TEAL)
sc("$6.50 a month doesn't", "title", PX("shocked2"), lines=[("FOR SOME PEOPLE:", INK), ("MORE THAN 3× THE PREMIUM", WARN)], size=110)

# ---------- 3 IRMAA ----------
sc("Change number three, the", "chap", PX("taxes"), n=3, title="IRMAA: THE INCOME SURCHARGE")
sc("If your income is", "note", PX("form1040"), kicker="YOUR 2027 PART B PREMIUM IS BASED ON", big="YOUR 2025 INCOME", lines=["Your tax return from two years ago"], src="SSA · CMS", bcol=WARN)
_i = tw("For 2027, if you're")
sc("For 2027, if you're", "table", PX("taxes"), title="2027 PART B PREMIUM BY 2025 INCOME (PER PERSON, MONTHLY)", hdr=("SINGLE  /  MARRIED FILING JOINTLY", "PREMIUM"),
   rows=[("Up to $112,000  /  up to $224,000", "$209.40", 0.4, False), ("$112,001–141,000  /  $224,001–282,000", "$293.10", rel("Above that, it", _i), False),
         ("$141,001–177,000  /  $282,001–354,000", "$418.80", rel("Above that, it", _i) + 0.4, False), ("$177,001–212,000  /  $354,001–424,000", "$544.40", rel("Above that, it", _i) + 0.8, False),
         ("$212,001–499,999  /  $424,001–749,999", "$670.00", rel("Above that, it", _i) + 1.2, False), ("$500,000+  /  $750,000+", "$711.80", rel("The top level", _i), True)],
   src="CMS · Federal Register 2026-23601")
_e = tw("Let me give you")
sc("Let me give you", "table", PX("couple3"), title="EXAMPLE · MARRIED, FILING JOINTLY", rows=[("2025 income on the tax return", "$230,000", rel("came to $230,000", _e), False), ("Line for the standard premium", "$224,000", rel("just $6,000", _e), False),
   ("2027 Part B premium, each", "$293.10", rel("each of them pays", _e), True), ("Extra per person, per month", "+$83.70", rel("That's $83.70", _e), False), ("Extra for both, per year", "≈ $2,009", rel("For both of them", _e), True)],
   src="Federal Register 2026-23601 · our math")
sc("Part D has its", "title", PX("pinkpills"), lines=[("PART D HAS ITS OWN", INK), ("INCOME SURCHARGE TOO", GOLD)], size=120)
sc("Now, here's what most", "note", PX("mailbox"), kicker="INCOME DROPPED AFTER A LIFE-CHANGING EVENT?", big="FORM SSA-44", lines=["Stopped working · divorce · death of a spouse", "Ask Social Security to use a more recent year"], src="ssa.gov/medicare/lower-irmaa", bcol=TEAL)
sc("Quick question for you.", "title", PX("laptop"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("GOT AN IRMAA LETTER?", INK), ("YES OR NO", GOLD)], size=130)

# ---------- 4 dates ----------
sc("Change number four, when", "chap", PX("clock"), n=4, title="WHEN THE MONEY ARRIVES")
_d0 = tw("Social Security pays most")
sc("Social Security pays most", "cal", PX("clock"), ym=(2027, 1), hc=(30, 60, 120), holidays=[1],
   hl=[(13, RED2, rel("Wednesday, January 13th", _d0)), (20, (30, 60, 120), rel("Wednesday, January 20th", _d0)), (27, GRN2, rel("Wednesday, January 27th", _d0))],
   legend=[("BIRTHDAY 1st – 10th|Wednesday, Jan 13", RED2, rel("Wednesday, January 13th", _d0)), ("BIRTHDAY 11th – 20th|Wednesday, Jan 20", (30, 60, 120), rel("Wednesday, January 20th", _d0)),
           ("BIRTHDAY 21st – 31st|Wednesday, Jan 27", GRN2, rel("Wednesday, January 27th", _d0))], src="SSA payment schedule (2nd, 3rd, 4th Wednesday)")
sc("That's most people, but", "title", PX("dec31"), lines=[("FOR ONE GROUP:", INK), ("NO JANUARY PAYMENT DAY", WARN)], size=120)
sc("And stay with me,", "title", PX("cake"), kicker="COMING UP", lines=[("#6: BORN IN 1960", GOLD), ("#7: THE COSTLY MISTAKE", WARN)], size=120)

# ---------- 5 nothing in January ----------
sc("Change number five, the", "chap", PX("nye31"), n=5, title="THE GROUP THAT GETS NOTHING IN JANUARY")
_g1 = tw("Group one, people who")
sc("Group one, people who", "cal", PX("check"), ym=(2026, 12), hl=[(1, RED2, rel("SSI is normally", _g1)), (31, RED2, rel("on Thursday, December 31st.", _g1))],
   legend=[("GROUP 1: SSI|Dec 1 + Dec 31 (January's SSI)", RED2, rel("SSI is normally", _g1))], band="JAN 1 = HOLIDAY → PAID THE BUSINESS DAY BEFORE", db=rel("January 1st is", _g1), src="SSA press release Oct 14, 2026 · SSA FAQ KA-02531")
_g2 = tw("Group two, people who")
sc("Group two, people who", "cal", PX("mailbox"), ym=(2026, 12), hl=[(3, (30, 60, 120), rel("They're normally paid", _g2)), (31, RED2, rel("should also arrive", _g2))],
   legend=[("GROUP 2|started before May 1997, or SS + SSI", (30, 60, 120), 0.6), ("Dec 3 + Dec 31*|*expected under SSA's rules", RED2, rel("should also arrive", _g2))],
   band="JAN 3 = SUNDAY · JAN 1 = HOLIDAY → EXPECTED DEC 31", db=rel("January 3rd, 2027", _g2), src="SSA FAQ KA-02531 (weekend/holiday rule) · Kiplinger 2027 schedule")
sc("So these people get", "title", PX("pocket"), lines=[("2 PAYMENTS IN DECEMBER", INK), ("NONE IN JANUARY", WARN)], size=120)
sc("And this is where", "doc", PX("check"), head="SOCIAL SECURITY · ON TWO SSI PAYMENTS IN ONE MONTH",
   quote="\"It does not mean that you are receiving a duplicate payment.\" \"You will not get an SSI payment in January because you received it in December.\"",
   hl=["does not mean", "will not get an SSI payment in January"], dh=rel("For SSI, Social", tw("And this is where")), hs=2.5, cite="SSA blog, Dec 8, 2022 (the general rule for SSI)")
sc("If you or someone", "title", PX("wallet"), lines=[("DEC 31 PAYMENT =", INK), ("JANUARY'S RENT MONEY", GOLD)], size=120)
sc("If you know someone", "title", PX("couple"), kicker="KNOW SOMEONE ON SSI?", lines=[("SEND THEM THIS PART", GOLD)], size=130)

# ---------- 6 born 1960 ----------
sc("Change number 6, the", "chap", PX("cake"), n=6, title="BORN IN 1960: FULL RETIREMENT AGE 67")
sc("For anyone born in", "note", PX("cake"), kicker="BORN IN 1960 OR LATER", big="FULL RETIREMENT AGE: 67", lines=["Born in 1960? You turn 67 in 2027", "The first group to reach 67 as full retirement age"], src="SSA Benefits Planner (born 1960)", bcol=INK)
sc("Why does that matter?", "title", PX("clock"), lines=[("YOUR CLAIMING AGE", INK), ("CHANGES YOUR CHECK FOR LIFE", GOLD)], size=110)
_f = tw("With a full retirement")
sc("With a full retirement", "bars3", PX("chart"), bars=[(62, 70, "", RED2, rel("claiming at 62", _f)), (67, 100, "", (30, 60, 120), rel("Wait until 67", _f)), (70, 124, "", GRN2, rel("Wait until 70", _f))],
   band="AFTER 70: NOTHING MORE TO GAIN", db=rel("After 70, there's", _f))
_m = tw("Let's make that real.")
sc("Let's make that real.", "bars3", PX("couple3"), title="EXAMPLE: $2,000 FULL BENEFIT AT 67", bars=[(62, 70, "$1,400", RED2, rel("Claim at 62", _m)), (67, 100, "$2,000", (30, 60, 120), 0.3), (70, 124, "$2,480", GRN2, rel("Wait until 70", _m))],
   band="≈ $1,080 A MONTH DIFFERENCE, FOR LIFE", db=rel("That's a difference", _m))
sc("There's no single right", "note", PX("couple"), kicker="MARRIED? IT AFFECTS YOUR SPOUSE TOO", big="SPOUSE & SURVIVOR", lines=["Spousal benefit: up to 50% of your full benefit", "Survivor benefit based on your record"], src="SSA", bcol=INK)
sc("If you were born in 1960, tell", "title", PX("laptop"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("BORN IN 1960?", INK), ("CLAIMING AT 67 OR ALREADY STARTED?", GOLD)], size=100)

# ---------- 7 earnings test ----------
sc("Change number seven. The", "chap", PX("cashier"), n=7, title="WORKING WHILE YOU COLLECT", sub="The one people get wrong most often")
_w = tw("If you're under your")
sc("If you're under your", "table", PX("cashier"), title="2027 EARNINGS LIMITS", hdr=("YOUR SITUATION", "LIMIT · HELD BACK"),
   rows=[("Under full retirement age all year", "$25,560 · $1 per $2", rel("In 2027, it's", _w), False), ("Year you reach FRA (months before)", "$67,920 · $1 per $3", rel("In the year you", _w), False),
         ("From the month you reach FRA", "NO LIMIT", rel("And from the month", _w), True)], src="SSA 2027 COLA fact sheet")
_x = tw("Here's an example. Say")
sc("Here's an example. Say", "table", PX("worried2"), title="EXAMPLE · AGE 64, WORKING IN 2027", rows=[("Earnings", "$35,560", rel("and you earn", _x), False), ("Earnings limit", "$25,560", rel("That's $10,000", _x), False),
   ("Over the limit", "$10,000", rel("That's $10,000", _x) + 0.4, False), ("Benefits held back (half)", "$5,000", rel("Social Security holds back", _x), True)], src="SSA 2027 limits · our math")
sc("Now here's the mistake.", "title", PX("worried"), kicker="THE MISTAKE", lines=[("\"THE MONEY IS", INK), ("GONE FOREVER\"", WARN)], size=130)
sc("But Social Security says", "note", PX("check"), kicker="AT FULL RETIREMENT AGE", big="BENEFIT RECALCULATED", lines=["Credit for the months held back", "Your monthly check goes up from then on"], src="SSA Pub. 05-10069", bcol=TEAL)
sc("There are exceptions and", "title", PX("couple3"), kicker="FOR MOST RETIREES", lines=[("NOT A PENALTY", GOLD), ("MORE LIKE A DELAY", INK)], size=130)
sc("Did you know that?", "title", PX("laptop"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("DID YOU KNOW THIS?", GOLD)], size=130)

# ---------- 8 Part D ----------
sc("Change number eight, your", "chap", PX("pinkpills"), n=8, title="YOUR PRESCRIPTION DRUGS")
_p = tw("Starting January 1st, the")
sc("Starting January 1st, the", "options", PX("pills"), title="PART D, STARTING JANUARY 1, 2027", srcl="KFF (Oct 30, 2026) · CMS",
   opts=[("$700", "MAX DEDUCTIBLE", "was $615 · many plans less", STEELC), ("$2,400", "OUT-OF-POCKET CAP", "excl. premiums · was $2,100", (120, 54, 30))], d=[0.4, rel("And the most you", _p)])
sc("Here's how it works.", "note", PX("bottle"), kicker="ONCE YOU'VE PAID $2,400 OUT OF POCKET", big="$0 FOR COVERED DRUGS", lines=["For the rest of that year · your premium still applies"], src="KFF · CMS", bcol=TEAL)
sc("And if a big", "note", PX("pillbox2"), kicker="MEDICARE PRESCRIPTION PAYMENT PLAN", big="SPREAD IT MONTHLY", lines=["Spreads out-of-pocket drug costs over the year", "Doesn't lower the total"], src="Medicare.gov", bcol=INK)
sc("And remember, if your", "title", PX("pinkpills"), lines=[("NEW PLAN FOR 2027?", INK), ("CHECK IT BEFORE YOUR 1ST REFILL", GOLD)], size=110)

# ---------- 9 SSI ----------
sc("Change number 9, Supplemental", "chap", PX("mailbox"), n=9, title="SSI", sub="Supplemental Security Income")
sc("In 2027, the federal SSI", "note", PX("check"), kicker="FEDERAL SSI PAYMENT, 2027, MONTHLY", big="$1,029 · $1,544", lines=["Individual · couple", "Starts with the Dec 31 payment · some states add more"], src="SSA 2027 COLA fact sheet", bcol=INK)
sc("And one bonus change", "note", PX("cashier"), kicker="BONUS · STILL WORKING?", big="$192,300", lines=["Maximum earnings taxed for Social Security, 2027"], src="SSA 2027 COLA fact sheet", bcol=INK)

# ---------- recap ----------
_r = tw("So, let's put it")
sc("So, let's put it", "table", PX("nye31"), title="JANUARY 2027 · THE 9 CHANGES (1–5)", rows=[("1 · COLA raise", "+3.6%", rel("A 3.6% raise", _r), False), ("2 · Part B premium", "$209.40", rel("A Part B premium", _r), False),
   ("3 · IRMAA, based on 2025 income", "SSA-44", rel("IRMAA, based on", _r), False), ("4 · Payment dates", "Jan 13 / 20 / 27", rel("Payment dates on", _r), False), ("5 · SSI, SS+SSI & pre-May-1997", "Paid Dec 31", rel("For SSI and", _r), True)], src="SSA · CMS")
_r2 = tw("Full retirement age 67 for")
sc("Full retirement age 67 for", "table", PX("nye31"), title="JANUARY 2027 · THE 9 CHANGES (6–9)", rows=[("6 · Born in 1960", "FRA 67", 0.2, False), ("7 · Earnings limit", "Delay, not a loss", rel("The earnings limit", _r2), True),
   ("8 · Part D out-of-pocket cap", "$2,400", rel("A $2,400 cap", _r2), False), ("9 · SSI", "$1,029", rel("A higher SSI", _r2), False)], src="SSA · CMS · KFF")
_s = tw("Before January 1st, here")
sc("Before January 1st, here", "check", PX("laptop"), title="BEFORE JANUARY 1: 3 THINGS TO DO", items=[("Open your notice for next year", rel("First, open your", _s)),
   ("IRMAA + income dropped? Form SSA-44", rel("Second, if your", _s)), ("SSI / pre-May-1997: Dec 31 covers January", rel("Third, if you", _s))], src="SSA")
_n0 = tw("Want to see your")
sc("Want to see your", "check", PX("laptop"), title="WHERE TO SEE YOUR NUMBERS", items=[("my Social Security → Message Center", rel("If you have a", _n0)), ("Not paperless? By mail in December", rel("If you haven't", _n0))], src="SSA press release, Oct 14, 2026")
sc("This is general education,", "title", PX("mailbox"), lines=[("GENERAL EDUCATION", INK), ("NOT PERSONAL ADVICE", SOFT)], size=100)
sc("If someone you love", "title", PX("couple"), kicker="ON SOCIAL SECURITY? ESPECIALLY SSI?", lines=[("SEND THEM THIS VIDEO", GOLD)], size=120)
sc("And subscribe! We make", "title", PX("money"), lines=[("SUBSCRIBE", WARN), ("NEW VIDEOS EVERY WEEK", INK)], size=130)
sc("And don't forget, your", "title", PX("shocked"), kicker="TELL ME IN THE COMMENTS ↓", lines=[("YOUR BIRTH YEAR?", GOLD)], size=150)

import json as _json; _json.dump(SFX_T, open(os.path.join(ROOT, "sfx_times.json"), "w"))
OUTRO = 8.0
sc("", "outro", PX("money")); S[-1]["t0"] = AUDIO_END + 0.3
