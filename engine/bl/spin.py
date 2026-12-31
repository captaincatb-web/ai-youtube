# 실사풍 액체 장면(블렌더). 감광액이 웨이퍼에 떨어져 회전으로 얇게 퍼진다.
# 사용법: python bl/spin.py 장면(pour|spin) 폴더 시작 끝 [간격] [가로] [샘플]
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
# ── 웨이퍼: 거울 같은 실리콘 + 희미한 칩 격자
RWF=1.5
wm,wp=mat('waf',Base_Color=(.30,.32,.36,1),Metallic=1,Roughness=.09);T=wm.node_tree;N=T.nodes.new;K=T.links.new
tc=N('ShaderNodeTexCoord');br=N('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Mortar Size'].default_value=.0045;br.inputs['Mortar Smooth'].default_value=.3;br.inputs['Brick Width'].default_value=.2;br.inputs['Row Height'].default_value=.2
br.inputs['Color1'].default_value=(.26,.28,.33,1);br.inputs['Color2'].default_value=(.33,.34,.38,1);br.inputs['Mortar'].default_value=(.62,.62,.62,1);K(tc.outputs['Object'],br.inputs['Vector']);K(br.outputs['Color'],wp.inputs['Base Color'])
W=rev('wafer',[(0.0001,0),(RWF*.5,0),(RWF-.012,0),(RWF-.003,-.004),(RWF,-.012),(RWF-.003,-.02),(RWF-.012,-.024),(0.0001,-.024)],wm,256)
dk,_=mat('chuck',Base_Color=(.02,.02,.022,1),Metallic=.6,Roughness=.35);rev('chuck',[(0.001,-.026),(1.1,-.026),(1.1,-.12),(.5,-.16),(.5,-1.2)],dk)
cup,_=mat('cup',Base_Color=(.05,.05,.055,1),Metallic=.8,Roughness=.3);rev('cup',[(1.78,.10),(1.80,.12),(1.84,.12),(2.1,-.1),(2.15,-.7),(1.7,-.9)],cup,200)
# ── 감광액: 호박색 투명 액체
lq,lp=mat('resist',Base_Color=(1,.93,.80,1),Roughness=.0,IOR=1.5);lp.inputs['Transmission Weight'].default_value=1;t=lq.node_tree;va=t.nodes.new('ShaderNodeVolumeAbsorption');va.inputs['Color'].default_value=(1,.50,.06,1);va.inputs['Density'].default_value=5.5;t.links.new(va.outputs[0],[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs['Volume'])
# ── 노즐
nz,_=mat('noz',Base_Color=(.75,.76,.78,1),Metallic=1,Roughness=.16);ZN=1.02
NZ=rev('nozzle',[(.030,ZN+.25),(.030,ZN),(.040,ZN-.004),(.048,ZN+.01),(.052,ZN+.16),(.10,ZN+.26),(.10,ZN+.6),(.13,ZN+.62),(.13,ZN+1.6)],nz,96)
# ── 조명: 큰 면광원과 뒤쪽 빛망울
def area(loc,to,sx,sy,c,e):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=c;l.energy=e;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
area((-2.6,3.4,2.6),(0,0,0),1.6,2.6,(1,.86,.66),62);area((3.2,1.6,2.2),(0,0,.1),.7,2.6,(.72,.84,1),90);area((0,-1.5,4.2),(0,0,0),2.2,1.2,(1,.95,.88),45)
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
# ── 유체 계산
def puddle(R,h,n=70):  # 접촉각을 가진 납작한 액체 모양 (바깥→안)
    x=np.linspace(1,0,n)**.8;return [(max(R*u,1e-4),h*(1-u**5)**.55 if u<1 else 0.) for u in x]
Q=.0125;TOFF=3.3   # 초당 부피, 붓기를 멈추는 때
OBJ=[]
def liquid(t):
    global OBJ
    for o in OBJ:me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
    OBJ=[];g=7.0;v0=.55
    head=ZN-v0*(t+.42)-.5*g*max(0,t+.10)**2            # 첫 방울이 내려오는 높이
    vol=Q*max(0,min(t,TOFF+.22)-.30)
    zt=ZN if t<TOFF else ZN-.5*g*.55*(t-TOFF)**2-.12*(t-TOFF)  # 멈춘 뒤 줄기 끝
    rs=lambda z:.030*(1/(1+2*g*max(0,ZN-z)/.9))**.25*1.05
    if vol>0:
        R=(vol/(math.pi*.80*.42*.2))**(1/2.6) if vol<.02 else (vol/(math.pi*.80*.42*.2))**(1/2.6);h=vol/(math.pi*R*R*.80)
        h*=1+.10*math.exp(-1.2*t)*math.sin(t*17)
        pf=puddle(R,h)
        if zt>h+.05:
            r0=rs(h);fil=min(.10+.02*math.sin(t*13),R*.55);pf=[p for p in pf if p[0]>r0+fil] or pf[:1]
            zb=pf[-1][1]
            for k in np.linspace(0,1,16)[1:]:an=k*math.pi/2;pf.append((r0+fil*(1-math.sin(an)),zb+fil*.9*(1-math.cos(an))))
            z1=pf[-1][1]
            top=ZN-.001 if t<TOFF else zt
            for z in np.linspace(z1,top,46)[1:]:pf.append((rs(z)*(1+.05*math.sin(z*38+t*30)*io((ZN-z)*3)),z))
            if t>=TOFF:
                rr=pf[-1][0]
                for k in np.linspace(0,1,9)[1:]:pf.append((max(1e-4,rr*math.cos(k*math.pi/2)),top+rr*1.6*math.sin(k*math.pi/2)))
        else:
            bmp=.05*math.exp(-6*max(0,t-TOFF-.4));pf=[(r,z+bmp*math.exp(-(r/.07)**2)) for r,z in pf]
        OBJ.append(rev('liq',[(pf[0][0]*.0001+1e-4,.0006)]+[(pf[0][0],.0006)]+pf[1:],lq))
    elif head<ZN:
        z0=max(head,.02);pf=[(1e-4,z0)];rb=.052
        for k in np.linspace(0,1,18)[1:]:an=k*math.pi*.80;pf.append((rb*math.sin(an),z0+rb*(1-math.cos(an))))
        ze=pf[-1][1];re=pf[-1][0]
        if ze<ZN:
            for z in np.linspace(ze,ZN-.001,36)[1:]:k=io((z-ze)/.10);pf.append((L(re,rs(z),k),z))
        OBJ.append(rev('liq',pf,lq))
def film(t):  # 회전 박막: 에밀리-보너-펙 식 h=h0/sqrt(1+4K w^2 h0^2 t), 앞선은 부피 보존으로 퍼진다
    global OBJ
    for o in OBJ:me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
    OBJ=[];w=io(t/1.6);tau=max(0,t-.25)
    R=min(RWF+.6,.66*(1+1.7*tau**2.1)**.5);h=.062*(.66/R)**2.0/math.sqrt(1+1.1*tau*w)
    seg=300;an=np.linspace(0,2*np.pi,seg,endpoint=False);amp=.05*io((R-.72)/.5)
    fr=R*(1+amp*(np.sin(an*11+1)*.6+np.sin(an*17+2.2)*.3))
    if fr.min()<RWF:
        us=np.concatenate([np.linspace(1,.9,14),np.linspace(.88,0.0005,26)]);vs=[]
        for u in us:
            rim=.55*math.exp(-((u-.95)/.03)**2)*io((R-.66)/.3)
            zz=h*((1-u**24)**.5+rim*(1 if u<1 else 0))
            for j in range(seg):
                r=min(fr[j]*u,RWF-.004);vs.append((r*math.cos(an[j]),r*math.sin(an[j]),max(.0008,zz+.0008)))
        n=len(us);f=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(n-1) for j in range(seg)]
        me=bpy.data.meshes.new('f');me.from_pydata(vs,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(lq);o=bpy.data.objects.new('f',me);S.collection.objects.link(o);OBJ.append(o)
    
    for j in range(46):  # 가장자리에서 튀어 나가는 방울
        q=rg2[j];u=t-1.05-q[0]*2.2
        if 0<u<.42:
            a0=q[1]*6.283;v=2.0+q[2];x=RWF*math.cos(a0)-v*u*math.sin(a0)+.5*u*math.cos(a0);y=RWF*math.sin(a0)+v*u*math.cos(a0)+.5*u*math.sin(a0)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.010+.014*q[3],location=(x,y,.01+.25*u-1.2*u*u));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(lq);OBJ.append(o)
    return w
rg2=np.random.default_rng(3).random((46,4))
TF=N('ShaderNodeValue');tr=N('ShaderNodeMath')
def rainbow():  # 막 두께에 따라 색이 달라지는 간섭색(실제 박막 간섭 계산은 블렌더가 한다)
    sp=N('ShaderNodeVectorMath');sp.operation='LENGTH';K(tc.outputs['Object'],sp.inputs[0]);tr.operation='MULTIPLY_ADD';K(sp.outputs['Value'],tr.inputs[0]);tr.inputs[1].default_value=70;K(TF.outputs[0],tr.inputs[2]);K(tr.outputs[0],wp.inputs['Thin Film Thickness']);wp.inputs['Thin Film IOR'].default_value=1.6
if mode=='spin':rainbow()
ang=0.
for i in range(0,b):
    t=i/FPS
    if mode=='spin':ang+=.012+io(t/2)*.085
    if i<a or (i-a)%st or os.path.exists(f'{out}/{i:04d}.jpg'):continue
    if mode=='pour':
        liquid(t);k=io(t/6.0);W.rotation_euler[2]=.35*t
        az=L(-.30,.22,k);d=L(2.15,3.5,k);el=L(.17,.34,k);z=L(.30,.24,k);look((d*math.sin(az)*math.cos(el),-d*math.cos(az)*math.cos(el),z+d*math.sin(el)),(0,0,z),50,L(1.6,2.4,k))
    else:
        w=film(t);W.rotation_euler[2]=ang
        if OBJ and OBJ[0].name.startswith('f'):OBJ[0].rotation_euler[2]=ang*.8
        TF.outputs[0].default_value=1050-620*io((t-2.2)/3.6) if t>1.2 else 0
        if t<=1.2:tr.inputs[1].default_value=0
        else:tr.inputs[1].default_value=150*io((t-1.2)/1.5)*(1-.8*io((t-3)/3))
        k=io(t/6.5);az=L(.22,-.12,k);d=L(4.9,5.6,k);el=L(.42,.62,k);look((d*math.sin(az)*math.cos(el),-d*math.cos(az)*math.cos(el),d*math.sin(el)+.05),(0,0,.05),44,1.3);NZ.location=(0,0,2.5*io(t/.7))
    S.render.filepath=f'{out}/{i:04d}.jpg';bpy.ops.render.render(write_still=True)
