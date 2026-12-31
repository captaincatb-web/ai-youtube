const PR='Pr',SE='"Noto Serif KR"',DM='#8f897c',LN='rgba(233,207,154,.28)',PA='rgba(255,246,228,.045)',CB='#8fc0ee',CR='#f08a6a',CG='#9ed6a8';
const cS=i=>cuts[i].s,wA=(i,s,n=0)=>{const x=cuts[i].w.filter(x=>x[0].includes(s))[n];if(!x)throw Error('no word '+i+' '+s);return x[1]};
let NOW=0;const A=(t0,d=.5)=>eo(cl((NOW-t0+.25)/d)),AI=(t0,d=.8)=>io(cl((NOW-t0+.15)/d));
// text: x,y baseline; al l/c/r; k reveal
const tx=(s,x,y,z,k=1,o={})=>{if(k<=0)return 0;G.save();G.globalAlpha=k*(o.a??1);G.font=`${o.w||500} ${z}px ${o.f||PR}`;G.letterSpacing=(o.ls??(o.f==SE?-.035:-.015))*z+'px';G.textAlign=o.al||'left';G.fillStyle=o.c||IV;const w=G.measureText(s).width;G.fillText(s,x,y+(1-k)*12);G.restore();return w};
const mw=(s,z,o={})=>{G.save();G.font=`${o.w||500} ${z}px ${o.f||PR}`;G.letterSpacing=(o.ls??(o.f==SE?-.035:-.015))*z+'px';const w=G.measureText(s).width;G.restore();return w};
const rr=(x,y,w,h,r,k,f,s,lw=2)=>{if(k<=0||w<=0||h<=0)return;G.save();G.globalAlpha=k;G.beginPath();G.roundRect(x,y,w,h,Math.min(r,w/2,h/2));if(f){G.fillStyle=f;G.fill()}if(s){G.strokeStyle=s;G.lineWidth=lw;G.stroke()}G.restore()};
const li=(p,k=1,c=LN,w=2,dash)=>{if(k<=0)return;let T=0;const s=[];for(let i=1;i<p.length;i++){const l=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);s.push(l);T+=l}G.save();G.strokeStyle=c;G.lineWidth=w;G.lineJoin=G.lineCap='round';if(dash){G.setLineDash(dash);G.lineCap='butt'}G.beginPath();G.moveTo(...p[0]);let a=T*k;for(let i=0;i<s.length&&a>0;i++){const f=Math.min(1,a/(s[i]||1));G.lineTo(L(p[i][0],p[i+1][0],f),L(p[i][1],p[i+1][1],f));a-=s[i]}G.stroke();G.restore()};
const ci=(x,y,r,c,k=1,s,lw=2)=>{if(k<=0||r<=0)return;G.save();G.globalAlpha=k;G.beginPath();G.arc(x,y,r,0,7);if(c){G.fillStyle=c;G.fill()}if(s){G.strokeStyle=s;G.lineWidth=lw;G.stroke()}G.restore()};
const ptAt=(p,u)=>{let T=0;const s=[];for(let i=1;i<p.length;i++){const l=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);s.push(l);T+=l}let a=cl(u)*T;for(let i=0;i<s.length;i++){if(a<=s[i]||i==s.length-1){const f=s[i]?a/s[i]:0;return[L(p[i][0],p[i+1][0],f),L(p[i][1],p[i+1][1],f)]}a-=s[i]}};
const run=(p,sp,n,c=GD,r=5,k=1,ph=0)=>{for(let i=0;i<n;i++){const u=(NOW*sp+i/n+ph)%1;ci(...ptAt(p,u),r,c,k*Math.min(1,u*10,(1-u)*10))}};
// equation: tokens [text,label,time] or operators
const eqn=(tk,y,z=74,o={})=>{const g=z*.42,ws=tk.map(q=>Math.max(mw(q[0],z,{f:SE,w:500}),q[1]?mw(q[1],30,{w:400}):0));const W_=ws.reduce((a,b)=>a+b,0)+g*(tk.length-1);let x=(o.x??W/2)-W_/2;tk.forEach((q,i)=>{const k=A(q[2],.5),c=x+ws[i]/2;tx(q[0],c,y,z,k,{f:SE,al:'center',c:q[3]||(q[1]?IV:GD)});if(q[1])tx(q[1],c,y+z*.36+30,30,k,{al:'center',c:DM,w:400});x+=ws[i]+g})};
const chipL=(s,x,y,k,c=GD,z=34,al='center')=>{const w=mw(s,z,{w:600})+z*1.1,X=al=='left'?x:al=='right'?x-w:x-w/2;rr(X,y-z*.98,w,z*1.5,z*.75,k,'rgba(11,13,18,.86)',c==GD?LN:c+'55');tx(s,X+w/2,y+z*.12,z,k,{al:'center',w:600,c})};
const note=(s,k=1)=>W<1200?tx(s,80,1076,26,k,{c:DM,w:400}):tx(s,1810,900,26,k,{al:"right",c:DM,w:400});
const veil=(x0,x1,a=.9)=>{const g=G.createLinearGradient(x0,0,x1,0);g.addColorStop(0,`rgba(9,11,15,${a})`);g.addColorStop(1,'rgba(9,11,15,0)');G.fillStyle=g;G.fillRect(Math.min(0,x0),0,W,H)};
const cover=(a,b,sub)=>{veil(300,1150,.88);const k=cl((NOW-.1)/.8);tx(a,110,440,118,eo(k),{f:SE});tx(b,110,590,118,eo(cl((NOW-.35)/.8)),{f:SE});rr(114,650,92*io(cl((NOW-.7)/.6)),3,1,1,GD);tx(sub,110,722,38,eo(cl((NOW-.8)/.6)),{c:GD,w:400})};
const summ=(rows,nx,t0)=>{rows.forEach((r,i)=>{const k=A(r[2],.6),y=330+i*178;rr(110,y-74,1700,148,18,k,PA);tx(String(i+1),176,y+26,72,k,{f:SE,c:GD,w:400,al:'center'});tx(r[0],260,y-4,46,k,{w:600});tx(r[1],260,y+46,33,k,{c:'#b9b1a1',w:400})});if(nx)tx(nx,1810,870,38,A(t0),{al:'right',c:GD,f:SE})};
const axes=(x,y,w,h,k=1)=>li([[x,y-h],[x,y],[x+w,y]],k,'rgba(246,239,225,.4)',2.5);
