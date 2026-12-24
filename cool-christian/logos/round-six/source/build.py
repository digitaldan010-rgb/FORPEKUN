"""Exports logo files and the three presentation boards. usage: build.py <boards dir> <json of image urls>"""
import os,sys,json; from marks import *
OUT=os.path.abspath('..'); BO=sys.argv[1]; IMG=json.loads(sys.argv[2]); PD={}
def P(g):
    if id(g) not in PD: PD[id(g)]=(path(g,.06),g)
    return PD[id(g)][0]
def put(m,c,ac,cx,cy,h=None,w=None):
    """ac None = one-colour version, the picture stays an open hole (or a solid piece, for 'apart')"""
    a,b,e,d=unary_union(list(m)).bounds; s=h/(d-b) if h else w/(e-a)
    return f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.5f}) translate({-(a+e)/2:.2f} {-(b+d)/2:.2f})">{paths(m,c,ac)}</g>'
def paths(m,c,ac): return f'<path fill="{c}" fill-rule="evenodd" d="{P(m[0])}"/>'+(f'<path fill="{ac}" fill-rule="evenodd" d="{P(m[1])}"/>' if ac else '')
svg=lambda w,h,bg,inner,lab:f'<svg role="img" aria-label="{lab}" viewBox="0 0 {w} {h}" style="display: block; width: {w}px; height: {h}px; background: {bg}">{inner}</svg>'
img=lambda u,w,h,alt:f'<img src="{u}" alt="{alt}" style="display: block; width: {w}px; height: {h}px; object-fit: cover">'
from palette import *
for k,(slug,w,m) in marks().items():
    t=slug.title(); d=f'{OUT}/{slug}'; os.makedirs(d,exist_ok=True); one=lambda c:c if k=='c' else None
    for n,q in(('logo',w),('mark',m)):
        a,b,e,f=unary_union(list(q)).bounds
        for cn,c1,c2 in(('black','#111111',one('#111111')),('white','#FFFFFF',one('#FFFFFF')),('red',HOT,SUN),('cream',CREAM,SUN)):
            open(f'{d}/{n}-{cn}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a:.2f} {b:.2f} {e-a:.2f} {f-b:.2f}"><title>The Cool Christian</title>{paths(q,c1,c2)}</svg>')
    sizes=''.join(put(m,CREAM,SUN,x,150,h=z) for x,z in((560,180),(800,100),(960,56),(1070,30)))
    mh=250 if k!='b' else 210; row='<div style="display: flex">'
    body=f'''<div style="width: 1600px; height: 3500px; overflow: hidden">
{svg(1600,900,HOT,put(w,CREAM,SUN,800,450,w=940),t+' logo')}
{row}{svg(534,500,SUN,put(m,INK,HOT,267,250,h=mh),t+' logo mark')}{svg(533,500,'#FFFFFF',put(w,'#111111',one('#111111'),266,250,w=350),t+' logo in black')}{svg(533,500,'#111111',put(w,'#FFFFFF',one('#FFFFFF'),266,250,w=350),t+' logo in white')}</div>
{img(IMG[k+'-tee'],1600,1200,t+' logo on a heavyweight tee')}
{row}{img(IMG[k+'-print'],800,600,'All-over print made from the '+t+' mark')}{img(IMG[k+'-label'],800,600,t+' mark on a sewn neck label')}</div>
{svg(1600,300,HOT,sizes,t+' mark at small sizes')}
</div>'''
    open(f'{BO}/{t}.dc.html','w').write(f'''<!doctype html>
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
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1600,"height":3500}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
