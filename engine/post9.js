const CZ=57;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c},B1=mk(270,480),b1=B1.getContext('2d'),B2=mk(135,240),b2=B2.getContext('2d'),BG=mk(W,H);
{const q=BG.getContext('2d'),g=q.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0c0e13');g.addColorStop(.6,'#101217');g.addColorStop(1,'#090a0d');q.fillStyle=g;q.fillRect(0,0,W,H);const r=q.createRadialGradient(850,260,0,850,260,1100);r.addColorStop(0,'rgba(150,118,66,.2)');r.addColorStop(1,'rgba(150,118,66,0)');q.fillStyle=r;q.fillRect(0,0,W,H);const d=q.getImageData(0,0,W,H);for(let i=0;i<d.data.length;i+=4){const n=(rnd(i*.37)-.5)*5;d.data[i]+=n;d.data[i+1]+=n;d.data[i+2]+=n}q.putImageData(d,0,0)}
const CW=cuts.map(c=>{const ws=c.w.map(x=>x[0]),f=ws.join(' '),z=CZ;if(mw(f,z,{w:600})<850)return[f];let best=null;if(mw(f,z,{w:600})>1560){let b3=null;for(let i=1;i<ws.length-1;i++)for(let j=i+1;j<ws.length;j++){const q=[ws.slice(0,i),ws.slice(i,j),ws.slice(j)].map(x=>x.join(' ')),m=Math.max(...q.map(x=>mw(x,z,{w:600})))-q.slice(0,2).filter(x=>/[,.?]$/.test(x)).length*110+q.slice(0,2).filter(x=>/ .$/.test(x)).length*160;if(!b3||m<b3[0])b3=[m,...q]}return b3.slice(1)}for(let i=1;i<ws.length;i++){const a=ws.slice(0,i).join(' '),b=ws.slice(i).join(' '),d=Math.abs(mw(a,z,{w:600})-mw(b,z,{w:600}))-(/[,.?]$/.test(a)?500:0)+(Math.max(mw(a,z,{w:600}),mw(b,z,{w:600}))>940?2000:0);if(!best||d<best[0])best=[d,a,b]}return best.slice(1)});
const SB=TL.sl,NS=SB.length,FL_=EP.p||[];
function FR(t){NOW=t;let s=0;while(s<NS-1&&t>=cuts[SB[s+1]].s-.45)s++;const q=EP.s[s],s0=s?cuts[SB[s]].s-.45:0,s1=s<NS-1?cuts[SB[s+1]].s-.45:TL.end;
 G.globalAlpha=1;G.globalCompositeOperation='source-over';G.filter='none';
 if(q.d3){pn=0;PT.material.size=.07;fl.visible=true;OX=0;OY=200;M0();hide(FL_);q.d3(t,(t-s0)/(s1-s0));pg.setDrawRange(0,pn);pg.attributes.position.needsUpdate=pg.attributes.color.needsUpdate=true;R.toneMappingExposure=EX;R.render(SC,cam);G.fillStyle='#08090d';G.fillRect(0,0,W,H);G.drawImage(R.domElement,0,-150,W,H);
  b1.clearRect(0,0,270,480);b1.filter='brightness(.75) contrast(2.4) blur(2px)';b1.drawImage(out,0,0,270,480);b2.clearRect(0,0,135,240);b2.filter='blur(7px)';b2.drawImage(B1,0,0,135,240);G.globalCompositeOperation='lighter';G.globalAlpha=.16;G.drawImage(B1,0,0,W,H);G.globalAlpha=.24;G.drawImage(B2,0,0,W,H);G.globalAlpha=1;G.globalCompositeOperation='source-over'}
 else G.drawImage(BG,0,0);
 let g=G.createLinearGradient(0,975,0,H);g.addColorStop(0,'rgba(8,10,14,0)');g.addColorStop(.16,'rgba(8,10,14,.8)');g.addColorStop(1,'rgba(8,10,14,.96)');G.fillStyle=g;G.fillRect(0,975,W,H-975);
 if(q.h&&q.d3){g=G.createLinearGradient(0,0,0,520);g.addColorStop(0,'rgba(8,10,14,.85)');g.addColorStop(1,'rgba(8,10,14,0)');G.fillStyle=g;G.fillRect(0,0,W,520)}
 G.save();G.translate(10,34);G.scale(.88,.88);q.d2&&q.d2(t);
 if(q.h){const k=eo(cl((t-s0-.1)/.5));q.h.split('|').forEach((x,i)=>tx(x,80,262+i*82,66,k,{f:SE}));rr(83,(q.h.includes('|')?344:262)+30,70*io(cl((t-s0-.35)/.5)),3,1,1,GD)}
 tx(EP.n,80,160,32,1,{c:GD,w:500,ls:0});
 G.restore();rr(0,H-5,W*t/TL.end,5,0,1,GD);
 let c=-1;for(let i=0;i<cuts.length;i++)if(t>=cuts[i].s-.12)c=i;
 if(c>=0&&t<cuts[c].e+.5){const l=CW[c],cz=Math.min(CZ,CZ*855/Math.max(...l.map(x=>mw(x,CZ,{w:600})))),k=eo(cl((t-cuts[c].s+.12)/.2));l.forEach((x,i)=>tx(x,490,1066+i*73,cz,k,{al:'center',w:600}))}
 const f=1-cl((t-s0)/.3);if(s&&f>0){G.globalAlpha=f*.8;G.fillStyle='#08090d';G.fillRect(0,0,W,H-5);G.globalAlpha=1}
 const e=cl((t-TL.end+.6)/.6);if(e>0){G.globalAlpha=e;G.fillStyle='#08090d';G.fillRect(0,0,W,H);G.globalAlpha=1}return s}
