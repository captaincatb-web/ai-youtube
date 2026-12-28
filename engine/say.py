# 음성: 1번 목소리(기본 6번+8번 혼합). 사용법: python3 say.py 후보수 편번호 [문장번호,..]  (번호 생략 = 바뀐 문장만)
import sys,os,json,numpy as np,soundfile as sf,parselmouth,sherpa_onnx,pyloudnorm as pyln
from scipy.signal import resample_poly
from parselmouth.praat import call
from pedalboard import Pedalboard,HighpassFilter,LowShelfFilter,PeakFilter,Compressor
from ko import *
B=os.environ.get('SHORTS_MODELS',os.path.expanduser('~/.shorts-models'))+'/';T=B+"tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/";A=B+"asr/sherpa-onnx-zipformer-korean-2024-06-24/"
VB=B+'voice1.bin'
if not os.path.exists(VB):
    raw=open(T+'voice.bin','rb').read();D=np.frombuffer(raw[48:],np.float32);A1=D[:128000].reshape(10,50,256);A2=D[128000:].reshape(10,8,16)
    a=(A1[6]+A1[8])*.5;b=(A2[6]+A2[8])*.5;r=(np.linalg.norm(A1[6])+np.linalg.norm(A1[8]))/2/np.linalg.norm(a);a=a*(1+.6*(r-1))
    open(VB,'wb').write(raw[:48]+np.repeat(a[None],10,0).astype(np.float32).tobytes()+np.repeat(b[None],10,0).astype(np.float32).tobytes())
m=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=T+"duration_predictor.int8.onnx",text_encoder=T+"text_encoder.int8.onnx",vector_estimator=T+"vector_estimator.int8.onnx",vocoder=T+"vocoder.int8.onnx",tts_json=T+"tts.json",unicode_indexer=T+"unicode_indexer.bin",voice_style=VB)
tts=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=m,num_threads=2,provider="cpu")))
asr=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=A+"encoder-epoch-99-avg-1.int8.onnx",decoder=A+"decoder-epoch-99-avg-1.int8.onnx",joiner=A+"joiner-epoch-99-avg-1.int8.onnx",tokens=A+"tokens.txt",num_threads=2,sample_rate=16000,feature_dim=80,decoding_method="greedy_search",modeling_unit="bpe",bpe_vocab=A+"bpe.model")
def hear(y,sr):
    g=np.gcd(sr,16000);s=asr.create_stream();s.accept_waveform(16000,resample_poly(y,16000//g,sr//g).astype(np.float32));asr.decode_stream(s);r=s.result;return r.text,list(r.tokens),list(r.timestamps)
def ana(y,sr):
    s=parselmouth.Sound(y.astype(float),sr);pt=s.to_pitch(pitch_floor=65,pitch_ceiling=400);p=pt.selected_array['frequency'];p=p[p>0]
    h=s.to_harmonicity().values;h=h[h>-100].mean();pp=call(s,"To PointProcess (periodic, cc)",65,400);j=call(pp,"Get jitter (local)",0,0,.0001,.02,1.3)*100;sh=call([s,pp],"Get shimmer (local)",0,0,.0001,.02,1.3,1.6)*100
    st=12*np.log2(np.percentile(p,90)/np.percentile(p,10));return float(np.median(p)),float(st),float(h),float(j),float(sh)
def soft(y,sr):
    y=Pedalboard([HighpassFilter(68),LowShelfFilter(140,2),PeakFilter(380,-1.8,1),PeakFilter(2600,1.2,.8),PeakFilter(6800,-3.5,1.6),Compressor(-23,2.2,10,140)])(y.astype(np.float32),sr)
    y=y*10**((-16-pyln.Meter(sr,block_size=.2).integrated_loudness(y))/20);return y*min(1,.8/abs(y).max())
K=int(sys.argv[1]);n=sys.argv[2];Ls=[phon(x) for x in ep(n)['lines']];os.makedirs(f'w/{n}',exist_ok=True)
try:meta=json.load(open(f'w/{n}/meta.json'))
except Exception:meta={}
todo=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else [c for c in range(len(Ls)) if meta.get(str(c),{}).get('text')!=Ls[c]]
for c in todo:
    best=None
    for k in range(K):
        g=sherpa_onnx.GenerationConfig();g.sid=0;g.num_steps=16;g.speed=1.17;g.extra['lang']='ko';a=tts.generate(Ls[c],g);r=a.sample_rate;x=np.asarray(a.samples,np.float32)
        if len(x)<r*.3:continue
        y=soft(x,r);t,tk,ts=hear(y,r);q=ed(n_(Ls[c]),n_(t))
        try:mm=ana(y,r)
        except Exception:mm=(105,8,9,2.8,10)
        s=min(q,.97)*12+mm[2]*.12-mm[4]*.06+min(mm[1],11)*.05-.02*max(0,mm[0]-112)
        if best is None or s>best[0]:best=(s,q,y,t,tk,ts)
        if k>=2 and best[1]>.965:break
    s,q,y,t,tk,ts=best;ix=np.where(abs(y)>.015)[0];s0=max(0,ix[0]-int(.04*r));y=y[s0:ix[-1]+int(.14*r)]
    sf.write(f'w/{n}/c{c}.wav',y,r);meta[str(c)]=dict(text=Ls[c],q=round(q,2),asr=t,dur=len(y)/r,off=s0/r,tk=tk,ts=ts);print(c,round(q,2),round(len(y)/r,2),t if q<.95 else '',flush=True)
    json.dump(meta,open(f'w/{n}/meta.json','w'),ensure_ascii=False)
print('SAY DONE')
