def F(x): return f"₦{x:,.0f}"
def N(x):
    if x>=1e6: return f"₦{x/1e6:.1f}M"
    return f"₦{round(x/1e3):,}K"
pages=[]
def page(sec,num,body,cls=""):
    pages.append(f'<section class="pg {cls}"><header><span>NACK APPAREL · LXN JANUARY PUSH</span><span>{sec}</span><span>{num:02d}</span></header>{body}</section>')
pages.append('''<section class="pg cover"><div class="top"><div>A 3-week plan to sell LXN jerseys: go live, put Tolu's videos on the big pages, spread every piece of content we have, and add Snapchat for the IJGB crowd.</div><div style="text-align:right">Prepared for<br>The NACK team</div></div>
<div class="mid"><b>NACK APPAREL</b><span>Before they fly back.</span></div>
<div class="bot"><h1 style="font-size:150px">LXN<br>January Push</h1><div class="r"><div class="arrow">→</div><div class="when">(30 Dec – 19 Jan)</div><div class="by">By Daniel Mgbolu</div></div></div></section>''')
page("01 / WHERE WE ARE",2,'''<div class="split"><div><p class="lede">LXN on the website in December, and what that tells us.</p><h2>Where<br>we are</h2></div><div class="rule"></div>
<div><span class="pill">December, website</span><div class="stats"><div><b>24</b><small>LXN jerseys sold</small></div><div><b>13</b><small>LXN orders</small></div><div><b>1.8</b><small>Jerseys per order</small></div></div>
<p class="sub">People buy LXN in groups: four orders of 4 jerseys. Each LXN order is worth about ₦170K.</p><hr>
<span class="pill">What we have</span><div class="stats"><div><b>349</b><small>Jerseys on the live listing</small></div><div><b>₦18K</b><small>Meta CAC in December</small></div><div><b>₦96K</b><small>Jersey price</small></div></div>
<p class="sub">We've made far more content than we've posted. Most of Tolu's videos and the creator content have only been posted once, on one platform.</p></div></div>''')
page("02 / THE PLAN",3,'''<div class="head"><h2 class="sm">Five moves, starting now</h2><p>IJGBs fly back in the first two weeks of January. Everything runs at once, so we catch them before they leave.</p></div>
<div class="moves">
<div><em>01</em><h4>Go live</h4><p>Instagram and TikTok Lives three times a week. Try-ons, styling, name printing on camera, and a live-only offer.</p></div>
<div><em>02</em><h4>Big pages</h4><p>Tolu's videos on Instablog9ja and Tunde Ednut, the pages IJGBs scroll, while the ads are running.</p></div>
<div><em>03</em><h4>Spread everything</h4><p>Every video we have, cut for Reels, TikTok, Snapchat, Stories, WhatsApp and email. Nothing posted only once.</p></div>
<div><em>04</em><h4>Snapchat</h4><p>The IJGB platform. New channel, ₦1.5M, aimed at returnees in Lagos and Nigerians abroad.</p></div>
<div><em>05</em><h4>Scale Meta + TikTok</h4><p>₦2M Meta on proven sales ads. ₦1.5M TikTok, now with a sales test so we can measure CAC.</p></div></div>''')
B=[("Meta",2000000,""),("Snapchat",1500000,""),("TikTok",1500000,""),("PR + media tour",1000000,"pr")]
bars="".join(f'<div class="hb"><span>{n}</span><i class="{c}" style="width:{v/2000000*520}px"></i><b>{N(v)}</b></div>' for n,v,c in B)
page("03 / BUDGET",4,f'''<div class="split"><div><p class="lede">₦5M on ads and ₦1M on PR and the media tour, over three weeks.</p><h2>₦6M<br>over 3<br>weeks</h2></div><div class="rule"></div>
<div><span class="pill">Split</span><div style="margin:20px 0 34px">{bars}</div><hr>
<div class="stats small"><div><b>₦5M</b><small>Ads</small></div><div><b>₦1M</b><small>PR + media tour</small></div><div><b>₦286K</b><small>A day, all in</small></div><div><b>6x</b><small>December's ad spend</small></div></div></div></div>''')
W=[("Week 1","Wed 30 Dec – Tue 5 Jan","Detty December finale","New Year parties and the last week IJGBs are in Lagos. Biggest spend. Lives start, first big-page posts.",800,600,600,600),
("Week 2","Wed 6 – Tue 12 Jan","Don't leave without it","Departures. Airport, packing and \"proof I was home\" content. Second big-page posts.",700,525,525,400),
("Week 3","Wed 13 – Tue 19 Jan","Take Nigeria with you","Gift and diaspora angle. Ship abroad, Lagos payday. Spend only on what's working.",500,375,375,0)]
r="".join(f'<tr><td><b style="font-family:DM Sans;font-weight:700">{a}</b><br><span class="mut">{d}</span></td><td><b style="font-family:DM Sans;font-weight:700">{t}</b><br>{x}</td><td>{N(m*1000)}</td><td>{N(s*1000)}</td><td>{N(k*1000)}</td><td>{N(p*1000) if p else "–"}</td><td>{N((m+s+k+p)*1000)}</td></tr>' for a,d,t,x,m,s,k,p in W)
page("03 / BUDGET",5,f'''<div class="head"><h2 class="sm">Week by week</h2><p>Front-loaded while IJGBs are still here. 43% of the money goes in week 1.</p></div>
<table class="wk"><tr><th>Week</th><th>Theme</th><th>Meta</th><th>Snapchat</th><th>TikTok</th><th>PR</th><th>Total</th></tr>{r}
<tr class="tot"><td>3 weeks</td><td></td><td>₦2.0M</td><td>₦1.5M</td><td>₦1.5M</td><td>₦1.0M</td><td>₦6.0M</td></tr></table>
<p class="foot">Week 3 numbers are a ceiling. At the end of week 2 we move money out of any channel above ₦60K CAC and into the best one.</p>''')
page("04 / THE MOVES",6,'''<div class="two"><div><h2 class="sm">01 · Go live</h2><p class="sub" style="margin-bottom:24px">People want to see the jersey on a real body and ask about sizes. A Live does both, and it costs nothing.</p>
<ul class="list"><li><b>3 Lives a week</b> on Instagram and TikTok, 8pm Lagos time: Mon, Wed, Fri.</li><li><b>Try-on and fit:</b> men and women, S to 3XL, green, white and black.</li><li><b>Name printing on camera:</b> print a viewer's name live.</li><li><b>Live-only offer:</b> free name printing on any jersey bought during the Live.</li><li><b>Guests:</b> Tolu and one creator per Live, to bring their followers in.</li></ul></div>
<div><h2 class="sm">02 · Big pages</h2><p class="sub" style="margin-bottom:24px">IJGBs follow Instablog9ja and Tunde Ednut. A post there while our ads run makes LXN feel like the thing everyone is wearing.</p>
<ul class="list"><li><b>Instablog9ja:</b> Tolu's strongest video, week 1, plus a repost or story in week 2.</li><li><b>Tunde Ednut:</b> a different Tolu video, week 1, plus a repost or story in week 2.</li><li><b>Smaller pages:</b> Lagos lifestyle and Detty December pages with the rest of the budget.</li><li><b>Tracking:</b> each page gets its own code (e.g. INSTABLOG, TUNDE) so we see what it sold.</li><li><b>Next step:</b> get rate cards from both pages this week. Rates still to confirm.</li></ul></div></div>''')
page("04 / THE MOVES",7,'''<div class="head"><h2 class="sm">03 · Spread everything</h2><p>We don't need new content. We need the content we have to show up everywhere.</p></div>
<table class="wk"><tr><th>Content we have</th><th>Reels + IG feed</th><th>TikTok</th><th>Snapchat</th><th>Stories + WhatsApp</th><th>Ads</th><th>Email</th></tr>
<tr><td>Tolu's videos</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td>✓ Partnership ads</td><td>✓</td></tr>
<tr><td>Creator / influencer videos</td><td>Collab posts</td><td>Spark Ads</td><td>✓</td><td>✓</td><td>✓ Whitelisted</td><td>–</td></tr>
<tr><td>Product photos + reveal</td><td>✓ Carousel</td><td>✓</td><td>✓</td><td>✓</td><td>✓ Catalogue</td><td>✓</td></tr>
<tr><td>Customer photos + group orders</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td>✓ Social proof</td><td>✓</td></tr>
<tr><td>Live recordings</td><td>Clip highlights</td><td>Clip highlights</td><td>✓</td><td>✓</td><td>–</td><td>–</td></tr></table>
<p class="foot">Rule: every video gets 9:16 cuts at 6, 15 and 30 seconds and goes on every platform within 48 hours. Aim for 3 posts a day across platforms for 3 weeks, about 60 posts from what we already have. Email goes to all 2,560 subscribers twice a week, with Smart Sending off.</p>''')
page("04 / THE MOVES",8,'''<div class="two"><div><h2 class="sm">04 · Snapchat</h2><p class="sub" style="margin-bottom:24px">IJGBs and young Lagos live on Snapchat. We've never advertised there, so ads cost less and stand out more.</p>
<ul class="list"><li><b>Who:</b> 18–35, Lagos and Abuja, plus Nigerians in the UK, US and Canada.</li><li><b>What:</b> full-screen Snap Ads and Story Ads from Tolu's videos and creator clips. Swipe up to the LXN page.</li><li><b>Before we spend:</b> install the Snapchat app on Shopify so the Snap Pixel tracks purchases.</li><li><b>Test:</b> ₦200K in the first 3 days across 4–5 videos, then scale the best two.</li></ul></div>
<div><h2 class="sm">05 · Meta + TikTok</h2><p class="sub" style="margin-bottom:24px">Meta is our proven sales channel. TikTok has only run awareness, so we add a sales test to measure it.</p>
<ul class="list"><li><b>Meta, ₦2M:</b> 70% sales ads (catalogue, partnership ads with Tolu, retargeting site visitors and engagers), 30% customers and lookalikes.</li><li><b>TikTok, ₦1.5M:</b> ₦1M Spark Ads for reach, ₦500K sales campaign with the TikTok pixel on Shopify, our first measurable TikTok CAC.</li><li><b>Diaspora:</b> one ad set per platform aimed abroad, with delivery to the UK, US and Canada clearly stated.</li></ul></div></div>''')
# projections
J=96000; JPO=1.8; AOV=170000; S=6000000
sc=[("Floor","New channels underperform",60000),("Target","Meta holds near December, new channels ~₦35–40K",35000),("Stretch","Big pages + Lives take off",25000)]
r=""
for n,d,c in sc:
    o=S/c; j=o*JPO; rev=o*AOV
    r+=f'<tr class="{"target" if n=="Target" else ""}"><td>{n}<br><span class="mut">{d}</span></td><td>{N(c)}</td><td>{o:,.0f}</td><td>{j:,.0f}</td><td>{j/21:,.0f}</td><td>{N(rev)}</td><td>{rev/S:.1f}x</td></tr>'
page("05 / PROJECTION",9,f'''<div class="head"><h2 class="sm">What ₦6M should sell</h2><p>We're aiming for the target: about 300 jerseys and ₦29M in sales from ₦6M.</p></div>
<table class="wk"><tr><th>Scenario</th><th>Blended CAC</th><th>Orders</th><th>Jerseys</th><th>Jerseys a day</th><th>Sales</th><th>Return on ₦6M</th></tr>{r}</table>
<p class="foot">Blended CAC = all ₦6M (ads + PR) ÷ orders. Assumes 1.8 jerseys and about ₦170K per order, our December LXN average. Sales include name printing and delivery. For scale: December sold 24 jerseys on the website from ₦1M spend across all products. The target is a big jump, so week 1 numbers decide whether we keep going at this level.</p>''')
C=[("Meta",2000000,25000,"December was ₦18K. Expect it to rise at 6x the spend."),("Snapchat",1500000,40000,"New channel, no history. Cheaper reach, untested conversion."),("TikTok",1500000,45000,"Only ₦500K is a sales campaign. The rest is reach that helps the others."),("PR + media tour",1000000,50000,"Tracked through page-specific codes. Also lifts every other channel.")]
r="";to=0
for n,s,c,why in C:
    o=s/c; to+=o; r+=f'<tr><td>{n}</td><td>{N(s)}</td><td>{N(c)}</td><td>{o:,.0f}</td><td>{o*JPO:,.0f}</td><td>{N(o*AOV)}</td><td class="mut">{why}</td></tr>'
page("05 / PROJECTION",10,f'''<div class="head"><h2 class="sm">Targets by channel</h2><p>The target scenario, channel by channel. These are the numbers we check every week.</p></div>
<table class="wk">{'<tr><th>Channel</th><th>Spend</th><th>Target CAC</th><th>Orders</th><th>Jerseys</th><th>Sales</th><th>Why this CAC</th></tr>'}{r}
<tr class="tot"><td>Total</td><td>₦6.0M</td><td>{N(S/to)}</td><td>{to:,.0f}</td><td>{to*JPO:,.0f}</td><td>{N(to*AOV)}</td><td></td></tr></table>
<p class="foot">Lives, email and WhatsApp aren't counted here. Any sales from them come on top.</p>''')
page("06 / RUNNING IT",11,'''<div class="two"><div><h2 class="sm">Rules</h2><p class="sub" style="margin-bottom:24px">So we don't burn ₦6M finding out what doesn't work.</p>
<ul class="list"><li><b>Kill:</b> any ad with ₦100K spent and no sale is switched off.</li><li><b>Move:</b> any channel above ₦60K CAC after ₦500K spend loses budget to the best channel.</li><li><b>Scale:</b> any ad under ₦20K CAC gets 20% more budget every 2 days.</li><li><b>Refresh:</b> new videos every week, so the same people don't see the same ad 10 times.</li></ul></div>
<div><h2 class="sm">Tracking</h2><p class="sub" style="margin-bottom:24px">Every naira traced to a sale.</p>
<ul class="list"><li><b>Pixels:</b> Meta (live), TikTok and Snapchat pixels installed on Shopify before day 1.</li><li><b>Links:</b> a UTM link for every channel and every creator.</li><li><b>Codes:</b> one code per big page and creator.</li><li><b>Check-in:</b> every Monday, a one-page update on spend, orders, jerseys and CAC by channel.</li><li><b>Stock:</b> daily size check on the 349 live jerseys. Move the draft stock onto the live listing before sizes sell out.</li></ul></div></div>''')
page("06 / RUNNING IT",12,'''<div class="head"><h2 class="sm">The next 48 hours</h2><p>What has to happen before the money goes out.</p></div>
<table class="wk"><tr><th></th><th>Task</th><th>Owner</th><th>By</th></tr>
<tr><td>01</td><td>Approve the ₦6M budget and the channel split</td><td>Management</td><td>Tue 29 Dec</td></tr>
<tr><td>02</td><td>Get rate cards and book Instablog9ja + Tunde Ednut for week 1</td><td>Marketing</td><td>Wed 30 Dec</td></tr>
<tr><td>03</td><td>Set up a Snapchat Ads account, install Snapchat + TikTok pixels on Shopify</td><td>E-commerce</td><td>Wed 30 Dec</td></tr>
<tr><td>04</td><td>Pull every LXN video; cut 6/15/30s 9:16 versions of the top 10</td><td>Content</td><td>Thu 31 Dec</td></tr>
<tr><td>05</td><td>Tolu: approve his videos for the big pages and partnership ads</td><td>Tolu</td><td>Wed 30 Dec</td></tr>
<tr><td>06</td><td>First Live: try-on + name printing, 8pm</td><td>Content + Showroom</td><td>Wed 30 Dec</td></tr>
<tr><td>07</td><td>Launch Meta, TikTok and Snapchat campaigns with codes and UTM links</td><td>Marketing</td><td>Thu 31 Dec</td></tr>
<tr><td>08</td><td>Email + WhatsApp broadcast: "Don't leave Lagos without your LXN"</td><td>Marketing</td><td>Thu 31 Dec</td></tr></table>''')
CSS=open('style.css').read()
open('deck.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
