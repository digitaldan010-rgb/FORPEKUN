"""Exports every logo file (SVG) and the three presentation boards."""
import os,sys; from marks import *
OUT=os.path.abspath('..'); BO=sys.argv[1]; os.makedirs(BO,exist_ok=True)
def bd(p): return unary_union([g for _,g in p]).bounds
def pre(p): return [(r,path(g),g) for r,g in p]
def frag(P,pal): return ''.join(f'<path fill="{pal[r]}" fill-rule="evenodd" d="{d}"/>' for r,d,_ in P if pal.get(r))
def place(P,pal,cx,cy,w=None,h=None,rot=0):
    a,b,c,d=bd([(r,g) for r,_,g in P]); s=w/(c-a) if w else h/(d-b)
    if w and h: s=min(w/(c-a),h/(d-b))
    return f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({s:.4f}) translate({-(a+c)/2:.2f} {-(b+d)/2:.2f})">{frag(P,pal)}</g>'
def save(name,P,pal,pad=.0):
    a,b,c,d=bd([(r,g) for r,_,g in P]); 
    open(f'{OUT}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a:.1f} {b:.1f} {c-a:.1f} {d-b:.1f}"><title>The Cool Christian</title>{frag(P,pal)}</svg>')
def stack(m,w,mw,gap):   # mark above/left of the wordmark
    a=bd(m); s=mw/(a[2]-a[0]); m=[(r,A.translate(A.scale(g,s,s,origin=(a[0],a[1])),-a[0],-a[1])) for r,g in m]; h=bd(m)[3]; b=bd(w)
    return m+[('word' if r=='ink' else 'wlens',A.translate(g,mw+gap-b[0],(h-(b[3]-b[1]))/2-b[1])) for r,g in w]
INK='#1B1230'
mA,wA,mB,iB,mC,wC=markA(),wordA(),markB(),iconB2(),markC(),wordC()
# one-colour versions: details become holes, so one ink or one thread is enough
d=dict(mA); monoA=[('ink',soften(d['head'].difference(d['ink'].union(d['cross'])),1))]
d=dict(mC); monoC=[('ink',unary_union([d['tee'].difference(d['cross']),d['leg'].difference(unary_union([d['tee'].buffer(8),d['shoe'].buffer(8),d['sole'].buffer(8)])),d['shoe'],d['sole']]))]
flat=lambda p:[('ink',unary_union([g for _,g in p]))]
OPT=dict(
 a=dict(icon=mA,word=wA,full=stack(mA,wA,560,90),mono=monoA,mfull=stack(monoA,flat(wA),560,90),bg='#FFB8D9',
  pal=dict(head='#FF5A1F',ink=INK,cross='#FFF6E6',lens=INK,word=INK,wlens=INK)),
 b=dict(icon=iB,word=mB,full=mB,mono=flat(iB),mfull=flat(mB),bg='#FFE680',pal=dict(ink='#2238FF',cross='#FF3B1D')),
 c=dict(icon=mC,word=wC,full=stack(mC,wC,600,110),mono=monoC,mfull=stack(monoC,flat(wC),600,110),bg='#0F8A4B',
  pal=dict(tee='#FFD21F',cross='#0F8A4B',leg=INK,shoe='#FFFFFF',sole='#FF5A1F',ink='#FFD21F',word='#FFD21F')))
NAME=dict(a='option-a-shades',b='option-b-the-cut',c='option-c-walking-tee')
for k,o in OPT.items():
    for q in('icon','word','full','mono','mfull'): o[q]=pre(o[q])
    n=NAME[k]; os.makedirs(f'{OUT}/{n}',exist_ok=True)
    save(f'{n}/logo-full-colour',o['full'],o['pal']); save(f'{n}/icon-full-colour',o['icon'],o['pal'])
    if k!='b': save(f'{n}/wordmark',o['word'],o['pal'])
    for cn,c in(('black','#111111'),('white','#FFFFFF')):
        m=dict.fromkeys(['ink','word','wlens'],c); save(f'{n}/logo-one-colour-{cn}',o['mfull'],m); save(f'{n}/icon-one-colour-{cn}',o['mono'],m)
# ---------- merch, drawn flat ----------
def tee(c,line,art):   # back view, 800x760
    body='M296 92C330 108 470 108 504 92C560 104 606 122 640 146C684 196 716 262 738 336C704 362 662 380 618 388C610 362 602 340 592 322C590 440 594 560 600 690C470 708 330 708 200 690C206 560 210 440 208 322C198 340 190 362 182 388C138 380 96 362 62 336C84 262 116 196 160 146C194 122 240 104 296 92Z'
    return f'<path d="{body}" fill="{c}"/><path d="M208 322C206 270 198 210 180 160M592 322C594 270 602 210 620 160M294 104C340 124 460 124 506 104M74 326C108 350 146 366 188 374M726 326C692 350 654 366 612 374M202 672C330 690 470 690 598 672" fill="none" stroke="{line}" stroke-width="3" stroke-linecap="round"/><path d="M214 560C250 590 262 640 256 694L200 690C202 650 204 610 206 560ZM586 520C560 580 560 640 566 694L600 690C597 630 595 580 594 520Z" fill="{line}" opacity=".35"/>'+art
def cap(c,line,brim,art):  # front view, 800x760
    return f'<path d="M152 458C142 270 250 150 400 150C550 150 658 270 648 458C570 440 480 428 400 428C320 428 230 440 152 458Z" fill="{c}"/><path d="M400 150C330 200 268 300 262 440M400 150C470 200 532 300 538 440" fill="none" stroke="{line}" stroke-width="3"/><ellipse cx="400" cy="150" rx="22" ry="10" fill="{brim}"/><path d="M138 480C210 436 310 420 400 420C490 420 590 436 662 480C700 520 716 560 712 590C640 540 520 520 400 520C280 520 160 540 88 590C84 560 100 520 138 480Z" fill="{brim}"/><path d="M112 556C200 516 300 500 400 500C500 500 600 516 688 556" fill="none" stroke="{line}" stroke-width="3" stroke-dasharray="9 7"/>'+art
def tote(c,line,art):
    return f'<path d="M290 270C286 120 330 70 400 70C470 70 514 120 510 270" fill="none" stroke="{line}" stroke-width="24"/><path d="M190 240L610 240C614 400 622 560 632 700C480 712 320 712 168 700C178 560 186 400 190 240Z" fill="{c}"/><path d="M188 272L612 272" stroke="{line}" stroke-width="3" stroke-dasharray="9 7"/><path d="M270 240h40v52h-40zM490 240h40v52h-40z" fill="{line}"/>'+art
M={}
o=OPT['a'];p=o['pal']
M['a']=[('#FF5A1F',tee('#FFF6E6','#E4D6C2',place(o['word'],p,400,330,w=310))),(INK,cap('#FFB8D9','#E58DB9','#FF5A1F',place(o['icon'],p,400,315,w=160))),('#FFF6E6',tote('#1B1230','#4A3E66',place(o['icon'],p,400,480,w=270)))]
o=OPT['b'];p=o['pal']
M['b']=[('#FF3B1D',tee('#FFFFFF','#D9DDE8',place(o['word'],p,400,360,w=345))),('#CFE0FF',cap('#2238FF','#1526B8','#FF3B1D',place(o['icon'],dict(ink='#FFE680',cross='#FF3B1D'),400,310,w=165))),('#2238FF',tote('#FFE680','#E0BF3E',place(o['word'],p,400,480,w=330)))]
o=OPT['c'];p=o['pal']
M['c']=[('#FF5A1F',tee('#0F8A4B','#0A6A39',place(o['icon'],p,400,300,w=240)+place(o['word'],p,400,545,w=240))),('#CDEFD9',cap('#FFD21F','#D9AC00',INK,place(o['icon'],{**p,'tee':'#0F8A4B','cross':'#FFD21F'},400,310,h=180))),(INK,tote('#FFFFFF','#D5D5DE',place(o['icon'],{**p,'cross':'#FFFFFF','tee':'#0F8A4B','shoe':'#FFD21F'},400,480,w=290)))]
def tile(w,h,bg,vb,inner,lab): return f'<svg role="img" aria-label="{lab}" viewBox="0 0 {vb}" style="display: block; width: {w}px; height: {h}px; background: {bg}" preserveAspectRatio="xMidYMid meet">{inner}</svg>'
T=dict(a='Option A: Shades',b='Option B: The Cut',c='Option C: Walking Tee')
for k,o in OPT.items():
    p=o['pal']; bk=dict.fromkeys(['ink','word','wlens'],'#111111'); wh=dict.fromkeys(['ink','word','wlens'],'#FFFFFF')
    hero=place(o['full'],p,800,400,**(dict(h=640) if k=='b' else dict(w=1240)))
    r2=''.join(tile(w,560,bg,'800 760',art,f'{T[k]} on a {n}') for (bg,art),w,n in zip(M[k],(534,533,533),('T-shirt','cap','tote bag')))
    ic={'a':'#FFF6E6','b':'#2238FF','c':'#FFD21F'}[k]; ip={'a':p,'b':dict(ink='#FFFFFF',cross='#FF3B1D'),'c':{**p,'tee':'#0F8A4B','cross':'#FFD21F'}}[k]
    small=''.join(place(o['icon'],p,x,170,h=s) for x,s in((100,120),(222,64),(300,32),(352,18)))
    r3=tile(400,340,ic,'400 340',place(o['icon'],ip,200,170,h=250),'Icon')+tile(400,340,'#FFFFFF','400 340',place(o['mfull'],bk,200,170,w=300,h=240),'One colour, black')+tile(400,340,'#111111','400 340',place(o['mfull'],wh,200,170,w=300,h=240),'One colour, white')+tile(400,340,o['bg'],'400 340',small,'Icon at small sizes')
    row='<div style="display: flex">'
    body=f'<div style="width: 1600px; height: 1700px; overflow: hidden">{tile(1600,800,o["bg"],"1600 800",hero,T[k]+", main logo")}{row}{r2}</div>{row}{r3}</div></div>'
    fn={'a':'Main','b':'OptionB','c':'OptionC'}[k]
    open(f'{BO}/{fn}.dc.html','w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{T[k]}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1600,"height":1700}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
