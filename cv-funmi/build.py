import sys
head=open('../cv/cv.html').read(); head=head[:head.index('<body>')]
def page(title, tagline, summary, exp, skills, extra_certs):
    hd=head.replace('David Mgbolu Awele CV',title)
    return hd+f'''<body><div class="page">
<header>
<h1>FUNMILAYO DEBORAH OBEBE</h1>
<div class="title">{tagline}</div>
<div class="contact">+234 707 212 6801 &nbsp;|&nbsp; funmilayoobebe@gmail.com &nbsp;|&nbsp; linkedin.com/in/funmilayo-obebe-a073a5198 &nbsp;|&nbsp; Lagos, Nigeria</div>
</header>
<h2>Professional Summary</h2>
<p>{summary}</p>
{exp}
<h2>Education</h2>
<div class="role"><span>Higher National Diploma (HND), Food Technology</span><span>Mar 2025</span></div>
<div class="sub"><span>Yaba College of Technology, Yaba, Lagos</span><span></span></div>
<div class="role"><span>Ordinary National Diploma (OND), Food Technology</span><span>May 2022</span></div>
<div class="sub"><span>Yaba College of Technology, Yaba, Lagos</span><span></span></div>
<h2>Certifications &amp; Training</h2>
<div class="grid">
{extra_certs}
</div>
<h2>Core Skills</h2>
<div class="grid">
{skills}
</div>
</div></body></html>'''

def job(t,d,org,loc,bul):
    return f'<div class="job"><div class="role"><span>{t}</span><span>{d}</span></div><div class="sub"><span>{org}</span><span>{loc}</span></div><ul>'+''.join(f'<li>{b}</li>' for b in bul)+'</ul></div>'

certs_order_general=['Flight Dispatch – Lagos Aviation Academy (Jul 2026)','Social Media Marketing – Udemy','Foundations of Project Management – Coursera','Food &amp; Beverage Certification – Dowen Food &amp; Beverage (Feb 2021)']
C=lambda L:'\n'.join(f'<div>{c}</div>' for c in L)

# ---------- General version ----------
gen_exp=''.join(['<h2>Work Experience</h2>',
job('Social Media Manager &amp; Digital Content Creator','Aug 2025 – Jan 2026','Looppklicka','Remote',[
 'Created and published daily content on sports, music, celebrity news and social trends, reporting breaking stories and viral topics in real time.',
 'Wrote punchy captions and headlines that increased reach, shares and audience interaction.',
 'Tracked trending conversations across platforms to keep content timely, relatable and ahead of competitors.']),
job('Social Media Manager','Oct 2024 – Jul 2025','Yoruba2theWorld','Remote',[
 'Planned and executed social media strategies across Facebook, Instagram, X (Twitter) and LinkedIn to grow brand awareness.',
 'Managed content creation, scheduling and posting; reviewed analytics and adjusted strategy to improve reach and follower growth.',
 'Engaged with followers and answered enquiries promptly, building an active, loyal online community.']),
job('Social Media Manager (Trainee)','Oct 2024 – Jul 2025','The Yoruba Times','Remote',[
 'Optimised WordPress articles for SEO and social sharing, and kept a consistent brand voice across the website and social channels.',
 'Monitored performance metrics across all platforms and used insights to refine content plans.']),
job('Front Desk Officer &amp; Legal Secretary','Jan 2024 – Aug 2024','Oluwakemi Balogun &amp; Co.','Lagos Island, Lagos',[
 'Welcomed clients and visitors, creating a professional first impression and directing enquiries to the right lawyer.',
 'Managed correspondence, calls, courier services, scanning and document filing with strict confidentiality.',
 'Supported the firm\'s marketing and promotional campaigns.']),
job('Front Desk Officer','Feb 2022 – Jan 2023','Isglo Hotels','Ikoyi, Lagos',[
 'Handled guest check-ins, check-outs and enquiries on Oracle Opera PMS, delivering friendly, efficient service.',
 'Coordinated meetings, travel logistics and accommodation; managed supplies, inventory and administrative records.']),
job('Cashier','Apr 2018 – Mar 2019','Eat-Rite','Akure, Ondo State',[
 'Guided customers through the menu and processed cash, cheque and card payments accurately within cash limits.']),
])
gen_skills=C(['<b>Social Media:</b> Strategy, Content Planning, Community Management, Trend Monitoring, Analytics',
 '<b>Content:</b> Graphics, Short-form Video &amp; Reels, Captions &amp; Headlines, WordPress &amp; SEO Basics',
 '<b>Customer &amp; Admin:</b> Client Relations, CRM, Front Desk Operations, Scheduling, Records Management',
 '<b>Tools:</b> Canva, CapCut, Buffer, Meta Business Suite, Google Analytics, Microsoft Office, Oracle Opera PMS',
 '<b>Personal:</b> Communication, Persuasion, Problem-Solving, Time Management, Confidentiality',
 '<b>Interests:</b> Singing, Marketing, Wig Making'])
open('cv-general.html','w').write(page('Funmilayo Obebe CV',
 'Social Media Manager &amp; Digital Content Creator | Customer Relations · Front Desk Operations',
 'Versatile, people-focused professional with 3+ years of experience across social media management, digital content creation, customer service and front desk operations. Skilled at planning and publishing engaging content, growing online communities and reading analytics to sharpen strategy, alongside hands-on experience welcoming clients, managing records and handling payments. A confident communicator and problem-solver who brings energy, organisation and a strong eye for what audiences and customers want.',
 gen_exp, gen_skills, C(certs_order_general)))

# ---------- Sales associate version ----------
s_exp=''.join(['<h2>Customer Service &amp; Sales Experience</h2>',
job('Front Desk Officer &amp; Legal Secretary','Jan 2024 – Aug 2024','Oluwakemi Balogun &amp; Co.','Lagos Island, Lagos',[
 'Welcomed clients professionally, handled calls and enquiries, and directed each client to the right service.',
 'Supported marketing and promotional campaigns to attract and retain clients.']),
job('Front Desk Officer','Feb 2022 – Jan 2023','Isglo Hotels','Ikoyi, Lagos',[
 'Served as the first point of contact for guests, handling check-ins, check-outs and enquiries with warm, efficient service.',
 'Recommended rooms and services to suit guest needs, using Oracle Opera PMS to manage bookings accurately.',
 'Coordinated meetings, travel and accommodation; managed stock, supplies and administrative records.']),
job('Cashier','Apr 2018 – Mar 2019','Eat-Rite','Akure, Ondo State',[
 'Used strong menu and product knowledge to help customers choose and suggest add-ons that suited their tastes.',
 'Processed cash, cheque and card payments accurately, balanced takings and stayed within cash limits.',
 'Kept service friendly and fast during busy periods, encouraging repeat visits.']),
'<h2>Digital Marketing Experience</h2>',
job('Social Media Manager &amp; Digital Content Creator','Aug 2025 – Jan 2026','Looppklicka','Remote',[
 'Created daily content and persuasive captions that grew reach and engagement, building strong instincts for what makes people act.']),
job('Social Media Manager','Oct 2024 – Jul 2025','Yoruba2theWorld &amp; The Yoruba Times','Remote',[
 'Grew brand awareness across Facebook, Instagram, X and LinkedIn; answered customer enquiries and built loyal online communities.',
 'Tracked performance metrics and adjusted strategy based on what customers responded to.']),
])
s_skills=C(['<b>Sales:</b> Customer Needs Assessment, Product Recommendations, Upselling, Persuasive Communication',
 '<b>Customer Service:</b> Greeting &amp; Assisting Customers, Handling Enquiries &amp; Complaints, Building Repeat Business',
 '<b>Transactions:</b> Cash Handling, Card &amp; Cheque Payments, Balancing Takings, Stock &amp; Inventory Records',
 '<b>Promotion:</b> Social Media Marketing, Product Content &amp; Graphics (Canva, CapCut), Meta Business Suite',
 '<b>Systems:</b> CRM, Oracle Opera PMS, Microsoft Office, Google Analytics',
 '<b>Personal:</b> Friendly &amp; Confident, Team Player, Time Management, Reliable Under Pressure'])
open('cv-sales.html','w').write(page('Funmilayo Obebe Sales CV',
 'Sales Associate | Customer Service · Cash Handling · Product Promotion',
 'Friendly, persuasive and customer-focused professional with 3+ years of experience in customer service, front desk operations, cashiering and digital marketing. Experienced at welcoming customers, understanding what they need and recommending the right product or service, while handling payments accurately and keeping records in order. Brings social media marketing skills that help promote products and build loyal customers. Eager to help a retail or sales team hit its targets and deliver an excellent customer experience.',
 s_exp, s_skills, C(['Food &amp; Beverage Certification – Dowen Food &amp; Beverage (Feb 2021)','Social Media Marketing – Udemy','Foundations of Project Management – Coursera','Flight Dispatch – Lagos Aviation Academy (Jul 2026)'])))
