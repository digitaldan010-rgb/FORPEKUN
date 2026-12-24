"""Exports logo, mark and pattern files, and the design-system folder. usage: export.py <brand dir> <system dir> '<json asset ids>'"""
import sys,json,re,datetime; from kit import *
O,DS=sys.argv[1],sys.argv[2]+'/project'
W=lambda p,s:(os.makedirs(os.path.dirname(p),exist_ok=True),open(p,'w').write(s))
WAY=dict([('on-red',(LINEN,SUN)),('on-sun',(CAVE,RED)),('on-cave',(LINEN,SUN)),('on-linen',(RED,SUN)),('on-garden',(LINEN,SUN)),('on-sky',(CAVE,RED)),('black',('#111111',None)),('white',('#FFFFFF',None))])
def fsvg(m,c,a): b=LB if m is LOGO else MB; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b[0]:.2f} {b[1]:.2f} {b[2]-b[0]:.2f} {b[3]-b[1]:.2f}"><title>The Cool Christian</title>{paths(m,c,a)}</svg>'
for k,(c,a) in WAY.items():
    if k in('on-garden',) : continue
    n={'on-red':'linen-sun','on-sun':'cave-red','on-linen':'red-sun','black':'black','white':'white'}.get(k)
    if n: W(f'{O}/logo/logo-{n}.svg',fsvg(LOGO,c,a)); W(f'{O}/mark/mark-{n}.svg',fsvg(MARK,c,a))
W(f'{O}/mark/profile-photo.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><path fill="{RED}" d="M0 0H1000V1000H0Z"/>{put(MARK,LINEN,SUN,500,500,w=640)}</svg>')
pat=lambda w,h,s:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{s}</svg>'
W(f'{O}/pattern/strip.svg',pat(1200,100,pattern(12,1,100,FULL,seed=8))); W(f'{O}/pattern/all-over.svg',pat(1200,800,pattern(12,8,100,WIDE,seed=21))); W(f'{O}/pattern/tone-red.svg',pat(1200,800,pattern(12,8,100,TONE,seed=2)))
# ---- design system
C=lambda n,v,u:dict(name=n,value=v,usage=u); two=lambda n,l,d,u:C(n,dict(linen=l,cave=d),u)
tok=dict(name='The Cool Christian',version=1,color=dict(themes=[dict(id='linen',name='Linen'),dict(id='cave',name='Cave')],tokens=[
 C('risen-red',RED,'Lead colour, about 40% of any layout. Cave text on it at any size; linen only at 24px and up (3.1:1).'),C('first-light',SUN,'The light in the door, highlights and big blocks, about 20%. Cave text only.'),C('cave',CAVE,'Text on linen, first-light, sky and risen-red. Also the dark background.'),C('linen',LINEN,'Our white. Backgrounds, and text on cave and garden.'),C('garden',GARDEN,'Seasonal accent, 10% or less. Linen text at any size.'),C('sky',SKY,'Seasonal accent, 10% or less. Cave text only.'),
 two('ground','{linen}','{cave}','Page background.'),two('surface','#FFFFFF','#262321','Cards and fields on ground.'),two('ink','{cave}','{linen}','All text on ground and surface.'),two('ink-soft','#5C564A','#BDB6A5','Secondary text on ground and surface.'),two('line','#7F7867','#8A8372','Field borders and dividers on ground and surface.'),C('accent','{risen-red}','Main button and price flags.'),C('on-accent','{cave}','Text on accent.'),two('focus','{cave}','{first-light}','3px solid focus ring on ground and surface.')]),
 type=dict(fonts=[dict(family='TCC Stone',file='fonts/TCCStone-Regular.woff2',weight='400'),dict(family='Hanken Grotesk',file='fonts/HankenGrotesk-Variable.woff2',weight='100 900')],families=dict(stone='"TCC Stone", "Arial Black", sans-serif',talk='"Hanken Grotesk", Arial, sans-serif'),groups=[
  dict(name='Shout',family='stone',styles=[dict(name='shout-xl',fontSize='160px',lineHeight=1,fontWeight=400,sample='He is not here.',usage='Posters, hero, first slide.'),dict(name='shout-lg',fontSize='96px',lineHeight=1,fontWeight=400,sample='Wear it out loud.',usage='Page headlines.'),dict(name='shout-md',fontSize='56px',lineHeight=1.02,fontWeight=400,sample='The stone moved.',usage='Section headlines, product names. 48px is the smallest Stone goes.')]),
  dict(name='Talk',family='talk',styles=[dict(name='sub',fontSize='48px',lineHeight=1.2,fontWeight=800,usage='Subheadings.'),dict(name='lead',fontSize='32px',lineHeight=1.4,fontWeight=500,usage='Opening paragraph, scripture references.'),dict(name='body',fontSize='20px',lineHeight=1.5,fontWeight=400,usage='Running text.'),dict(name='button',fontSize='20px',lineHeight=1.2,fontWeight=700,usage='Buttons, labels, prices.'),dict(name='small',fontSize='16px',lineHeight=1.45,fontWeight=500,usage='Care notes, captions, small print.')])]),
 spacing=dict(tokens=[C(f'space-{n}',f'{v}px',u) for n,v,u in((1,4,'Hairline gaps between pattern tiles and tags.'),(2,8,'Inside tags.'),(3,16,'Between a label and its field.'),(4,24,'Card padding, grid gaps.'),(5,32,'Between text blocks.'),(6,48,'Card padding on wide screens.'),(7,64,'Between groups.'),(8,96,'Page margins on 1920 layouts, between sections.'))]),
 radius=dict(tokens=[C('radius-none','0px','Photos, pattern and full-bleed blocks.'),C('radius-md','12px','Cards and fields.'),C('radius-lg','36px','Tiles on a brand board.'),C('radius-pill','999px','Buttons and tags.')]))
W(f'{DS}/tokens.json',json.dumps(tok,indent=1))
W(f'{DS}/README.md','''The Cool Christian is a clothing brand that treats people as walking billboards for Christ. The first thing you say is what you wear, so everything here is loud, clear and unashamed.

## The mark

Two circles. The big one is the tomb with its door open. The small one is the stone, rolled away. The light in the door is the point: "He is not here: for he is risen" (Matthew 28:6).

- Use the **full logo** when someone meets us for the first time: website header, neck label, first page, first post.
- Use the **mark alone** everywhere else: chest, cap, swing tag, bag, sticker, profile photo, post corner.
- Never show the logo and the mark side by side on one item.
- Go big and crop it. The edge may cut the tomb or the stone. The whole doorway must always show.
- Keep one doorway of clear space on every side.
- Smallest sizes: logo 120px or 25mm wide, mark 24px or 8mm wide (15mm stitched).
- Never stretch, tilt, flip, outline, recolour, shade or add to it. The stone always sits lower right.

## Voice

Short. Sure. A little cheeky. We talk like the friend who invites you, not the one who corrects you.

- Say His name plainly. Never shame, never beg, never explain the joke.
- Headlines run eight words or fewer. No emoji, no hashtags inside a design.
- Good: "He is not here." "Grave: empty." "The stone moved. So do we." "Ask me about Sunday."
- Quote scripture word for word and give the reference.

## Colour

- Lead with `risen-red`, support with `first-light`, `cave` and `linen`. Use `garden` or `sky` for a season or a drop, one at a time, 10% or less.
- Flat colour only. No gradients, no tints, no transparency.
- Set text on `risen-red` in `cave`. Use `linen` on `risen-red` only at 24px or larger.
- Logo colours: `linen` with a `first-light` door on `risen-red`, `cave` and `garden`; `cave` with a `risen-red` door on `first-light` and `sky`; `risen-red` with a `first-light` door on `linen`.
- For print, treat the CMYK values in the guideline PDF as a starting point and ask for a proof.

## Type

- Shout in TCC Stone (`shout-xl`, `shout-lg`, `shout-md`). It is drawn from the logo and has one case and one weight. Never below 48px, never for paragraphs, prices or buttons.
- Talk in Hanken Grotesk (`sub`, `lead`, `body`, `button`, `small`).
- Left-align. Let one headline touch or break the edge of a poster.

## Pattern

Eight shapes cut from the logo, one per square. Use it as a strip along one edge, all over, or tone on tone. Squares butt together with no gap. Never put text on top of it.

## People

One face, one look, one loud colour. Black and white cut-outs on a flat brand colour, or billboard dots in `cave` on `first-light`. Straight at the camera, or up. No stock smiles, praying hands or sunset crosses.

## Interface

- Buttons and tags are pills (`radius-pill`), cards and fields use `radius-md`, photos and pattern are square.
- No shadows. Separate things with colour.
- Hover swaps fill and text colour. Focus is a 3px solid `focus` ring with a 3px gap.
- Icons: none of our own yet. Use Phosphor Bold in `ink` where a control needs one, and never use the mark as an icon for something else.
''')
W(f'{DS}/components/bundle.css','''.tcc-btn{font:700 20px/1.2 var(--font-talk);display:inline-block;padding:16px 32px;border:2px solid var(--accent);border-radius:var(--radius-pill);background:var(--accent);color:var(--on-accent);cursor:pointer;text-decoration:none}
.tcc-btn:hover{background:var(--ink);border-color:var(--ink);color:var(--ground)}
.tcc-btn.is-line{background:none;border-color:var(--ink);color:var(--ink)}.tcc-btn.is-line:hover{background:var(--ink);color:var(--ground)}
.tcc-btn:disabled{background:none;border-color:var(--line);color:var(--ink-soft);cursor:not-allowed}
.tcc-btn:focus-visible,.tcc-field input:focus-visible,.tcc-product:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
.tcc-tag{font:700 16px/1.2 var(--font-talk);display:inline-block;padding:8px 16px;border-radius:var(--radius-pill);background:var(--first-light);color:var(--cave)}.tcc-tag.is-sky{background:var(--sky)}.tcc-tag.is-cave{background:var(--cave);color:var(--linen);box-shadow:inset 0 0 0 2px var(--linen)}
.tcc-field{display:grid;gap:8px;font:700 16px/1.4 var(--font-talk);color:var(--ink)}.tcc-field input{font:400 20px/1.3 var(--font-talk);padding:14px 16px;border:2px solid var(--line);border-radius:var(--radius-md);background:var(--surface);color:var(--ink)}.tcc-field input::placeholder{color:var(--ink-soft);opacity:1}.tcc-field small{font:500 16px/1.4 var(--font-talk);color:var(--ink-soft)}.tcc-field.is-error input{border-color:var(--ink);border-width:3px}.tcc-field.is-error small{color:var(--ink);font-weight:700}
.tcc-product{display:block;color:var(--ink);text-decoration:none;background:var(--surface);border-radius:var(--radius-md);overflow:hidden}.tcc-product figure{margin:0;height:300px;overflow:hidden;position:relative}.tcc-product figure img{position:absolute;left:50%;top:0;transform:translateX(-50%);width:330px}.tcc-product .tcc-tag{position:absolute;left:16px;top:16px}.tcc-product p{margin:0;padding:18px 24px 22px;display:flex;justify-content:space-between;gap:16px;font:700 20px/1.3 var(--font-talk)}
.tcc-verse{background:var(--first-light);color:var(--cave);padding:var(--space-6);margin:0}.tcc-verse blockquote{margin:0;font:400 56px/1.02 var(--font-stone)}.tcc-verse figcaption{margin-top:var(--space-4);font:800 24px/1.3 var(--font-talk)}
.tcc-strip{height:var(--strip,80px);background-size:auto 100%;background-repeat:repeat-x}
.tcc-crop{position:relative;overflow:hidden;background:var(--risen-red)}.tcc-crop svg{position:absolute}
.tcc-stamp{background:var(--garden);padding:var(--space-5)}.tcc-stamp>div{background:var(--risen-red);color:var(--cave);padding:var(--space-6) var(--space-5);--r:9px;-webkit-mask:radial-gradient(circle var(--r) at 50% 0,#0000 98%,#000) 0 0/30px 51% repeat-x,radial-gradient(circle var(--r) at 50% 100%,#0000 98%,#000) 0 100%/30px 51% repeat-x;mask:radial-gradient(circle var(--r) at 50% 0,#0000 98%,#000) 0 0/30px 51% repeat-x,radial-gradient(circle var(--r) at 50% 100%,#0000 98%,#000) 0 100%/30px 51% repeat-x}.tcc-stamp h3{margin:0 0 16px;font:400 64px/1 var(--font-stone);color:var(--linen)}.tcc-stamp p{margin:0;font:700 20px/1.4 var(--font-talk)}
.tcc-banner{background:var(--cave);color:var(--linen);font:700 20px/1.3 var(--font-talk);padding:16px 24px;display:flex;gap:24px;align-items:center;justify-content:space-between}.tcc-banner a{color:var(--first-light)}.tcc-banner a:focus-visible{outline:3px solid var(--first-light);outline-offset:3px}
''')
ID=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}; blob=lambda n:'/_blob/'+ID.get(n,'x')
def comp(n,g,h,body,doc,st=''): W(f'{DS}/components/{n}/preview.html',f'<!-- @dsCard group="{g}" height={h} -->\n<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0;padding:24px;background:var(--ground);color:var(--ink)}}.r{{display:flex;flex-wrap:wrap;gap:16px;align-items:center}}{st}</style></head><body>{body}</body></html>'); W(f'{DS}/components/{n}/README.md',doc)
comp('Button','Actions',110,'<div class="r"><button class="tcc-btn">Add to bag</button><button class="tcc-btn is-line">See the drop</button><button class="tcc-btn" disabled>Sold out</button></div>','The main thing to press on a page. Use one filled `tcc-btn` per view and `is-line` for the second choice.\n\n```html\n<button class="tcc-btn">Add to bag</button>\n```\n\nThree words or fewer, starting with a verb. Set the label in `button`, never TCC Stone. Use `disabled` with a reason as the label, such as "Sold out".')
comp('Tag','Actions',90,'<div class="r"><span class="tcc-tag">New drop</span><span class="tcc-tag is-sky">Easter</span><span class="tcc-tag is-cave">Last few</span></div>','A small pill that says one fact about a product or post. Use it once per card.\n\n```html\n<span class="tcc-tag">New drop</span>\n```\n\n`is-sky` is for a season, `is-cave` for stock. On posters it may tilt up to 6 degrees.')
comp('Field','Forms',170,'<div class="r" style="align-items:start"><label class="tcc-field">Email<input type="email" placeholder="you@example.com"><small>Drops and nothing else.</small></label><label class="tcc-field is-error">Email<input value="ada@" aria-invalid="true"><small>That email is missing its ending.</small></label></div>','A labelled text field. Always keep the label above it; the placeholder is only an example.\n\n```html\n<label class="tcc-field">Email<input type="email"><small>Drops and nothing else.</small></label>\n```\n\nFor a mistake add `is-error`, set `aria-invalid="true"` and say how to fix it in the `small` line. Never rely on red alone.')
comp('ProductCard','Shop',440,f'<div class="r"><a class="tcc-product" href="#" style="width:300px"><figure style="background:var(--sky)"><img src="{blob("guy-tee.webp")}" alt="Man wearing the Tomb Tee"><span class="tcc-tag">New drop</span></figure><p><span>The Tomb Tee</span><span>Price</span></p></a><a class="tcc-product" href="#" style="width:300px"><figure style="background:var(--risen-red)"><img src="{blob("cap.jpg")}" alt="Black cap with the mark" style="width:auto;height:300px"></figure><p><span>The Tomb Cap</span><span>Price</span></p></a></div>','A product in a grid: a cut-out on one flat brand colour, the name and the price.\n\nProvide an `img`, a background colour on `figure`, a name and a price. Change the background from card to card so the grid looks like the pattern. The whole card is the link.')
comp('Verse','Content',314,'<figure class="tcc-verse"><blockquote>Be not conformed to this world.</blockquote><figcaption>Romans 12:2</figcaption></figure>','Scripture, set big, with its reference.\n\nQuote it word for word and name the reference in `figcaption`. If it runs past eight words, set the quote in `sub` instead of TCC Stone.')
comp('DropCard','Content',330,'<div class="tcc-stamp"><div><h3>Not hidden</h3><p>Drop one. Date here.</p></div></div>','The postage-stamp card for launches and events: a message sent out.\n\nProvide a headline of three words or fewer and one line of facts. Use it for drops, collaborations and events, not for everyday products.')
comp('Banner','Content',100,'<div class="tcc-banner"><span>The stone moved. So do we.</span><a href="#">See the drop</a></div>','One line across the top of the site.\n\nOne message and one link. Keep it on `cave` so it never fights the page below.')
strip="data:image/svg+xml;base64,"+base64.b64encode(open(f'{O}/pattern/strip.svg','rb').read()).decode()
comp('PatternStrip','Brand',140,f'<div class="tcc-strip" role="presentation" style="width:880px;background-image:url({strip})"></div>','The pattern as an edge. Use it once per layout, along the bottom or top.\n\nSet the height with `--strip` and point `background-image` at `assets/Pattern/strip.svg`. Show whole squares. Nothing sits on top of it.')
comp('MarkCrop','Brand',320,f'<div class="r" style="flex-wrap:nowrap"><div class="tcc-crop" style="flex:1;height:270px">{svg(660,270,put(MARK,"var(--linen)","var(--first-light)",350,140,w=640),st="left:0;top:0;")}</div><div class="tcc-crop" style="width:270px;height:270px;background:var(--first-light)">{svg(270,270,put(MARK,"var(--cave)","var(--risen-red)",175,150,w=380),st="left:0;top:0;")}</div></div>','The mark blown up until the edge cuts it. This is our default picture when there is no photo.\n\nCut the tomb or the stone, never the doorway. No text on top of the doorway.')
W(f'{DS}/components/Cover/preview.html',f'''<!-- @dsCard height=288 -->
<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0;background:var(--ground);width:960px;height:288px;overflow:hidden;position:relative}}svg{{position:absolute;left:0;top:0}}.red{{fill:var(--risen-red)}}.sun{{fill:var(--first-light)}}.cave{{fill:var(--cave)}}.lin{{fill:var(--linen)}}.gar{{fill:var(--garden)}}h1{{position:absolute;left:32px;bottom:58px;margin:0;font:400 76px/.96 var(--font-stone);color:var(--ink)}}p{{position:absolute;left:34px;bottom:26px;margin:0;font:500 14px/1.4 var(--font-talk);color:var(--ink-soft)}}</style></head><body>
<!-- blocks: risen-red 288x288, first-light 96x192 + 96x96, cave 96x96, garden 96x96
arrangement: one large square, then a staggered column pair, all bleeding off top, right and bottom
pattern: literal motif, the open tomb and the shapes cut from the logo ("eight shapes cut from the logo, one per square")
scales: space-8 (96px) grid, radius-none -->
<svg width="960" height="288" viewBox="0 0 960 288" aria-hidden="true"><rect class="red" x="480" width="288" height="288"/><circle class="lin" cx="624" cy="144" r="144"/><path class="sun" d="M573 216V117a51 51 0 0 1 102 0V216Z"/><rect class="sun" x="768" width="96" height="96"/><circle class="cave" cx="816" cy="48" r="48"/><rect class="gar" x="864" width="96" height="96"/><path class="lin" d="M864 96a48 48 0 0 1 96 0Z"/><circle class="sun" cx="912" cy="24" r="16"/><rect class="cave" x="768" y="96" width="96" height="96"/><path class="red" d="M785 192v-48a31 31 0 0 1 62 0v48Z"/><rect class="sun" x="864" y="96" width="96" height="96"/><path class="red" d="M864 96h96a96 96 0 0 1-96 96Z"/><rect class="sun" x="768" y="192" width="96" height="96"/><path class="cave" d="M802.600 192h26.800v23h23v26.900h-23V288h-26.800v-46.100h-23V215h23Z"/><rect class="red" x="864" y="192" width="96" height="96"/><circle class="cave" cx="912" cy="240" r="48"/></svg>
<h1>The Cool<br>Christian</h1><p>The first thing you say is what you wear.</p></body></html>''')
if ID:
    import mimetypes; G=dict(Logo=('l','The full logo, for first meetings. `linen-sun` goes on risen-red, cave and garden; `cave-red` on first-light and sky; `red-sun` on linen. `black` and `white` are for one-colour jobs such as stitching, stamps and engraving.'),Mark=('m','The mark on its own, our default. Same colour names as the logo. `profile-photo.svg` is ready to upload to social accounts.'),Pattern=('l','`strip` for edges, `all-over` for linings and tissue, `tone-red` for quiet backgrounds.'),Mockups=('l','Computer-made pictures that show the mark in use. The people are AI-made stand-ins: use them to plan, then replace them with real photos of real people.')); ag={}
    for g,(t,doc) in G.items():
        W(f'{DS}/assets/{g}/README.md',doc); f={n.split(':')[1]:dict(name=n.split(':')[1],blob=i,size=ID['size:'+n],type=mimetypes.guess_type(n)[0] or 'image/webp') for n,i in ID.items() if n.startswith(g+':')}; ag[g]=dict(name=g,tile=t,order=list(f),files=f)
    now=datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')
    W(f'{DS}/design-system.json',json.dumps(dict(v=3,layout='files',createdOnFiles=dict(v=1,at=now),title='The Cool Christian design system',namespace='TCC',libraries=[],sections={},groups=list(G),assetGroups=ag,blobs={},docs=dict(sections=[]),lastChange=dict(by='Claude',at=now,via='Claude Code',note='First version')),indent=1))
