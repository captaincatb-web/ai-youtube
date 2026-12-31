import json,numpy as np,soundfile as sf
p='w/99123101/';x,R=sf.read(p+'mix.wav');T=json.load(open(p+'tl.json'))['cuts'];K=json.load(open(p+'mark.json'))
def put(t,y):
    i=int(t*R);y=y[:len(x)-i];x[i:i+len(y)]+=y
q=lambda d:np.arange(int(d*R))/R
z=T[4]['s']+K['chwi'];s=q(1.35);f=1500-650*s/1.35
put(z+.65,.045*np.sin(2*np.pi*np.cumsum(f)/R+3*np.sin(2*np.pi*5*s))*np.minimum(1,s*10)*np.minimum(1,(1.35-s)*20))
s=q(.5);put(z+2.05,.16*np.sin(2*np.pi*1900*s)*np.exp(-s*12))
for j in range(6):
    s=q(.26);put(T[5]['s']-.25+j*.36,.085*np.sin(2*np.pi*(880 if j%2==0 else 660)*s)*np.minimum(1,s*80)*np.minimum(1,(.26-s)*40))
e=T[7]['s']+K['end7'];s=q(.7);put(e+.15,.11*np.sin(2*np.pi*np.cumsum(420-260*s/.7)/R)*np.minimum(1,s*30)*np.minimum(1,(.7-s)*8))
sf.write(p+'mix.wav',np.clip(x,-.9,.9),R,subtype='PCM_16')
