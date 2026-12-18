# exponent vs mixture frequency: the deformation-family target surface
# periodic blocks with exact controlled gap-1 frequencies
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
# frequency p as fraction a/b — build evenly-spaced periodic block
def block(a,b):
    # distribute a gap-1s evenly among b positions
    out=[]
    for i in range(b):
        if int((i+1)*a/b)-int(i*a/b)==1: out.append(1)
        else: out.append(2)
    return out
spec=sys.argv[1] if len(sys.argv)>1 else '2-5'
a,b=int(spec.split('-')[0]),int(spec.split('-')[1])
p=a/b
t0=time.time()
Cc,Mcc,th=converge()
print(f'[{spec}] conv {time.time()-t0:.0f}s',flush=True)
state_c=Cc.copy();state_m=Mcc.copy()
T=250
thx=th
ths=[]
for i in range(T):
    xx=ALPHA*thx;xx=(xx+RHO)%1.0;thx=xx/ALPHA
    ths.append(thx)
bl=block(a,b)
orbit=[(ths[i],bl[i%b]) for i in range(T)]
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
d1=np.abs(pt-ref)[:,1]/1e-4
print(f'[{spec}] p={p:.3f}: exponent track:')
ex=[]
for k in [16,32,64,128,200]:
    if k<T and d1[k]>0:
        k2=min(2*k,T-1)
        le=-np.log(d1[k2]/d1[k])/np.log(k2/k) if d1[k2]>0 else float('nan')
        ex.append((k,le))
        print(f'  age {k:4d}: ampl {d1[k]:.3e} exponent {le:+.3f}')
np.savez(f'data/expscan-{spec}.npz',d1=d1)
print(f'[{spec}] asymptotic-ish exponent (age128): {ex[-2][1] if len(ex)>1 else float("nan"):+.3f}')
