# zorlamalı hizalama: metin belli, sesten her kelimenin başı/sonu (20 ms çözünürlük)
import json,re,sys,wave,numpy as np,torch
from transformers import Wav2Vec2ForCTC
D=open('r10/mdl').read().strip(); V=json.load(open(D+'/vocab.json')); M=Wav2Vec2ForCTC.from_pretrained(D).eval(); torch.set_num_threads(4)
blank=V.get('[PAD]',V.get('<pad>')); sep=V['|']
w=wave.open('kon16.wav');X=np.frombuffer(w.readframes(-1),np.int16)/32768.
spec=json.load(open('r11/spec0.json')); t=0;segs=[]
import math
for s in spec['segments']: d=math.ceil(round((s['out']-s['in'])*30,3))/30;segs.append((s,t,t+d));t+=d
def norm(q): 
    q=q.replace('4','dört').replace('I','ı').replace('İ','i').lower().replace('â','a'); return [V[c] for c in q if c in V and c!='|']
lines=[]
for li,L in enumerate(spec['subs']):
    same=[g for g in segs if g[0]['clip']==L['clip']]; g=same[L.get('occ',0)]; lines.append((li,L,g))
res={}
for g in segs:
    W=[(li,k,q[0]) for li,L,h in lines if h is g for k,q in enumerate(L['words'])]
    if not W: continue
    a,b=max(0,g[1]-.0),g[2]+.05; x=X[int(a*16000):int(b*16000)].astype(np.float32); x=(x-x.mean())/(x.std()+1e-7)
    with torch.no_grad(): lp=torch.log_softmax(M(torch.tensor(x)[None]).logits[0],-1).numpy()
    T=len(lp); fd=(b-a)/T; tok=[];own=[]
    for i,(li,k,q) in enumerate(W):
        if i: tok.append(sep);own.append(-1)
        for c in norm(q): tok.append(c);own.append(i)
    # CTC viterbi
    st=[blank]; so=[-1]
    for c,o in zip(tok,own): st+=[c,blank];so+=[o,-1]
    S=len(st);dp=np.full((T,S),-1e9);bp=np.zeros((T,S),int);dp[0,0]=lp[0,st[0]];dp[0,1]=lp[0,st[1]]
    for f in range(1,T):
        for s in range(S):
            c=[(dp[f-1,s],s)]
            if s: c.append((dp[f-1,s-1],s-1))
            if s>1 and st[s]!=blank and st[s]!=st[s-2]: c.append((dp[f-1,s-2],s-2))
            m=max(c);dp[f,s]=m[0]+lp[f,st[s]];bp[f,s]=m[1]
    s=S-1 if dp[-1,-1]>dp[-1,-2] else S-2;path=[]
    for f in range(T-1,-1,-1): path.append(s);s=bp[f,s]
    path=path[::-1]
    for i,(li,k,q) in enumerate(W):
        fr=[f for f in range(T) if so[path[f]]==i]; sc=np.exp(np.mean([lp[f,st[path[f]]] for f in fr]))
        old=g[1]+spec['subs'][li]['words'][k][1]-g[0]['in']; n=a+fr[0]*fd; e=a+(fr[-1]+1)*fd
        res[f'{li},{k}']=[n,e]; print(f"{li:2d} {q:15s} eski {old:6.2f} yeni {n:6.2f}-{e:6.2f} fark {n-old:+.2f} guven {sc:.2f}")
json.dump(res,open('hiza.json','w'))
