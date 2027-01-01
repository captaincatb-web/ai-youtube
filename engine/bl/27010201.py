# 실사풍 와이어 본딩 장면(블렌더). 세라믹 바늘이 금실로 칩과 기판을 잇는다.
# 사용법: python bl/27010201.py 장면(stitch) 폴더 시작 끝 [간격] [가로] [샘플]
import bpy,sys,math,numpy as np,os
from mathutils import Vector
mode,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);st=int(sys.argv[5]) if len(sys.argv)>5 else 1;RW=int(sys.argv[6]) if len(sys.argv)>6 else 720;SM=int(sys.argv[7]) if len(sys.argv)>7 else 40
FPS=30;os.makedirs(out,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
io=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)));L=lambda p,q,k:p+(q-p)*k
def mat(n,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF']
    for q,v in k.items():p.inputs[q.replace('_',' ')].default_value=v
    return m,p
def emit(n,c,s):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=s;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
def rev(name,prof,m,seg=160):  # 회전체
    n=len(prof);an=np.linspace(0,2*np.pi,seg,endpoint=False);v=[(r*math.cos(t),r*math.sin(t),z) for r,z in prof for t in an]
    f=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(n-1) for j in range(seg)]
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(m);me.update();o=bpy.data.objects.new(name,me);S.collection.objects.link(o);return o
# ── 기판, 칩, 금 패드, 금실. 실보다 바늘과 간격을 크게 과장
def box(x,y,z,sx,sy,sz,m,bv=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);o.data.materials.append(m)
    if bv:bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);d=o.modifiers.new('b','BEVEL');d.width=bv;d.segments=3
    return o
gd,_=mat('gold',Base_Color=(1,.60,.16,1),Metallic=1,Roughness=.20)
gp,_=mat('pad',Base_Color=(1,.66,.25,1),Metallic=1,Roughness=.34)
pcb,_=mat('pcb',Base_Color=(.008,.060,.045,1),Roughness=.32,Coat_Weight=.6);sid,_=mat('side',Base_Color=(.16,.17,.20,1),Metallic=.9,Roughness=.28)
top,tp=mat('top',Base_Color=(.05,.09,.20,1),Metallic=.85,Roughness=.22,Coat_Weight=1)
tp.inputs['Thin Film Thickness'].default_value=420;tp.inputs['Thin Film IOR'].default_value=1.7
cer,cq=mat('cer',Base_Color=(.80,.76,.70,1),Roughness=.22,Coat_Weight=.5)
HC=.20;YP=-.10;YF=-.78;PT=.125
box(0,0,-.10,9,7,.2,pcb);box(0,1.15,HC/2,3.1,2.6,HC,sid,.012);box(0,1.15,HC+.002,3.04,2.54,.008,top)
rb=np.random.default_rng(11);blk=[mat(f'k{i}',Base_Color=c,Metallic=.85,Roughness=r)[0] for i,(c,r) in enumerate([((.10,.20,.42,1),.25),((.20,.14,.40,1),.3),((.05,.28,.34,1),.25),((.34,.30,.26,1),.3)])]
for i in range(12):
    for j in range(7):
        box(-1.38+i*.251,.22+j*.32,HC+.009,.251*rb.uniform(.6,.9),.32*rb.uniform(.55,.88),.006,blk[rb.integers(4)])
X=[(i-11.5)*PT for i in range(24)]
FX=lambda x:x*1.22
for x in X:
    box(x,YP,HC+.008,.080,.080,.010,gp);box(FX(x),YF-.03,.006,.072,.26,.014,gp,.004);box(FX(x),YF-1.2,.002,.022,2.2,.006,gp)
def curve(p,r):
    cu=bpy.data.curves.new('w','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;sp=cu.splines.new('POLY');sp.points.add(len(p)-1)
    for q,v in zip(sp.points,p):q.co=(*v,1)
    sp.use_smooth=True;cu.materials.append(gd);o=bpy.data.objects.new('w',cu);S.collection.objects.link(o);return o
def loop(x,tip):  # 칩의 공에서 솟아 바늘 끝까지 이어지는 실
    P0=np.array((x,YP,HC+.03));T1=np.array(tip,float);pr=min(1,max(0,(YP-T1[1])/(YP-YF)));rise=max(.0,T1[2]-P0[2])
    k1=min(.20,rise) if pr<.02 else .20;A1=P0+(0,.0,k1);M=A1+(T1-A1)*.45+np.array((0,0,.085*pr+.02*pr))
    if pr<.02:A1=P0+(T1-P0)*.4;M=P0+(T1-P0)*.7
    c=[P0,A1,M,T1];c=[2*c[0]-c[1]]+c+[2*c[3]-c[2]];o=[]
    for i in range(1,4):
        a_,b_,c_,d_=c[i-1:i+3]
        for u in np.linspace(0,1,14,endpoint=i==3):o.append(.5*((2*b_)+(-a_+c_)*u+(2*a_-5*b_+4*c_-d_)*u*u+(-a_+3*b_-3*c_+d_)*u**3))
    return o
RW_=.0125
def ball(p,r,sq=1.):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=r,location=p);o=bpy.context.object;o.scale=(1,1,sq);bpy.ops.object.shade_smooth();o.data.materials.append(gd);return o
def done(x):return [curve(loop(x,(FX(x),YF,.022)),RW_),ball((x,YP,HC+.026),.034,.55),ball((FX(x),YF-.008,.018),.026,.35)]
N0=7;N1=9;TW=.78  # 이미 이은 수, 새로 잇는 수, 한 가닥 시간(초)
for x in X[:N0]:done(x)
CAPI=rev('capi',[(.010,.0),(.030,.0),(.040,.012),(.075,.20),(.085,.26),(.20,.62),(.21,.66),(.21,4)],cer,96)
# ── 조명: 큰 면광원과 뒤쪽 빛망울
def area(loc,to,sx,sy,c,e):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=c;l.energy=e;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
area((-2.6,3.4,2.6),(0,0,0),1.6,2.6,(1,.86,.66),62);area((3.2,1.6,2.2),(0,0,.1),.7,2.6,(.72,.84,1),90);area((0,-1.5,4.2),(0,0,0),2.2,1.2,(1,.95,.88),45)
area((-1.2,-5.2,.75),(0,0,.12),3.6,.5,(.80,.90,1),70)
rg=np.random.default_rng(7)
for i in range(22):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=rg.uniform(.05,.10),location=(rg.uniform(-4.2,4.2),rg.uniform(5.5,9),rg.uniform(-.3,5.2)));bpy.context.object.data.materials.append(emit('b',(1,rg.uniform(.45,.72),rg.uniform(.12,.4)),rg.uniform(5,16)))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;
wt=w.node_tree;g=wt.nodes.new('ShaderNodeTexCoord');sx=wt.nodes.new('ShaderNodeSeparateXYZ');cr=wt.nodes.new('ShaderNodeValToRGB');wt.links.new(g.outputs['Generated'],sx.inputs[0]);mr=wt.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;wt.links.new(sx.outputs[2],mr.inputs[0]);wt.links.new(mr.outputs[0],cr.inputs[0]);wt.links.new(cr.outputs[0],wt.nodes['Background'].inputs[0])
e=cr.color_ramp.elements;e[0].position=.36;e[0].color=(.006,.006,.008,1);e[1].position=1;e[1].color=(.10,.12,.16,1)
for q,c in((.50,(.030,.027,.026,1)),(.60,(.10,.082,.066,1)),(.72,(.34,.31,.28,1)),(.86,(.16,.19,.25,1))):x=e.new(q);x.color=c
# ── 카메라
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cd.dof.use_dof=True
def look(p,q,lens,fs):
    cam.location=p;d=Vector(q)-Vector(p);cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cd.lens=lens;cd.dof.focus_distance=d.length;cd.dof.aperture_fstop=fs
S.render.engine='CYCLES';C=S.cycles;C.samples=SM;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.use_adaptive_sampling=True;C.adaptive_threshold=.04;C.max_bounces=6;C.transmission_bounces=6;C.glossy_bounces=3;C.diffuse_bounces=1;C.volume_bounces=0;C.caustics_refractive=False;C.caustics_reflective=False;C.sample_clamp_indirect=6
S.render.resolution_x=RW;S.render.resolution_y=round(RW*1150/1080/2)*2;S.render.use_persistent_data=True;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.threads_mode='AUTO'
S.render.use_motion_blur=False
TMP=[];made=0
def clear():
    global TMP
    for o in TMP:
        d=o.data;bpy.data.objects.remove(o);(bpy.data.curves if isinstance(d,bpy.types.Curve) else bpy.data.meshes).remove(d)
    TMP=[]
for i in range(a,b):
    t=i/FPS
    if (i-a)%st or os.path.exists(f'{out}/{i:04d}.jpg'):continue
    clear();v=(t+.12)/TW;n=min(int(v),N1-1);u=min(v-n,1);x=X[N0+n];xn=X[N0+n+1]
    while made<n:done(X[N0+made]);made+=1
    zp=HC+.045;zf=.030
    if u<.16:p=(x,YP,zp+.16*(1-io(u/.13)));TMP.append(ball((x,YP,p[2]-.014),.034,1-.45*io((u-.10)/.05)))
    elif u<.24:p=(x,YP,zp);TMP.append(ball((x,YP,HC+.026),.034,.55))
    elif u<.70:
        if u<.38:p=(x,YP,zp+.36*io((u-.24)/.14))
        else:k=io((u-.38)/.32);p=(L(x,FX(x),k),L(YP,YF,k),L(zp+.36,zf,k**1.7)+.10*math.sin(math.pi*k))
        TMP+=[curve(loop(x,p),RW_),ball((x,YP,HC+.026),.034,.55)]
    else:
        TMP+=done(x);k=io((u-.76)/.24);p=(L(FX(x),xn,k),L(YF,YP,k),L(zf,zp+.16,k)+.22*math.sin(math.pi*k))
        if k>.25:TMP.append(ball((p[0],p[1],p[2]-.014),.034*io((k-.25)/.3)+.001))
    CAPI.location=p
    k=io(t/6);az=L(-.50,-.20,k);d=L(2.15,2.75,k);el=L(.34,.46,k);cx=L(-.86,-.14,k);q=(cx,-.38,.26)
    look((q[0]+d*math.sin(az)*math.cos(el),q[1]-d*math.cos(az)*math.cos(el),q[2]+d*math.sin(el)),q,50,L(3.2,4.0,k));cd.dof.focus_distance=d-.05
    S.render.filepath=f'{out}/{i:04d}.jpg';bpy.ops.render.render(write_still=True)
