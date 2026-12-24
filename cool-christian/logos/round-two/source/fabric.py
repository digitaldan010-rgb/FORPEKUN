"""Rendered fabric close-ups: embroidery on heavy jersey, and a sewn woven label."""
import numpy as np,sys; from PIL import Image,ImageDraw; from scipy.ndimage import gaussian_filter as G, distance_transform_edt as edt, rotate
from marks import *
W,H=1600,1200; rng=np.random.default_rng(7); Y,X=np.mgrid[0:H,0:W].astype(np.float32)
hexc=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])**2.2
def mask(shape,cx,cy,h,rot=0):
    a,b,c,d=shape.bounds;s=h/(d-b);k=2; g=A.translate(A.rotate(A.scale(shape,s,s,origin=(a,b)),rot,origin='center'),0,0); e=g.centroid if 0 else None
    p,q,r,t=g.bounds; g=A.scale(A.translate(g,cx-(p+r)/2,cy-(q+t)/2),k,k,origin=(0,0))
    im=Image.new('L',(W*k,H*k),0);dr=ImageDraw.Draw(im)
    for P in polys(g):
        dr.polygon(list(P.exterior.coords),fill=255)
        for i in P.interiors: dr.polygon(list(i.coords),fill=0)
    return np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255
def light(h,amt):   # height map to shading, light from top left
    gy,gx=np.gradient(h); n=1/np.sqrt(1+(gx*amt)**2+(gy*amt)**2); return np.clip((gx*amt*.55+gy*amt*.62+.56)*n/.56,0,2.4)
def folds(sc,ang): 
    n=G(rng.standard_normal((H,W)).astype(np.float32),(sc,sc*2.2)); n/=n.std(); return n
def jersey(p=9):    # knit V columns
    u=X/p; v=(Y+np.abs((u%1)-.5)*p*1.5)/(p*.82); return (np.abs(np.sin(np.pi*u))**.6)*(.55+.45*np.abs(np.sin(np.pi*v)))
def twill(p=6): return .5+.5*np.sin(2*np.pi*(X+Y)/p)*np.cos(2*np.pi*(X-Y)/(p*2.6))
def grade(rgb): 
    vig=1-.34*(((X-W*.42)/W)**2+((Y-H*.4)/H)**2)*1.9; rgb=rgb*vig[...,None]; rgb=rgb+rng.normal(0,.0035,(H,W,1)); return Image.fromarray((np.clip(rgb,0,1)**(1/2.2)*255).astype('uint8'))
def cloth(col,p=9,amp=1.):
    f=folds(120,0); base=light(G(f,8)*26,1.5)*.5+.5; k=jersey(p); nz=G(rng.standard_normal((H,W)),1.2)
    return hexc(col)*(base*(.62+.5*k)*(1+.22*nz))[...,None], base
def embroidery(shape,col,thread,h):
    c,base=cloth(col); m=mask(shape,W/2,H/2,h); d=edt(m>.5); hgt=np.minimum(d,11); hgt=G(np.sqrt(np.clip(22*hgt-hgt**2,0,None)),1.1)
    j=G(rng.standard_normal((H,W)),(1,9))*3
    st=np.abs(np.sin(np.pi*(X*.30+Y+j)/5.4))**.7; seg=.5+.5*np.sin(2*np.pi*(X+ (np.floor((X*.3+Y)/5.4)*37%83))/83)
    s=light(hgt,.42)*(.5+.55*st)*(.93+.09*seg)*base
    sh=G(np.roll(m,(9,8),(0,1)),7)*.55; c=c*(1-sh*(1-m))[...,None]
    pk=G(m,16)-m; c=c*(1-.25*np.clip(pk,0,1))[...,None]
    return grade(c*(1-m[...,None])+hexc(thread)*s[...,None]*m[...,None]*.92)
def label(shape,col,lab,ink,h):
    c,base=cloth(col,8); a,b,cc,d=shape.bounds; r=box(0,0,820,560); L=mask(r,W/2,H/2,560); M=mask(shape,W/2,H/2,h)
    sh=G(np.roll(L,(16,13),(0,1)),13)*.62; c=c*(1-sh*(1-L))[...,None]
    dd=edt(L>.5); edge=np.clip(dd/9,0,1); t=twill(5); rib=.5+.5*np.sin(2*np.pi*Y/4.2)
    s=(light(G(np.minimum(dd,9),2),.35))*(.80+.16*t+.10*rib)*(base*.55+.45)*(1+.05*G(rng.standard_normal((H,W)),.8))
    fold=1-.13*np.exp(-((np.abs(X-W/2)-352)/3.)**2)
    j=(.5+.5*np.sin(2*np.pi*Y/4.2+np.pi)); M2=np.clip(G(M,.8),0,1)
    lab3=hexc(lab)*s[...,None]*fold[...,None]; ink3=hexc(ink)*(s*(.82+.3*j))[...,None]
    o=c*(1-L[...,None])+(lab3*(1-M2[...,None])+ink3*M2[...,None])*L[...,None]
    # four corner/side stitches
    for sx in(-1,1):
        x0=W/2+sx*381; on=(np.abs(Y-H/2)<262); dash=np.clip(np.sin(2*np.pi*(Y-H/2)/34)*4+1.2,0,1); w=np.clip(1-((X-x0)/4.2)**2,0,1)**.5*dash*on
        dk=G(np.roll(w,(3,3),(0,1)),2)*.5; o=o*(1-dk)[...,None]; o=o*(1-w)[...,None]+hexc(ink)*(.75+.4*w)[...,None]*w[...,None]
    return grade(o)
if __name__=='__main__':
    out=sys.argv[1]; k=sys.argv[2]; s=MARKS[k][1]
    E=dict(a=('#1b1b1d','#f1f0ec'),b=('#2a4a3c','#e6e8dc'),c=('#d9d9d6','#1f35b4'))[k]; Lb=dict(a=('#c9c8c4','#121213','#f1f0ec'),b=('#dcddd2','#23463a','#e6e8dc'),c=('#1c2f9c','#eeeeea','#1f35b4'))[k]
    embroidery(s,*E,h=640).save(f'{out}/{k}-emb.jpg',quality=90); label(s,*Lb,h=330).save(f'{out}/{k}-lab.jpg',quality=90)
