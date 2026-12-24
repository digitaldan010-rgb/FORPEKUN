"""Exports logo files and the three presentation boards. usage: build.py <boards dir> <json of image urls>"""
import os,sys,json; from marks import *; from fabric import C
OUT=os.path.abspath('..'); BO=sys.argv[1]; IMG=json.loads(sys.argv[2]); NAME=text('The Cool Christian'); PD={}
def P(g):
    if id(g) not in PD: PD[id(g)]=(path(g,.06),g)
    return PD[id(g)][0]
def put(g,c,cx,cy,h=None,w=None):
    a,b,e,d=g.bounds; s=h/(d-b) if h else w/(e-a)
    return f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.5f}) translate({-(a+e)/2:.2f} {-(b+d)/2:.2f})"><path fill="{c}" fill-rule="evenodd" d="{P(g)}"/></g>'
def lock(g):
    a,b,c,d=g.bounds; s=300/(d-b); m=A.translate(A.scale(g,s,s,origin=(a,b)),-a,-b)
    n=fit_to(NAME,0,0,h=118); q=n.bounds; return U([m,A.translate(n,m.bounds[2]+80,150-(q[3]-q[1])/2)])
svg=lambda w,h,bg,inner,lab:f'<svg role="img" aria-label="{lab}" viewBox="0 0 {w} {h}" style="display: block; width: {w}px; height: {h}px; background: {bg}">{inner}</svg>'
img=lambda u,w,h,alt:f'<img src="{u}" alt="{alt}" style="display: block; width: {w}px; height: {h}px; object-fit: cover">'
for k,(slug,m) in MARKS.items():
    c=C[k]; t=slug.title(); L=lock(m); d=f'{OUT}/{slug}'; os.makedirs(d,exist_ok=True)
    for n,g in(('mark',m),('mark-with-name',L)):
        for cn,cc in(('black','#111111'),('white','#FFFFFF'),('colour',c['bg'] if k=='a' else c['dk'])):
            a,b,e,f=g.bounds; open(f'{d}/{n}-{cn}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a:.2f} {b:.2f} {e-a:.2f} {f-b:.2f}"><title>The Cool Christian</title><path fill="{cc}" fill-rule="evenodd" d="{P(g)}"/></svg>')
    sizes=''.join(put(m,c['lt'],x,200,h=s) for x,s in((98,112),(222,60),(302,34),(358,20)))
    row='<div style="display: flex">'
    body=f'''<div style="width: 1600px; height: 3100px; overflow: hidden">
{svg(1600,900,c['bg'],put(m,c['ink'],800,450,h=dict(a=400,b=480,c=470)[k]),t+' logomark')}
{img(IMG[k+'-tee'],1600,1200,t+' mark on a heavyweight tee')}
{row}{img(IMG[k+'-print'],800,600,'All-over print made from the '+t+' mark')}{img(IMG[k+'-label'],800,600,t+' mark on a sewn neck label')}</div>
{row}{svg(800,400,'#FFFFFF',put(L,'#111111',400,200,w=580),t+' mark with the brand name')}{svg(400,400,c['lt'],put(m,c['dk'],200,200,h=170),t+' mark in one colour')}{svg(400,400,c['dk'],sizes,t+' mark at small sizes')}</div>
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
