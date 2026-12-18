# count-cocycle contraction probe — parallel-measurable pieces
# mode A: extended exponent track; mode B: propagation delays; mode C: depth distribution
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
    for ev in range(120000):
        xx=ALPHA*th;xx=(xx+RHO)%1.0;th=xx/ALPHA
        g=gap_of(th)
        Cc,Mcc=event_step(Cc,Mcc,th,g,K)
        sc=Cc[0] if Cc[0]!=0 else 1.0
        Cc=Cc/sc;Mcc=Mcc/sc
    return Cc,Mcc,th
mode=sys.argv[1] if len(sys.argv)>1 else 'A'
print(f'mode {mode}: converging...',flush=True)
Cc,Mcc,th=converge()
state_c=Cc.copy();state_m=Mcc.copy()
thx=th
orbit=[]
for i in range(420):
    xx=ALPHA*thx;xx=(xx+RHO)%1.0;thx=xx/ALPHA
    orbit.append((thx,gap_of(thx)))
def run(injC=None,eps=1e-4):
    Cc=state_c.copy();Mcc=state_m.copy()
    cprof=[]
    for i,(thh,g) in enumerate(orbit):
        Cc,Mcc=event_step(Cc,Mcc,thh,g,K)
        if injC is not None and i==0:
            Cc=Cc.copy()
            for j,v in injC: Cc[j]+=eps*v
        sc=Cc[0] if Cc[0]!=0 else 1.0
        Cc=Cc/sc;Mcc=Mcc/sc
        cprof.append((Cc[:40]/Cc[0]).copy())
    return np.array(cprof)
if mode=='A':
    ref=run(None)
    pt=run([(1,1.0)])
    dd=np.abs(pt-ref)/1e-4
    print('extended exponent track — count-ratio defect at depths 1,2,5:')
    print('age   exponent(d1)   exponent(d2)   exponent(d5)')
    for k in [4,8,16,32,64,128,256]:
        row=[]
        for dep in [1,2,5]:
            if dd[k,dep]>0 and dd[2*k,dep]>0:
                le=-np.log(dd[2*k,dep]/dd[k,dep])/np.log(2)
                row.append(f'{le:+.3f}')
            else: row.append('nan')
        print(f'{k:4d}  {row[0]:>8s}  {row[1]:>8s}  {row[2]:>8s}')
    np.savez('data/count-contraction-extended.npz',dd=dd)
elif mode=='B':
    ref=run(None)
    print('propagation delays: boundary(depth-0/1) response time by injection depth:')
    print('injdepth   first-response-age   peak-response-age   peak-amplitude')
    for j in [1,2,3,4,5,6,8,10,12,16]:
        pt=run([(j,1.0)])
        dd=np.abs(pt-ref)[:,1]  # response measured at depth 1
        nz=np.where(dd>1e-8)[0]
        first=nz[0] if len(nz) else -1
        peak=int(np.argmax(dd)) if len(nz) else -1
        print(f'{j:6d}     {first:4d}               {peak:4d}              {dd[peak]:.2e}')
elif mode=='C':
    print('invariant count-profile depth structure (stationary distribution):')
    print('count ratios C[k]/C[0] mean along orbit:')
    # sample along orbit
    Cc=state_c.copy();Mcc=state_m.copy()
    acc=np.zeros(40);cnt=0
    for thh,g in orbit[:200]:
        Cc,Mcc=event_step(Cc,Mcc,thh,g,K)
        sc=Cc[0]
        Cc=Cc/sc;Mcc=Mcc/sc
        acc+=Cc[:40]/Cc[0];cnt+=1
    acc/=cnt
    print('depth   mean ratio    ratio-to-pow2   ratio-to-pow3   log-log exponent vs depth')
    for k in range(1,20):
        if acc[k]>0:
            print(f'{k:4d}  {acc[k]:.4e}    {acc[k]*2**k:.3f}         {acc[k]*3**k:.3f}         k^2*ratio {k*k*acc[k]:.3f}')
