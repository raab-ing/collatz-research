# decisive mechanism experiment: defect decay in true vs synthetic gap sequences
# if algebraic only in quasiperiodic -> environment fluctuations are the mechanism
import numpy as np, time, sys
from event_cocycle import event_step, gap_of, ALPHA
RHO=2-ALPHA
K=300
maxlane=60
def converge():
    C=np.zeros(maxlane);Mre=np.zeros(maxlane);Mim=np.zeros(maxlane)
    C[0]=1.0;Mre[0]=1.0
    warr=np.arange(maxlane)
    profs=[]
    for n in range(1,5):
        mn=int(n/ALPHA)+1
        nC=np.zeros_like(C);nMre=np.zeros_like(Mre);nMim=np.zeros_like(Mim)
        nC[mn:]+=C[mn:];nMre[mn:]+=Mre[mn:];nMim[mn:]+=Mim[mn:]
        act=(C!=0);ws=warr[act];sel=(ws+1>=mn)&(ws+1<maxlane);ws=ws[sel]
        if len(ws):
            ex=(n-1)-ALPHA*ws
            incr=np.exp2(np.clip(ex,-1000,1000))
            angle=-2*np.pi*incr/27.0
            ca=np.cos(angle);sa=np.sin(angle)
            fr=Mre[ws];fi=Mim[ws]
            np.add.at(nC,ws+1,C[ws])
            np.add.at(nMre,ws+1,fr*ca-fi*sa)
            np.add.at(nMim,ws+1,fr*sa+fi*ca)
        C,Mre,Mim=nC,nMre,nMim
        if mn-(int((n-1)/ALPHA)+1)==1:
            carr=np.array([C[mn+k] if mn+k<maxlane else 0.0 for k in range(K+1)])
            marr=np.array([complex(Mre[mn+k],Mim[mn+k]) if mn+k<maxlane else 0j for k in range(K+1)])
            profs.append((n,(n/ALPHA)%1.0,carr,marr))
    n0,th0,c0,m0=profs[0]
    Cc,Mcc=c0.copy(),m0.copy()
    th=th0
    for ev in range(100000):
        xx=ALPHA*th;xx=(xx+RHO)%1.0;th=xx/ALPHA
        g=gap_of(th)
        Cc,Mcc=event_step(Cc,Mcc,th,g,K)
        sc=Cc[0] if Cc[0]!=0 else 1.0
        Cc=Cc/sc;Mcc=Mcc/sc
    return Cc,Mcc,th
variant=sys.argv[1] if len(sys.argv)>1 else 'true'
t0=time.time()
Cc,Mcc,th=converge()
print(f'[{variant}] converged {time.time()-t0:.0f}s',flush=True)
state_c=Cc.copy();state_m=Mcc.copy()
T=250
# build gap sequences: true (from theta orbit) or synthetic — same frequencies
thx=th
true_th=[]
for i in range(T):
    xx=ALPHA*thx;xx=(xx+RHO)%1.0;thx=xx/ALPHA
    true_th.append((thx,gap_of(thx)))
rng=np.random.RandomState(42)
if variant=='true':
    orbit=true_th
elif variant=='random':
    # iid gaps same frequency, same thetas (angles don't matter for count)
    orbit=[(thh,1 if rng.rand()<0.41504 else 2) for thh,g in true_th]
elif variant=='random2':
    orbit=[(thh,1 if rng.rand()<0.41504 else 2) for thh,g in true_th]
    rng=np.random.RandomState(137)
    orbit=[(thh,1 if rng.rand()<0.41504 else 2) for thh,g in true_th]
elif variant=='periodic':
    # periodic repetition of the first 17 events (one CF-block-ish)
    base=[g for thh,g in true_th[:17]]
    orbit=[(thh,base[i%17]) for i,(thh,g) in enumerate(true_th)]
elif variant=='allgap2':
    orbit=[(thh,2) for thh,g in true_th]
elif variant=='allgap1':
    orbit=[(thh,1) for thh,g in true_th]
else:
    raise SystemExit('unknown variant')
def run(inj=False,eps=1e-4):
    Cc=state_c.copy();Mcc=state_m.copy()
    out=[]
    for i,(thh,g) in enumerate(orbit):
        Cc,Mcc=event_step(Cc,Mcc,thh,g,K)
        if inj and i==0:
            Cc=Cc.copy();Cc[1]+=eps
        sc=Cc[0] if Cc[0]!=0 else 1.0
        Cc=Cc/sc;Mcc=Mcc/sc
        out.append((Cc[:20]/Cc[0]).copy())
    return np.array(out)
ref=run(False)
pt=run(True)
dd=np.abs(pt-ref)/1e-4
d1=dd[:,1]
print(f'[{variant}] depth-1 defect decay:')
print('age    ampl       local exponent')
for k in [2,4,8,16,32,64,128,200]:
    if k<T and d1[k]>0:
        k2=min(2*k,T-1)
        le=-np.log(d1[k2]/d1[k])/np.log(k2/k) if d1[k2]>0 else float('nan')
        print(f'{k:4d}  {d1[k]:.3e}    {le:+.3f}')
np.savez(f'data/decay-{variant}.npz',d1=d1)
print(f'[{variant}] saved')
