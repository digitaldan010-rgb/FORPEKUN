"""Builds every guideline page, the brand board and the social templates.
usage: boards.py <out dir> '<json: image name -> url>' [dc]   (dc = canvas files, otherwise plain html)"""
import sys,json,html as HT; from kit import *
OUT,IMG=sys.argv[1],json.loads(sys.argv[2]); DC='dc' in sys.argv[3:]; PAGES=[]
F='"Hanken Grotesk",Arial,sans-serif'
def H(t,x,y,s,c,w=None,lh=1.0,st=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;{f"width:{w}px;" if w else "white-space:nowrap;"}font-family:\'TCC Stone\',Arial Black,sans-serif;font-size:{s}px;line-height:{lh};color:{c};{st}">{t}</div>'
def T(t,x,y,s,c,w=None,wt=500,lh=1.4,st=''): return f"<div style=\"position:absolute;left:{x}px;top:{y}px;{f'width:{w}px;' if w else 'white-space:nowrap;'}font-family:'Hanken Grotesk',Arial,sans-serif;font-weight:{wt};font-size:{s}px;line-height:{lh};color:{c};{st}\">{t}</div>"
def A(x,y,inner,st=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;{st}">{inner}</div>'
def B(x,y,w,h,bg,inner='',st=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};overflow:hidden;{st}">{inner}</div>'
def I(n,x,y,w=None,h=None,alt='',st=''): return f'<img src="{IMG[n]}" alt="{alt}" style="position:absolute;left:{x}px;top:{y}px;{f"width:{w}px;" if w else ""}{f"height:{h}px;" if h else ""}max-width:none;{st}">'
def page(n,w,h,bg,*body): PAGES.append((n,w,h,bg,''.join(body)))
L=96
def contrast(a,b):
    f=lambda h:sum(k*(v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4) for k,v in zip((.2126,.7152,.0722),[int(h[i:i+2],16)/255 for i in(1,3,5)])); x,y=sorted((f(a),f(b)),reverse=True); return (x+.05)/(y+.05)
# 1
page('01 Cover',1920,1080,RED,crop(1920,1080,LINEN,SUN,'none',2060,1500,600,'position:absolute;left:0;top:0'),A(L,L,logo(LINEN,SUN,400)),T('Brand guidelines',L,942,34,CAVE,wt=700))
# 2
page('02 Why we exist',1920,1080,CAVE,H('The first<br>thing you<br>say is what<br>you wear.',L,80,172,LINEN),
 T('Before a name, before hello, people read your clothes. So we make clothes worth reading. Every person in The Cool Christian is a walking billboard for Christ: bright, sure of themselves and not hiding it.',1250,96,32,LINEN,574),
 T('Be not conformed to this world: but be ye transformed.<br>Romans 12:2',1250,500,32,SUN,574,700),A(0,920,svg(1920,160,pattern(12,1,160,FULL,seed=8))))
# 3
mk=lambda c,ac,cx,cy,w:put(MARK,c,ac,cx,cy,w=w)
page('03 The mark',1920,1080,LINEN,H('One picture.<br>The whole gospel.',L,80,112,CAVE),svg(1920,1080,mk(RED,SUN,980,680,840)+f'<g stroke="{CAVE}" stroke-width="3" fill="none"><path d="M470 520H640M470 830H838M1500 740H1360"/></g>',st='position:absolute;left:0;top:0'),
 T('The tomb',L,496,40,CAVE,wt=800),T('Where they laid Him.',L,548,30,CAVE,340),T('The open door',L,806,40,CAVE,wt=800),T('Light where a body should be.',L,858,30,CAVE,340),T('The stone',1524,716,40,CAVE,wt=800),T('Rolled away. It is not going back.',1524,768,30,CAVE,300),
 T('He is not here:<br>for he is risen, as he said.<br><b>Matthew 28:6</b>',1284,92,32,CAVE))
# 4
tw=tomb(); lk=unary_union(list(LOGO)); s=1180/(LB[2]-LB[0]); lh=s*(LB[3]-LB[1])
ghost=f'<g transform="translate({L} 330) scale({s:.4f}) translate({-LB[0]:.2f} {-LB[1]:.2f})">{paths(LOGO,"#E39A00",None)}<g transform="translate(208 0)">{paths(tw,CAVE,RED)}</g></g>'
page('04 Inside the name',1920,1080,SUN,H('It was in the name all along.',L,80,104,CAVE),svg(1920,1080,ghost+mk(CAVE,RED,1600,622,400),st='position:absolute;left:0;top:0'),
 T('Look at the two Os in “cool”. The first is the tomb with its door open. The second is the stone.',L,942,32,CAVE,760),T('Lift them out and you have the mark.',1400,942,32,CAVE,424))
# 5
ul=lambda items,x,y,c,w:T(''.join(f'<div style="padding:13px 0">{i}</div>' for i in items),x,y,32,c,w,600,1.3)
page('05 Logo or mark',1920,1080,LINEN,B(960,0,960,1080,RED),H('Say the name',L,80,78,CAVE),H('Let the mark talk',1056,80,78,CAVE),A(L+94,250,logo(RED,SUN,480)),A(1206,268,mark(LINEN,SUN,460)),
 T('Use the full logo when someone is meeting us for the first time.',L,632,32,CAVE,740,700),ul(['Website header and shop front','Neck label and care label','First post, first page, first email'],L,744,CAVE,740),
 T('Use the mark alone when they already know, or when it looks better. That is most of the time.',1056,632,32,CAVE,740,700),ul(['Chest, cap, sleeve and hem','Swing tags, bags, boxes and stickers','Profile photo and corner sign-off'],1056,744,CAVE,740))
# 6
cr=lambda x,bg,c,ac,w,cx,cy:A(x,330,crop(560,560,c,ac,bg,w,cx,cy))
page('06 Go big',1920,1080,GARDEN,H('Blow it up. Cut it off. Keep the door.',L,72,84,LINEN),T('Cropping is how the mark stays fresh. Let the edge slice the tomb or the stone. The whole doorway must always show.',L,186,32,LINEN,1200),
 cr(L,RED,LINEN,SUN,1000,437,290),cr(L+584,SUN,CAVE,RED,760,372,285),cr(L+1168,LINEN,RED,SUN,1400,513,285),T('The tomb bleeds off',L,914,30,LINEN,wt=600),T('The stone rolls off',L+584,914,30,LINEN,wt=600),T('Only the door is left',L+1168,914,30,LINEN,wt=600))
# 7
W0=760; k=W0/(LB[2]-LB[0]); dw=58*k; h0=k*(LB[3]-LB[1]); X,Y=L+dw,300+dw
dr=f'<g fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="9 9"><rect x="{X-dw:.1f}" y="{Y-dw:.1f}" width="{W0+2*dw:.1f}" height="{h0+2*dw:.1f}"/></g>'
door=lambda x,y:f'<path fill="{SUN}" transform="translate({x:.1f} {y:.1f}) scale({k:.4f}) translate(-71 -60)" d="{P(tw[1])}"/>'
page('07 Space and size',1920,1080,LINEN,H('Room to breathe',L,80,104,CAVE),svg(1920,1080,dr+put(LOGO,CAVE,None,X+W0/2,Y+h0/2,w=W0)+door(X-dw,Y+h0/2-40)+door(X+W0,Y+h0/2-40),st='position:absolute;left:0;top:0'),
 T('Leave one doorway of clear space on every side of the logo. The same goes for the mark.',L,870,32,CAVE,760),
 H('How small',1200,300,56,CAVE),A(1200,410,logo(CAVE,None,120)),T('Logo: 120 px wide on screen, 25 mm in print or stitch.',1400,410,30,CAVE,424),A(1200,580,mark(CAVE,None,32)),T('Mark: 24 px wide on screen, 8&nbsp;mm in print, 15&nbsp;mm in stitch.',1400,564,30,CAVE,424),T('Any smaller and the door closes up. Use the mark in place of the logo when space is tight.',1200,870,32,CAVE,624))
# 8
cw=[(RED,LINEN,SUN),(SUN,CAVE,RED),(CAVE,LINEN,SUN),(LINEN,RED,SUN),(GARDEN,LINEN,SUN),(SKY,CAVE,RED),('#FFFFFF','#111111',None),('#111111','#FFFFFF',None)]
page('08 Colourways',1920,1080,CAVE,*[B(480*(i%4),540*(i//4),480,540,b,A(90,150,logo(c,a,300)) if i%2==0 else A(105,180,mark(c,a,270))) for i,(b,c,a) in enumerate(cw)],*[T(n,480*(i%4)+32,540*(i//4)+478,26,(LINEN if b in(GARDEN,CAVE,'#111111') else CAVE),wt=600) for i,((b,_,_),n) in enumerate(zip(cw,['On Risen Red','On First Light','On Cave','On Linen','On Garden','On Sky','One colour','One colour, reversed']))])
# 9
def bad(i,inner,cap,bg='#FFFFFF'): x=L+438*(i%4); y=270+380*(i//4); return B(x,y,414,270,bg,inner,'border-radius:12px;')+T(cap,x,y+286,28,CAVE,wt=600)
M=lambda c,ac,t='':f'<g transform="translate(207 135) {t} translate(-207 -135)">{mk(c,ac,207,135,230)}</g>'; Sv=lambda s:svg(414,270,s)
out=f'<g transform="translate(207 135) scale({230/300}) translate(-150 -100)" fill="none" stroke="{RED}" stroke-width="5"><path d="{P(MARK[0])}{P(MARK[1])}"/></g>'
flip=f'<g transform="translate(414 0) scale(-1 1)">{mk(RED,SUN,207,135,230)}</g>'
page('09 Leave it alone',1920,1080,LINEN,H('Leave it alone',L,80,112,CAVE),bad(0,Sv(M(RED,SUN,'scale(1.45 .72)')),'Don’t stretch it'),bad(1,Sv(M(RED,SUN,'rotate(-28)')),'Don’t tip it over'),bad(2,Sv(out),'Don’t outline it'),bad(3,Sv(flip),'Don’t move the stone'),
 bad(4,Sv(mk(RED,None,207,135,230)+f'<g transform="translate(207 135) scale({230/300}) translate(-150 -100)"><path fill="{SKY}" d="{P(MARK[1])}"/></g>'),'Don’t recolour the door'),bad(5,Sv(M(GARDEN,CAVE)),'Don’t hide it',CAVE),bad(6,Sv(M(RED,'#FFFFFF')+f'<path fill="{CAVE}" d="M171 118h9v14h14v9h-14v28h-9v-28h-14v-9h14z"/>'),'Don’t add to it'),bad(7,Sv(f'<g style="filter:drop-shadow(0 12px 10px rgba(0,0,0,.55))">{M(RED,SUN)}</g>'),'Don’t add shadows'))
# 10
COL=[(RED,'Risen Red','255 59 36','0 88 92 0','Our loudest colour. Lead with it.',CAVE,700),(SUN,'First Light','255 184 28','0 31 95 0','The light in the door.',CAVE,380),(CAVE,'Cave','20 19 18','60 55 55 90','Type and dark backgrounds.',LINEN,280),(LINEN,'Linen','244 240 226','3 3 11 0','The folded grave cloth. Our white.',CAVE,280),(GARDEN,'Garden','0 105 75','90 32 78 22','Seasonal.',LINEN,140),(SKY,'Sky','124 196 255','45 12 0 0','Seasonal.',CAVE,140)]
x=0;b=''
for c,n,rgb,cm,use,t,w in COL:
    small=w<200
    b+=B(x,0,w,1080,c,(H(n.replace(' ','<br>'),32,44,86 if w>=700 else 50,t)+T(f'{use}',32,330,30,t,w-60,600,1.35)+T(f'HEX {c}<br>RGB {rgb}<br>CMYK {cm}',32,900,26,t,w-40)) if not small else f'<div style="position:absolute;left:0;bottom:40px;width:{w}px;writing-mode:vertical-rl;transform:rotate(180deg);display:flex;align-items:center;gap:26px;height:1000px;justify-content:flex-start"><span style="font:400 50px \'TCC Stone\';color:{t}">{n}</span><span style="font:500 26px/1.35 {F.replace(chr(34),chr(39))};color:{t}">{use} HEX {c}<br>RGB {rgb} &nbsp; CMYK {cm}</span></div>'); x+=w
page('10 Colour',1920,1080,CAVE,b)
# 11
PR=[(RED,CAVE),(RED,LINEN),(SUN,CAVE),(CAVE,LINEN),(CAVE,SUN),(CAVE,RED),(LINEN,CAVE),(LINEN,RED),(GARDEN,LINEN),(GARDEN,SUN),(SKY,CAVE),(LINEN,GARDEN)]; NM={c[0]:c[1] for c in COL}
def pr(i,bg,fg): r=contrast(bg,fg); ok=r>=4.5; x=L+438*(i%4); y=270+250*(i//4); return B(x,y,414,226,bg,H('Risen',28,30,84,fg)+T(f'{NM[fg]} on {NM[bg]}<br>{r:.1f} to 1, {"any size" if ok else "big type only"}',30,128,26,CAVE if bg in(RED,LINEN) else fg,wt=600,lh=1.35),'border-radius:12px;'+('border:2px solid #d9d3bd;box-sizing:border-box;' if bg==LINEN else ''))
page('11 Colour pairs',1920,1080,'#FFFFFF',H('Pairs that work',L,80,112,CAVE),*[pr(i,*p) for i,p in enumerate(PR)])
# 12
page('12 TCC Stone',1920,1080,RED,H('Abcdefghi<br>jklmnopq<br>rstuvwxyz<br>0123456789',L,64,218,LINEN,lh=.98),T('TCC Stone. Drawn from our own logo, so every headline looks like it came from us. One weight, one case, set tight.',L,946,32,CAVE,900,600),H('&?!+',1450,926,110,SUN))
# 13
page('13 Type in use',1920,1080,LINEN,H('Shout in Stone.',L,72,150,RED),T('Talk in Hanken Grotesk.',L,252,96,CAVE,wt=700,lh=1.2),
 H('Headline',L,452,40,CAVE),T('TCC Stone. 48 px and up, eight words or fewer. Line height 100%.',L,504,30,CAVE,480),H('Never',L,680,40,CAVE),T('No Stone for paragraphs, prices or buttons. Its small cuts fill in.',L,732,30,CAVE,480),
 *[T(a,716,y,s,CAVE,1100,w,1.3)+T(d,1430,y+(s*1.3-34)/2,26,CAVE,394) for a,d,s,w,y in(('Subheading','ExtraBold 800, 48 px',48,800,452),('Lead paragraph','Medium 500, 32 px',32,500,560),('Body text for product pages','Regular 400, 20 px',20,400,650),('Button or label','Bold 700, 20 px',20,700,718),('Care notes and small print','Medium 500, 16 px',16,500,786))],
 T('Hanken Grotesk is free from Google Fonts. TCC Stone comes with this guide.',716,900,30,CAVE,1108,600))
# 14
page('14 Pattern',1920,1080,LINEN,A(0,0,svg(1920,960,pattern(8,4,240,WIDE,seed=21))),T('The Stone pattern. Eight shapes, all cut from the logo. Loud on purpose.',L,994,32,CAVE,wt=600))
# 15
nm=dict(tomb='Tomb',stone='Stone',door='Door',rise='Risen',cross='Cross',foot='L foot',foot2='J foot',dot='Eye',slit='Slit')
ks=['tomb','stone','door','rise','cross','foot','dot','slit']
page('15 Pattern in use',1920,1080,CAVE,H('Build it from eight shapes',L,80,92,LINEN),*[A(L+218*i,230,svg(194,194,tile(k,0,0,194,*FULL[[0,1,3,1,0,3,1,0][i]])))+T(nm[k],L+218*i,438,26,LINEN,wt=600) for i,k in enumerate(ks)],
 A(L,560,svg(560,280,pattern(8,2,70,FULL,seed=5,y0=70))),A(L+584,560,svg(560,280,pattern(8,4,70,WIDE,seed=11))),A(L+1168,560,svg(560,280,pattern(4,2,140,TONE,seed=2),bg=RED)),
 T('<b>Strip.</b> One or two rows along an edge. Posters, posts, tape.',L,866,30,LINEN,520),T('<b>All over.</b> Linings, tissue, lounge sets, backdrops.',L+584,866,30,LINEN,520),T('<b>Tone on tone.</b> Same colour, two shades. When you want quiet.',L+1168,866,30,LINEN,520))
# 16
page('16 People',1920,1080,CAVE,B(0,0,440,1080,RED,I('braids-bw',-206,190,h=1000,alt='Woman with long braids looking straight at the camera')),B(440,0,600,1080,SUN,I('joy-dots',-116,0,h=1080,alt='Laughing woman printed in billboard dots')),B(1040,0,420,1080,GARDEN,I('cap-bw',-250,170,h=1000,alt='Man in a cap looking up')),
 H('One face.<br>One look.<br>One loud<br>colour.',1500,80,70,LINEN),T('Real people who look like our people. Straight at the camera, or up.',1500,420,28,LINEN,340),T('Black and white cut-out on flat brand colour. Or print them in billboard dots, because that is what we are.',1500,580,28,LINEN,340),T('No stock smiles, no praying hands, no sunset crosses.',1500,848,28,SUN,340,700))
# 17
SAY=['He is not here.','Grave: empty.','The stone moved. So do we.','Not of this world. Dressed for it.','Ask me about Sunday.']
page('17 Voice',1920,1080,SKY,H('<br>'.join(SAY),L,80,96,CAVE,lh=1.16),T('Short. Sure. A little cheeky.',L,752,48,CAVE,wt=800),T('We talk like the friend who invites you, not the one who corrects you. We say His name plainly. We never shame, never beg, never explain the joke.',L,826,32,CAVE,820),T('<b>We say</b><br>“Wear it out loud.”<br>“Come as you are.”',1130,760,32,CAVE,360,500,1.5),T('<b>We don’t say</b><br>“Turn or burn.”<br>“Blessed and highly favoured drip.”',1500,760,32,CAVE,360,500,1.5))
# 18-21
fill='object-fit:cover;'
page('18 Bag and tags',1920,1080,SUN,I('bag',0,0,840,1080,'Red shopping bag with the mark cropped large',fill),I('tags',840,0,1080,1080,'Two swing tags, one with the logo and one with only the mark',fill))
page('19 Billboard',1920,1080,SKY,I('board',0,0,1920,1080,'Billboard reading He is not here',fill))
page('20 Wear it',1920,1080,SKY,B(0,0,960,1080,SKY,I('guy-tee',20,-20,h=1145,alt='Man wearing a tee with the mark on the chest')),I('cap',960,0,960,1080,'Black cap with the mark on the front',fill))
page('21 Cards',1920,1080,SKY,I('cards',0,0,1920,1080,'Business cards, one side only the mark',fill))
# social
GR='<svg aria-hidden="true" viewBox="0 0 1080 1350" style="position:absolute;left:0;top:0;width:1080px;height:1350px;mix-blend-mode:overlay;opacity:.42"><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  1.6 0 0 0 -.45"/></filter><rect width="1080" height="1350" filter="url(#gr)"/></svg>'
def social():
    S=[]
    S.append(('Social 1 Portrait',GARDEN,H('Ris',-16,-54,664,SUN,lh=1)+I('braids-bw',-4,110,h=1352,alt='Woman with long braids')+H('en',132,872,640,SUN,lh=1)+T('He is<br>not here:<br>for he is<br>risen, as<br>he said.<br><b>Matthew<br>28:6</b>',48,600,32,LINEN,lh=1.3)+A(896,640,mark(LINEN,SUN,136))+GR))
    S.append(('Social 2 Drop',GARDEN,svg(1080,1350,f'<g transform="translate(60 60)">{stamp(960,1230,24,RED)}<g mask="url(#st9601230)">{put(MARK,"#EB2F18",RED,560,690,w=1240)}</g></g>',st='position:absolute;left:0;top:0')+A(140,128,mark(LINEN,SUN,130))+T('Drop one',760,142,40,CAVE,wt=800,st='width:180px;text-align:right;')+H(f'<span style="color:{CAVE}">Not</span> hidden',0,232,146,LINEN,1080,st='text-align:center;')+f'<div style="position:absolute;left:84px;top:400px;width:912px;height:866px;overflow:hidden">{I("guy-tee",48,0,h=1015,alt="Man wearing the mark tee")}</div>'+T('The Tomb Tee',118,900,38,CAVE,wt=800,st=f'background:{SKY};padding:14px 32px;border-radius:44px;transform:rotate(-6deg);')+B(250,1128,580,104,SUN,T('Date here&nbsp;&nbsp;&nbsp;Place here',0,26,38,CAVE,580,800,st='text-align:center;'))))
    S.append(('Social 3 Bold',CAVE,H('Not of<br>this',52,200,264,LINEN,lh=1.02)+f'<div style="position:absolute;left:0;top:0;width:1080px;height:1190px;overflow:hidden">{I("cap-bw",420,352,h=972,alt="Man in a cap looking up",st="transform:scaleX(-1);")}</div>'+H('World',46,906,276,RED)+T('Dressed for it.',64,836,48,SUN,wt=800)+A(64,64,mark(LINEN,SUN,130))+A(0,1190,svg(1080,160,pattern(7,1,160,FULL,seed=15)))))
    S.append(('Social 4 Scripture',SUN,crop(1080,1350,RED,LINEN,'none',1750,780,1010,'position:absolute;left:0;top:0')+H('Be not<br>conformed<br>to this<br>world.',64,64,150,CAVE,lh=1.0)+T('Romans<br>12:2',64,1218,40,CAVE,wt=800,lh=1.2)))
    S.append(('Social 5 Joy',SUN,I('joy-dots',-6,-4,w=1092,alt='Laughing woman printed in billboard dots')+B(0,1056,1080,294,RED)+H('Joy looks<br>good on you.',56,1080,128,LINEN)+A(860,64,mark(RED,LINEN,156))))
    S.append(('Social 6 Mark only',RED,crop(1080,1350,LINEN,SUN,'none',1980,860,600,'position:absolute;left:0;top:0')))
    return S
SO=social()
page('22 Social',1920,1080,LINEN,H('Social that stops thumbs',L,72,92,CAVE),*[A(L+584*i,210,f'<div style="width:560px;height:700px;overflow:hidden"><div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};transform:scale({560/1080});transform-origin:0 0">{b.replace("gr","g"+str(i)) if 0 else b}</div></div>') for i,(_,bg,b) in enumerate(SO[:3])],T('One idea per post. Type so big it touches the edges. One face or none. The mark in one corner, never the logo and the mark together. End a poster with the pattern strip.',L,936,30,CAVE,1500,600))
page('23 Close',1920,1080,SUN,crop(1920,1080,CAVE,RED,'none',1500,1440,620,'position:absolute;left:0;top:0'),H('Wear<br>it out<br>loud.',L,80,160,CAVE))
for n,bg,b in SO: page(n,1080,1350,bg,b)
# brand board
WN='#3B0805'
def r(x,y,w,h,bg,inner=''): return B(x,y,w,h,bg,inner,'border-radius:36px;')
page('Brand board',1600,2200,WN,r(40,40,660,380,RED,A(130,72,logo(LINEN,SUN,400))),
 r(740,40,820,1060,RED,crop(820,1060,SUN,WN,RED,1560,820,470,'position:absolute;left:0;top:0')+I('braids-bw',-32,118,h=1130,alt='Woman with long braids in front of the cropped mark')),
 r(40,460,660,640,SUN,I('bag',0,-8,660,656,'Shopping bag',fill)),r(40,1140,920,560,SKY,I('board',0,0,920,560,'Billboard',fill)),r(1000,1140,560,560,GARDEN,I('tags',0,0,560,560,'Swing tags',fill)),
 r(40,1740,440,420,RED,''.join(f'<div style="position:absolute;left:{x}px;top:0;width:{w}px;height:420px;background:{c}"></div>' for x,w,c in((0,190,RED),(190,90,SUN),(280,60,CAVE),(340,50,LINEN),(390,25,GARDEN),(415,25,SKY)))),r(520,1740,440,420,RED,I('cap',0,0,440,420,'Cap',fill)),r(1000,1740,560,420,CAVE,svg(560,420,pattern(4,3,140,FULL,seed=4))))
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700;800&amp;display=swap">'
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); L_=[]
    for n,w,h,bg,b in PAGES:
        body=f'<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:{bg}">{b}</div>'; L_.append([n,w,h])
        if DC: open(f'{OUT}/{n}.dc.html','w').write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{n}</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n{FONT}\n<style>\n{FACE}\nbody{{margin:0}}\n</style>\n</helmet>\n{body}\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{{"$preview":{{"width":{w},"height":{h}}}}}\'>\nclass Component extends DCLogic {{\nrenderVals() {{ return {{}}; }}\n}}\n</script>\n</body>\n</html>\n')
        else: open(f'{OUT}/{n}.html','w').write(f'<!doctype html><meta charset="utf-8"><title>{n}</title><style>@font-face{{font-family:"Hanken Grotesk";font-weight:100 900;src:url({IMG["font"]})}}{FACE}@page{{size:{w}px {h}px;margin:0}}body{{margin:0}}</style>{body}')
    json.dump(L_,open(f'{OUT}/pages.json','w'))
