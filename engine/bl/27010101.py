# 실사풍 연마 장면(블렌더). 다이아몬드 숫돌이 웨이퍼 뒷면을 갈아 얇게 만든다.
# 사용법: python bl/27010101.py 장면(grind) 폴더 시작 끝 [간격] [가로] [샘플]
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
# ── 웨이퍼(뒷면이 위): 위로 갈수록 갈린 자국이 있는 실리콘. 두께는 크게 과장
RWF=1.5;H0=.30;H1=.022
wm,wp=mat('waf',Base_Color=(.34,.36,.41,1),Metallic=1,Roughness=.2);T=wm.node_tree;N=T.nodes.new;K=T.links.new
tc=N('ShaderNodeTexCoord');wv=N('ShaderNodeTexWave');wv.wave_type='RINGS';wv.rings_direction='Z';wv.inputs['Scale'].default_value=9;wv.inputs['Distortion'].default_value=.6
mp=N('ShaderNodeMapping');mp.inputs['Location'].default_value=(-1.5,0,0);K(tc.outputs['Object'],mp.inputs[0]);K(mp.outputs[0],wv.inputs[0])
bm=N('ShaderNodeBump');bm.inputs['Strength'].default_value=.10;bm.inputs['Distance'].default_value=.01;K(wv.outputs['Color'],bm.inputs['Height']);K(bm.outputs[0],wp.inputs['Normal'])
wp.inputs['Coat Weight'].default_value=1;wp.inputs['Coat Roughness'].default_value=.02;wp.inputs['Coat IOR'].default_value=1.33
nz=N('ShaderNodeTexNoise');nz.noise_dimensions='4D';nz.inputs['Scale'].default_value=9;gm=N('ShaderNodeNewGeometry');K(gm.outputs['Position'],nz.inputs['Vector']);b2=N('ShaderNodeBump');b2.inputs['Strength'].default_value=.35;b2.inputs['Distance'].default_value=.03;K(nz.outputs[0],b2.inputs['Height']);K(b2.outputs[0],wp.inputs['Coat Normal'])
W=None
def wafer(h):
    global W
    if W:me=W.data;bpy.data.objects.remove(W);bpy.data.meshes.remove(me)
    W=rev('wafer',[(1e-4,h),(RWF*.5,h),(RWF-.012,h),(RWF-.003,h-.004),(RWF,h-.01),(RWF,.006),(RWF-.004,0)],wm,200)
tp,_=mat('tape',Base_Color=(.02,.16,.75,1),Roughness=.25);rev('tape',[(1.5,0),(1.515,-.006),(1.515,-.035),(1.4,-.04)],tp,200)
dk,_=mat('chuck',Base_Color=(.03,.03,.034,1),Metallic=.7,Roughness=.35);rev('chuck',[(1.4,-.04),(1.62,-.04),(1.64,-.06),(1.64,-.22),(1.3,-.26),(1.3,-1.4)],dk,200)
# ── 숫돌: 쇠 고리 아래에 다이아몬드 조각이 띄엄띄엄 박혀 있다
st_,_=mat('steel',Base_Color=(.70,.71,.74,1),Metallic=1,Roughness=.22);dm,_=mat('dia',Base_Color=(.36,.22,.10,1),Roughness=.6)
RG=1.5;CX,CY=1.02,1.10
WH=bpy.data.objects.new('wh',None);S.collection.objects.link(WH)
r1=rev('ring',[(RG-.13,.12),(RG+.03,.12),(RG+.05,.14),(RG+.05,.34),(RG-.02,.42),(.62,.62),(.40,.64),(.40,2.6)],st_,200);r1.parent=WH
for i in range(44):
    a0=i/44*2*math.pi;bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(.075,.165,.13);o.location=((RG-.05)*math.cos(a0),(RG-.05)*math.sin(a0),.065);o.rotation_euler[2]=a0;o.data.materials.append(dm);o.parent=WH
for i in range(8):  # 볼트: 회전이 눈에 보이게
    a0=i/8*2*math.pi;bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.055,depth=.05);o=bpy.context.object;o.location=(1.05*math.cos(a0),1.05*math.sin(a0),.525);o.rotation_euler=(0,.23*1,a0);o.data.materials.append(dk);o.parent=WH
wt_,wq=mat('water',Base_Color=(.93,.97,1,1),Roughness=0,IOR=1.33);wq.inputs['Transmission Weight'].default_value=1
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
rq=np.random.default_rng(5).random((170,7));DR=[]
for q in rq:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=9,radius=1);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(wt_);DR.append(o)
c0=math.atan2(-CY,-CX)
def drops(t,h):  # 숫돌이 닿는 가장자리에서 물방울이 튄다(되풀이 주기는 방울마다 다름)
    for q,o in zip(rq,DR):
        T0=.42+.35*q[0];u=((t+q[1]*T0)%T0);n=int((t+q[1]*T0)/T0);a0=c0+(((q[2]+n*.618)%1)-.5)*1.7
        px,py=CX+(RG+.04)*math.cos(a0),CY+(RG+.04)*math.sin(a0);v=.9+1.5*q[3];vr=.35+.9*q[4]
        x=px+(math.cos(a0)*vr-math.sin(a0)*v)*u;y=py+(math.sin(a0)*vr+math.cos(a0)*v)*u;z=h+.02+(.7+1.3*q[5])*u-4.2*u*u
        on=z>(h if math.hypot(x,y)<RWF else -.3);r=(.007+.017*q[6]**2)*(1 if on else 0);o.location=(x,y,z);o.scale=(r,r,r*1.15);o.hide_render=not on
for i in range(a,b):
    t=i/FPS
    if (i-a)%st or os.path.exists(f'{out}/{i:04d}.jpg'):continue
    h=H0+(H1-H0)*io((t-.25)/4.6);wafer(h);W.rotation_euler[2]=.5*t;WH.location=(CX,CY,h);WH.rotation_euler[2]=-2.1*t
    nz.inputs['W'].default_value=t*1.6;drops(t,h)
    k=io(t/6);az=L(-.42,-.12,k);d=L(4.5,5.0,k);el=L(.20,.27,k);look((.1+d*math.sin(az)*math.cos(el),-d*math.cos(az)*math.cos(el),.12+d*math.sin(el)),(.12,0,.30),44,L(2.0,2.6,k));cd.dof.focus_distance-=1.0
    S.render.filepath=f'{out}/{i:04d}.jpg';bpy.ops.render.render(write_still=True)
