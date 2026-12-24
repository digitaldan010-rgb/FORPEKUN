"""The Cool Christian: three logo options. Each part = (role, shape). Roles are coloured in build.py"""
from geo import *
UNB=Font('unbounded-latin-900-normal.woff2'); BAG=Font('bagel-fat-one-latin-400-normal.woff2')
def cross(cx,y0,y1,bw,barY,barH,arm,r=3): return soften(unary_union([box(cx-bw/2,y0,cx+bw/2,y1),box(cx-arm,barY,cx+arm,barY+barH)]),r)
def word(font,txt,track=0,sub={}):
    x=0;out=[]
    for i,ch in enumerate(txt):
        if ch==' ': x+=font.upm*.26; continue
        g,w=font.glyph(ch); 
        if ch in sub: g,w=sub[ch](g,w)
        out.append((i,ch,A.translate(g,x,0))); x+=w+track
    return out
U=lambda L:unary_union([g for *_,g in L])

# ---------- A  SHADES ----------
def shades(cx,y,w,h,gap=.045):
    """two round lenses with a flat brow, joined by a bridge, so they still read as o-o"""
    lw=w/2*(1-gap); th=np.linspace(0,2*math.pi,361)[:-1]; pts=[]
    for t in th:
        c,q=math.cos(t),math.sin(t); n=.62 if q<0 else .96
        px=math.copysign(abs(c)**n,c)*lw/2; py=math.copysign(abs(q)**(.7 if q<0 else 1),q)*(h*.36 if q<0 else h*.64)
        pts.append((px,py))
    l=A.rotate(Polygon(pts),3,origin=(0,0)); l=A.translate(l,w/2-lw/2,h*.36)
    return A.translate(unary_union([l,A.scale(l,-1,1,origin=(0,0)),box(-w*.08,h*.06,w*.08,h*.3)]),cx,y)
def markA():
    head=soften(Polygon([(250+232*math.copysign(abs(math.cos(t))**.88,math.cos(t)),250+232*math.copysign(abs(math.sin(t))**.88,math.sin(t))) for t in np.linspace(0,2*math.pi,721)[:-1]]),4)
    x=cross(250,84,338,42,158,42,84,5)
    sh=soften(shades(250,142,430,176).difference(x.buffer(14,join_style=2)),5)
    gl=unary_union([A.skew(box(92,200,116,264),-24,0),A.skew(box(127,200,137,264),-24,0),A.skew(box(378,200,402,264),-24,0),A.skew(box(413,200,423,264),-24,0)])
    sh=sh.difference(soften(gl,4))
    sm=LineString(bez([(172,372),(212,424),(300,424),(346,360)])).buffer(14,32)
    dim=LineString(bez([(328,344),(342,350),(354,362),(360,378)])).buffer(12,32)
    return [('head',head),('ink',unary_union([sh,sm,dim])),('cross',x)]
def tcross(font,k=1):
    """swap a font's t for a true cross in the same weight"""
    st=font.glyph('i')[0]; b=[p for p in polys(st)]; b=max(b,key=lambda p:p.area).bounds; sw=b[2]-b[0]; top=font.glyph('h')[0].bounds[1]; xh=font.glyph('n')[0].bounds[1]
    def f(g,w):
        a=sw*.92; W=sw*2.75; c=cross(W/2+sw*.1,top,0,1,0,1,1) if 0 else soften(unary_union([box(W/2-sw/2,top,W/2+sw/2,0),box(0,xh-a*.12,W,xh+a*.78)]),sw*k)
        return A.translate(c,sw*.16,0),W+sw*.32
    return f
def wordA():
    f=UNB; t=tcross(f,.06); the=U(word(f,'the',4,{'t':t})); chn=U(word(f,'christian',6,{'t':t}))
    L=word(f,'cool',-22); os=[g for i,c,g in L if c=='o']; c=[g for i,ch,g in L if ch=='c'][0]; l=[g for i,ch,g in L if ch=='l'][0]
    a=os[0].bounds; b=os[1].bounds; ov=6
    cool=[c,l]; x0,y0,x1,y1=a[0]+ov,a[1],b[2]-ov,a[3]; h=y1-y0
    sh=soften(shades((x0+x1)/2,y0+h*.0,x1-x0,h),10)
    # the light catching each lens
    gl=[]
    for q in(a,b):
        m=(q[0]+q[2])/2+ (-18 if q is a else 0); gl.append(A.skew(box(m-70,y0+h*.24,m-18,y0+h*.66),-24,0)); gl.append(A.skew(box(m+12,y0+h*.24,m+34,y0+h*.66),-24,0))
    sh=sh.difference(soften(unary_union(gl),6))
    cb=unary_union(cool+[sh]); 
    W=1000; cb2=fit_to(cb,0,0,w=W); s=W/(cb.bounds[2]-cb.bounds[0]); ox,oy=cb.bounds[0],cb.bounds[1]
    mv=lambda g:A.translate(A.scale(g,s,s,origin=(ox,oy)),-ox,-oy)
    C=fit_to(chn,0,0,w=W); top=cb2.bounds[3]+34; C=A.translate(C,0,top)
    # "the" tucks over c-o, left of the l ascender
    xh=mv(c).bounds[1]; T=fit_to(the,0,0,h=112); T=A.translate(T,4,xh-26-112)
    return [('ink',unary_union([T,mv(unary_union(cool)),C])),('lens',mv(sh))]

# ---------- B  THE CUT ----------
def L_(ch,w,h,k=20):
    R=lambda *a:rbox(*a,k*.45); big=min(w,h)*.42; full=rbox(0,0,w,h,9)
    if ch=='O': return rbox(0,0,w,h,big).difference(rbox(w/2-k*.75,h*.27,w/2+k*.75,h*.73,k*.75))
    if ch=='C': return rbox(0,0,w,h,big).difference(unary_union([rbox(w*.47-k*.6,h*.26,w*.47+k*.75,h*.74,k*.6),box(w*.47,h*.42,w+5,h*.58)]))
    if ch=='I': return full
    if ch=='L': return full.difference(box(w*.6,-5,w+5,h*.68))
    if ch=='H': return full.difference(unary_union([R(w/2-k/2,-20,w/2+k/2,h*.41),R(w/2-k/2,h*.59,w/2+k/2,h+20)]))
    if ch=='E': return full.difference(unary_union([R(w*.42,h*.31-k*.42,w+20,h*.31+k*.42),R(w*.42,h*.69-k*.42,w+20,h*.69+k*.42)]))
    if ch=='T': return unary_union([rbox(0,0,w,h*.46,9),rbox(w*.29,0,w*.71,h,9)])
    if ch=='R':
        o=unary_union([rbox(0,0,w,h*.6,w*.4),box(0,0,w*.5,h*.5),rbox(0,0,w*.5,h,9),rbox(w*.2,h*.5,w,h,9)])
        return unary_union([o,rbox(0,h*.4,w*.9,h*.8,4)]).difference(unary_union([R(w*.5-k*.5,h*.19,w*.5+k*.5,h*.36),R(w/2-k/2,h*.66,w/2+k/2,h+20),Polygon([(w+6,h*.45),(w*.8,h*.53),(w+6,h*.6)])]))
    if ch=='S': return rbox(0,0,w,h,big*.95).difference(unary_union([R(w*.44,h*.33-k*.45,w+20,h*.33+k*.45),R(-20,h*.67-k*.45,w*.56,h*.67+k*.45)]))
    if ch=='A': return Polygon([(w*.2,0),(w*.8,0),(w,h),(0,h)]).difference(unary_union([R(w/2-k*.5,h*.25,w/2+k*.5,h*.48),R(w/2-k*.55,h*.7,w/2+k*.55,h+20)]))
    if ch=='N': return full.difference(unary_union([Polygon([(w*.36,h+5),(w*.36,h*.4),(w*.36+k*1.5,h+5)]),Polygon([(w*.64,-5),(w*.64,h*.6),(w*.64-k*1.5,-5)])]))
def dens(g,s=4): return g.segmentize(s)
def lay():
    g=15; P=[]
    def put(ch,x,y,w,h,k=20): P.append((ch,A.translate(L_(ch,w,h,k),x,y)))
    bar=318; bh=96; H=900; sw=100
    x=0; ws=dict(C=128,H=136,R=136,I=72,S=124)
    for ch in 'CHRIS':
        w=ws[ch]; y=bar if ch!='S' else bar+bh+g
        put(ch,x,y,w,H-y); x+=w+g
    st=x; x+=sw+g; arm=124+g
    for ch,w,y in(('I',84,bar+bh+g),('A',156,bar),('N',142,bar)): put(ch,x,y,w,H-y); x+=w+g
    Wd=x-g; cx=st+sw/2
    X=unary_union([box(st,-26,st+sw,H),box(cx-sw/2-arm,bar,cx+sw/2+arm,bar+bh)])
    # top row:  T/H/E stacked, C, O  | O, L
    th=bar-g; tw=132; eh=(th-2*g)/3
    for i,ch in enumerate('THE'): put(ch,0,i*(eh+g),tw,eh,14)
    lw=(st-g-tw-g-g)/2; put('C',tw+g,0,lw,th,30); put('O',tw+2*g+lw,0,lw,th,30)
    r0=st+sw+g; rw=(Wd-r0-g); put('O',r0,0,rw*.53,th,30); put('L',r0+rw*.53+g,0,rw*.47,th,30)
    return P,X,Wd,H,cx
def warp(W,H,amp=1):
    def f(x,y,z=None):
        x=np.asarray(x,float);y=np.asarray(y,float);u=x/W;v=y/H
        ny=y+amp*(46*np.sin(2*math.pi*(u*.95+.02))+ (v-.36)*H*(.10*np.sin(math.pi*u)))
        nx=x+amp*(26*np.sin(2*math.pi*(v*.9+.08))*(1)+ (u-.5)*W*.07*np.sin(math.pi*np.clip(v,0,1)))
        return nx,ny
    return f
def markB():
    P,X,W,H,cx=lay(); keep=X.buffer(15,join_style=2); w=warp(W,H)
    ink=unary_union([soften(transform(w,dens(g.difference(keep))),5) for _,g in P]); x=soften(transform(w,dens(X)),7)
    return [('ink',ink),('cross',x)]
def iconB():
    """C + cross + C, cut from the same block"""
    W=560;H=600;sw=96;g=16;cx=W/2;bar=170;bh=92;arm=150
    X=unary_union([box(cx-sw/2,0,cx+sw/2,H),box(cx-sw/2-arm,bar,cx+sw/2+arm,bar+bh)]); cw=(W-sw)/2-g
    l=[A.translate(L_('C',cw,H-40,34),0,20),A.translate(L_('C',cw,H-40,34),cx+sw/2+g,20)]
    return X
def iconB2():
    W=620;H=620;sw=104;g=16;bar=0
    # crossbar roofs the two Cs: T C C in one block
    cx=W/2; top=150; bh=100; cw=(W-sw)/2-g
    X=unary_union([box(cx-sw/2,0,cx+sw/2,H),box(cx-sw/2-cw*.0-g-cw,top,cx+sw/2+g+cw,top+bh)])
    y=top+bh+g; Cs=[A.translate(L_('C',cw,H-y,36),0,y),A.translate(L_('C',cw,H-y,36),cx+sw/2+g,y)]
    f=warp(W,H,.55)
    return [('ink',unary_union([soften(transform(f,dens(c)),6) for c in Cs])),('cross',soften(transform(f,dens(X)),8))]

# ---------- C  WALKING TEE ----------
def shoe(rot,x,y):
    """chunky low-top; origin = ankle"""
    up=Polygon(bez([(-36,-10),(-20,-2),(14,-2),(30,-12),(42,18),(74,30),(106,36),(140,42),(156,58),(154,84),(90,84),(10,84),(-56,84),(-66,58),(-54,20),(-36,-10)]))
    sole=rbox(-70,78,166,114,17)
    lace=unary_union([LineString([(50,14),(32,36)]).buffer(6),LineString([(76,24),(58,48)]).buffer(6)])
    m=lambda g:A.translate(A.rotate(g,rot,origin=(0,0)),x,y)
    return m(soften(up,5).difference(lace).difference(sole.buffer(7))),m(sole)
def markC():
    # boxy oversized tee, sleeves swinging like arms mid-stride
    tee=Polygon(bez([(214,60),(236,112),(344,112),(366,60),(410,66),(446,78),(476,96),(530,130),(572,186),(596,252),(570,276),(530,296),(490,304),(480,276),(470,258),(458,244),(456,320),(460,400),(468,470),(380,490),(224,492),(132,474),(134,400),(134,320),(128,240),(112,250),(94,262),(76,268),(44,248),(8,214),(-10,176),(24,136),(74,96),(130,76),(160,66),(190,60),(214,60)]))
    tee=soften(tee,10); x=cross(292,182,420,52,250,52,84,5)
    leg=lambda p:LineString(bez(p)).buffer(29,cap_style=2)
    back=leg([(222,440),(216,520),(190,556),(134,606)]); front=leg([(372,440),(392,520),(414,570),(438,640)])
    b1,b2=shoe(44,130,604); f1,f2=shoe(-16,434,628)
    return [('leg',unary_union([back,front])),('shoe',unary_union([b1,f1])),('sole',unary_union([b2,f2])),('tee',tee),('cross',x)]
def wordC():
    f=BAG; t=tcross(f,.2); rows=['the cool','christian']; out=[];y=0
    a=fit_to(U(word(f,'the cool',-14,{'t':t})),0,0,w=1000); b=fit_to(U(word(f,'christian',-14,{'t':t})),0,a.bounds[3]+30,w=1000)
    return [('ink',unary_union([a,b]))]
