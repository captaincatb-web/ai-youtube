# 음악과 효과음(직접 합성)을 섞는다. 사용법: python3 mix.py 편번호
import json,sys,numpy as np,soundfile as sf,pyloudnorm as pyln,pedalboard
from scipy.signal import butter,sosfilt,resample_poly
ep=sys.argv[1];V,sr0=sf.read(f'w/{ep}/voice.wav');R=48000;g=np.gcd(R,sr0);V=resample_poly(V,R//g,sr0//g);n=len(V);TL=json.load(open(f'w/{ep}/tl.json'));C=TL['cuts'];end=TL['end']
rg=np.random.default_rng(3);mu=np.zeros(n);fx=np.zeros(n);T=lambda d:np.arange(int(d*R))/R;hz=lambda m:440*2**((m-69)/12)
def put(b,t,x,a):
    i=max(0,int(t*R));x=x[:max(0,n-i)];b[i:i+len(x)]+=x*a
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def pad(ns,d):
    q=T(d);return sum(np.sin(2*np.pi*hz(m)*q+.35*np.sin(2*np.pi*.23*q+m))+.3*np.sin(2*np.pi*hz(m)*1.003*q) for m in ns)*np.minimum(1,q/2)*np.minimum(1,(d-q)/2)
def bell(m,d=1.6):
    q=T(d);f=hz(m);return (np.sin(2*np.pi*f*q)+.25*np.sin(2*np.pi*3.01*f*q)*np.exp(-q*9))*np.exp(-q*3.6)*np.minimum(1,q*300)
def pl(m):
    q=T(1.8);f=hz(m);return sum(np.sin(2*np.pi*f*k*q)*np.exp(-q*(2.4+2*k))/k**1.6 for k in(1,2,3))*np.minimum(1,q*200)
tr=[0,-3,2,-1,1,-4][int(ep)%6];CH=[[45,57,60,64,71],[41,53,60,64,69],[48,55,60,64,67],[43,55,59,62,69]]
D=8.0;k=0
while k*D<end:
    c=[m+tr for m in CH[k%4]];put(mu,k*D-.6,pad(c[1:4],D+2),.03);put(mu,k*D-.6,pad([c[0]-0],D+2),.045)
    for j,o in enumerate([0,1.5,3,4.5,6]):put(mu,k*D+o,pl(c[1+(j*2+k)%4]+12),.045)
    k+=1
for i,s in enumerate(TL['sl'][1:]):
    t=C[s]['s']-.55;q=T(.9);put(fx,t,bp(rg.standard_normal(len(q)),300,3200)*np.sin(np.pi*q/.9)**2,.09);put(fx,t+.55,bell(76+tr),.05)
import re
for c in C:
    for w,t in c['w']:
        if re.search(r'\d',w):put(fx,t-.08,bell(88+tr,.7),.018)
bg=mu+fx;env=np.sqrt(sosfilt(butter(1,5,fs=R,output='sos'),V**2).clip(0));env/=env.max();bg*=1-.45*np.minimum(1,env*5)
bg*=np.minimum(1,np.arange(n)/R/.8)*np.minimum(1,(n-np.arange(n))/R/1.6)
V=V*10**((-16-pyln.Meter(R).integrated_loudness(V))/20)
x=V+bg;B=pedalboard.Pedalboard([pedalboard.Compressor(-22,2,8,120)]);x=B(x.astype(np.float32),R)
for _ in range(4):
    x=x*10**((-14.5-pyln.Meter(R).integrated_loudness(x))/20);x=np.tanh(np.clip(x,-3,3)*.0+x) if 0 else x
    x=pedalboard.Pedalboard([pedalboard.Limiter(-2.6,80)])(x.astype(np.float32),R) if 0 else x*np.minimum(1,.74/np.maximum(.74,np.maximum.reduce([np.roll(np.abs(x),s) for s in range(-96,97,12)])))
sf.write(f'w/{ep}/mix.wav',x,R,subtype='PCM_16');w=R//2;sp=np.abs(V)>.02
r=[10*np.log10((V[i:i+w]**2).mean()/(bg[i:i+w]**2).mean()) for i in range(0,n-w,w) if sp[i:i+w].mean()>.4]
print(ep,round(pyln.Meter(R).integrated_loudness(x),1),'peak',round(20*np.log10(abs(x).max()),1),'min V/B',round(min(r),1),'med',round(np.median(r),1))
