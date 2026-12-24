"""Exports the logo files and the three presentation boards."""
import os,sys,json; from marks import *
OUT=os.path.abspath('..'); BO=sys.argv[1]; IMG=json.loads(sys.argv[2])
NAME=text('The Cool Christian')
PD={}
def P(g):
    k=id(g)
    if k not in PD: PD[k]=(path(g,.06),g)
    return PD[k][0]
def put(g,c,cx,cy,h=None,w=None,rot=0):
    a,b,e,d=g.bounds; s=h/(d-b) if h else w/(e-a)
    return f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({s:.5f}) translate({-(a+e)/2:.2f} {-(b+d)/2:.2f})"><path fill="{c}" fill-rule="evenodd" d="{P(g)}"/></g>'
def lock(g):   # mark + name on one line
    a,b,c,d=g.bounds; s=300/(d-b); m=A.translate(A.scale(g,s,s,origin=(a,b)),-a,-b); mw=m.bounds[2]
    n=fit_to(NAME,0,0,h=112); cap=n.bounds; return U([m,A.translate(n,mw+90,150-(cap[3]-cap[1])/2)])
C=dict(a=dict(bg='#F0F0ED',ink='#121213',bg2='#121213',ink2='#F0F0ED',mid='#D9D9D5'),
       b=dict(bg='#1D3B30',ink='#E6E8DC',bg2='#E6E8DC',ink2='#1D3B30',mid='#C9CDBB'),
       c=dict(bg='#1B30A6',ink='#F1F1EE',bg2='#F1F1EE',ink2='#1B30A6',mid='#D6DAE8'))
TEE='M296 92C330 108 470 108 504 92C560 104 606 122 640 146C684 196 716 262 738 336C704 362 662 380 618 388C610 362 602 340 592 322C590 440 594 560 600 690C470 700 330 700 200 690C206 560 210 440 208 322C198 340 190 362 182 388C138 380 96 362 62 336C84 262 116 196 160 146C194 122 240 104 296 92Z'
def flat(c,fill,front):
    neck='M296 92C312 158 488 158 504 92M280 95C300 180 500 180 520 95' if front else 'M296 92C330 108 470 108 504 92M280 95C322 126 478 126 520 95'
    return f'<path d="{TEE}" fill="{fill}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/><path d="{neck}M208 322C206 270 198 210 176 138M592 322C594 270 602 210 624 138" fill="none" stroke="{c}" stroke-width="3"/><path d="M72 324C108 348 146 364 188 372M728 324C692 348 654 364 612 372M201 674C330 684 470 684 599 674" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="7 5"/>'
def pattern(k,c):
    o=''
    if k=='a':
        turned={(1,3),(5,1),(7,4),(3,0)}; s=78; g=22
        for i in range(-1,9):
            for j in range(-1,7):
                x=i*(s+g)+11;y=j*(s+g)+11
                o+=f'<path d="M{x} {y}A{s} {s} 0 0 1 {x+s} {y+s}L{x} {y+s}Z"/>' if (i,j) in turned else f'<path d="M{x} {y}h{s}v{s}h-{s}z"/>'
    if k=='b':
        s=50;g=13;p=90;e=p-s-g      # each thread runs over one, then under one
        for i in range(-1,10):
            for j in range(-1,8):
                x=i*p+20;y=j*p+5
                o+=f'<path d="M{x} {y-e}h{s}v{s+2*e}h-{s}z"/>' if (i+j)%2 else f'<path d="M{x-e} {y}h{s+2*e}v{s}h-{s+2*e}z"/>'
    if k=='c':
        return ''.join(put(CC,c,100+i*200,100+j*200,h=176,rot=[0,90,180,270][(i+2*j+i*j)%4]) for i in range(4) for j in range(3))
    return f'<g fill="{c}">{o}</g>'
# the two Cs alone, for the "sent" pattern
def _cc():
    s,g=48,34;a=230;b=a+s+g; ring=lambda r:D(0,0,r).difference(D(0,0,r-s)); cut=box(0,-s/2-g,999,s/2+g)
    return U([ring(a-s-g).difference(cut),ring(a).difference(cut),ring(b).difference(cut)])
CC=_cc()
T=dict(a='Set Apart',b='Woven',c='Sent')
def svg(w,h,bg,inner,lab): return f'<svg role="img" aria-label="{lab}" viewBox="0 0 {w} {h}" style="display: block; width: {w}px; height: {h}px; background: {bg}">{inner}</svg>'
def img(id,alt): return f'<img src="{id}" alt="{alt}" style="display: block; width: 800px; height: 600px; object-fit: cover">'
for k,(slug,m) in MARKS.items():
    c=C[k]; L=lock(m); hh=dict(a=460,b=520,c=480)[k]
    d=f'{OUT}/{slug}'; os.makedirs(d,exist_ok=True)
    for n,g in(('mark',m),('mark-with-name',L)):
        for cn,cc in(('black','#111111'),('white','#FFFFFF'),('colour',c['ink2'] if k!='a' else c['ink'])):
            if k=='a' and cn=='colour': continue
            a,b,e,f=g.bounds; open(f'{d}/{n}-{cn}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a:.2f} {b:.2f} {e-a:.2f} {f-b:.2f}"><title>The Cool Christian</title><path fill="{cc}" fill-rule="evenodd" d="{P(g)}"/></svg>')
    t=T[k]; dark=c['bg2'] if k=='a' else c['bg']; lite=c['bg'] if k=='a' else c['bg2']
    tees=f'<g transform="translate(12 118) scale(.485)">{flat(dark,lite,True)}{put(m,dark,515,262,h=74)}</g><g transform="translate(400 118) scale(.485)">{flat(dark,dark,False)}<path d="M280 95C322 126 478 126 520 95M208 322C206 270 198 210 176 138M592 322C594 270 602 210 624 138M72 324C108 348 146 364 188 372M728 324C692 348 654 364 612 372M201 674C330 684 470 684 599 674" fill="none" stroke="{lite}" stroke-width="2" opacity=".55"/>{put(m,lite,400,345,h=250)}</g>'
    sizes=''.join(put(m,lite,x,200,h=s) for x,s in((95,120),(210,64),(290,36),(348,22)))
    row='<div style="display: flex">'
    body=f'''<div style="width: 1600px; height: 2500px; overflow: hidden">
{svg(1600,900,c['bg'],put(m,c['ink'],800,450,h=hh),t+' logomark')}
{row}{img(IMG[k+'-emb'],t+' mark embroidered on heavy jersey')}{img(IMG[k+'-lab'],t+' mark on a sewn label')}</div>
{row}{svg(800,600,c['mid'],tees,t+' mark on the chest and back of a T-shirt')}{svg(800,600,dark,pattern(k,lite),'Pattern made from the '+t+' mark')}</div>
{row}{svg(800,400,lite,put(L,dark,400,200,w=560),t+' mark with the brand name')}{svg(400,400,'#FFFFFF',put(m,'#111111',200,200,h=190),t+' mark in black')}{svg(400,400,dark,sizes,t+' mark at small sizes')}</div>
</div>'''
    fn={'a':'SetApart','b':'Woven','c':'Sent'}[k]
    open(f'{BO}/{fn}.dc.html','w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{t}</title>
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
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1600,"height":2500}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
