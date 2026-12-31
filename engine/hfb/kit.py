# B 디자인 장면 도우미. 좌표는 1080x1920 전체 기준, 장면은 x 50~890 · y 200~950, 가운데 x=470
import math
_n=[0]
def dies(r,s):  # 원판 위 칩 칸: (x,y,온전한가)
    o=[]
    k=int(r/s)+2
    for i in range(-k,k):
        for j in range(-k,k):
            n=sum(math.hypot(a*s,b*s)<=r*.965 for a in(i,i+1) for b in(j,j+1));near=math.hypot(max(0,i*s,-(i+1)*s),max(0,j*s,-(j+1)*s))
            if near<r-8:o.append((i*s,j*s,n==4))
    return sorted(o,key=lambda d:d[0]+d[1])
def waf(x,y,r,s=0,cls=''):  # 무지갯빛 웨이퍼. s=칩 칸 크기(0이면 빈 판). 칸은 rect.ok / rect.bad
    _n[0]+=1;k=f'k{_n[0]}';d=''
    if s:d=f'<svg class="fx dies" viewBox="{-r} {-r} {2*r} {2*r}"><defs><clipPath id="{k}"><circle r="{r-7}"/></clipPath></defs><g clip-path="url(#{k})">'+''.join(f'<rect class="{"ok" if ok else "bad"}" x="{a+2:.1f}" y="{b+2:.1f}" width="{s-4}" height="{s-4}" rx="4"/>' for a,b,ok in dies(r,s))+'</g></svg>'
    return f'<div class="waf {cls}" style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px"><div class="iris fx"></div>{d}<div class="gloss fx"></div></div>'
pill=lambda t,x,y,cls='',c='teal':f'<div class="pw" style="left:{x-400}px;top:{y-42}px"><div class="pill {c} {cls}">{t}</div></div>'  # c: teal red white gold
big=lambda t,x,y,z,cls='',c='gold':f'<div class="pw fx" style="left:{x-450}px;width:900px;top:{y-z*.6}px"><div class="big {c} {cls}" style="font-size:{z}px">{t}</div></div>'  # c: gold white
ttl=lambda t,cls='',z=70,y=212:f'<div class="ttl {cls}" style="top:{y}px;font-size:{z}px">{t}</div>'  # 장면 제목. <em>강조</em>
note=lambda t,cls='nt':f'<div class="note {cls}">{t}</div>'  # 자료 출처·이해를 돕는 그림
tile=lambda x,y,s,cls='':f'<div class="tile {cls}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"><i></i></div>'  # 금색 칩
board=lambda x,y,s,cls='',inner='':f'<div class="board {cls}" style="left:{x-s//2}px;top:{y-s//2}px;width:{s}px;height:{s}px"><div class="iris fx"></div><div class="gloss fx"></div>{inner}</div>'  # 네모 판
CHIP='<div class="chip" style="left:140px;top:705px"><i class="fx"></i><b>CHIP</b></div>'
POT=lambda y:f'<div class="pot" style="top:{y}px"><div class="cav fx"><div class="melt"></div></div></div>'  # 도가니
side=lambda t,y=212,z=92,cls='sd',c='gold':f'<div class="side {c} {cls}" style="top:{y}px;font-size:{z}px">{t}</div>'  # 블렌더 장면의 왼쪽 제목(가운데 물체를 가리지 않게 폭 400 안쪽)
