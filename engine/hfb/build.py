# 사용법: python3 hfb/build.py 편번호 → w/편번호/hfb/index.html (say·tl 다음에, engine 폴더에서)
import sys,json,re,html,os,shutil,subprocess
sys.path[:0]=['hfb','.'];e=sys.argv[1];T=json.load(open(f'w/{e}/tl.json'));C=T['cuts'];SL=T['sl'];TOT=T['end'];ns={}
exec(open(f'ep/{e}.py').read(),ns);S=ns['S'];HEAD=ns.get('HEAD','반도체 AI');KEYS=set(ns.get('KEYS',[]))
assert len(S)==len(SL),f'장면 {len(S)}개, sl {len(SL)}개가 다름'
wd=lambda s,z:sum(.9 if re.match('[가-힣]',c) else .3 if c in ' ,.?!·' else .62 for c in s)*z
def wrap(ws,z):
    L=[[]];x=0
    for w in ws:
        d=wd(w[0],z)
        if L[-1] and x+z*.26+d>790:L.append([]);x=0
        x+=(z*.26 if L[-1] else 0)+d;L[-1].append(w)
    return L
B=[];J=[]
for i,c in enumerate(C):
    nx=C[i+1]['s']-.1 if i+1<len(C) else TOT;ws=c['w'];n=sum(len(w[0]) for w in ws);G=[ws]
    if n>21:
        cand=[j for j in range(2,len(ws)-1) if ws[j-1][0][-1] in '.,?']
        if cand:j=min(cand,key=lambda j:abs(sum(len(w[0]) for w in ws[:j])-n/2));G=[ws[:j],ws[j:]]
    for k,g in enumerate(G):
        z=86
        while len(wrap(g,z))>2:z-=2
        a=g[0][1]-.1;b=(G[k+1][0][1]-.1) if k+1<len(G) else nx
        L=''.join('<div class="ln">'+''.join(f'<span class="w{" k" if re.search(chr(92)+"d",w[0]) or w[0].strip(".,?!") in KEYS else ""}" data-t="{w[1]-.05:.3f}">{html.escape(w[0])}</span>' for w in l)+'</div>' for l in wrap(g,z))
        B.append(f'<div class="clip" data-start="{max(0,a):.3f}" data-duration="{b-max(0,a):.3f}" data-track-index="1"><div class="cap" style="font-size:{z}px">{L}</div></div>')
D=f'w/{e}/hfb';os.makedirs(D,exist_ok=True)
def blend(i,s,a,b):  # 블렌더 장면: 'bl':'이름' (거꾸로 다시 쓰기는 '이름:rev'). w/편번호/bl/이름/0000.jpg… → 영상으로 묶어 바닥에 깐다
    k,_,rv=s['bl'].partition(':');src=f'w/{e}/bl/{k}';n=json.load(open(f'w/{e}/bl/list.json'))[k];d=b-a;need=int(d*30+.5)
    assert rv or n>=need-6,f'{k}: 그림 {n}장, 필요 {need}장'
    vf=('reverse,' if rv else '')+f'scale=1080:1150:flags=lanczos,tpad=stop_mode=clone:stop_duration=2,trim=duration={d:.3f},format=yuv420p'
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',src+'/%04d.jpg','-vf',vf,'-c:v','libx264','-crf','14','-g','6','-movflags','+faststart',f'{D}/bl{i}.mp4'],check=True)
    B.append(f'<video id="v{i}" class="bv" src="bl{i}.mp4" muted playsinline preload="auto" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="{5+i}"></video><div class="clip" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="{30+i}"><div class="bvs"></div></div>')
    J.append(f"tl.to('#hd,.bg',{{opacity:0,duration:.01}},{a:.3f});tl.to('#hd,.bg',{{opacity:1,duration:.01}},{b:.3f});")
CAP=B;B=[]
for i,s in enumerate(S):
    a=0 if i==0 else C[SL[i]]['s']-.3;b=C[SL[i+1]]['s']-.3 if i+1<len(SL) else TOT
    if s.get('bl'):blend(i,s,a,b)
    B.append(f'<div id="s{i}" class="clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="0"><div class="in"><div class="scene">{s["h"]}</div></div></div>')
    if i:J.append(f"tl.fromTo('#s{i} .in',{{opacity:0}},{{opacity:1,duration:.12}},{a:.3f});")
    if i+1<len(S):J.append(f"tl.to('#s{i} .in',{{opacity:0,duration:.1}},{b-.1:.3f});")
    J.append(f"((s,q,e)=>{{const pop=(c,t)=>tl.fromTo(q(c),{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:'back.out(1.7)'}},t),show=(c,t)=>tl.fromTo(q(c),{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:'power3.out'}},t),hide=(c,t)=>tl.to(q(c),{{opacity:0,duration:.2}},t);{s['j']}}})({a:.3f},x=>x.split(',').map(v=>'#s{i} '+v.trim()).join(','),{b:.3f});")
B+=CAP  # 자막은 맨 위
CSS=open('hfb/style.css').read()+ns.get('CSS','');shutil.copy('pr.woff2',D)
open(D+'/index.html','w').write(f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{e}</title><script src="gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="root" data-start="0" data-width="1080" data-height="1920" data-duration="{TOT}" data-fps="30">
<div class="bg"><div id="g1"></div><div id="g2"></div><div id="grid"></div></div><div id="pt"></div><div id="pb"></div><div id="hd">{HEAD}</div>{''.join(B)}<div id="fd"></div></div>
<script>const TL={json.dumps(C,ensure_ascii=False)};
const cS=i=>TL[i].s,wA=(i,s,n=0)=>{{const x=TL[i].w.filter(x=>x[0].includes(s))[n];if(!x)throw Error('낱말 없음 '+i+' '+s);return x[1]}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo('#pb',{{scaleX:.012}},{{scaleX:1,duration:{TOT},ease:'none'}},0);tl.fromTo('#grid',{{y:0}},{{y:-420,duration:{TOT},ease:'none'}},0);
tl.fromTo('#g1',{{x:-60}},{{x:160,duration:{TOT},ease:'none'}},0);tl.fromTo('#g2',{{x:80,y:0}},{{x:-160,y:-160,duration:{TOT},ease:'none'}},0);
tl.fromTo('#fd',{{opacity:0}},{{opacity:.95,duration:.5}},{TOT-.5:.3f});
document.querySelectorAll('.w[data-t]').forEach(e=>tl.fromTo(e,{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.16}},+e.dataset.t));
{chr(10).join(J)}
window.__timelines=window.__timelines||{{}};window.__timelines.root=tl;</script></body></html>''')
print('BUILD',D)
