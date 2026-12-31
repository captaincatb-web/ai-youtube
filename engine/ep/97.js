const s1=.0,sA=()=>cS(4)-.45,AM='#e8a24a';
const EP={n:'감광액 바르기',i:'',p:[],s:[
{d2:t=>{blv('pour',t*30,A(wA(0,'95%')-.3));{const k=A(wA(0,'95%')-.1)*(1-A(cS(1)-.1));tx('95%는',80,300,112,k,{f:SE,c:GD});tx('버려진다',80,412,96,k,{f:SE,c:GD})};tx('감광액',80,300,104,A(wA(1,'감광액')-.15),{f:SE,c:AM});tx('빛을 받으면',80,372,40,A(wA(1,'감광액')+.1));tx('성질이 변하는 약품',80,424,40,A(wA(1,'감광액')+.1));note('이해를 돕는 3D 그림 · 일반적인 회전 도포 기준',A(.4))}},
{h:'사진 찍듯, 빛으로 그린다',d2:t=>{const k=A(cS(2)),q=A(wA(2,'사진처럼')-.2,.8),z=A(wA(2,'얇게')-.15);
 const M=[[150,120],[330,70],[460,140],[660,60],[780,60]];
 for(const[x,w]of M)rr(x,455,w,372*q,0,q*.8,'rgba(143,192,238,.30)');
 let p=100;for(const[x,w]of[...M,[880,0]]){rr(p,425,x-p,30,4,k,'#4a4d55');p=x+w}
 tx('회로 무늬 판',100,405,38,k,{c:'#cfc6b4'});tx('빛',530,655,48,q,{al:'center',c:IV,w:600});
 rr(100,828,780,30,4,k,AM);for(const[x,w]of M)rr(x,828,w,30,0,q,'#fff0c4');rr(100,858,780,90,6,k,'#59616e');
 tx('감광액',100,808,38,z,{c:AM,w:600});tx('웨이퍼',490,916,40,k,{al:'center'});note('이해를 돕는 단면 그림 · 두께는 과장',k)}},
{h:'붓으로 바르면',d2:t=>{const k=A(cS(3)),g=io(cl((t-wA(3,'붓으로')+.2)/1.3)),x0=100,w=780,y=800,e=x0+w*g;
 const f=x=>78+16*Math.sin(x*.045)+11*Math.sin(x*.021+1)+8*Math.sin(x*.11);
 G.save();G.globalAlpha=k;G.fillStyle=AM;G.beginPath();G.moveTo(x0,y);for(let x=x0;x<=e;x+=4)G.lineTo(x,y-f(x));G.lineTo(e,y);G.fill();G.restore();
 rr(x0,y,w,90,6,k,'#59616e');tx('웨이퍼',490,y+58,40,k,{al:'center'});
 if(g<1){G.save();G.globalAlpha=k;G.translate(e,y-f(e));G.rotate(.35);G.fillStyle='#8a5a34';G.fillRect(-16,-300,32,190);G.fillStyle='#b9b1a1';G.fillRect(-30,-112,60,34);G.fillStyle='#d8c8a4';G.beginPath();G.moveTo(-30,-78);G.lineTo(30,-78);G.lineTo(14,4);G.lineTo(-22,4);G.fill();G.restore()}
 const r=A(wA(3,'자국이')-.15);li([[x0,y-62],[x0+w,y-62]],r,IV,4,[16,12]);tx('두께가 제각각',490,610,56,r,{al:'center',c:CR,w:600});note('이해를 돕는 단면 그림 · 두께는 과장',k)}},
{d2:t=>{blv('spin',(t-sA())*30);const q=A(wA(5,'얇고')-.1);tx('1분에 수천 번',80,275,92,A(wA(4,'1분에')-.1)*(1-A(wA(5,'얇고')-.55,.35)),{f:SE,c:GD});tx('얇고 고르게',80,275,92,q,{f:SE,c:CG});tx('200mm 웨이퍼에서 두께 차이 1% 안팎',80,328,36,A(wA(5,'고른')));note('이해를 돕는 3D 그림 · 실제보다 느리게',A(cS(4)))}},
{h:'적게 부으면',d2:t=>{const k=A(cS(6)),g=io(cl((t-wA(6,'부으면')+.1)/1.6)),dr=A(wA(6,'말라')-.15,.6),cx=490,cy=640,r=280;
 ci(cx,cy,r,'rgba(143,192,238,.13)',k,CB,4);G.save();G.globalAlpha=k;G.fillStyle=AM;G.beginPath();for(let i=0;i<=160;i++){const a=i/160*TAU,R0=70+g*(118+34*Math.sin(a*5+1)+24*Math.sin(a*8+2));i?G.lineTo(cx+R0*Math.cos(a),cy+R0*Math.sin(a)):G.moveTo(cx+R0*Math.cos(a),cy+R0*Math.sin(a))}G.closePath();G.fill();G.globalAlpha=k*dr*.72;G.fillStyle='#7a4a22';G.fill();G.restore();
 if(dr>0){G.save();G.beginPath();G.arc(cx,cy,150,0,7);G.clip();for(let i=0;i<9;i++){const a=i*.7+.3;let p=[[cx+18*Math.cos(a),cy+18*Math.sin(a)]];for(let j=1;j<5;j++)p.push([cx+34*j*Math.cos(a+(rnd(i*7+j)-.5)*.5),cy+34*j*Math.sin(a+(rnd(i*7+j)-.5)*.5)]);li(p,dr,'rgba(30,16,6,.75)',4)}G.restore()}
 tx('빈 곳',cx+330,cy-215,44,dr,{al:'center',c:CB,w:600});li([[cx+300,cy-190],[cx+190,cy-125]],dr,CB,3);tx('퍼지기 전에 마른다',cx,985,52,dr,{al:'center',c:CR,w:600});note('이해를 돕는 그림',k)}},
{d2:t=>{blv('spin',193-(t-cS(7)+.45)*22);const w=mw('버린 만큼 ',84,{f:SE});tx('버린 만큼',80,275,84,A(cS(7)),{f:SE});tx('고르게',80+w,275,84,A(wA(7,'고르게')-.12),{f:SE,c:GD});note('자료: Nanomanufacturing(2024), 미국 특허 5885661, Elveflow',A(cS(7)))}}
]};
