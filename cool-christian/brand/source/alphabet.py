"""TCC Stone: the logo's letters grown into a full display alphabet, exported as an installable font.
usage: alphabet.py <out dir>"""
import sys; from letters import *; from letters import glyph as base
H=200;u=100;s=8;d=17
def sv(x,a,b): return box(x-s/2,a,x+s/2,b)
def sh(y,a,b): return box(a,y-s/2,b,y+s/2)
def cut(g,*c): return g.difference(U(list(c)))
def stone(ch):
    if ch in 'colhristan': return base(ch,s=s,d=d)
    if ch=='b': W=164; return cut(U([rc(0,0,W-8,102,tr=51,br=51),rc(0,94,W,H,tr=53,br=53)]),D(W/2-4,50,14),D(W/2,148,14))
    if ch=='d': return cut(rc(0,0,186,H,tr=u,br=u),D(88,u,d))
    if ch=='e': W=164; return cut(rc(0,0,W,H,tl=u,bl=u),sh(66,70,W+9),sh(134,70,W+9))
    if ch=='f': W=156; return cut(U([rc(0,0,W,124,tl=u),box(0,90,84,H)]),sh(66,70,W+9))
    if ch=='g': return cut(U([D(u,u,u),box(u,u,H,H)]),D(u,u,d),box(u,u-s/2,H+9,u+s/2))
    if ch=='j': W=160; return cut(rc(0,0,W,H,bl=u),box(-9,-9,66,112))
    if ch=='k': W=184; m=W/2; return cut(U([box(0,0,m,H),rc(m-1,0,W,101,br=82),rc(m-1,99,W,H,tr=82)]),sv(m,-9,74),sv(m,126,H+9))
    if ch=='m': W=272; return cut(rc(0,0,W,H,tr=92),sv(W/3,84,H+9),sv(W*2/3,84,H+9))
    if ch=='p': W=164; return cut(U([rc(0,0,W,128,tr=64,br=64),box(0,0,W/2,H)]),D(W/2,64,15))
    if ch=='q': return cut(U([D(u,u,u),box(u,u,H,H)]),D(u,u,d))
    if ch=='u': W=184; return cut(rc(0,0,W,H,bl=92),sv(W/2,-9,116))
    if ch=='v': W=190; return cut(Polygon([(0,0),(W,0),(W*.74,H),(W*.26,H)]),sv(W/2,-9,104))
    if ch=='w': W=272; return cut(rc(0,0,W,H,bl=92,br=92),sv(W/3,-9,116),sv(W*2/3,-9,116))
    if ch=='x': W=184; return cut(box(0,0,W,H),D(-8,u,48),D(W+8,u,48),D(W/2,-10,38),D(W/2,H+10,38))
    if ch=='y': W=184; return cut(U([rc(0,0,W,132,bl=66,br=66),box(W/2-44,90,W/2+44,H)]),sv(W/2,-9,70))
    if ch=='z': W=160; return cut(box(0,0,W,H),sh(62,-9,W*.60),sh(138,W*.40,W+9))
    if ch=='0': W=156; return cut(rc(0,0,W,H,tl=78,tr=78,br=78,bl=78),D(78,74,14),D(78,126,14),box(64,74,92,126))
    if ch=='1': W=116; return cut(U([rc(0,0,W,84,tl=60),box(W-84,0,W,H)]))
    if ch=='2': W=160; return cut(U([rc(0,0,W,101,tr=84),box(0,99,W,H)]),sh(62,-9,W*.60),sh(138,W*.40,W+9))
    if ch=='3': W=160; return cut(U([rc(0,0,W-8,102,tr=51,br=51),rc(0,94,W,H,tr=53,br=53)]),sh(50,-9,W*.54),sh(148,-9,W*.54))
    if ch=='4': W=172; return cut(U([rc(0,0,W,146,bl=40),box(W-90,0,W,H)]),sv(W-90,-9,86))
    if ch=='5': W=160; return cut(U([box(0,0,W,101),rc(0,99,W,H,br=u)]),sh(62,W*.40,W+9),sh(138,-9,W*.60))
    if ch in'69':
        W=164; g=cut(rc(0,0,W,H,tl=u,bl=70,br=70,tr=0),sh(56,78,W+9),D(W/2,134,15)); return g if ch=='6' else A.rotate(g,180,origin=(W/2,u))
    if ch=='7': W=156; return U([box(0,0,W,84),Polygon([(W,0),(W,84),(W-46,H),(W-134,H),(W-84,60)])])
    if ch=='8': W=164; return cut(U([rc(4,0,W-4,102,tl=51,tr=51,br=51,bl=51),rc(0,94,W,H,tl=53,tr=53,br=53,bl=53)]),D(W/2,50,14),D(W/2,148,14))
    if ch=='.': return D(32,H-32,32)
    if ch==',': return U([D(32,H-32,32),Polygon([(32,H),(64,H-32),(64,H-6),(38,H+30),(10,H+30)])])
    if ch in"'\u2019": return U([D(32,32,32),Polygon([(32,64),(64,32),(64,58),(38,94),(10,94)])])
    if ch=='\u2018': return A.rotate(stone("'"),180,origin=(32,47))
    if ch in'"\u201d': return U([stone("'"),A.translate(stone("'"),72,0)])
    if ch=='\u201c': return U([stone('\u2018'),A.translate(stone('\u2018'),72,0)])
    if ch=='!': return U([rc(0,0,72,120,tl=36,tr=36),D(36,H-34,34)])
    if ch=='?': W=150; return U([cut(U([rc(0,0,W,96,tr=48,br=48),box(34,90,106,120)]),sh(48,-9,W*.5)),D(70,H-34,34)])
    if ch==':': return U([D(32,60,32),D(32,H-32,32)])
    if ch=='-': return box(0,80,92,128)
    if ch=='+': return U([box(0,72,150,132),box(45,27,105,177)])
    if ch=='/': return Polygon([(70,0),(130,0),(60,H),(0,H)])
    if ch=='&': return cut(U([rc(10,0,140,102,tl=50,tr=50,br=50,bl=50),rc(0,90,190,H,tl=55,bl=55),]),D(75,52,14),D(80,146,14),sv(140,82,132),box(140,82,200,118))
    raise KeyError(ch)
CH="abcdefghijklmnopqrstuvwxyz0123456789.,'\u2018\u2019\"\u201c\u201d!?:-+/&"
def text(t,gap=8,space=54):
    """one line as a shape, letters set hairline-close like the logo"""
    x=0;o=[]
    for ch in t.lower():
        if ch==' ': x+=space; continue
        q=stone(ch); a=q.bounds; o.append(A.translate(q,x-a[0],0)); x+=a[2]-a[0]+gap
    return U(o)
def build(out):
    import re; from fontTools.fontBuilder import FontBuilder; from fontTools.pens.ttGlyphPen import TTGlyphPen; from fontTools.pens.cu2quPen import Cu2QuPen
    K=3.5; SB=14; gl={}; adv={}; cm={}; names=['.notdef','space']
    for n in names: gl[n]=TTGlyphPen(None).glyph(); adv[n]=(190,0)
    for ch in CH:
        n=f'uni{ord(ch):04X}'; g=stone(ch); a,b,c,e=g.bounds
        g=A.translate(A.scale(g,K,-K,origin=(0,0)),-a*K+SB,H*K); pen=TTGlyphPen(None); q=Cu2QuPen(pen,.6,reverse_direction=False)
        from shapely.geometry.polygon import orient
        for p in polys(g):
            p=orient(p,-1)
            for r in [p.exterior,*p.interiors]:
                for cmd,args in re.findall(r'([MLCZ])([^MLCZ]*)',ring(list(r.coords),.35)):
                    v=[float(k) for k in args.split()]; P=list(zip(v[::2],v[1::2]))
                    if cmd=='M': q.moveTo(P[0])
                    elif cmd=='L': q.lineTo(P[0])
                    elif cmd=='C': q.curveTo(*P)
                    else: q.closePath()
        gl[n]=pen.glyph(); adv[n]=(round((c-a)*K)+2*SB,SB); names.append(n); cm[ord(ch)]=n
        if ch.isalpha(): cm[ord(ch.upper())]=n
    cm[32]=cm[160]='space'; cm[0x2013]=cm[ord('-')]
    f=FontBuilder(1000,isTTF=True); f.setupGlyphOrder(names); f.setupCharacterMap(cm); f.setupGlyf(gl); f.setupHorizontalMetrics(adv)
    f.setupHorizontalHeader(ascent=820,descent=-180); f.setupNameTable(dict(familyName='TCC Stone',styleName='Regular',uniqueFontIdentifier='TCCStone-1',fullName='TCC Stone',psName='TCCStone-Regular',version='Version 1.000',copyright='The Cool Christian'))
    f.setupOS2(sTypoAscender=820,sTypoDescender=-180,sTypoLineGap=0,usWinAscent=820,usWinDescent=200,sCapHeight=700,sxHeight=700,usWeightClass=400,achVendID='TCC '); f.setupPost(); f.save(f'{out}/TCCStone-Regular.ttf')
    t=TTFont(f'{out}/TCCStone-Regular.ttf'); t.flavor='woff2'; t.save(f'{out}/TCCStone-Regular.woff2')
if __name__=='__main__': build(sys.argv[1])
