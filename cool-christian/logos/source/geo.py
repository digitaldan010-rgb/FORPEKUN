"""Shape helpers: glyph outlines -> shapely, smoothing, bezier fitting, SVG paths."""
import math, numpy as np
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union, transform
from shapely import affinity as A
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen

def rbox(x0,y0,x1,y1,r):
    r=min(r,(x1-x0)/2-.01,(y1-y0)/2-.01)
    return box(x0+r,y0+r,x1-r,y1-r).buffer(r,64)
def soften(g,r):            # round outer and inner corners
    return g.buffer(-r,32).buffer(2*r,32).buffer(-r,32)
def bez(pts,n=40):
    pts=[np.array(p,float) for p in pts]; out=[]
    for i in range(0,len(pts)-1,3):
        a,b,c,d=pts[i:i+4]
        for k in range(n):
            t=k/n; out.append(tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d))
    return out+[tuple(pts[-1])]
class Font:
    def __init__(s,p):
        s.f=TTFont(p); s.gs=s.f.getGlyphSet(); s.cm=s.f.getBestCmap(); s.upm=s.f['head'].unitsPerEm
    def glyph(s,ch):
        pen=DecomposingRecordingPen(s.gs); s.gs[s.cm[ord(ch)]].draw(pen); cs=[];cur=[]
        for op,a in pen.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo': cur.append(a[0])
            elif op=='qCurveTo':
                P=list(a)
                q=[]
                for i in range(len(P)-1):
                    on=P[i+1] if i==len(P)-2 else ((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2)
                    q.append((P[i],on))
                for c,e in q:
                    b=cur[-1]
                    cur+=[((1-t)**2*b[0]+2*(1-t)*t*c[0]+t*t*e[0],(1-t)**2*b[1]+2*(1-t)*t*c[1]+t*t*e[1]) for t in [k/24 for k in range(1,25)]]
            elif op=='curveTo': cur+=bez([cur[-1],*a],24)[1:]
            elif op in('closePath','endPath'): cs.append(cur)
        g=Polygon()
        for c in cs:
            if len(c)>2:
                p=Polygon(c).buffer(0)
                g=g.symmetric_difference(p) if s_area(c)*s_area(cs[0])<0 else g.union(p)
        return A.scale(g,1,-1,origin=(0,0)), s.gs[s.cm[ord(ch)]].width
def s_area(c): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(c,c[1:]+c[:1]))
def polys(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>1]
def fit_to(g,x,y,w=None,h=None):
    a,b,c,d=g.bounds; s=(w/(c-a)) if w else h/(d-b)
    return A.translate(A.scale(g,s,s,origin=(a,b)),x-a,y-b)
# --- cubic fitting (Schneider) so exported files have clean, editable curves
def _q(c,t): t=np.asarray(t)[:,None]; return (1-t)**3*c[0]+3*(1-t)**2*t*c[1]+3*(1-t)*t*t*c[2]+t**3*c[3]
def _fit(P,t1,t2,err,out,depth=0):
    n=len(P); d=np.linalg.norm(P[-1]-P[0])
    if n<=2: out.append([P[0],P[0]+t1*d/3,P[-1]+t2*d/3,P[-1]]); return
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=u[-1]; u=u/L
    for it in range(5):
        b0,b1,b2,b3=(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3
        A1,A2=b1[:,None]*t1,b2[:,None]*t2
        C=np.array([[np.sum(A1*A1),np.sum(A1*A2)],[np.sum(A1*A2),np.sum(A2*A2)]])
        R=P-(P[0]*(b0+b1)[:,None]+P[-1]*(b2+b3)[:,None]); X=np.array([np.sum(A1*R),np.sum(A2*R)])
        try: a=np.linalg.solve(C,X)
        except np.linalg.LinAlgError: a=np.array([L/3,L/3])
        if a[0]<1e-3*L or a[1]<1e-3*L or max(a)>3*L: a=np.array([d/3,d/3])
        c=np.array([P[0],P[0]+t1*a[0],P[-1]+t2*a[1],P[-1]]); D=_q(c,u)-P; e=np.sum(D*D,1); k=int(np.argmax(e))
        if e[k]<err**2: out.append(list(c)); return
        d1=3*((1-u)**2)[:,None]*(c[1]-c[0])+6*((1-u)*u)[:,None]*(c[2]-c[1])+3*(u*u)[:,None]*(c[3]-c[2])
        den=np.sum(d1*d1,1); u=np.clip(u-np.sum(D*d1,1)/np.where(den<1e-9,1,den),0,1); u=np.maximum.accumulate(u)
    k=min(max(k,1),n-2); t=P[k-1]-P[k+1]; t=t/(np.linalg.norm(t) or 1)
    _fit(P[:k+1],t1,t,err,out); _fit(P[k:],-t,t2,err,out)
def ring(c,err):
    P=np.array(c)[:-1]; P=P[np.linalg.norm(P-np.roll(P,1,0),axis=1)>1e-4]
    a=P-np.roll(P,1,0); b=np.roll(P,-1,0)-P
    ang=np.abs(np.degrees(np.arctan2(a[:,0]*b[:,1]-a[:,1]*b[:,0],np.sum(a*b,1))))
    la,lb=np.linalg.norm(a,axis=1),np.linalg.norm(b,axis=1); m=np.median(la)
    cor=[i for i in range(len(P)) if ang[i]>20 or (max(la[i],lb[i])>12*min(la[i],lb[i]) and max(la[i],lb[i])>4)]
    if len(cor)<2: cor=sorted({*cor,0,len(P)//2})
    f=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'); s=''
    for i,k in enumerate(cor):
        e=cor[(i+1)%len(cor)]; seg=P[k:e+1] if e>k else np.r_[P[k:],P[:e+1]]
        if i==0: s+=f'M{f(seg[0][0])} {f(seg[0][1])}'
        if len(seg)==2: s+=f'L{f(seg[1][0])} {f(seg[1][1])}'; continue
        sharp=lambda j:ang[j]>20
        t=lambda v:v/np.linalg.norm(v)
        # smooth joins share a tangent; prefer the straight neighbour's direction
        def tan(j,fwd):
            if sharp(j): return t(b[j]) if fwd else t(-a[j])
            v=a[j] if la[j]>lb[j]*3 else b[j] if lb[j]>la[j]*3 else a[j]+b[j]
            return t(v) if fwd else t(-v)
        out=[]; _fit(seg,tan(k,1),tan(e,0),err,out)
        for q in out: s+='C'+' '.join(f'{f(p[0])} {f(p[1])}' for p in q[1:])
    return s+'Z'
def path(g,err=.12): return ''.join(ring(r.coords,err) for p in polys(g) for r in [p.exterior,*p.interiors])
