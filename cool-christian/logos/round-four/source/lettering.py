"""Single-weight letter drawing: every letter is built from strokes, no font."""
from geo import *
import math
from shapely.geometry import LineString
U=unary_union; D=lambda x,y,r:Point(x,y).buffer(r,128)
def line(P,r,w,cap='flat'):
    """polyline with rounded corners (r single or per corner), stroked to width w"""
    n=len(P); rs=[r]*n if not isinstance(r,(list,tuple)) else [0]+list(r)+[0]; o=[P[0]]
    for i in range(1,n-1):
        p,q,s=P[i-1],P[i],P[i+1]; R=rs[i]
        if R<=0: o.append(q); continue
        u=((p[0]-q[0]),(p[1]-q[1])); v=((s[0]-q[0]),(s[1]-q[1])); lu=math.hypot(*u); lv=math.hypot(*v)
        u=(u[0]/lu,u[1]/lu); v=(v[0]/lv,v[1]/lv); a=(q[0]+u[0]*R,q[1]+u[1]*R); c=(q[0]+(u[0]+v[0])*R,q[1]+(u[1]+v[1])*R)
        for k in range(33):
            t=k/32*math.pi/2; o.append((c[0]-v[0]*R*math.cos(t)-u[0]*R*math.sin(t),c[1]-v[1]*R*math.cos(t)-u[1]*R*math.sin(t)))
    o.append(P[-1])
    return LineString(o).buffer(w/2,64,cap_style=cap,join_style='mitre')
def glyph(ch,W,H,w,r=None,m=.5):
    """capital in a W x H box, single stroke weight"""
    a=w/2; l,R,t,b=a,W-a,a,H-a; r=(W-w)/2 if r is None else r; c=H*m; L=lambda P,q=r:line(P,q,w)
    return {
     'C':lambda:L([(R,H*.36),(R,t),(l,t),(l,b),(R,b),(R,H*.64)]),
     'O':lambda:rbox(0,0,W,H,r+a).difference(rbox(w,w,W-w,H-w,max(r-a,.01))),
     'H':lambda:U([box(0,0,w,H),box(W-w,0,W,H),box(0,c-a,W,c+a)]),
     'R':lambda:U([L([(l,H),(l,t),(R,t),(R,c),(l,c)],[0,r,r]),L([(l,c),(R,c),(R,H)],[min(r,20)])]) ,
     'I':lambda:box(0,0,w,H),
     'S':lambda:L([(R,H*.30),(R,t),(l,t),(l,c),(R,c),(R,b),(l,b),(l,H*.70)]),
     'A':lambda:U([L([(l,H),(l,t),(R,t),(R,H)]),box(l,H*.6-a,R,H*.6+a)]),
     'N':lambda:L([(l,H),(l,t),(R,t),(R,H)],[0,r]),
     'T':lambda:U([box(0,0,W,w),box(W/2-a,0,W/2+a,H)]),
     'E':lambda:U([box(0,0,w,H),box(0,0,W,w),box(0,c-a,W,c+a),box(0,H-w,W,H)]),
     'L':lambda:U([box(0,0,w,H),box(0,H-w,W,H)])}[ch]()
def word(s,W,H,w,g,r=None,m=.5):
    x=0;o=[]
    for ch in s:
        q=glyph(ch,W,H,w,r,m); o.append(A.translate(q,x,0)); x+=q.bounds[2]+g
    return U(o),x-g
