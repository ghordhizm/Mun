# ses ham kayıttan TEK PARÇA kurulur: her kesimde gerçek çapraz geçiş, hiç sessiz boşluk yok; outro son klibin sesinin kesintisiz devamı
import json,math,subprocess,wave,numpy as np
sr=48000; sp=json.load(open('r13/spec0.json')); S=sp['segments']
AF='highpass=f=110,equalizer=f=280:t=q:w=1:g=-2.5,equalizer=f=3000:t=q:w=0.9:g=4'
src={}
def rd(c):
    if c not in src: src[c]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"raw/{'5534' if c=='5534c' else c}.MP4",'-af',AF,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
    return src[c]
LE=.1
def foto(a,b,c,d,j=.06):   # iki parça ham ses, gerçek çapraz geçiş + başta/sonda ham devam payı
    x=rd('5517');J=int(j*sr/2);A=x[int((a-LE)*sr):int(b*sr)+J].copy();C=x[int(c*sr)-J:int((d+.15)*sr)].copy();q=np.linspace(0,np.pi/2,2*J)
    A[-2*J:]*=np.cos(q);C[:2*J]*=np.sin(q);o=np.zeros(len(A)+len(C)-2*J);o[:len(A)]+=A;o[len(A)-2*J:]+=C;return o
src['foto']=foto(60.47,62.92,64.72,66.95);src['foto2']=foto(93.95,98.4,99.0,100.18)
def lvl(x):
    n=sr//20; r=np.array([x[i:i+n].std() for i in range(0,len(x)-n,n)]); r.sort(); return 20*np.log10(np.sqrt((r[int(.6*len(r)):]**2).mean())+1e-9)
N=[math.ceil(round((s['out']-s['in'])*30,3)) for s in S]; off=np.cumsum([0]+N)/30; B=off[-1]; T=B+2.4
out=np.zeros(int(T*sr)+sr); cf=[0]+[.12 if S[k].get('xin') else .02 for k in range(1,len(S))]
for k,s in enumerate(S):
    x=rd(s['clip'])*s.get('vol',1); a=int((s['in']+(LE if s['clip'].startswith('foto') else 0))*sr); L=int(round(off[k+1]*sr))-int(round(off[k]*sr))
    g=-18-lvl(x[a:a+int((s['out']-s['in'])*sr)]); g=min(g,3) if k==2 else min(g,14)
    h0=int(cf[k]*sr/2); last=k==len(S)-1; h1=0 if last else int(cf[k+1]*sr/2)
    if last: L=len(x)-a-int(.02*sr)           # sona kadar ham ses
    i0=max(0,a-h0); y=x[i0:a+L+h1].copy(); y=np.pad(y,(h0-(a-i0),max(0,L+h1-(len(y)-(a-i0)))))*10**(g/20)
    if h0: y[:2*h0]*=np.sin(np.linspace(0,np.pi/2,2*h0))**2
    if last:                                   # oda sesiyle uzatıp logo altında yumuşakça bitir
        c=int(.15*sr); tone=x[int(.02*sr):int(.42*sr)]; tone=np.concatenate([tone,tone[::-1],tone])
        e=y[-int(.25*sr):].std()/10**(0); tone=tone*(e/tone.std()); q=np.linspace(0,1,c)
        z=np.concatenate([y[:-c],y[-c:]*np.cos(q*np.pi/2)+tone[:c]*np.sin(q*np.pi/2),tone[c:]])
        st=int((B-off[k]+.03)*sr)+h0; f=np.ones(len(z)); m=int(1.15*sr); f[st:st+m]=(np.cos(np.linspace(0,np.pi/2,m))**2)[:len(f)-st]; f[st+m:]=0; y=z*f
    elif h1: y[-2*h1:]*=np.cos(np.linspace(0,np.pi/2,2*h1))**2
    p=int(round(off[k]*sr))-h0; b=max(0,-p); out[p+b:p+len(y)]+=y[b:]
    print(k,s['clip'],'%.1f dB'%g,end=' | ')
out=out[:int(T*sr)]; out[:240]*=np.linspace(0,1,240)
w=wave.open('son_konusma.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(out*.7,-1,1)*32767).astype(np.int16).tobytes());w.close();print('sure',T,'B',B)
