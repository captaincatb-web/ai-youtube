# 멍냥 반도체 공장 (만화풍). 털·입체 명암·팔 동작을 SVG로 직접 그린다
from kit import *
import random,json as _j
HEAD='<div class="h1">멍냥판 반도체 공장</div><div class="h2"><em>털 한 올!</em> 다들 움직이지 마!</div>'
KEYS=['털','올도','먼지','간질간질해요','참아','에취','얼음','방진복을','온몸이']
MK=_j.load(open('w/99123101/mark.json'))
C_={ # 밝은 털, 기본, 어두운 털, 주둥이, 귀 안쪽, 눈
 'boss':('#f6b265','#dd8a38','#a85a1c','#fff3e0','#f7c9a4','#6a3b14'),
 'puf':('#dfe6f0','#aab5c6','#74819a','#f6f8fc','#f2b3bd','#f0a52a'),
 'lab':('#5b606d','#33363f','#17181d','#565b68','#24262d','#b87434'),
 'tux':('#f0b27a','#cf7f3e','#94521f','#ffffff','#ffc9b0','#63b565')}
DEF='<svg width="0" height="0" style="position:absolute"><defs>'+''.join(
 f'<radialGradient id="f{k}" cx=".38" cy=".25" r=".85"><stop offset="0" stop-color="{c[0]}"/><stop offset=".55" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[2]}"/></radialGradient><radialGradient id="i{k}" cx=".5" cy=".7" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".3" stop-color="{c[5]}"/><stop offset="1" stop-color="{c[5]}"/></radialGradient>' for k,c in C_.items())+'''
<linearGradient id="suit" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#e8eff8"/><stop offset="1" stop-color="#a9bad2"/></linearGradient>
<linearGradient id="wall" x2="0" y2="1"><stop offset="0" stop-color="#f9e9b0"/><stop offset="1" stop-color="#d9c98f"/></linearGradient><linearGradient id="flo" x2="0" y2="1"><stop offset="0" stop-color="#93a7bd"/><stop offset="1" stop-color="#dfe9f3"/></linearGradient>
<linearGradient id="mach" x2="1" y2="1"><stop offset="0" stop-color="#f4f8fd"/><stop offset="1" stop-color="#9fb1c8"/></linearGradient>
<radialGradient id="vig" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a1020" stop-opacity=".55"/></radialGradient>
<linearGradient id="wg"><stop offset="0" stop-color="#4fb0d8"/><stop offset=".25" stop-color="#8f8ae8"/><stop offset=".45" stop-color="#e59ad0"/><stop offset=".65" stop-color="#7fd8c0"/><stop offset=".85" stop-color="#6a9cf0"/><stop offset="1" stop-color="#3a62b0"/></linearGradient><filter id="bl"><feGaussianBlur stdDeviation="5"/></filter><filter id="b2"><feGaussianBlur stdDeviation="12"/></filter></defs></svg>'''
def fur(k,rx,ry,n,L,seed):
    c=C_[k];R=random.Random(seed);o=[]
    for col,w,m in((c[2],3,n//3),(c[0],3,n//2),(c[1],4,n//4)):
        d=''
        for _ in range(m):
            a=R.uniform(0,2*math.pi);r=R.uniform(.6,1.0);x,y=rx*r*math.sin(a),-ry*r*math.cos(a)
            if y>-10 and abs(x)<78:continue
            l=L*R.uniform(.6,1.2);b=a+R.uniform(-.35,.35)
            d+=f'M{x:.0f},{y:.0f}q{l*.5*math.sin(b)+4:.0f},{-l*.5*math.cos(b)+5:.0f} {l*math.sin(b):.0f},{-l*math.cos(b)+l*.35:.0f}'
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity=".75"/>')
    return ''.join(o)
def tuft(rx,ry,n,j,seed):
    R=random.Random(seed);p=[]
    for i in range(n*2):
        a=math.pi*i/n;r=1+(j*R.uniform(.6,1.2) if i%2 else 0);p.append((rx*r*math.sin(a+(.05 if i%2 else 0)),-ry*r*math.cos(a+(.05 if i%2 else 0))))
    return ' '.join(f'{x:.0f},{y:.0f}' for x,y in p)
def an(k,x,y,s,cls=''):
    c=C_[k];F=f'url(#f{k})';sd=len(k)*7+ord(k[0])
    if k=='lab':ears=f'<path d="M-84,-66C-150,-70 -160,30 -124,66C-96,60 -84,10 -70,-20Z M84,-66C150,-70 160,30 124,66C96,60 84,10 70,-20Z" fill="{F}" stroke="{c[2]}" stroke-width="4"/>'
    else:
        h=-172 if k!='boss' else -162
        ears=f'<path d="M-104,-30Q-112,-110 -92,{h}Q-52,-140 -20,-88Z M104,-30Q112,-110 92,{h}Q52,-140 20,-88Z" fill="{F}" stroke="{c[2]}" stroke-width="4" stroke-linejoin="round"/><path d="M-86,-62Q-92,-110 -82,-138Q-58,-120 -42,-90Z M86,-62Q92,-110 82,-138Q58,-120 42,-90Z" fill="{c[4]}"/>'
        if k=='puf':ears+=f'<path d="M-78,-66Q-90,-90 -76,-124M-66,-70Q-72,-90 -60,-112M78,-66Q90,-90 76,-124M66,-70Q72,-90 60,-112" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'
    rx,ry,n,j={'boss':(114,102,40,.07),'puf':(118,104,34,.32),'lab':(106,104,50,.03),'tux':(108,98,40,.07)}[k]
    head=f'<polygon points="{tuft(rx,ry,n,j,sd)}" fill="{F}" stroke="{c[2]}" stroke-width="3" stroke-linejoin="round"/>'+fur(k,rx,ry,230 if k=='puf' else 170,34 if k=='puf' else 20,sd)
    if k=='boss':head+='<path d="M-108,20Q-70,0 -40,40Q0,-10 40,40Q70,0 108,20Q90,98 0,103Q-90,98 -108,20Z" fill="#fff3e0" opacity=".92"/><ellipse cx="-40" cy="-54" rx="15" ry="9" fill="#fff3e0"/><ellipse cx="40" cy="-54" rx="15" ry="9" fill="#fff3e0"/>'
    if k=='tux':head+='<path d="M-20,-98L20,-98Q14,-30 50,30L-50,30Q-14,-30 -20,-98Z" fill="#fff" opacity=".9"/>'
    if k=='puf':head+=f'<path d="M-14,-92V-60M14,-92V-60M0,-98V-56" stroke="{c[2]}" stroke-width="7" stroke-linecap="round" opacity=".7"/>'
    if k=='lab':head+='<ellipse cx="-36" cy="-66" rx="34" ry="14" fill="#fff" opacity=".12"/>'
    def eye(sx):
        z=30 if k in('puf','tux') else 25
        return (f'<g transform="translate({sx*46},-14)"><g class="eo"><ellipse rx="{z}" ry="{z+1}" fill="#fff" stroke="#1b1412" stroke-width="5"/><g class="pu"><circle r="{z-6}" fill="url(#i{k})"/><ellipse class="pp" rx="{9 if k in("puf","tux") else 11}" ry="13" fill="#0c0808"/><circle cx="7" cy="-8" r="6" fill="#fff"/><circle cx="-6" cy="8" r="3" fill="#fff" opacity=".8"/></g></g>'
          f'<path class="ec" d="M-26,2Q0,-22 26,2" fill="none" stroke="#1b1412" stroke-width="9" stroke-linecap="round" opacity="0"/><path class="es" d="M{-sx*24},-16L{sx*-4+sx*22},2L{-sx*24},18" fill="none" stroke="#1b1412" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" opacity="0" transform="scale(-1,1)"/></g>')
    bc='#5a2f0e' if k=='boss' else c[2]
    brow=(f'<g class="bw"><path d="M-76,-66L-24,-46M76,-66L24,-46" stroke="{bc}" stroke-width="13" stroke-linecap="round"/></g>' if k=='boss' else f'<g class="bw" opacity="0"><path d="M-74,-50L-30,-66M74,-50L30,-66" stroke="{bc}" stroke-width="9" stroke-linecap="round"/></g>')
    wh='' if k in('boss','lab') else '<path d="M-58,38Q-100,24 -146,26M-58,48Q-104,48 -146,62M58,38Q100,24 146,26M58,48Q104,48 146,62" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>'
    muz=f'<ellipse cx="-24" cy="46" rx="36" ry="30" fill="{c[3]}"/><ellipse cx="24" cy="46" rx="36" ry="30" fill="{c[3]}"/><ellipse cy="62" rx="34" ry="26" fill="{c[3]}"/>'
    nose=('<path d="M-22,14Q0,4 22,14Q20,34 0,38Q-20,34 -22,14Z" fill="#1a1214"/><ellipse cx="-7" cy="16" rx="7" ry="4" fill="#fff" opacity=".6"/>' if k in('boss','lab') else '<path d="M-15,18Q0,12 15,18Q10,32 0,34Q-10,32 -15,18Z" fill="#e07f8e"/>')
    lc='#08080a' if k=='lab' else '#3a2320'
    mouth=(f'<path class="mc" d="M0,36V52M-28,54Q-13,70 0,52Q13,70 28,54" fill="none" stroke="{lc}" stroke-width="6" stroke-linecap="round"/>'
      '<g class="mo" opacity="0"><path d="M-34,52Q0,44 34,52Q32,96 0,98Q-32,96 -34,52Z" fill="#4e101b" stroke="#2a0a10" stroke-width="4"/><path d="M-20,84Q0,62 20,84Q12,95 0,95Q-12,95 -20,84Z" fill="#ff8797"/><path d="M-27,53L-22,67L-15,51M27,53L22,67L15,51" fill="#fff"/></g>'
      f'<path class="mw" d="M-30,64Q-22,54 -15,64T0,64T15,64T30,64" fill="none" stroke="{lc}" stroke-width="7" stroke-linecap="round" opacity="0"/>')
    arm=lambda sx,n:f'<g class="{n}"><path d="M{sx*118},140Q{sx*176},200 {sx*150},300" stroke="#9fb0c8" stroke-width="72" stroke-linecap="round" fill="none"/><path d="M{sx*118},140Q{sx*176},200 {sx*150},300" stroke="#f1f5fb" stroke-width="64" stroke-linecap="round" fill="none"/><path d="M{sx*122},286Q{sx*150},300 {sx*180},286" stroke="#7fb4e8" stroke-width="10" fill="none"/><ellipse cx="{sx*148}" cy="330" rx="40" ry="38" fill="{F}" stroke="{c[2]}" stroke-width="4"/><path d="M{sx*148-14},346V360M{sx*148+14},346V360" stroke="{c[2]}" stroke-width="5" stroke-linecap="round"/></g>'
    return (f'<g transform="translate({x},{y}) scale({s})"><g class="{k} {cls}"><g class="bd">'
     f'<path d="M-132,66Q-140,-40 0,-50Q140,-40 132,66Q90,130 0,132Q-90,130 -132,66Z" fill="#c4d1e2"/><path d="M-160,900V260Q-160,110 -62,92H62Q160,110 160,260V900Z" fill="url(#suit)" stroke="#9fb0c8" stroke-width="4"/><path d="M0,120V900" stroke="#8ea2bd" stroke-width="7"/><path d="M-60,190Q-40,240 -56,300M70,210Q52,250 66,310" stroke="#b9c7da" stroke-width="6" fill="none" stroke-linecap="round"/><rect x="40" y="196" width="64" height="42" rx="6" fill="#4f8cff"/><circle cx="58" cy="217" r="10" fill="{c[1]}"/><path d="M75,210H96M75,224H90" stroke="#fff" stroke-width="5"/></g>'
     f'{arm(-1,"aL")}{arm(1,"aR")}<ellipse cy="112" rx="96" ry="22" fill="#5d708c" opacity=".45"/>'
     f'<g class="hd">{ears}{head}{muz}<g class="ck" opacity="0"><ellipse cx="-78" cy="26" rx="22" ry="13" fill="#ff6f80" opacity=".6"/><ellipse cx="78" cy="26" rx="22" ry="13" fill="#ff6f80" opacity=".6"/></g>{eye(-1)}{eye(1)}{brow}{wh}{mouth}<g class="ns">{nose}</g>'
     '<path class="sw" d="M104,-84Q84,-50 104,-42Q124,-50 104,-84Z" fill="#7fd0ff" stroke="#fff" stroke-width="3" opacity="0"/></g></g></g>')
def room(inner,front='',far=1):
    w=''.join(f'<rect x="{i*200-40}" y="-40" width="180" height="300" rx="10" fill="#fff6cf" opacity=".5"/>' for i in range(7))
    m=f'<g filter="url(#bl)">'+''.join(f'<rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="14" fill="url(#mach)" stroke="#8598b2" stroke-width="3"/><rect x="{X+20}" y="{Y+24}" width="{W-40}" height="{H*.4}" rx="8" fill="#23395c"/><circle class="led" cx="{X+34}" cy="{Y+H*.72}" r="9" fill="#35e08a"/><circle class="led" cx="{X+64}" cy="{Y+H*.72}" r="9" fill="#ffc23a"/>' for X,Y,W,H in((-30,120,210,290),(430,150,200,250),(890,110,240,300)))+'</g>'
    return f'<div class="pic fx"><svg viewBox="0 0 1080 600" width="1080" height="600"><g class="far"><rect x="-80" y="-60" width="1240" height="480" fill="url(#wall)"/>{w}{m}<rect x="-80" y="400" width="1240" height="300" fill="url(#flo)"/><path d="M-80,402H1160" stroke="#7b8ea6" stroke-width="6"/><path class="beam" d="M160,-60H330L560,660H60Z M720,-60H860L1000,660H560Z" fill="#fffbe0" opacity=".22"/></g><g class="act">{inner}</g>{front}<rect width="1080" height="600" fill="url(#vig)"/></svg></div>'
_w=[0]
def wafer(x,y,s):
    _w[0]+=1;k=f"wc{_w[0]}"
    g=''.join(f'M{i*44},-90V90' for i in range(-7,8))+''.join(f'M-340,{j*20}H340' for j in range(-3,4))
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cy="34" rx="350" ry="80" fill="#0b1830" opacity=".35" filter="url(#b2)"/><ellipse cy="12" rx="330" ry="74" fill="#28456f"/><clipPath id="{k}"><ellipse rx="326" ry="70"/></clipPath><ellipse rx="330" ry="74" fill="url(#wg)" stroke="#f4faff" stroke-width="5"/><g clip-path="url(#{k})"><path d="{g}" stroke="#fff" stroke-width="2" opacity=".35"/><path class="sh" d="M-420,-90H-300L-360,90H-480Z" fill="#fff" opacity=".55"/></g></g>'
def table(y):return f'<path d="M-60,{y}H1140V700H-60Z" fill="#dce6f1"/><path d="M-60,{y}H1140V{y+10}H-60Z" fill="#fff"/>'
HR='<path d="M-46,8Q-14,-26 10,0T52,-8" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".7"/><path d="M-46,8Q-14,-26 10,0T52,-8" fill="none" stroke="#66728a" stroke-width="7" stroke-linecap="round"/>'
hair=lambda x,y,s,c='hr':f'<g transform="translate({x},{y}) scale({s})"><g class="{c}">{HR}</g></g>'
J0="""const P=q('.pic svg'),hd=(c,v,t)=>tl.to(q(c+' .hd'),Object.assign({svgOrigin:'0 90'},v),t),arm=(c,a,r,t,d=.3)=>tl.to(q(c+' .'+a),{svgOrigin:(a=='aR'?118:-118)+' 140',rotation:r,duration:d,ease:'back.out(1.6)'},t),
face=(c,k,t)=>{['eo','ec','es'].forEach(n=>tl.set(q(c+' .'+n),{opacity:n==k?1:0},t))},mouth=(c,k,t)=>{['mc','mo','mw'].forEach(n=>tl.set(q(c+' .'+n),{opacity:n==k?1:0},t))},
blink=(c,t)=>{face(c,'ec',t);face(c,'eo',t+.12)},look=(c,x,y,t)=>tl.to(q(c+' .pu'),{x,y,duration:.18},t),
talk=(c,i,z=99)=>{TL[i].w.forEach((w,n)=>{const a=w[1],b=Math.min(n+1<TL[i].w.length?TL[i].w[n+1][1]:a+.45,a+.6);for(let u=a,k=0;u<b-.06;u+=.15,k++){mouth(c,'mo',u);tl.set(q(c+' .mo'),{scaleY:[1,.6,.85][k%3],svgOrigin:'0 50'},u);mouth(c,'mc',u+.09)}hd(c,{y:n%2?0:7,duration:.14},a)})},
breathe=c=>tl.fromTo(q(c+' .bd'),{scaleY:1},{scaleY:1.012,svgOrigin:'0 300',duration:.9,repeat:Math.max(0,Math.floor((e-s)/.9)-1),yoyo:true,ease:'sine.inOut'},s);
tl.fromTo(q('.beam'),{opacity:.14},{opacity:.28,duration:e-s},s);tl.fromTo(q('.far'),{x:-14},{x:14,duration:e-s,ease:'none'},s);
"""
Z=f"const z=cS(4)+{MK['chwi']};";N7=f"const f=cS(7)+{MK['end7']};"
S=[
{'h':DEF+room(an('lab',610,250,.66)+an('tux',950,258,.66)+an('puf',785,320,.8)+an('boss',285,285,1.12)),
 'j':J0+"talk('.boss',0);['.boss','.puf','.lab','.tux'].forEach(breathe);tl.fromTo(P,{scale:1.16,x:70},{scale:1,x:0,duration:1.3,ease:'power2.out'},0);arm('.boss','aR',-158,.3,.35);tl.to(q('.boss .aR'),{rotation:-146,duration:.14,repeat:5,yoyo:true},.75);tl.to(q('.puf .bw'),{opacity:1,duration:.1},.9);look('.puf',-8,0,.4);look('.tux',-8,0,.5);look('.lab',-7,0,.4);blink('.tux',1.2);"},
{'h':room(an('puf',905,330,.8)+an('lab',620,265,1.0)+an('boss',215,300,1.08)+an('tux',1130,300,.7)),
 'j':J0+"talk('.boss',1);['.boss','.puf','.lab'].forEach(breathe);tl.fromTo(P,{scale:1.05,x:20},{scale:1.13,x:-30,duration:e-s,ease:'sine.inOut'},s);look('.boss',8,0,s+.2);look('.puf',-8,0,s);arm('.boss','aR',-60,wA(1,'먼지'));face('.lab','ec',s+.5);hd('.lab',{y:34,rotation:9,duration:1,ease:'sine.in'},s+.5);face('.lab','eo',s+1.6);hd('.lab',{y:-6,rotation:0,duration:.12},s+1.6);tl.to(q('.lab .pp'),{scale:.6,transformOrigin:'50% 50%',duration:.1},s+1.6);tl.to(q('.lab .sw'),{opacity:1,duration:.1},s+1.7);tl.to(q('.lab .hd'),{y:0,duration:.2},s+1.8);"},
{'h':room(an('puf',540,285,1.55),table(520)+wafer(540,575,1.25)),
 'j':J0+"breathe('.puf');talk('.puf',2);tl.fromTo(P,{scale:1},{scale:1.12,duration:e-s,ease:'none'},s);tl.fromTo(q('.sh'),{x:0},{x:900,duration:1.4,ease:'none'},s+.2);tl.set(q('.puf .bw'),{opacity:1},s);const g=wA(2,'간질')-.15;tl.to(q('.puf .ns'),{x:5,y:-3,duration:.06,repeat:19,yoyo:true},g);tl.to(q('.puf .ck'),{opacity:1,duration:.3},g);tl.to(q('.puf .hd'),{rotation:3,svgOrigin:'0 90',duration:.08,repeat:11,yoyo:true},g+.2);look('.puf',4,6,g);"},
{'h':room(an('puf',760,300,1.15)+an('boss',300,300,1.25),table(545)+wafer(720,592,.95)),
 'j':J0+"talk('.boss',3);look('.boss',9,0,s);tl.fromTo(P,{scale:1.25,x:120},{scale:1.08,x:20,duration:.35,ease:'power3.out'},s);arm('.boss','aR',-88,cS(3)-.15,.2);tl.to(P,{y:6,duration:.05,repeat:9,yoyo:true},cS(3));tl.set(q('.puf .bw'),{opacity:1},s);mouth('.puf','mw',s);face('.puf','es',s+.1);tl.set(q('.puf .ck'),{opacity:1},s);tl.to(q('.puf .hd'),{x:3,duration:.05,repeat:23,yoyo:true},s+.1);tl.set(q('.puf .sw'),{opacity:1},s+.2);tl.fromTo(q('.puf .sw'),{y:0},{y:22,duration:.9},s+.2);"},
{'h':'<div class="g1 fx">'+room(an('puf',540,280,1.6),table(530)+wafer(540,582,1.25)+hair(560,400,1.2)+'<g class="wd" opacity="0"><path d="M430,430L250,560M650,430L830,560M490,450L420,590M590,450L660,590M390,400L190,470M690,400L890,470" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>')+'</div><div class="g2 fx">'+room('',table(250)+wafer(540,430,1.55)+hair(540,415,2.1,'h2')+'<ellipse class="rp" cx="540" cy="430" rx="110" ry="26" fill="none" stroke="#fff" stroke-width="7" opacity="0"/>')+'</div>',
 'j':J0+Z+"""tl.set(q('.g2'),{opacity:0},s);tl.set(q('.hr'),{opacity:0},s);tl.set(q('.puf .ck'),{opacity:1},s);tl.set(q('.puf .bw'),{opacity:1},s);face('.puf','ec',s);mouth('.puf','mo',cS(4));tl.set(q('.puf .mo'),{scaleY:.5,svgOrigin:'0 50'},cS(4));
tl.to(q('.puf .hd'),{svgOrigin:'0 90',rotation:-5,y:-6,duration:.4},cS(4));tl.to(q('.puf .hd'),{rotation:-2,y:0,duration:.2},cS(4)+.45);tl.to(q('.puf .mo'),{scaleY:1,duration:.3},wA(4,'에',1));tl.to(q('.puf .hd'),{rotation:-13,y:-14,duration:.75,ease:'power2.out'},wA(4,'에',1));
tl.to(q('.g1 .pic svg'),{scale:1.14,duration:z-s-.1,ease:'power1.in'},s);face('.puf','es',z-.12);tl.to(q('.puf .hd'),{rotation:9,y:44,duration:.09,ease:'power4.in'},z-.06);tl.to(q('.puf .mo'),{scaleY:1.35,duration:.06},z);tl.set(q('.wd'),{opacity:1},z+.03);tl.fromTo(q('.wd'),{scale:.7,svgOrigin:'540 400'},{scale:1.2,duration:.3,ease:'power2.out'},z+.03);tl.to(q('.wd'),{opacity:0,duration:.15},z+.28);tl.fromTo(q('.g1 .pic svg'),{x:-18,y:8},{x:18,y:-8,duration:.045,repeat:7,yoyo:true},z);tl.to(q('.g1 .pic svg'),{x:0,y:0,duration:.05},z+.4);tl.set(q('.hr'),{opacity:1},z+.03);tl.fromTo(q('.hr'),{x:0,y:0,rotation:0},{x:120,y:-190,rotation:200,duration:.6,ease:'power2.out'},z+.03);
tl.set(q('.g1'),{opacity:0},z+.62);tl.set(q('.g2'),{opacity:1},z+.62);tl.fromTo(q('.g2 .pic svg'),{scale:1},{scale:1.12,duration:1.6,ease:'none'},z+.62);tl.fromTo(q('.h2'),{y:-240,rotation:-50},{y:0,rotation:0,duration:1.38,ease:'sine.in'},z+.65);tl.fromTo(q('.h2'),{x:-70},{x:70,duration:.46,repeat:2,yoyo:true,ease:'sine.inOut'},z+.65);tl.to(q('.h2'),{x:0,duration:.05},z+2.03);tl.fromTo(q('.rp'),{opacity:1,scale:.4,svgOrigin:'540 430'},{opacity:0,scale:2.4,duration:.45},z+2.05);tl.set(q('.rp'),{opacity:0},s);"""},
{'h':room(an('tux',985,265,.66)+an('lab',785,290,.85)+an('puf',560,300,.95)+an('boss',205,290,1.08),table(530)+wafer(560,580,.95)+hair(560,565,1)+'<rect class="al" width="1080" height="600" fill="#ff1428" opacity="0"/>'),
 'j':J0+"talk('.boss',5);tl.fromTo(P,{scale:1.3},{scale:1.02,duration:.28,ease:'power4.out'},s);tl.fromTo(q('.al'),{opacity:.12},{opacity:.46,duration:.18,repeat:Math.floor((e-s)/.18)-1,yoyo:true},s+.02);tl.to(q('.pp'),{scale:.45,transformOrigin:'50% 50%',duration:.08},s+.1);mouth('.lab','mo',s+.05);mouth('.tux','mw',s+.05);mouth('.puf','mw',s+.05);tl.set(q('.puf .bw,.lab .bw,.tux .bw,.sw'),{opacity:1},s+.05);tl.set(q('.boss .sw'),{opacity:0},s+.06);arm('.boss','aR',-158,s+.05,.18);look('.lab',-6,4,s+.6);look('.tux',-7,4,s+.6);"},
{'h':room(an('puf',800,310,1.05)+an('boss',300,285,1.3)),
 'j':J0+"talk('.boss',6);breathe('.boss');breathe('.puf');tl.fromTo(P,{scale:1.02},{scale:1.08,duration:e-s,ease:'none'},s);arm('.boss','aR',-40,s+.2);tl.to(q('.boss .bd'),{y:-6,duration:.12,repeat:3,yoyo:true},wA(6,'방진복을'));blink('.boss',s+1);tl.set(q('.puf .bw'),{opacity:1},s);look('.puf',-7,-2,s+.1);blink('.puf',s+1.3);"},
{'h':room(an('boss',240,300,1.1)+an('puf',700,285,1.45),''.join(hair(500+i*41%430,120+i*67%300,.7+.1*(i%3),f'fz z{i}') for i in range(14))),
 'j':J0+N7+"""talk('.boss',7);breathe('.puf');look('.boss',9,0,s);look('.puf',-8,0,s);tl.set(q('.fz'),{opacity:0},s);tl.fromTo(P,{scale:1},{scale:1.1,duration:.5,ease:'power2.out'},wA(7,'온몸이')-.1);hd('.boss',{rotation:7,duration:.3},s+.1);tl.set(q('.puf .bw'),{opacity:1},s);look('.puf',0,9,wA(7,'온몸이')+.2);
mouth('.puf','mw',f-.1);tl.set(q('.puf .ck'),{opacity:1},f-.1);tl.to(q('.puf .hd'),{x:5,duration:.05,repeat:11,yoyo:true},f+.1);for(let i=0;i<14;i++){tl.set(q('.z'+i),{opacity:1},f+.12+i*.03);tl.fromTo(q('.z'+i),{y:-20,rotation:i*40},{y:170+i%4*30,x:(i%2?1:-1)*(30+i*4),rotation:i*40+200,duration:1.9,ease:'sine.out'},f+.12+i*.03)}
face('.boss','ec',f+.45);hd('.boss',{rotation:0,y:22,duration:.5},f+.45);arm('.boss','aR',-150,f+.4,.35);look('.puf',-8,0,f+.7);"""}]
CSS='''.bg{background:#000}#g1,#g2,#grid,#pt,#pb{display:none}#hd{left:0;width:1080px;top:128px;color:#fff;line-height:1.2}.h1{font-size:62px;font-weight:800}.h2{font-size:80px;font-weight:900;white-space:nowrap}.h2 em{font-style:normal;color:#f4ff1a}
.pic{position:absolute;left:0;top:320px;width:1080px;height:630px;overflow:hidden;background:#222}.pic svg{display:block;width:1134px;height:630px;margin-left:-27px}.g1,.g2{position:absolute;inset:0}.cap{top:985px}'''
