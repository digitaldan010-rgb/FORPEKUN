"""The Cool Christian, round three: fashion marks. One gesture each, faith underneath."""
from geo import *
U=unary_union; D=lambda x,y,r:Point(x,y).buffer(r,256)
def shift(w=150,h=218,aw=150,ah=140,g=20,lean=23):
    """a cross cut in half at speed: one half, and the same half turned 180"""
    top=U([box(0,-g/2-h,w,-g/2),box(w+g,-g/2-ah,w+g+aw,-g/2)])
    return A.skew(U([top,A.translate(A.rotate(top,180,origin=(0,0)),w,0)]),xs=-lean,origin=(0,0))
def step(w=150,H=440,bw=126,bar=172,by=132,lean=22,g=20,R=58):
    """an italic t that is also a leg mid-stride: the walking billboard"""
    c=(w+R,H-R); foot=D(*c,R+w).intersection(box(0,H-R,w+R,H+w)).difference(D(*c,R))
    return A.skew(U([box(0,0,w,H-R),foot,box(w+R-.1,H,w+R+66,H+w),box(w+g,by,w+g+bar,by+bw)]),xs=-lean,origin=(0,0))
def break_line(r=250,dx=104,g=30,cx=22,cy=-62):
    """a whole circle, cut by a cross, knocked out of line with itself"""
    d=D(0,0,r); v=box(cx-g/2,-999,cx+g/2,999)
    top=d.intersection(box(-999,-999,999,cy-g/2)).difference(v); bot=d.intersection(box(-999,cy+g/2,999,999)).difference(v)
    return U([A.translate(top,dx/2,0),A.translate(bot,-dx/2,0)])
MARKS=dict(a=('shift',shift()),b=('step',step()),c=('break',break_line()))
_F=Font('hanken-grotesk-latin-600-normal.woff2')
def text(t,track=-14):
    x=0;o=[]
    for ch in t:
        if ch==' ': x+=_F.upm*.23; continue
        g,w=_F.glyph(ch); o.append(A.translate(g,x,0)); x+=w+track
    return U(o)
