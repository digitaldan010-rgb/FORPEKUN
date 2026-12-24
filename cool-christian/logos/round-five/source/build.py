"""Exports logo files and the three presentation boards. usage: build.py <boards dir> <json of image urls>"""
import os,sys,json; from marks import *
OUT=os.path.abspath('..'); BO=sys.argv[1]; IMG=json.loads(sys.argv[2]); PD={}
def P(g):
    if id(g) not in PD: PD[id(g)]=(path(g,.06),g)
    return PD[id(g)][0]
def put(g,c,cx,cy,h=None,w=None):
    a,b,e,d=g.bounds; s=h/(d-b) if h else w/(e-a)
    return f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.5f}) translate({-(a+e)/2:.2f} {-(b+d)/2:.2f})"><path fill="{c}" fill-rule="evenodd" d="{P(g)}"/></g>'
svg=lambda w,h,bg,inner,lab:f'<svg role="img" aria-label="{lab}" viewBox="0 0 {w} {h}" style="display: block; width: {w}px; height: {h}px; background: {bg}">{inner}</svg>'
img=lambda u,w,h,alt:f'<img src="{u}" alt="{alt}" style="display: block; width: {w}px; height: {h}px; object-fit: cover">'
from palette import *
#            hero ground, hero logo, width | black-tile lockup | small sizes ground, logo
SET=dict(a=(HOT,CREAM,940,INK,HOT),b=(BLUE,CREAM,880,CREAM,BLUE),c=(OLIVE,LIME,520,LIME,OLIVE))
NAMED=tiles_name()
for k,(slug,m) in marks().items():
    t=slug.title(); bg,fg,hw,sb,sf=SET[k]; second=dict(a=m,b=m,c=NAMED)[k]; d=f'{OUT}/{slug}'; os.makedirs(d,exist_ok=True)
    for n,g in(('logo',m),)+((('logo-with-name',NAMED),) if k=='c' else ()):
        for cn,cc in(('black','#111111'),('white','#FFFFFF'),('colour',bg)):
            a,b,e,f=g.bounds; open(f'{d}/{n}-{cn}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a:.2f} {b:.2f} {e-a:.2f} {f-b:.2f}"><title>The Cool Christian</title><path fill="{cc}" fill-rule="evenodd" d="{P(g)}"/></svg>')
    wd=m.bounds[2]-m.bounds[0]; sizes=''.join(put(m,sf,x,200,w=z) for x,z in((250,260),(480,130),(620,68),(715,36)))
    row='<div style="display: flex">'
    body=f'''<div style="width: 1600px; height: 3100px; overflow: hidden">
{svg(1600,900,bg,put(m,fg,800,450,w=hw),t+' logo')}
{img(IMG[k+'-tee'],1600,1200,t+' mark on a heavyweight tee')}
{row}{img(IMG[k+'-print'],800,600,'All-over print made from the '+t+' mark')}{img(IMG[k+'-label'],800,600,t+' mark on a sewn neck label')}</div>
{row}{svg(800,400,'#FFFFFF',put(second,INK,400,200,h=dict(a=210,b=190,c=310)[k]),t+' logo in black')}{svg(800,400,sb,sizes,t+' logo at small sizes')}</div>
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
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1600,"height":3100}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
