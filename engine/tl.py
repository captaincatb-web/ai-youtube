# 음성 파일로 시간표를 만든다. 사용법: python3 tl.py 편번호
import json,re,difflib,sys,numpy as np,soundfile as sf
from ko import *
ep_=ep
def srt(t):h=int(t//3600);return f"{h:02}:{int(t//60)%60:02}:{int(t%60):02},{int(t*1000)%1000:03}"
for ep in map(int,sys.argv[1:]):
    E=ep_(ep);SLe=E['sl'];M=json.load(open(f'w/{ep}/meta.json'));t=.35;cuts=[]
    for c,L in enumerate(E['lines']):
        m=M[str(c)];ref=n_(phon(L));hy='';ht=[]
        assert m['text']==phon(L),c
        for k,s in zip(m['tk'],m['ts']):
            for ch in n_(k):hy+=ch;ht.append(max(0,s-m['off']))
        T=[None]*len(ref)
        for a,b,n in difflib.SequenceMatcher(None,ref,hy,autojunk=False).get_matching_blocks():
            for i in range(n):T[a+i]=ht[b+i]
        xs=[i for i,v in enumerate(T) if v is not None];T=np.interp(range(len(ref)+1),[-.01]+xs+[len(ref)],[0]+[T[i] for i in xs]+[m['dur']-.1]);T=np.maximum.accumulate(T)
        # display word -> phoneme index
        D='';ix=[];p=0
        for d,f in seg(L):
            k=len(n_(f))
            if d==f:
                for ch in d:D+=ch;ix.append(p);p+=len(n_(ch)) if re.match('[가-힣]',ch) else 0
            else:
                for j,ch in enumerate(d):D+=ch;ix.append(p+int(k*j/len(d)))
                p+=k
        w=[[x.group(),round(t+float(T[min(ix[x.start()],len(ref))]),3)] for x in re.finditer(r'\S+',D)]
        cuts.append(dict(s=round(t,3),e=round(t+m['dur'],3),w=w,q=m['q']))
        t+=m['dur']+(.6 if c+1 in SLe else .42)
    end=round(cuts[-1]['e']+1.4,2);json.dump(dict(ep=ep,cuts=cuts,sl=SLe,end=end),open(f'w/{ep}/tl.json','w'),ensure_ascii=False)
    sr=sf.info(f'w/{ep}/c0.wav').samplerate;V=np.zeros(int(end*sr)+sr)
    for c in range(len(M)):
        x,_=sf.read(f'w/{ep}/c{c}.wav');i=int(cuts[c]['s']*sr);V[i:i+len(x)]+=x
    sf.write(f'w/{ep}/voice.wav',V[:int(end*sr)],sr)
    open(f'w/{ep}/cap.srt','w').write('\n'.join(f"{i+1}\n{srt(c['s'])} --> {srt(min(c['e']+.3,cuts[i+1]['s']-.05) if i+1<len(cuts) else c['e']+.5)}\n{disp(E['lines'][i])}\n" for i,c in enumerate(cuts)))
    print(ep,end,[(i,c['q']) for i,c in enumerate(cuts) if c['q']<.92])
