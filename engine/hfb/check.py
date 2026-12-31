# 사용법: python3 hfb/check.py 편번호 → 안전 영역 검사(0건이어야 함) + w/편번호/sheet.jpg(문장마다 가운데·끝)
import sys,json,pathlib,os
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
e=sys.argv[1];C=json.load(open(f'w/{e}/tl.json'))['cuts'];ts=[]
for x in C:ts+=[x['s']+.5*(x['e']-x['s']),x['e']-.1]
ERR=[]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda x:ERR.append(str(x)));g.goto(pathlib.Path(f'w/{e}/hfb/index.html').resolve().as_uri());g.wait_for_timeout(500)
    if ERR:print('화면 오류',ERR);sys.exit(1)
    bad=g.evaluate('''()=>{const tl=window.__timelines.root,T=+document.querySelector('#root').dataset.duration,o={};for(let t=0;t<T;t+=1/6){tl.seek(t);document.querySelectorAll('.clip').forEach(c=>{const s=+c.dataset.start;if(t<s||t>=s+ +c.dataset.duration)return;
     [...c.querySelectorAll('.scene *,.cap span')].filter(e=>!e.closest('.fx')&&!e.classList.contains('pw')&&!(e.matches('.ttl,.note')&&e.scrollWidth<=842)).forEach(e=>{let a=1;for(let n=e;n&&n!==c;n=n.parentElement)a*=+getComputedStyle(n).opacity;const r=e.getBoundingClientRect(),m=e.closest('.cap')?9:0;
     if(a>.05&&r.width&&r.height&&(r.left-m<48||r.right+m>892||r.top-m<116||r.bottom+m>1235))o[(c.id||'자막')+' '+(e.className||e.tagName)]=[+t.toFixed(2),Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom)]})})}return o}''')
    print('안전 영역 밖',len(bad),bad);os.makedirs(f'w/{e}/hs',exist_ok=True)
    for i,t in enumerate(ts):
        g.evaluate("t=>{document.querySelectorAll('.clip').forEach(e=>{const s=+e.dataset.start;e.style.visibility=t>=s&&t<s+ +e.dataset.duration?'visible':'hidden'});window.__timelines.root.seek(t);return Promise.all([...document.querySelectorAll('video')].map(v=>new Promise(r=>{const s=+v.dataset.start,on=t>=s&&t<s+ +v.dataset.duration;v.style.visibility=on?'visible':'hidden';if(!on)return r();v.onseeked=()=>r();setTimeout(r,3000);v.currentTime=t-s+.001})))}",t);g.wait_for_timeout(60);g.screenshot(path=f'w/{e}/hs/{i:02d}.png')
r=-(-len(ts)//6);o=Image.new('RGB',(6*336,r*592),'white')
for i in range(len(ts)):
    a=Image.open(f'w/{e}/hs/{i:02d}.png').convert('RGB');d=ImageDraw.Draw(a,'RGBA')
    for q in ((935,870,1050,1760),(40,1250,935,1900),(40,20,1050,115)):d.rectangle(q,fill=(255,0,0,50))
    o.paste(a.resize((330,587)),(i%6*336,i//6*592))
o.save(f'w/{e}/sheet.jpg',quality=88);print('SHEET',f'w/{e}/sheet.jpg');sys.exit(1 if bad else 0)
