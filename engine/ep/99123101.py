from kit import *
HEAD='<div class="h1">멍냥판 반도체 공장</div><div class="h2"><em>털 한 올!</em> 다들 움직이지 마!</div>'
KEYS=['털','올도','먼지','간질간질해요','참아','에취','얼음','방진복을','온몸이']
def an(x,y,s,cls,fur,muz,inn,iris,ear='cat',fluffy=0):
    if ear=='flop': ears=f'<path d="M-88,-60Q-150,-40 -128,50Q-100,70 -78,-10Z M88,-60Q150,-40 128,50Q100,70 78,-10Z" fill="{inn}"/>'
    else: ears=f'<path d="M-98,-40L-88,-158L-22,-92Z M98,-40L88,-158L22,-92Z" fill="{fur}"/><path d="M-82,-66L-78,-130L-40,-92Z M82,-66L78,-130L40,-92Z" fill="{inn}"/>'
    if fluffy:
        P=[];n=30
        for i in range(n*2):
            a=math.pi*i/n;r=136 if i%2 else 108
            P.append(f'{r*1.05*math.sin(a):.0f},{-r*.95*math.cos(a):.0f}')
        base=f'<polygon points="{" ".join(P)}" fill="{fur}"/>'
    else: base=f'<ellipse rx="112" ry="102" fill="{fur}"/>'
    eye=lambda sx:f'<g transform="translate({sx*44},-14)"><g class="eo"><ellipse rx="25" ry="27" fill="#fff"/><circle r="19" fill="{iris}"/><circle class="pu" r="10" fill="#111"/><circle cx="6" cy="-7" r="5" fill="#fff"/></g><path class="ec" d="M-24,4Q0,-20 24,4" fill="none" stroke="#111" stroke-width="8" stroke-linecap="round" opacity="0"/></g>'
    brow='<path class="br" d="M-72,-58L-24,-44M72,-58L24,-44" stroke="#4a2a10" stroke-width="10" stroke-linecap="round"/>' if 'boss' in cls else ''
    wh='' if ear in('flop','dog') else '<path d="M-60,34L-135,22M-60,44L-135,52M60,34L135,22M60,44L135,52" stroke="#fff" stroke-width="3" opacity=".8"/>'
    return (f'<g transform="translate({x},{y}) scale({s})"><g class="{cls}">'
     f'<path d="M-150,330Q-160,120 -70,92L70,92Q160,120 150,330V900H-150Z" fill="#eef4fb" stroke="#b9c8dc" stroke-width="5"/><path d="M0,100V900" stroke="#8fa3bd" stroke-width="6"/><path d="M-82,84Q0,140 82,84L70,120Q0,166 -70,120Z" fill="#d5e0ee"/>'
     f'<g class="hd">{ears}{base}<ellipse cy="44" rx="62" ry="46" fill="{muz}"/>{eye(-1)}{eye(1)}{brow}{wh}'
     f'<path d="M-17,18H17L0,36Z" fill="#2a1a1a"/><path class="mc" d="M0,36V50M-26,52Q-12,66 0,50Q12,66 26,52" fill="none" stroke="#2a1a1a" stroke-width="6" stroke-linecap="round"/>'
     f'<g class="mo" opacity="0"><ellipse cy="64" rx="26" ry="24" fill="#5a1420"/><ellipse cy="75" rx="15" ry="10" fill="#ff7f8f"/></g></g></g></g>')
boss=lambda x,y,s,c='':an(x,y,s,'boss '+c,'#e0903f','#fff1da','#ffd9b0','#5a3210','dog')
puf=lambda x,y,s,c='':an(x,y,s,'puf '+c,'#aab4c4','#eef1f6','#f3b9c0','#f2a72c','cat',1)
lab=lambda x,y,s,c='':an(x,y,s,'lab '+c,'#33363f','#4a4e5a','#22242b','#a8682c','flop')
tux=lambda x,y,s,c='':an(x,y,s,'tux '+c,'#d98a4a','#fff','#ffc9a8','#5fae5a','cat')
def room(inner):
    w=''.join(f'<rect x="{i*180+10}" y="20" width="160" height="330" rx="10" fill="#f7efcf" opacity=".55"/>' for i in range(6))
    return f'<div class="pic fx"><svg viewBox="0 0 1080 600" width="1080" height="600"><rect width="1080" height="600" fill="#cfdbe6"/><rect width="1080" height="380" fill="#e6e3c8"/>{w}<path d="M0,380H1080M180,380L60,600M420,380L380,600M660,380L700,600M900,380L1020,600" stroke="#a9b9c9" stroke-width="4"/>{inner}</svg></div>'
def wafer(x,y,s): return f'<g transform="translate({x},{y}) scale({s})"><ellipse cy="14" rx="330" ry="72" fill="#23406b"/><ellipse rx="330" ry="72" fill="url(#wg)" stroke="#fff" stroke-width="5"/><ellipse cx="-90" cy="-22" rx="150" ry="16" fill="#fff" opacity=".45"/></g><defs><linearGradient id="wg"><stop offset="0" stop-color="#5fb8d8"/><stop offset=".35" stop-color="#a58fe0"/><stop offset=".65" stop-color="#7fd0c8"/><stop offset="1" stop-color="#4f7fd0"/></linearGradient></defs>'
hair='<g class="hr"><path d="M-46,8Q-14,-26 10,0T52,-8" fill="none" stroke="#5d6675" stroke-width="7" stroke-linecap="round"/></g>'
TALK="const talk=(c,i)=>TL[i].w.forEach(w=>{tl.set(q(c+' .mo'),{opacity:1},w[1]);tl.set(q(c+' .mc'),{opacity:0},w[1]);tl.set(q(c+' .mo'),{opacity:0},w[1]+.17);tl.set(q(c+' .mc'),{opacity:1},w[1]+.17)});"
N=note('무료 시안 · 이해를 돕는 그림')
S=[
{'h':room(lab(640,250,.72)+tux(930,265,.7)+puf(790,330,.85)+boss(270,290,1.15))+N,
 'j':TALK+"talk('.boss',0);talk('.boss',1);tl.fromTo(q('.pic svg'),{scale:1.12,x:40},{scale:1,x:0,duration:e-s,ease:'power1.out'},s);tl.to(q('.boss .hd'),{rotation:5,duration:.25,repeat:7,yoyo:true,ease:'sine.inOut'},.35);tl.to(q('.lab .eo'),{opacity:0,duration:.05},1.4);tl.to(q('.lab .ec'),{opacity:1,duration:.05},1.4);tl.to(q('.lab .hd'),{y:16,duration:1.4,ease:'sine.inOut'},1.4);tl.to(q('.puf .pu'),{x:-7,duration:.2},1);"},
{'h':room(wafer(540,520,1.25)+puf(700,240,1.35)+boss(190,300,.95))+N,
 'j':TALK+"talk('.puf',2);talk('.boss',3);tl.fromTo(q('.pic svg'),{scale:1},{scale:1.1,duration:e-s,ease:'none'},s);tl.to(q('.puf .hd'),{rotation:4,x:4,duration:.09,repeat:23,yoyo:true},wA(2,'간질')-.1);tl.to(q('.boss'),{scale:1.15,duration:.2,ease:'back.out(2)'},cS(3)-.05);"},
{'h':room(wafer(540,560,1.3)+puf(540,270,1.75)+'<g transform="translate(640,420) scale(1.5)">'+hair+'</g>')+N,
 'j':"tl.set(q('.pic svg'),{scale:1.05},s);tl.set(q('.hr'),{opacity:0},s);tl.set(q('.puf .eo'),{opacity:0},s);tl.set(q('.puf .ec'),{opacity:1},s);tl.fromTo(q('.puf .hd'),{y:0,rotation:0},{y:-6,rotation:-9,duration:cS(4)+.35-s,ease:'power1.in'},s);const z=cS(4)+.4;tl.set(q('.puf .mo'),{opacity:1},z);tl.set(q('.puf .mc'),{opacity:0},z);tl.to(q('.puf .hd'),{y:46,rotation:5,duration:.09},z);tl.fromTo(q('.pic svg'),{x:-14},{x:14,duration:.05,repeat:5,yoyo:true},z);tl.set(q('.pic svg'),{x:0},z+.35);tl.set(q('.hr'),{opacity:1},z);tl.fromTo(q('.hr'),{x:-60,y:-60,rotation:0},{x:30,y:40,rotation:160,duration:e-z,ease:'power2.out'},z);"},
{'h':room(lab(910,270,.95)+puf(600,300,1)+boss(250,290,1.1)+wafer(560,540,1)+'<g transform="translate(600,520) scale(1.1)">'+hair+'</g><rect class="al" width="1080" height="600" fill="#ff2030" opacity="0"/>')+N,
 'j':TALK+"talk('.boss',5);tl.fromTo(q('.hr'),{y:-150,rotation:-60},{y:0,rotation:0,duration:.35,ease:'sine.in'},s);tl.fromTo(q('.al'),{opacity:.08},{opacity:.42,duration:.28,repeat:Math.floor((e-s)/.28)-1,yoyo:true},s+.05);tl.to(q('.pu'),{scale:.55,transformOrigin:'50% 50%',duration:.1},s+.3);tl.to(q('.lab .mo'),{opacity:1,duration:.05},s+.3);tl.fromTo(q('.pic svg'),{scale:1.15},{scale:1,duration:.25,ease:'power3.out'},s);"},
{'h':room(puf(770,290,1.3)+boss(290,280,1.25))+N,
 'j':TALK+"talk('.boss',6);talk('.boss',7);tl.to(q('.boss .pu'),{x:9,duration:.2},cS(7)-.2);tl.to(q('.boss .hd'),{rotation:8,duration:.3},cS(7)-.2);tl.to(q('.puf .pu'),{x:-8,y:4,duration:.2},cS(7)+.2);tl.to(q('.puf .hd'),{y:14,duration:.5},wA(7,'온몸이'));tl.fromTo(q('.pic svg'),{scale:1},{scale:1.12,duration:.5,ease:'power2.out'},cS(7)-.2);"}]
CSS='''.bg{background:#000}#g1,#g2,#grid,#pt,#pb{display:none}#hd{left:0;width:1080px;top:128px;color:#fff;line-height:1.2}.h1{font-size:62px;font-weight:800}.h2{font-size:80px;font-weight:900;white-space:nowrap}.h2 em{font-style:normal;color:#f4ff1a}
.pic{position:absolute;left:0;top:320px;width:1080px;height:600px;overflow:hidden}.pic svg{display:block}.note{top:930px;font-size:26px}.cap{top:985px}'''
