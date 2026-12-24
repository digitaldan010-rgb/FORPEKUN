"""The Cool Christian, round five: solid letters. Blocks and quarter circles, hairline gaps, counters shrunk to a dot and a slit."""
from geo import *
U=unary_union; D=lambda x,y,r:Point(x,y).buffer(r,256)
def rc(x0,y0,x1,y1,tl=0,tr=0,br=0,bl=0):
    """block with its own radius on each corner"""
    g=box(x0,y0,x1,y1)
    for (x,y,sx,sy,r) in((x0,y0,1,1,tl),(x1,y0,-1,1,tr),(x1,y1,-1,-1,br),(x0,y1,1,-1,bl)):
        if r: c=box(min(x,x+sx*r),min(y,y+sy*r),max(x,x+sx*r),max(y,y+sy*r)); g=g.difference(c.difference(D(x+sx*r,y+sy*r,r)))
    return g
def glyph(ch,s=8,d=17,H=200):
    """s: slit width, d: dot radius"""
    u=H/2; w=H*.92; sl=lambda x,y0,y1:box(x-s/2,y0,x+s/2,y1)
    if ch=='o': return D(u,u,u).difference(D(u,u,d))
    if ch=='c': return D(u,u,u).difference(U([D(u,u,d),box(u,u-s/2,H+9,u+s/2)]))
    if ch=='l': return rc(0,0,186,H,br=u).difference(box(96,-9,H,H*.53))
    if ch=='h': return box(0,0,w,H).difference(U([sl(w/2,-9,H*.38),sl(w/2,H*.62,H+9)]))
    if ch=='r': W=H*.82; return U([rc(0,0,W,H*.52,tr=H*.26,br=H*.26),box(0,0,W/2,H),rc(W/2-1,H*.5,W,H,tr=W/2)]).difference(U([D(W/2,H*.26,d*.85),sl(W/2,H*.70,H+9)]))
    if ch=='i': k=H*.4; return U([D(k/2,k/2,k/2),box(0,k+s,k,H)])
    if ch=='s': W=H*.8; return U([rc(0,0,W,u+.5,tl=u),rc(0,u-.5,W,H,br=u)]).difference(U([box(W*.40,u*.62-s/2,W+9,u*.62+s/2),box(-9,u*1.38-s/2,W*.60,u*1.38+s/2)]))
    if ch=='t': W=H*.8;b=W*.27; return U([box(b,0,W-b,H),box(0,H*.22,W,H*.55)])
    if ch=='a': return rc(0,0,w,H,tl=w/2,tr=w/2).difference(U([D(w/2,H*.46,d),sl(w/2,H*.72,H+9)]))
    if ch=='n': return rc(0,0,w,H,tr=w/2).difference(sl(w/2,H*.42,H+9))
def row(t,g,**k):
    x=0;o=[]
    for ch in t: q=glyph(ch,**k); a=q.bounds; o.append(A.translate(q,x-a[0],0)); x+=a[2]-a[0]+g
    return U(o),x-g
def wide(g,w): a,b,c,d=g.bounds; f=w/(c-a); return A.translate(A.scale(g,f,f,origin=(a,b)),-a,-b)
import os
_F=Font(os.path.dirname(os.path.abspath(__file__))+'/hanken-grotesk-latin-800-normal.woff2')
def small(t,track=-22):
    x=0;o=[]
    for ch in t: g,w=_F.glyph(ch); o.append(A.translate(g,x,0)); x+=w+track
    return U(o)
def solid():
    """the whole name as one block, a small 'The' sitting on its shoulder"""
    a,w=row('cool',8); b,_=row('christian',9,s=9.5,d=18); b=wide(b,w); t=small('The'); t=wide(t,118); h=t.bounds[3]
    return U([A.translate(t,2,-h-10),a,A.translate(b,0,208)])
def tcc(H=240,s=9.5,d=20,g=9):
    """the t is a cross, tucked against two solid Cs"""
    u=H/2;b=u*.92;a=u*.60; t=U([box(a,-u*.78,a+b,H),box(0,0,2*a+b,u*.80)])
    c=A.scale(glyph('c',s*200/H,d*200/H),H/200,H/200,origin=(0,0)); x=a+b
    while A.translate(c,x,0).distance(t)<g: x+=.5
    return U([t,A.translate(c,x,0),A.translate(c,x+H+g,0)])
def tiles(W=236,top=204,bot=272,g=24,s=9,d=18.5,r=116):
    """C O / O L: the space between the four letters is the cross"""
    m=W/2; q=top/2
    c=rc(0,0,W,top,tl=r).difference(U([D(m,q,d),box(m,q-s/2,W+9,q+s/2)])); o=rc(0,0,W,top,tr=r).difference(D(m,q,d))
    p=rc(0,0,W,bot,bl=r).difference(D(m,bot/2,d)); l=rc(0,0,W,bot,br=r).difference(box(m,-9,W+9,bot*.52))
    return U([c,A.translate(o,W+g,0),A.translate(p,0,top+g),A.translate(l,W+g,top+g)])
def tiles_name():
    a=tiles(); w=a.bounds[2]; b,_=row('christian',10,s=11,d=19); return U([a,A.translate(wide(b,w),0,a.bounds[3]+24)])
def marks(): return dict(a=('solid',solid()),b=('tcc',tcc()),c=('tiles',tiles()))
