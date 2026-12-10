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
 'Posted daily content on sports, music, celebrity news and trends, sharing breaking and viral stories as they happened.',
 'Wrote catchy captions and headlines that got more people to see, share and comment.',
 'Kept an eye on what people were talking about online so our posts stayed fresh and relatable.']),
job('Social Media Manager','Oct 2024 – Jul 2025','Yoruba2theWorld','Remote',[
 'Planned and ran the brand\'s pages on Facebook, Instagram, X (Twitter) and LinkedIn to help more people know the brand.',
 'Created, scheduled and posted content, then checked the results and made changes to reach more people and gain followers.',
 'Replied to followers and answered questions quickly, building a friendly and loyal online community.']),
job('Social Media Manager (Trainee)','Oct 2024 – Jul 2025','The Yoruba Times','Remote',[
 'Set up WordPress articles so they were easy to find on Google and share online, keeping the same brand voice everywhere.',
 'Checked how posts performed on each platform and used what I learned to plan better content.']),
job('Front Desk Officer &amp; Legal Secretary','Jan 2024 – Aug 2024','Oluwakemi Balogun &amp; Co.','Lagos Island, Lagos',[
 'Welcomed clients and visitors warmly and pointed them to the right lawyer.',
 'Handled letters, phone calls, deliveries, scanning and filing, and kept client information private.',
 'Helped with the firm\'s marketing and promotions.']),
job('Front Desk Officer','Feb 2022 – Jan 2023','Isglo Hotels','Ikoyi, Lagos',[
 'Checked guests in and out and answered their questions using Oracle Opera, always with a smile.',
 'Arranged meetings, travel and rooms, and kept track of supplies, stock and office records.']),
job('Cashier','Apr 2018 – Mar 2019','Eat-Rite','Akure, Ondo State',[
 'Helped customers choose from the menu and took cash, cheque and card payments accurately.']),
])
gen_skills=C(['<b>Social Media:</b> Planning Posts, Growing Pages, Replying to Followers, Spotting Trends, Checking Results',
 '<b>Content:</b> Graphics, Short Videos &amp; Reels, Captions &amp; Headlines, WordPress',
 '<b>Customer &amp; Office:</b> Customer Service, Front Desk, Booking &amp; Scheduling, Keeping Records',
 '<b>Tools:</b> Canva, CapCut, Buffer, Meta Business Suite, Google Analytics, Microsoft Office, Oracle Opera PMS',
 '<b>Personal:</b> Good Communicator, Convincing, Solves Problems, Organised, Trustworthy',
 '<b>Interests:</b> Singing, Marketing, Wig Making'])
open('cv-general.html','w').write(page('Funmilayo Obebe CV',
 'Social Media Manager &amp; Content Creator | Customer Service · Front Desk',
 'Friendly, hard-working person with 3+ years of experience in social media, content creation, customer service and front desk work. I plan and post content people enjoy, grow online pages and use the numbers to see what works. I have also welcomed clients, kept records and handled payments. I communicate well, stay organised and always try to give people a great experience.',
 gen_exp, gen_skills, C(certs_order_general)))

# ---------- Sales associate version ----------
s_exp=''.join(['<h2>Customer Service &amp; Sales Experience</h2>',
job('Front Desk Officer &amp; Legal Secretary','Jan 2024 – Aug 2024','Oluwakemi Balogun &amp; Co.','Lagos Island, Lagos',[
 'Welcomed clients, answered calls and questions, and pointed each client to the right person.',
 'Helped with marketing and promotions to bring in new clients and keep existing ones.']),
job('Front Desk Officer','Feb 2022 – Jan 2023','Isglo Hotels','Ikoyi, Lagos',[
 'Was the first face guests saw, checking them in and out and answering questions warmly and quickly.',
 'Suggested rooms and services that suited each guest, and managed bookings on Oracle Opera.',
 'Arranged meetings, travel and rooms, and kept track of stock, supplies and records.']),
job('Cashier','Apr 2018 – Mar 2019','Eat-Rite','Akure, Ondo State',[
 'Knew the menu well, helped customers choose and suggested extras they would enjoy.',
 'Took cash, cheque and card payments accurately and made sure the money balanced at the end of each shift.',
 'Stayed friendly and quick during busy times, so customers kept coming back.']),
'<h2>Digital Marketing Experience</h2>',
job('Social Media Manager &amp; Digital Content Creator','Aug 2025 – Jan 2026','Looppklicka','Remote',[
 'Posted daily content and catchy captions that got people talking, and learned what makes people take action.']),
job('Social Media Manager','Oct 2024 – Jul 2025','Yoruba2theWorld &amp; The Yoruba Times','Remote',[
 'Helped more people discover the brand on Facebook, Instagram, X and LinkedIn, and answered customer questions online.',
 'Checked how posts performed and changed our approach based on what customers liked.']),
])
s_skills=C(['<b>Sales:</b> Understanding What Customers Need, Recommending Products, Suggesting Extras, Closing the Sale',
 '<b>Customer Service:</b> Welcoming Customers, Answering Questions, Handling Complaints Calmly, Building Loyal Customers',
 '<b>Money &amp; Stock:</b> Handling Cash, Card &amp; Cheque Payments, Balancing the Till, Keeping Stock Records',
 '<b>Promotion:</b> Social Media Marketing, Product Posts &amp; Graphics (Canva, CapCut), Meta Business Suite',
 '<b>Systems:</b> CRM, Oracle Opera PMS, Microsoft Office, Google Analytics',
 '<b>Personal:</b> Friendly &amp; Confident, Team Player, Organised, Calm Under Pressure'])
open('cv-sales.html','w').write(page('Funmilayo Obebe Sales CV',
 'Sales Associate | Customer Service · Cash Handling · Product Promotion',
 'Friendly, confident and customer-loving person with 3+ years of experience in customer service, front desk work, cashiering and social media. I enjoy welcoming people, finding out what they need and helping them pick the right thing. I handle money carefully and keep good records. I also know how to promote products online. I\'m ready to help a sales team hit its targets and keep customers happy.',
 s_exp, s_skills, C(['Food &amp; Beverage Certification – Dowen Food &amp; Beverage (Feb 2021)','Social Media Marketing – Udemy','Foundations of Project Management – Coursera','Flight Dispatch – Lagos Aviation Academy (Jul 2026)'])))

# ---------- HR version ----------
h_exp=''.join(['<h2>Admin &amp; People Experience</h2>',
job('Front Desk Officer &amp; Legal Secretary','Jan 2024 – Aug 2024','Oluwakemi Balogun &amp; Co.','Lagos Island, Lagos',[
 'Kept client files and private documents safe, organised and confidential.',
 'Handled letters, emails, phone calls and deliveries, making sure every message reached the right person.',
 'Welcomed clients and visitors warmly and helped keep the office running smoothly.',
 'Helped with the firm\'s marketing and promotions.']),
job('Front Desk Officer','Feb 2022 – Jan 2023','Isglo Hotels','Ikoyi, Lagos',[
 'Arranged meetings, travel and rooms for guests and staff, keeping schedules on track.',
 'Kept office records, supplies and stock up to date and easy to find.',
 'Answered questions and solved problems calmly, using Oracle Opera to manage bookings.']),
job('Cashier','Apr 2018 – Mar 2019','Eat-Rite','Akure, Ondo State',[
 'Served customers with care, handled payments accurately and worked well with the team on busy shifts.']),
'<h2>Communications Experience</h2>',
job('Social Media Manager &amp; Digital Content Creator','Aug 2025 – Jan 2026','Looppklicka','Remote',[
 'Wrote clear, catchy posts and captions every day, building strong writing and communication skills.']),
job('Social Media Manager','Oct 2024 – Jul 2025','Yoruba2theWorld &amp; The Yoruba Times','Remote',[
 'Planned and ran the brand\'s pages, kept a friendly, consistent voice and replied to people\'s questions quickly.',
 'Checked how posts performed and used what I learned to plan better content, skills I can bring to employer branding and staff communication.']),
])
h_skills=C(['<b>People:</b> Welcoming New People, Listening, Answering Staff Questions, Building Good Working Relationships',
 '<b>Admin:</b> Keeping Staff &amp; Office Records, Filing, Scheduling Meetings &amp; Interviews, Handling Letters &amp; Emails',
 '<b>Trust:</b> Keeping Information Private, Professional, Fair and Dependable',
 '<b>Communication:</b> Clear Writing, Phone &amp; Email Etiquette, Internal Updates, Social Media for Hiring',
 '<b>Tools:</b> Microsoft Office (Word, Excel, Outlook), Google Workspace, Canva, Oracle Opera',
 '<b>Personal:</b> Organised, Calm Under Pressure, Good at Solving Problems, Team Player'])
open('cv-hr.html','w').write(page('Funmilayo Obebe HR CV',
 'HR Assistant | Administration · Records &amp; Confidentiality · People Support',
 'Organised, friendly and trustworthy person with 3+ years of experience in front desk, office admin, customer service and communications. I have kept private files safe, managed schedules and records, and been the first person clients and visitors meet. I enjoy helping people, solving everyday problems and keeping things running smoothly. I\'m ready to support an HR team with recruitment, staff records and making every employee feel welcome.',
 h_exp, h_skills, C(['Foundations of Project Management – Coursera','Social Media Marketing – Udemy','Food &amp; Beverage Certification – Dowen Food &amp; Beverage (Feb 2021)','Flight Dispatch – Lagos Aviation Academy (Jul 2026)'])))

# ---------- Receptionist version ----------
r_exp=''.join(['<h2>Front Desk &amp; Reception Experience</h2>',
job('Front Desk Officer &amp; Legal Secretary','Jan 2024 – Aug 2024','Oluwakemi Balogun &amp; Co.','Lagos Island, Lagos',[
 'Greeted every client and visitor with a warm smile and made a great first impression for the firm.',
 'Answered phone calls, took clear messages and directed each person to the right lawyer.',
 'Handled letters, deliveries, scanning and filing, and kept client information private.',
 'Helped with the firm\'s marketing and promotions.']),
job('Front Desk Officer','Feb 2022 – Jan 2023','Isglo Hotels','Ikoyi, Lagos',[
 'Checked guests in and out and answered their questions quickly and politely using Oracle Opera.',
 'Answered incoming calls, sent out mail and kept the front desk neat and well organised.',
 'Booked meetings, travel and rooms, and kept track of office supplies and records.',
 'Stayed calm and helpful when guests had complaints, making sure they left happy.']),
job('Cashier','Apr 2018 – Mar 2019','Eat-Rite','Akure, Ondo State',[
 'Welcomed customers, helped them choose from the menu and took payments accurately.']),
'<h2>Other Experience</h2>',
job('Social Media Manager &amp; Content Creator','Oct 2024 – Jan 2026','Looppklicka, Yoruba2theWorld &amp; The Yoruba Times','Remote',[
 'Ran social media pages, replied to people\'s questions quickly and kept a friendly, professional tone, building strong communication skills.']),
])
r_skills=C(['<b>Front Desk:</b> Greeting Visitors, Answering Calls, Taking Messages, Booking Appointments, Check-in &amp; Check-out',
 '<b>Office:</b> Handling Letters &amp; Deliveries, Filing &amp; Scanning, Keeping Records, Managing Supplies',
 '<b>Customer Care:</b> Friendly Service, Handling Complaints Calmly, Keeping Information Private',
 '<b>Tools:</b> Oracle Opera, Microsoft Office, Canva, Meta Business Suite',
 '<b>Personal:</b> Well Presented, Clear Speaker, Organised, Patient, Reliable, Team Player',
 '<b>Interests:</b> Singing, Marketing, Wig Making'])
open('cv-receptionist.html','w').write(page('Funmilayo Obebe Receptionist CV',
 'Receptionist | Front Desk · Customer Care · Office Admin',
 'Warm, well-organised receptionist with 3+ years of front desk and customer service experience in a hotel, a law firm and a restaurant. I love welcoming people, answering calls, sorting out questions and keeping the front office neat and running smoothly. I stay calm when things get busy, keep private information safe and always try to make every visitor feel at home.',
 r_exp, r_skills, C(['Food &amp; Beverage Certification – Dowen Food &amp; Beverage (Feb 2021)','Foundations of Project Management – Coursera','Social Media Marketing – Udemy','Flight Dispatch – Lagos Aviation Academy (Jul 2026)'])))
