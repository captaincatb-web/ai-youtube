import json,numpy as np,soundfile as sf
from pedalboard import Pedalboard,PitchShift
from scipy.signal import butter,sosfilt
p='w/99123101/';R=44100;rg=np.random.default_rng(5)
ps=lambda y,k:Pedalboard([PitchShift(k)])(y.astype(np.float32),R)[:len(y)]
def nz(d,a,b,env):
    q=np.linspace(0,1,int(d*R));return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),rg.standard_normal(len(q)))*env(q)
def fade(y,n=500):
    y=y.copy();n=min(n,len(y)//3);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);return y
y,_=sf.read('w/99123199/c0.wav');z,_=sf.read('w/99123199/c5.wav')
e=fade(z[int(.03*R):int(.30*R)],1500);chwi=fade(y[int(.17*R):int(.46*R)],300)
sil=lambda d:np.zeros(int(d*R))
gasp=lambda:nz(.28,500,3500,lambda q:.10*q**2*(1-q)**.3)
burst=nz(.42,900,9000,lambda q:.55*np.minimum(1,q*40)*np.exp(-q*6))
c=ps(chwi,3)*1.5;n=max(len(c),len(burst));last=np.zeros(n+int(.03*R));last[:len(c)]+=c;last[int(.03*R):int(.03*R)+len(burst)]+=burst
parts=[ps(e,3)*.8,gasp(),sil(.1),ps(e,6)*.95,gasp()*1.5,sil(.3),ps(fade(y[int(.03*R):int(.17*R)],300),6)*1.2,last,sil(2.1)]
t=np.cumsum([0]+[len(x) for x in parts])/R
sn=np.concatenate(parts);sn=np.tanh(sn*1.1)*.8
M=json.load(open(p+'meta.json'))
sf.write(p+'c4.wav',sn,R);M['4'].update(dur=len(sn)/R,off=0,tk=['에','에','에','취'],ts=[float(t[0])+.02,float(t[3]),float(t[6]),float(t[7])])
for i,k in enumerate([-1.5,-1.5,5,-1,None,-1,-1.5,-1.5]):
    if k is None:continue
    x,r=sf.read(p+f'c{i}.wav');x=ps(x,k)
    if i==7:x=np.concatenate([x,sil(1.7)])
    sf.write(p+f'c{i}.wav',x,r);M[str(i)]['dur']=len(x)/r
json.dump(M,open(p+'meta.json','w'),ensure_ascii=False)
json.dump(dict(chwi=float(t[7]),end7=M['7']['dur']-1.7),open(p+'mark.json','w'));print(t)
