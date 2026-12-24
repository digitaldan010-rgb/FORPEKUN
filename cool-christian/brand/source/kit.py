"""Shared drawing kit: colours, logo, mark, pattern. Everything on the boards comes from here."""
import base64,random,os; from marks import *
from letters import glyph as LG
RED,SUN,LINEN,CAVE,GARDEN,SKY='#FF3B24','#FFB81C','#F4F0E2','#141312','#00694B','#7CC4FF'
HERE=os.path.dirname(os.path.abspath(__file__)); PD={}
def P(g):
    if id(g) not in PD: PD[id(g)]=(path(g,.06),g)
    return PD[id(g)][0]
LOGO,MARK=word('stone'),tomb_mark(); LB=unary_union(list(LOGO)).bounds; MB=unary_union(list(MARK)).bounds
def paths(m,c,ac): return f'<path fill="{c}" fill-rule="evenodd" d="{P(m[0])}"/>'+(f'<path fill="{ac}" d="{P(m[1])}"/>' if ac else '')
def put(m,c,ac,cx,cy,w=None,h=None):
    a,b,e,d=LB if m is LOGO else MB; s=w/(e-a) if w else h/(d-b)
    return f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.5f}) translate({-(a+e)/2:.2f} {-(b+d)/2:.2f})">{paths(m,c,ac)}</g>'
def svg(w,h,inner,bg='none',st='',lab=''):
    al=f'role="img" aria-label="{lab}"' if lab else 'aria-hidden="true"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" {al} viewBox="0 0 {w} {h}" style="display:block;width:{w}px;height:{h}px;background:{bg};{st}">{inner}</svg>'
def logo(c,ac,w,st=''): h=w*(LB[3]-LB[1])/(LB[2]-LB[0]); return svg(round(w,1),round(h,1),put(LOGO,c,ac,w/2,h/2,w=w),st=st,lab='The Cool Christian')
def mark(c,ac,w,st=''): h=w*(MB[3]-MB[1])/(MB[2]-MB[0]); return svg(round(w,1),round(h,1),put(MARK,c,ac,w/2,h/2,w=w),st=st,lab='The Cool Christian mark')
def crop(W,H,c,ac,bg,w,cx,cy,st=''):
    """the mark blown up and cut by the edge; keep the doorway whole"""
    return svg(W,H,put(MARK,c,ac,cx,cy,w=w),bg=bg,st=st)
# --- pattern: six shapes taken from the logo, one per square
def tile(k,x,y,S,bg,f,a):
    r=S/2; q=lambda s:f'<g transform="translate({x} {y}) scale({S/100})">{s}</g>'
    b=f'<path fill="{bg}" d="M0 0H100V100H0Z"/>'
    return q(b+{'door':f'<path fill="{f}" d="M18 100V50A32 32 0 0 1 82 50V100Z"/>',
     'tomb':f'<circle cx="50" cy="50" r="50" fill="{f}"/><path fill="{a}" d="M33 76V45A17 17 0 0 1 67 45V76Z"/>',
     'stone':f'<circle cx="50" cy="50" r="50" fill="{f}"/>',
     'dot':f'<circle cx="50" cy="50" r="50" fill="{f}"/><circle cx="50" cy="50" r="13" fill="{a}"/>',
     'rise':f'<path fill="{f}" d="M0 100A50 50 0 0 1 100 100Z"/><circle cx="50" cy="25" r="17" fill="{a}"/>',
     'foot':f'<path fill="{f}" d="M0 0H100A100 100 0 0 1 0 100Z"/>',
     'foot2':f'<path fill="{f}" d="M100 0H0A100 100 0 0 0 100 100Z"/>',
     'cross':f'<path fill="{f}" d="M36 0H64V24H92V52H64V100H36V52H8V24H36Z"/>',
     'slit':f'<path fill="{f}" d="M0 0H100V100H53V46H47V100H0Z"/>'}[k])
SEQ=['tomb','foot','door','rise','cross','stone','slit','foot2','dot','door']
def pattern(cols,rows,S,pal,seed=3,x0=0,y0=0):
    """pal: list of (background, shape, accent)"""
    R=random.Random(seed); o='';g={}
    for j in range(rows):
        for i in range(cols):
            ks=[k for k in SEQ if k not in(g.get((i-1,j),(0,0))[0],g.get((i,j-1),(0,0))[0],g.get((i-2,j),(0,0))[0])]
            ps=[p for p in range(len(pal)) if pal[p][0] not in(pal[g[(i-1,j)][1]][0] if(i-1,j) in g else 0,pal[g[(i,j-1)][1]][0] if(i,j-1) in g else 0)]
            k,p=R.choice(ks),R.choice(ps); g[i,j]=(k,p); o+=tile(k,x0+i*S,y0+j*S,S,*pal[p])
    return o
FULL=[(RED,LINEN,SUN),(SUN,CAVE,RED),(CAVE,RED,SUN),(LINEN,RED,SUN),(CAVE,SUN,RED),(RED,CAVE,SUN),(SUN,RED,LINEN)]
WIDE=FULL+[(GARDEN,LINEN,SUN),(SKY,CAVE,RED),(GARDEN,SKY,LINEN),(LINEN,GARDEN,SUN)]
TONE=[(RED,'#E82D17',RED),('#F5341E','#FF4C36','#F5341E')]
# --- html
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
FACE='@font-face{font-family:"TCC Stone";src:url(data:font/woff2;base64,'+b64(f'{HERE}/../fonts/TCCStone-Regular.woff2')+') format("woff2")}'
def stamp(W,H,r=22,fill=RED):
    """postage-stamp edge"""
    n=round(W/(r*2.6)); m=round(H/(r*2.6)); a=W/n;b=H/m; c=''.join(f'<circle cx="{(i+.5)*a:.1f}" cy="{y}" r="{r*.62:.1f}"/>' for i in range(n) for y in(0,H))+''.join(f'<circle cy="{(i+.5)*b:.1f}" cx="{x}" r="{r*.62:.1f}"/>' for i in range(m) for x in(0,W))
    return f'<mask id="st{W}{H}"><rect width="{W}" height="{H}" fill="#fff"/><g fill="#000">{c}</g></mask><rect width="{W}" height="{H}" fill="{fill}" mask="url(#st{W}{H})"/>'
