"""The Cool Christian, round four: the lettering is the logo."""
from lettering import *
import numpy as np
def _sti(B,H,w,g):
    """S, T and I under one bar: the T reaches over the letters either side of it"""
    h=H-w-g; x=B+g; W=B+2*w+2*g
    return U([A.translate(glyph('S',B,h,w),0,w+g),box(0,0,W,w),box(x,0,x+w,H),box(x+w+g,w+g,W,H)]),W
def _ring(W,H,w,g,n):
    o=[];R=min(W,H)/2
    for i in range(n):
        k=i*(w+g);j=k+w; o.append(rbox(k,k,W-k,H-k,max(R-k,.02)).difference(rbox(j,j,W-j,H-j,max(R-j,.02))))
    return U(o)
def inline(w=32,g=15,H=226):
    """COOL in double lines over CHRISTIAN in single: one stroke, one gap, one block"""
    B=(13*w+7*g)/6      # makes the inner O counters equal to the gap
    a,x=word('CHRI',B,H,w,g); t,tw=_sti(B,H,w,g); b,bw=word('AN',B,H,w,g); T=x+2*g+tw+bw
    W=(T-3*g)/4; O=_ring(W,H,w,g,2); C=O.difference(box(W/2,H/2-w/2-g,W+9,H/2+w/2+g))
    L=U([line([(i*(w+g)+w/2,0),(i*(w+g)+w/2,H-i*(w+g)-w/2),(W,H-i*(w+g)-w/2)],max(W/2-i*(w+g)-w/2,0),w) for i in range(2)])
    y=H+g; p=[C,A.translate(O,W+g,0),A.translate(O,2*(W+g),0),A.translate(L,3*(W+g),0),A.translate(a,0,y),A.translate(t,x+g,y),A.translate(b,x+2*g+tw,y)]
    return U(p)
def roof(s=64,g=13,W=186,H=196,up=66,arm=60):
    """tcc: the bar of the t runs on as a roof over both Cs"""
    c=U([rbox(0,0,W,H,W/2),box(W/2,0,W,H)]).difference(U([box(W/2,H/2-15,W+1,H/2+15),D(W/2,H/2,15)])); x=arm+s+g
    return U([box(arm,-up,arm+s,s+g+H),box(0,0,x+2*W+g,s),A.translate(c,x,s+g),A.translate(c,x+W+g,s+g)])
def flow_field(w,h,st,cx,cy,amp,per,seed,arm=20,k=26,wob=.12):
    """stripes that run along a cross and turn at its corners, pushed through a slow liquid"""
    from scipy.ndimage import gaussian_filter as G
    rg=np.random.default_rng(seed); n=(int(h/st),int(w/st)); Y,X=np.mgrid[0:n[0],0:n[1]]*float(st)
    nz=lambda s:(lambda a:a/a.std())(G(rg.standard_normal(n),s/st))
    x=X+amp*nz(95); y=Y+amp*nz(95); qx=np.abs(x-cx)-arm; qy=np.abs(y-cy)-arm
    d=-np.logaddexp(-qx/k,-qy/k)*k
    return np.cos(2*np.pi*d/per)+wob*nz(70),X,Y
def _shape(F,st,mn=60):
    from skimage import measure
    F=np.pad(F,1,constant_values=-9); o=Polygon()
    for c in measure.find_contours(F,0):
        if len(c)>8:
            p=Polygon([((q[1]-1)*st,(q[0]-1)*st) for q in c]).buffer(0)
            if p.area>mn: o=o.symmetric_difference(p)
    return o
def flow(R=300,seed=1,amp=30,per=66,cx=300,cy=245,arm=33):
    """a marbled disc: the cross is only there in the way the lines move"""
    st=1.25; F,X,Y=flow_field(2*R,2*R,st,cx,cy,amp,per,seed,arm); s=_shape(np.minimum(F,(R-4-np.hypot(X-R,Y-R))/6),st)
    s=s.buffer(-2.5).buffer(5).buffer(-2.5); return U([p for p in polys(s) if p.area>500])
def flow_cloth(w=1600,h=1200): return _shape(flow_field(w,h,2,760,470,44,112,12,56,40)[0],2)
def marks(): return dict(a=('inline',inline()),b=('roof',roof()),c=('flow',flow()))
