from data import *
def N(x):
    if x>=1e6: return f"₦{x/1e6:.2f}M"
    if x>=1e3: return f"₦{round(x/1e3):,}K"
    return f"₦{x:,.0f}"
def F(x): return f"₦{x:,.0f}"
def P(x): return f"{x*100:.1f}%"
xd=[o for o in orders if 15<=o['day']<=26]
X_REV=sum(o['total'] for o in xd); X_N=len(xd); X_PC=sum(o['pieces'] for o in xd)
X_FULL=sum(o['full'] for o in xd); X_DISC=sum(o['disc'] for o in xd); X_SPEND=200000
M_REV=sum(o['total'] for o in orders); M_N=len(orders); M_PC=sum(o['pieces'] for o in orders)
pages=[]
def page(sec,num,body,cls=""):
    pages.append(f'''<section class="pg {cls}"><header><span>NACK APPAREL · DECEMBER REPORT</span><span>{sec}</span><span>{num:02d}</span></header>{body}</section>''')
# cover
pages.append('''<section class="pg cover"><div class="top"><div>Two reports in one: the 12 Days of NACKMAS campaign (15–26 Dec) and NACK Digital for the whole of December.</div><div style="text-align:right">Prepared for<br>The NACK team</div></div>
<div class="mid"><b>NACK APPAREL</b><span>Our biggest month online this year.</span></div>
<div class="bot"><h1>December<br>Report</h1><div class="r"><div class="arrow">→</div><div class="when">(12 Days + NACK Digital)</div><div class="by">By Daniel Mgbolu</div></div></div></section>''')
# contents
page("CONTENTS",2,f'''<div class="split"><div><p class="lede">What's inside</p><h2>Two<br>reports,<br>one deck</h2></div><div class="rule"></div>
<div class="toc"><div><em>Part 1</em><h3>12 Days of NACKMAS</h3><p>15–26 December. Every day's offer, every email and its open rate, what sold, the best and worst days, total worth and the ₦200K campaign spend.</p></div>
<div><em>Part 2</em><h3>NACK Digital, December</h3><p>1–28 December. Week by week sales, ₦1M ad spend split across TikTok and Meta, and CAC.</p></div>
<div class="note">All figures are website orders from Shopify and email numbers from Klaviyo. Days run midnight to midnight, Lagos time.</div></div></div>''')
# part 1 divider
pages.append('<section class="pg divider"><em>Part 1</em><h1>12 Days of<br>NACKMAS</h1><p>Tue 15 – Sat 26 December · nackapparel.com</p></section>')
# glance
page("01 / 12 DAYS",4,f'''<div class="split"><div><p class="lede">Every website order from Tuesday 15 to Saturday 26 December.</p><h2>The 12 days<br>at a glance</h2></div><div class="rule"></div>
<div><span class="pill">Sales</span><div class="stats"><div><b>{N(X_REV)}</b><small>Total sales</small></div><div><b>{X_N}</b><small>Orders</small></div><div><b>{X_PC}</b><small>Pieces sold</small></div></div>
<p class="sub">Average order {N(X_REV/X_N)}. 69% of December's website sales came in these 12 days.</p><hr>
<span class="pill">Worth + spend</span><div class="stats"><div><b>{N(X_FULL)}</b><small>Full-price worth of what sold</small></div><div><b>{N(X_DISC)}</b><small>Given away in offers</small></div><div><b>{N(X_SPEND/X_N)}</b><small>CAC on ₦200K ads</small></div></div>
<p class="sub">₦200K on Meta ads to existing customers, plus emails and broadcasts. Every ₦1 on ads came back as ₦{X_REV/X_SPEND:.0f} in sales.</p></div></div>''')
# day by day table
rows=""
for d,dt,offer in DAYS:
    s=[o for o in orders if o['day']==dt]; rev=sum(o['total'] for o in s)
    e=EM.get(dt)
    if e is None: em='<span class="mut">No email</span>'
    elif e[10]=="skipped": em='<span class="bad">Not delivered*</span>'
    else: em=P(e[4])
    tag="best" if rev>=600000 else ("zero" if rev==0 else "")
    wd=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"][datetime(2026,12,dt).weekday()]
    rows+=f'<tr class="{tag}"><td>{d}</td><td>{wd} {dt}</td><td>{offer}</td><td>{em}</td><td>{len(s) or "–"}</td><td>{F(rev) if rev else "₦0"}</td></tr>'
page("01 / 12 DAYS",5,f'''<div class="head"><h2 class="sm">Day by day</h2><p>Three days carried the campaign. Five days got nothing.</p></div>
<table><tr><th>Day</th><th>Date</th><th>Offer</th><th>Email open rate</th><th>Orders</th><th>Sales</th></tr>{rows}
<tr class="tot"><td></td><td></td><td>Total</td><td>avg 28.3%</td><td>{X_N}</td><td>{F(X_REV)}</td></tr></table>
<p class="foot">*Day 7 and the Day 12 last-call email were blocked by Klaviyo Smart Sending (it skips anyone emailed in the last 16 hours). Day 9 was dropped when Day 7 ran a second day.</p>''')
# bar chart
mx=1032952
bars=""
for d,dt,offer in DAYS:
    rev=sum(o['total'] for o in orders if o['day']==dt)
    h=max(2,rev/mx*330)
    bars+=f'<div class="bar"><span class="v">{N(rev) if rev else "₦0"}</span><i style="height:{h}px" class="{"hi" if rev>=600000 else ("lo" if rev==0 else "")}"></i><span class="l">Day {d}<br>{dt} Dec</span></div>'
page("01 / 12 DAYS",6,f'''<div class="head"><h2 class="sm">Sales by day</h2><p>The last day was the biggest. Day 12 alone made {N(1032952)}, 27% of the campaign.</p></div>
<div class="chart">{bars}</div>''')
# best / worst
page("01 / 12 DAYS",7,f'''<div class="head"><h2 class="sm">What bit, what didn't</h2><p>Big, simple price cuts on everything won. Gifts and thresholds didn't.</p></div>
<div class="cols3">
<div class="card good"><span class="pill">Best offers</span>
<h4>Day 12 · 20% off everything</h4><p>8 orders, ₦1.03M. Our best day. Price cuts with the old price slashed.</p>
<h4>Day 10 · 15% off NACK Him</h4><p>4 orders, ₦694K. 3 used the discount, mostly LXN jerseys (one order of 4).</p>
<h4>Day 2 · 15% off sitewide</h4><p>3 orders, ₦601K. Worked once we dropped the code and cut prices directly.</p></div>
<div class="card mid"><span class="pill">Did OK</span>
<h4>Day 3 · Free names on 2+ jerseys</h4><p>2 orders, ₦580K. One used the free names.</p>
<h4>Day 8 · Free name on LXN</h4><p>3 orders, ₦487K, but nobody used the offer. Normal sales.</p>
<h4>Day 5 · 15% off NACK Her</h4><p>2 orders, ₦243K. Two dresses.</p>
<h4>Day 11 · Christmas Day scarf</h4><p>1 order, ₦162K. The offer wasn't used.</p></div>
<div class="card bad"><span class="pill">Didn't bite (₦0)</span>
<h4>Day 1 · Free gift for the first 20</h4><p>Email went out at 7:30pm, too late in the day.</p>
<h4>Day 4 · Sweat Top 50% off</h4><p>One product only, and no email went out.</p>
<h4>Day 6 · Free delivery over ₦150K</h4><p>Free delivery alone isn't a reason to buy.</p>
<h4>Day 7 + extension · 10% off ₦300K+</h4><p>Bar too high for a small discount. The Day 7 email was also blocked.</p></div></div>''')
# emails
er=""
tot_r=tot_o=0
for dt in range(15,27):
    e=EM.get(dt)
    if not e: continue
    if e[10]=="skipped":
        er+=f'<tr class="zero"><td>{dt} Dec</td><td>{e[0]}</td><td colspan="5" class="bad">Not delivered: blocked by Smart Sending ({e[1]:,} skipped)</td><td>–</td></tr>'
    else:
        er+=f'<tr><td>{dt} Dec</td><td>{e[0]}</td><td>{e[2]:,}</td><td>{e[3]:,}</td><td>{P(e[4])}</td><td>{e[5]}</td><td>{e[7] or "–"}</td><td>{F(e[8]) if e[8] else "–"}</td></tr>'
    if dt==26:
        l=LASTCALL; er+=f'<tr class="zero"><td>26 Dec</td><td>{l[0]}</td><td colspan="5" class="bad">Not delivered: blocked by Smart Sending ({l[1]:,} skipped)</td><td>–</td></tr>'
page("01 / 12 DAYS",8,f'''<div class="head"><h2 class="sm">The emails</h2><p>12 emails set up, 10 delivered to ~2,560 people each. Opens held at 24–31%, well above the 15–20% retail norm.</p></div>
<table class="em"><tr><th>Sent</th><th>Email</th><th>Delivered</th><th>Opened</th><th>Open rate</th><th>Clicks</th><th>Orders</th><th>Sales</th></tr>{er}
<tr class="tot"><td></td><td>Total delivered emails</td><td>25,611</td><td>7,241</td><td>28.3%</td><td>93</td><td>7</td><td>₦1,221,121</td></tr></table>
<p class="foot">Orders = Klaviyo-tracked purchases within 5 days of opening. Open rates fell from 31% to 24% across the run: the same list got 10 emails in 12 days. Clicks were low (0.2–0.6%), so most buyers opened the email and then went to the site or Instagram on their own.</p>''')
# every order
orr=""
for o in xd:
    d=o['dt']; orr+=f'<tr><td>{o["n"]}</td><td>{d.strftime("%a %d")}</td><td>{o["desc"]}</td><td>{F(o["total"])}</td></tr>'
page("01 / 12 DAYS",9,f'''<div class="head"><h2 class="sm">Every order</h2><p>All 23 paid. 14 from first-time customers.</p></div>
<table class="tight">{orr}<tr class="tot"><td></td><td></td><td>{X_PC} pieces + 3 name prints</td><td>{F(X_REV)}</td></tr></table>''',"dense")
# what sold
page("01 / 12 DAYS",10,f'''<div class="head"><h2 class="sm">What sold</h2><p>LXN carried the campaign again. NACK Her and the two-piece sets did well on price-cut days.</p></div>
<div class="grid6">
<div><b>17</b><small>LXN Jerseys S2</small><p>Across 9 orders, including two orders of 4. Half of everything sold.</p></div>
<div><b>6</b><small>NACK Her pieces</small><p>Farrko Afro Dress, Ndokazi, two NothLove dresses, Farrko Barrel Pant, Farrko Alase 2pcs.</p></div>
<div><b>4</b><small>Two-piece sets</small><p>NACK Man ID 2.0 (Chuks + Ife), Tribe Man, Nubian. Big tickets, ₦158–200K each at full price.</p></div>
<div><b>{N(X_REV/X_N)}</b><small>Average order</small><p>Down from ₦187K in NACK Friday week. More single-piece orders.</p></div>
<div><b>{N(X_FULL)}</b><small>Full-price worth</small><p>What the goods would have sold for at normal prices. We gave away {N(X_DISC)} (13%) in offers.</p></div>
<div><b>3</b><small>Name prints</small><p>Two free (Day 3), one paid ₦20K (Day 12).</p></div></div>''')
# money summary
page("01 / 12 DAYS",11,f'''<div class="split"><div><p class="lede">What the 12 days cost and what they made.</p><h2>The<br>bottom<br>line</h2></div><div class="rule"></div>
<div><table class="kv">
<tr><td>Full-price worth of everything sold</td><td>{F(X_FULL)}</td></tr>
<tr><td>Given away in offers (price cuts + free names)</td><td>−{F(X_DISC)}</td></tr>
<tr><td>Product sales</td><td>{F(X_FULL-X_DISC)}</td></tr>
<tr><td>Delivery fees collected</td><td>{F(X_REV-(X_FULL-X_DISC))}</td></tr>
<tr class="tot"><td>Total sales</td><td>{F(X_REV)}</td></tr>
<tr><td>Meta ads to existing customers</td><td>−{F(X_SPEND)}</td></tr>
<tr><td>Emails + WhatsApp broadcasts</td><td>₦0 extra</td></tr>
<tr class="tot"><td>Sales after ad spend</td><td>{F(X_REV-X_SPEND)}</td></tr></table>
<div class="stats small"><div><b>{N(X_SPEND/X_N)}</b><small>CAC (₦200K ÷ 23)</small></div><div><b>{X_REV/X_SPEND:.1f}x</b><small>Return on ad spend</small></div><div><b>7</b><small>Orders tracked to email</small></div></div></div></div>''')
# lessons
page("01 / 12 DAYS",12,'''<div class="head"><h2 class="sm">What we learned</h2><p>Five things to carry into the next campaign.</p></div>
<ol class="learn">
<li><b>Price cuts beat gifts.</b> The three biggest % off days made ₦2.33M. The gift and threshold days made ₦0.</li>
<li><b>Show the slashed price.</b> Day 2 only worked once the discount showed on the product page, not behind a code.</li>
<li><b>Turn Smart Sending off for same-day emails.</b> Day 7 and the Day 12 last call never reached anyone (5,187 skipped sends).</li>
<li><b>Send early.</b> Day 1 went out at 7:30pm and got no orders that day.</li>
<li><b>Fewer, bigger days.</b> Opens dropped from 31% to 24% over 10 emails. Next time: 5–6 strong days, not 12 thin ones.</li></ol>''')
# PART 2
pages.append('<section class="pg divider"><em>Part 2</em><h1>NACK Digital<br>December</h1><p>Tue 1 – Mon 28 December · website sales and ads</p></section>')
W=[("Week 1","1–7 Dec",1,7),("Week 2","8–14 Dec",8,14),("Week 3","15–21 Dec",15,21),("Week 4","22–28 Dec",22,28)]
TT=[100000]*4; MA=[100000]*4; XM=[0,0,100000,100000]
wr=""; prev=None
for i,(a,b,s,e) in enumerate(W):
    ss=[o for o in orders if s<=o['day']<=e]; rev=sum(o['total'] for o in ss); n=len(ss); pc=sum(o['pieces'] for o in ss)
    meta=MA[i]+XM[i]; tot=meta+TT[i]
    ch="–" if prev is None else f"+{(rev/prev-1)*100:.0f}%"
    wr+=f'<tr><td>{a}<br><span class="mut">{b}</span></td><td>{n}</td><td>{pc}</td><td>{F(rev)}</td><td>{ch}</td><td>{F(TT[i])}</td><td>{F(meta)}</td><td>{F(tot)}</td><td>{N(meta/n)}</td><td>{rev/tot:.1f}x</td></tr>'
    prev=rev
page("02 / NACK DIGITAL",14,f'''<div class="split"><div><p class="lede">Every website order from 1 to 28 December, and every naira on ads.</p><h2>December<br>at a<br>glance</h2></div><div class="rule"></div>
<div><span class="pill">Website sales</span><div class="stats"><div><b>{N(M_REV)}</b><small>Total sales</small></div><div><b>{M_N}</b><small>Orders</small></div><div><b>{M_PC}</b><small>Pieces sold</small></div></div>
<p class="sub">Average order {N(M_REV/M_N)}. Sales grew every single week, from ₦550K in week 1 to ₦2.55M in week 4.</p><hr>
<span class="pill">Ads</span><div class="stats"><div><b>₦1M</b><small>Total ad spend</small></div><div><b>{N(600000/M_N)}</b><small>CAC on Meta, target ₦5–10K</small></div><div><b>{M_REV/1e6:.1f}x</b><small>Return on all ad spend</small></div></div>
<p class="sub">₦400K TikTok (awareness), ₦400K Meta, ₦200K Meta for 12 Days.</p></div></div>''')
page("02 / NACK DIGITAL",15,f'''<div class="head"><h2 class="sm">Week by week</h2><p>Every week beat the one before. Week 4 alone made 46% of the month.</p></div>
<table class="wk"><tr><th>Week</th><th>Orders</th><th>Pieces</th><th>Sales</th><th>vs last week</th><th>TikTok</th><th>Meta</th><th>Total spend</th><th>CAC (Meta)</th><th>Return</th></tr>{wr}
<tr class="tot"><td>December</td><td>{M_N}</td><td>{M_PC}</td><td>{F(M_REV)}</td><td></td><td>₦400,000</td><td>₦600,000</td><td>₦1,000,000</td><td>{N(600000/M_N)}</td><td>{M_REV/1e6:.1f}x</td></tr></table>
<p class="foot">Spend is spread evenly by week: TikTok ₦100K a week, Meta ₦100K a week, plus the ₦200K 12 Days budget split across weeks 3 and 4. CAC = Meta spend ÷ orders. TikTok is left out of CAC because it ran awareness campaigns, not sales. Week 4 includes one order on Mon 28.</p>''')
# weekly bar
mx=2545389.5; bars=""
for i,(a,b,s,e) in enumerate(W):
    rev=sum(o['total'] for o in orders if s<=o['day']<=e); sp=TT[i]+MA[i]+XM[i]
    bars+=f'<div class="bar wide"><span class="v">{N(rev)}</span><div class="pair"><i style="height:{rev/mx*300}px" class="hi"></i><i style="height:{sp/mx*300}px" class="sp"></i></div><span class="l">{a}<br>{b}</span></div>'
page("02 / NACK DIGITAL",16,f'''<div class="head"><h2 class="sm">Sales vs spend</h2><p>Spend went up 50% in weeks 3–4. Sales went up 2.6x.</p></div>
<div class="chart">{bars}</div><div class="legend"><span><i class="hi"></i>Sales</span><span><i class="sp"></i>Ad spend</span></div>''')
page("02 / NACK DIGITAL",17,f'''<div class="head"><h2 class="sm">Where the money went</h2><p>₦1M in December ads.</p></div>
<div class="cols3">
<div class="card"><span class="pill">TikTok · ₦400K</span><h4>Awareness</h4><p>Reach and views, not sales. We can't give a CAC for it because it wasn't built to drive orders and TikTok can't see Shopify sales. Judge it on reach, followers and profile visits.</p></div>
<div class="card"><span class="pill">Meta · ₦400K</span><h4>Always-on sales ads</h4><p>NACK Him, NACK Her, LXN and retargeting. Together with the 12 Days budget: ₦600K for 33 orders, a {N(600000/33)} CAC. Above the ₦5–10K target but down from ₦143K in mid-November.</p></div>
<div class="card"><span class="pill">Meta 12 Days · ₦200K</span><h4>Existing customers</h4><p>Ads to our own customer list during 15–26 Dec. 23 orders, a {N(200000/23)} CAC, inside target. Our cheapest sales of the year.</p></div></div>''')
page("02 / NACK DIGITAL",18,'''<div class="head"><h2 class="sm">What's next for January</h2><p>Keep what worked, fix what didn't.</p></div>
<ol class="learn">
<li><b>Talk to our customers first.</b> Ads and emails to people who already bought gave the best CAC of the year (₦8.7K). Keep a monthly customer-only offer.</li>
<li><b>LXN is the hero.</b> 20+ jerseys in December, many in groups of 2–4. Push group and team orders with name printing.</li>
<li><b>Give TikTok a sales test.</b> Move ₦100K of the awareness budget into a conversion campaign with Shopify tracking so we can measure CAC.</li>
<li><b>Fix email sending.</b> Smart Sending off on time-sensitive sends, emails out by 9am, and fewer sends so open rates recover above 30%.</li>
<li><b>Plan the January dip.</b> 29–31 Dec aren't in this report. Expect a quiet early January and plan a payday push for the last week.</li></ol>''')
CSS=open('style.css').read()
open('report.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
print(len(pages))
