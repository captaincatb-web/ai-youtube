import re,json
seg=lambda s:[(a or c,b or c) for a,b,c in re.findall(r'\{([^|}]*)\|([^}]*)\}|([^{]+)',s)]
disp=lambda s:''.join(x[0] for x in seg(s));phon=lambda s:''.join(x[1] for x in seg(s))
ep=lambda n:json.load(open(f'ep/{n}.json'))
def sino(n):
    if n==0:return '영'
    o='';D='영일이삼사오육칠팔구'
    for u,k in((10000,'만'),(1000,'천'),(100,'백'),(10,'십')):
        q=n//u;n%=u
        if q:o+=(sino(q) if q>9 else D[q] if q>1 else '')+k
    return o+(D[n] if n else '')
def num(s):
    s=s.replace(',','');s=re.sub(r'0\.24','영점이사',s);s=re.sub(r'1/365|365분의1','삼백육십오분의일',s).replace('32개','서른두개').replace('33번','서른세번').replace('28번','스물여덟번').replace('33개','서른세개').replace('33','서른셋').replace('10시','열시').replace('4시','네시').replace('32배','서른두배').replace('%','퍼센트')
    return re.sub(r'\d+',lambda m:sino(int(m[0])),s)
n_=lambda s:re.sub('[^가-힣]','',num(s.lower().replace('hbm','에이치비엠').replace('ai','에이아이').replace('tv','티비').replace('nm','나노')))
def ed(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return 1-d[-1]/max(len(a),len(b),1)
