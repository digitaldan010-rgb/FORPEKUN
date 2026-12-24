import bpy,sys,math; from mathutils import Vector as V
sc=sys.argv[-1]; D='/tmp/claude-0/s/640462239597/scratchpad/w/b/'
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def lin(h): return tuple((lambda c:c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))+(1,)
def mat(n,col=None,img=None,rough=.6,coord='UV',mask=None,bump=0,spec=.3):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec
    if col: b.inputs['Base Color'].default_value=lin(col)
    if img:
        i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(D+'tx/'+img+'.png'); i.extension='EXTEND' if not mask else 'CLIP'; c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs[coord],i.inputs['Vector'])
        if mask:
            x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=lin(mask); t.links.new(i.outputs['Color'],x.inputs[7]); t.links.new(i.outputs['Alpha'],x.inputs[0]); t.links.new(x.outputs[2],b.inputs['Base Color'])
        else: t.links.new(i.outputs['Color'],b.inputs['Base Color'])
    if bump:
        n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bump; u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.12; t.links.new(n.outputs['Fac'],u.inputs['Height']); t.links.new(u.outputs['Normal'],b.inputs['Normal'])
    return m
def mesh(n,v,f,m,uv=None,smooth=False):
    d=bpy.data.meshes.new(n); d.from_pydata(v,[],f); o=bpy.data.objects.new(n,d); S.collection.objects.link(o); d.materials.append(m)
    if uv:
        l=d.uv_layers.new()
        for p in d.polygons:
            for li in p.loop_indices: l.data[li].uv=uv[d.loops[li].vertex_index]
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    return o
def quad(n,a,b,c,d,m): return mesh(n,[a,b,c,d],[(0,1,2,3)],m,[(0,0),(1,0),(1,1),(0,1)])
def tube(pts,r,m,typ='NURBS'):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; s=c.splines.new(typ); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    if typ=='NURBS': s.use_endpoint_u=True; s.order_u=4
    c.materials.append(m); o=bpy.data.objects.new('t',c); S.collection.objects.link(o); return o
def card(w,h,r,front,back,hole=None,t=.004):
    """rounded card with optional hole; front texture by generated coords"""
    n=14; P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(n+1): a=math.radians(a0+90*k/n); P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=t/2
    for pts in [P]+([[(hole[0]+hole[2]*math.cos(-k*math.pi/16),hole[1]+hole[2]*math.sin(-k*math.pi/16)) for k in range(32)]] if hole else []):
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=True
        for p,q in zip(s.points,pts): p.co=(*q,0,1)
    o=bpy.data.objects.new('card',c); S.collection.objects.link(o); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o); bpy.data.objects.remove(o); o=bpy.data.objects.new('card',me); S.collection.objects.link(o); me.materials.clear(); me.materials.append(front); me.materials.append(back)
    l=me.uv_layers.new() if not me.uv_layers else me.uv_layers[0]
    for p in me.polygons:
        p.material_index=0 if p.normal.z>.5 else 1
        for li in p.loop_indices: q=me.vertices[me.loops[li].vertex_index].co; l.data[li].uv=(q.x/w+.5,q.y/h+.5)
    return o
def area(loc,to,size,e):
    d=bpy.data.lights.new('a','AREA'); d.size=size; d.energy=e; o=bpy.data.objects.new('a',d); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
def cam(loc,to,lens):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); S.camera=o; return o
def sweep(col,y=2.2): # seamless backdrop
    v=[];n=20;R=1.2
    pts=[(-6,0)]+[(y-R+R*math.sin(math.radians(90*k/n)),R-R*math.cos(math.radians(90*k/n))) for k in range(n+1)]+[(y,8)]
    for p in pts: v+=[(-9,p[0],p[1]),(9,p[0],p[1])]
    mesh('bg',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)],mat('bg',col,rough=.9,spec=.05),smooth=True)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; bgn=next(x for x in W.node_tree.nodes if x.type=='BACKGROUND'); bgn.inputs[1].default_value=.45
R=(1600,1200); sp=80
RED,SUN,LINEN,CAVE,GARDEN,SKY='#FF3B24','#FFB81C','#F4F0E2','#141312','#00694B','#7CC4FF'
if sc=='bag':
    sweep(SUN); w,d,h=1.0,.42,1.3; g=.09; t=mat('f',img='bag',rough=.42); s=mat('s',img='bagside',rough=.42); inn=mat('i','#C92A17',rough=.8)
    M=[]
    a=[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,-d/2+.03,h),(-w/2,-d/2+.03,h)]; b=[(x,-y,z) for x,y,z in a]
    M.append(quad('front',*a,t)); M.append(quad('back',b[1],b[0],b[3],b[2],t))
    for sx in(-1,1):
        x=sx*w/2; xi=x-sx*g
        v=[(x,-d/2,0),(xi+sx*.03,0,0),(x,d/2,0),(x,-d/2+.03,h),(xi-sx*.03,0,h),(x,d/2-.03,h)]
        M.append(mesh('side',v,[(0,1,4,3),(1,2,5,4)] if sx>0 else [(1,0,3,4),(2,1,4,5)],s,[(0,0),(.5,0),(1,0),(0,1),(.5,1),(1,1)] if sx>0 else [(1,0),(.5,0),(0,0),(1,1),(.5,1),(0,1)]))
    quad('base',(-w/2,-d/2,.004),(w/2,-d/2,.004),(w/2,d/2,.004),(-w/2,d/2,.004),inn)
    # inside faces so the mouth reads as paper
    quad('in',(-w/2+.004,d/2-.036,h-.002),(w/2-.004,d/2-.036,h-.002),(w/2-.004,d/2-.008,.01),(-w/2+.004,d/2-.008,.01),inn)
    rope=mat('r',CAVE,rough=.8)
    for y,k in((-d/2+.022,-.03),(d/2-.04,.04)): tube([(-.2,y,h-.09),(-.2,y+k*.2,h+.02),(-.2,y+k,h+.24),(-.12,y+k*1.6,h+.40),(.12,y+k*1.6,h+.40),(.2,y+k,h+.24),(.2,y+k*.2,h+.02),(.2,y,h-.09)],.013,rope)
    e=bpy.data.objects.new('E',None); S.collection.objects.link(e); bpy.context.view_layer.update()
    for o in list(S.collection.objects):
        if o.name!='bg' and o is not e: o.parent=e
    e.rotation_euler=(0,0,math.radians(-28))
    area((-3,-3.2,4),(0,0,.6),2,260); area((3.5,-2.5,2.5),(0,0,.6),3,70); cam((.0,-5.0,1.55),(0,0,.84),82); R=(1500,1500)
if sc=='tags':
    quad('g',(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0),mat('g',GARDEN,rough=.85,spec=.1))
    cord=mat('r',LINEN,rough=.9); edge=mat('e','#E9E3D0'); H=(0,.44,.028)
    for tx,x,y,z,r in(('tagA',-.40,-.10,.02,11),('tagB',.36,.02,.05,-13)):
        o=card(.72,1.17,.05,mat(tx,img=tx,rough=.55),edge,H,.014); o.location=(x,y,z); o.rotation_euler=(math.radians(1),math.radians(-1.5 if x>0 else 1),math.radians(r))
        a=math.radians(r); hx,hy=x-math.sin(a)*.44,y+math.cos(a)*.44; f=lambda u,v:(hx+u*math.cos(a)-v*math.sin(a),hy+u*math.sin(a)+v*math.cos(a))
        tube([(*f(0,-.03),z+.05),(*f(.01,.03),z+.05),(*f(.06,.2),z+.012),(*f(.13,.55),.02),(*f(.05,1.0),.02),(*f(-.08,1.0),.03),(*f(-.12,.55),.035),(*f(-.05,.2),z+.012),(*f(-.01,.03),z+.02),(*f(0,-.03),z-.0)],.011,cord)
    area((-3,2.6,3.2),(0,0,0),.8,250); area((3,-3,4),(0,0,0),4,100); cam((0,-1.15,3.5),(.02,.02,0),50); R=(1500,1400)
if sc=='cards':
    quad('g',(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0),mat('g',SKY,rough=.85,spec=.1)); e=mat('e',RED); e2=mat('e2',LINEN)
    for i in range(9): o=card(1.05,.6,.03,mat('A',img='cardA',rough=.45) if i==8 else e2,e2 if i<8 else e,None,.014); o.location=(-.30+.004*math.sin(i*3),.22+.004*math.cos(i*5),.01+.0155*i); o.rotation_euler=(0,0,math.radians(18+1.2*math.sin(i*2.1)))
    o=card(1.05,.6,.03,mat('B',img='cardB',rough=.5),e,None,.014); o.location=(.40,-.34,.075); o.rotation_euler=(math.radians(0),math.radians(-7.6),math.radians(18))
    area((-3,2.4,2.8),(0,0,0),.8,230); area((3,-3,4),(0,0,0),4,95); cam((0,-1.9,3.2),(.06,-.08,0),62); R=(1920,1080)
if sc=='board':
    m=mat('p',img='board',rough=.55); w,h,z=13,5.5,5.2; quad('p',(-w/2,-.02,z),(w/2,-.02,z),(w/2,-.02,z+h),(-w/2,-.02,z+h),m); st=mat('st','#2A2A2C',rough=.5)
    def bx(x0,y0,z0,x1,y1,z1,m): v=[(x,y,q) for x in(x0,x1) for y in(y0,y1) for q in(z0,z1)]; mesh('b',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
    bx(-w/2-.18,0,z-.18,w/2+.18,.5,z+h+.18,st); bx(-w/2-.18,-.12,z-.18,w/2+.18,0,z,st); bx(-w/2-.18,-.12,z+h,w/2+.18,0,z+h+.18,st); bx(-w/2-.18,-.12,z,-w/2,0,z+h,st); bx(w/2,-.12,z,w/2+.18,0,z+h,st)
    for x in(-3.6,3.6): bx(x-.28,.5,-1,x+.28,1.05,z+h-.6,st)
    bx(-w/2,-1.3,z-.34,w/2,-.1,z-.26,st)
    n=W.node_tree; tc=n.nodes.new('ShaderNodeTexCoord'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); r=n.nodes.new('ShaderNodeValToRGB'); n.links.new(tc.outputs['Generated'],sx.inputs[0]); n.links.new(sx.outputs[2],r.inputs[0]); n.links.new(r.outputs[0],bgn.inputs[0]); r.color_ramp.elements[0].color=lin('#CFE8FF'); r.color_ramp.elements[0].position=.02; r.color_ramp.elements[1].color=lin('#3E93E6'); r.color_ramp.elements[1].position=.55; bgn.inputs[1].default_value=.9
    d=bpy.data.lights.new('s','SUN'); d.energy=3.6; d.angle=.01; o=bpy.data.objects.new('s',d); o.rotation_euler=(math.radians(48),0,math.radians(-28)); S.collection.objects.link(o)
    cam((-7.2,-19,1.5),(-.1,0,6.9),36); R=(1920,1080); sp=40
if sc=='cap':
    sweep(RED); cl=mat('c',img='capd',rough=.95,coord='UV',mask=CAVE,bump=260,spec=.1); pl=mat('p',CAVE,rough=.95,bump=260,spec=.1); th=mat('t','#3a3835',rough=.9)
    N,Mx=96,40; v=[];uv=[]
    def prof(a,k): # a angle, k 0 base..1 top
        t=k*math.pi/2; r=math.cos(t)**.74; zz=math.sin(t)**.95; x=.80*r*math.cos(a); y=.98*r*math.sin(a); front=max(0,-math.sin(a)); z=.84*zz+ .10*front*math.sin(math.pi*k)
        return x,y,z
    for j in range(Mx+1):
        for i in range(N): x,y,z=prof(2*math.pi*i/N,j/Mx*.999); v.append((x,y,z)); uv.append((x/.80+.5,(z-.20)/.60) if y<0 else(-1,-1))
    mesh('crown',v,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(Mx) for i in range(N)],cl,uv,True)
    v=[];n1,n2=60,16
    for j in range(n2+1):
        q=j/n2
        for i in range(n1+1):
            a=math.radians(188+164*i/n1); x0,y0=.80*math.cos(a),.98*math.sin(a); u=(i/n1-.5)*2; ext=.78*(1-abs(u)**2.4)
            x=x0*(1+.10*q*(1-abs(u)**3)); y=y0-ext*q; z=.03-.05*q*q-.13*abs(u)**2*q+0*u; v.append((x,y,z))
    o=mesh('brim',v,[(j*(n1+1)+i,(j+1)*(n1+1)+i,(j+1)*(n1+1)+i+1,j*(n1+1)+i+1) for j in range(n2) for i in range(n1)],pl,None,True); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.03; k=o.modifiers.new('b','BEVEL'); k.width=.008
    for a in(30,90,150,210,330): tube([V(prof(math.radians(a),k/20))*1.004 for k in range(20)]+[V((0,0,.846))],.0055,th)
    for q in(.22,.42,.62,.82): tube([(V(v[int(q*n2)*(n1+1)+i])*1+V((0,0,.003))) for i in range(3,n1-2)],.0035,th)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=(0,0,.85)); b=bpy.context.object; b.scale=(1,1,.55); b.data.materials.append(pl)
    for o in S.collection.objects:
        if o.name!='bg': o.location.z+=.17
    area((-3,-3.4,3.6),(0,0,.5),1.6,170); area((3.6,-1.2,2.4),(0,0,.6),1.5,130); area((0,3,4),(0,0,.8),2,60); cam((-1.9,-5.2,1.35),(.03,-.25,.5),70); R=(1500,1400); 
S.render.engine='CYCLES'; S.cycles.samples=sp; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.render.resolution_x,S.render.resolution_y=R; S.view_settings.view_transform='Standard'; S.render.image_settings.file_format='PNG'; S.render.filepath=D+'rn/'+sc+'.png'; S.render.threads_mode='FIXED'; S.render.threads=4
if len(sys.argv)>2 and sys.argv[1]=='q': S.render.resolution_percentage=50; S.cycles.samples=24
bpy.ops.render.render(write_still=True)
