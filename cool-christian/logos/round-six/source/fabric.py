"""Rendered garments: tee, draped all-over print, sewn neck label."""
import numpy as np,sys; from PIL import Image,ImageDraw; from scipy.ndimage import gaussian_filter as G, distance_transform_edt as edt, map_coordinates as mc
from marks import *
W,H=1600,1200; rng=np.random.default_rng(11); Y,X=np.mgrid[0:H,0:W].astype(np.float32)
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)**2.2
def raster(gs):
    im=Image.new('L',(W*2,H*2),0);dr=ImageDraw.Draw(im)
    for g in gs:
        for P in polys(g):
            dr.polygon([(x*2,y*2) for x,y in P.exterior.coords],fill=255)
            for i in P.interiors: dr.polygon([(x*2,y*2) for x,y in i.coords],fill=0)
    return np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255
def at(g,cx,cy,h,rot=0):
    a,b,c,d=g.bounds;s=h/(d-b);g=A.translate(A.scale(g,s,s,origin=(0,0)),0,0);p=g.envelope.centroid
    return A.rotate(A.translate(g,cx-p.x,cy-p.y),rot,origin=(cx,cy))
def noise(sx,sy):   # smooth noise, made small then enlarged
    k=max(1,int(min(sx,sy)//10)); a=G(rng.standard_normal((H//k+2,W//k+2)).astype(np.float32),(sy/k,sx/k))
    n=mc(a,[Y/k,X/k],order=1) if k>1 else a[:H,:W]; return n/n.std()
def light(h,k): gy,gx=np.gradient(h);n=1/np.sqrt(1+(gx*k)**2+(gy*k)**2);return np.clip((gx*k*.6+gy*k*.55+.58)*n/.58,.12,1.9)
def knit(p=5): u=X/p;return .93+.07*np.sin(2*np.pi*u)*np.sin(2*np.pi*(Y+np.abs((u%1)-.5)*p)/(p*.9))
def out(rgb,p,q=90): Image.fromarray((np.clip(rgb+rng.normal(0,.003,(H,W,1)),0,1)**(1/2.2)*255).astype('uint8')).save(p,quality=q)
def pair(m,cx,cy,h,rot=0):
    """place main and accent together"""
    a,b,c,d=unary_union(list(m)).bounds; s=h/(d-b)
    return [A.rotate(A.translate(A.scale(g,s,s,origin=(0,0)),cx-s*(a+c)/2,cy-s*(b+d)/2),rot,origin=(cx,cy)) for g in m]
def pattern(k,m):
    w,h,z=dict(a=(214,196,168),b=(290,196,150),c=(214,196,168))[k]
    o=[pair(m,i*w+(j%2)*w/2,j*h+40,z,0) for j in range(-1,8) for i in range(-1,10)]
    return raster([q[0] for q in o]),raster([q[1] for q in o])
def drape(k,m,bg,fg,ac,p):
    P,Q=pattern(k,m); t=X*.86+Y*.5+90*noise(300,340); f=0
    for wl,am,ph in((760,1,.3),(430,.42,1.7)): f=f+am*np.sin(2*np.pi*t/wl+ph+.5*noise(260,300))
    h=G(f,6)*44; gy,gx=np.gradient(h); P,Q=[mc(z,[Y+gy*42,X+gx*42],order=1,mode='reflect') for z in(P,Q)]
    s=G(light(h,1.35),2); s=.30+.70*s; c=hx(bg)*(1-P-Q)[...,None]+hx(fg)*P[...,None]+hx(ac)*Q[...,None]
    out(c*(s*knit(4))[...,None]+(np.clip(s-1.05,0,1)*.10)[...,None],p)
def tee(m,col,ink,ac,wall,p,front=False):
    # boxy, heavy, dropped shoulder; y down, centre 800
    def seg(a,b,bend=0):
        a,b=np.array(a,float),np.array(b,float);t=np.linspace(0,1,40)[:,None];n=np.array([-(b-a)[1],(b-a)[0]]);return a+(b-a)*t+n*bend*4*t*(1-t)
    half=np.vstack([seg((0,88),(138,88)),seg((138,88),(388,150),-.03),seg((388,150),(588,508),-.035),seg((588,508),(392,590),-.02),seg((392,590),(344,428),.03),seg((344,428),(360,1096),.008),seg((360,1096),(0,1108),-.01)])
    L=half[::-1]*[-1,1]; g=Polygon(np.vstack([half,L])+[800,0]).buffer(-5).buffer(8).buffer(-3)
    ell=lambda a,b:A.translate(A.scale(D(0,0,1),a,b),800,80); nb=92 if front else 34
    g=g.difference(ell(126,nb)); collar=ell(126+30,nb+30).intersection(g)
    M=raster([g]); d=edt(M>.5)
    f=(.55*noise(150,210)+.3*noise(60,170)+.10*noise(26,60))
    pull=lambda cx,cy,a:np.exp(-(((X-cx)/170)**2+((Y-cy)/200)**2))*np.sin(((X-cx)*np.cos(a)+(Y-cy)*np.sin(a))/21+noise(150,150)*.8)*.45
    f+=pull(480,500,.75)+pull(1120,500,2.39)
    h=G(f,5)*13+np.sqrt(np.clip(1-(1-np.clip(d/12,0,1))**2,0,1))*4.5
    # seams
    def seam(pts,w=1.5):
        im=Image.new('L',(W,H),0);ImageDraw.Draw(im).line([tuple(q) for q in pts],fill=255,width=3);return G(np.asarray(im,np.float32)/255,w)
    S=0
    for sg in(1,-1):
        S=S+seam(seg((388,150),(344,428),.05)*[sg,1]+[800,0])+.8*seam(seg((566,470),(376,548),-.02)*[sg,1]+[800,0])
    S=S+.8*seam(np.vstack([seg((-357,1066),(357,1066),-.012)])+[800,0])
    K=raster([collar]); S=S+1.1*np.clip(G(K,1.2)*(1-G(K,1.2))*4,0,1)*(M>.5); rib=1-.10*K*(.5+.5*np.sin(X/2.2))
    s=light(h-S*5,.62)*knit(5)*rib*(1-.3*np.clip(S,0,1))
    I,J=raster([m[0]]),raster([m[1]]); gy,gx=np.gradient(G(h,6)); I,J=[mc(z,[Y+gy*5,X+gx*5],order=1) for z in(I,J)]
    base=hx(col); body=base*(1-(I+J)[...,None]*.97)+(hx(ink)*I[...,None]+hx(ac)*J[...,None])*.97
    body=body*s[...,None]+np.clip(s-1.1,0,1)[...,None]*.035
    v=1.05-.32*(((X-560)/W)**2+((Y-380)/H)**2)*1.8; w=hx(wall)*v[...,None]
    sh=G(np.roll(M,(26,20),(0,1)),26)*.42+G(np.roll(M,(8,6),(0,1)),6)*.35
    w=w*(1-np.clip(sh,0,.8))[...,None]
    out(w*(1-M[...,None])+body*M[...,None],p)
def label(m,col,lab,ink,ac,p):
    f=noise(170,200);h=G(f,8)*24;s=light(h,1.1)*knit(7); c=hx(col)*s[...,None]
    r=raster([box(470,290,1130,910)]);q=m[0].bounds; I,J=[raster([z]) for z in pair(m,800,600,min(330,480*(q[3]-q[1])/(q[2]-q[0])))];d=edt(r>.5)
    sh=G(np.roll(r,(16,12),(0,1)),14)*.6;c=c*(1-sh*(1-r))[...,None]
    tw=.93+.05*np.sin(2*np.pi*(X+Y)/5)+.03*np.sin(2*np.pi*Y/3.6); q=light(G(np.minimum(d,8),2)+h*.25,.5)*tw
    l=(hx(lab)*(1-I-J)[...,None]+hx(ink)*I[...,None]+hx(ac)*J[...,None])*q[...,None]
    st=0
    for x,y in((498,318),(1102,318),(498,882),(1102,882)):
        st=st+np.clip(1-((X-x)/3.6)**2,0,1)*(np.abs(Y-y)<19)+0
    st=np.clip(st,0,1)[...,None]; o=c*(1-r[...,None])+l*r[...,None]; out(o*(1-st)+hx(ink)*st,p)
from palette import *
if __name__=='__main__':
    o,k=sys.argv[1:3]; _,w,m=marks()[k]
    drape(k,m,CREAM,HOT,SUN,f'{o}/{k}-print.jpg')
    tee(pair(w,800,460,248),HOT,CREAM,SUN,'#D9D6CB',f'{o}/{k}-tee.jpg')
    label(m,INK,HOT,CREAM,SUN,f'{o}/{k}-label.jpg')
