"""Round six: the Solid wordmark, each with a picture inside its letters that lifts out as the logo mark.
Everything is a pair (main, accent): accent is None or a second-colour shape that sits in a hole of main."""
from letters import *
R=100
def quarters(g=15,bar=80):
    """O in four pieces: the gaps make a cross, one piece is a different colour"""
    d=D(R,R,R); d=d.difference(U([box(R-g/2,-9,R+g/2,209),box(-9,bar-g/2,209,bar+g/2)])); q=d.intersection(box(R,-9,209,bar))
    return d.difference(q),q
def cfish(h=33,x0=30,xc=138,k=1.0):
    """C whose opening is a fish swimming in, tail flaring out through the edge"""
    n=np.linspace(0,1,80); X=x0+(xc-x0)*n; Yb=h*np.sin(np.pi*n**.80)**.9
    body=Polygon(list(zip(X,R-Yb))+list(zip(X[::-1],R+Yb[::-1])))
    tail=Polygon([(xc-13,R-5),(212,R-h*1.2),(212,R+h*1.2),(xc-13,R+5)]); d=D(R,R,R); f=U([body,tail]).buffer(3,32).buffer(-3,32)
    return d.difference(f),f.intersection(d)
def tomb(w=58,top=60,bot=142,g=8,r=100,dx=208,roll=0):
    """O with a doorway, next O is the stone rolled away from it"""
    door=U([D(R,top+w/2,w/2),box(R-w/2,top+w/2,R+w/2,bot)]); a=D(R,R,R); s=D(R+dx,200-r,r)
    return U([a.difference(U([door,s.buffer(g)])),s]),door
def tomb_mark(): return tomb(w=70,top=46,bot=152,r=66,dx=134,g=9)
def word(pic):
    """COOL / CHRISTIAN with one letter group swapped for the picture"""
    x=lambda i:i*208; g=lambda c,i:A.translate(glyph(c),x(i),0); parts=[]; acc=None
    if pic=='stone': m,acc=tomb(); n=1
    if pic=='apart': m,acc=quarters(); n=2
    if pic=='fish': m,acc=cfish(); n=0
    acc=A.translate(acc,x(n),0); keep=dict(stone=[('c',0)],apart=[('c',0),('o',1)],fish=[('o',1),('o',2)])[pic]
    parts=[A.translate(m,x(n),0)]+[g(c,i) for c,i in keep]+[g('l',3)]
    w=3*208+186; b=wide(row('christian',9,s=9.5,d=18)[0],w); t=wide(small('The'),118)
    return U(parts+[A.translate(t,2,-t.bounds[3]-10),A.translate(b,0,208)]),acc
def marks(): return dict(a=('fish',word('fish'),cfish()),b=('stone',word('stone'),tomb_mark()),c=('apart',word('apart'),quarters()))
