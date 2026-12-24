"""The Cool Christian, round two: three logomarks, each a single shape in a single colour."""
from geo import *
U=unary_union; D=lambda x,y,r:Point(x,y).buffer(r,256)
def set_apart(w=200,t=200,b=330,g=50):
    """four tiles, the gaps make a Latin cross; three conform, one is transformed"""
    x=w+g
    return U([box(0,0,w,t),D(x,t,w).intersection(box(x,0,x+w,t)),box(0,t+g,w,t+g+b),box(x,t+g,x+w,t+g+b)])
def woven(s=62,g=16,L=600,W=440,cy=216):
    """warp and weft: two threads each way, over and under"""
    c=[-(s+g)/2,(s+g)/2]
    V=U([box(a-s/2,0,a+s/2,L) for a in c]); H=U([box(-W/2,cy+a-s/2,W/2,cy+a+s/2) for a in c])
    for i,a in enumerate(c):
        for j,b in enumerate(c):
            if (i+j)%2: V=V.difference(box(a-s/2-.01,cy+b-s/2-g,a+s/2+.01,cy+b+s/2+g))
            else: H=H.difference(box(a-s/2-g,cy+b-s/2-.01,a+s/2+g,cy+b+s/2+.01))
    return U([V,H])
def sent(s=48,g=34,up=40):
    """a cross inside two Cs; its right arm runs out through both"""
    a=230;b=a+s+g; ring=lambda r:D(0,0,r).difference(D(0,0,r-s)); y=-up
    gap=box(0,y-s/2-g,999,y+s/2+g); e=D(0,0,b)
    arm=box(-92,y-s/2,999,y+s/2).intersection(U([e,box(-99,-99,0,99)]))
    return U([ring(a).difference(gap),ring(b).difference(gap),box(-s/2,-148,s/2,148),arm])
MARKS=dict(a=('set-apart',set_apart()),b=('woven',woven()),c=('sent',sent()))
_F=Font('hanken-grotesk-latin-600-normal.woff2')
def text(t,track=-8):
    x=0;o=[]
    for ch in t:
        if ch==' ': x+=_F.upm*.25; continue
        g,w=_F.glyph(ch); o.append(A.translate(g,x,0)); x+=w+track
    return U(o)
