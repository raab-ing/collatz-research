# renewal validation: full propagation kernel H[j,t] + universality/factorization tests
import numpy as np, time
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
t0=time.time()
Cc,Mcc,th=converge()
print(f'converged {time.time()-t0:.0f}s',flush=True)
state_c=Cc.copy();state_m=Mcc.copy()
T=220
thx=th
orbit=[]
for i in range(T):
    xx=ALPHA*thx;xx=(xx+RHO)%1.0;thx=xx/ALPHA
    orbit.append((thx,gap_of(thx)))
def run(injC=None,eps=1e-4):
    Cc=state_c.copy();Mcc=state_m.copy()
    out=[]
    for i,(thh,g) in enumerate(orbit):
        Cc,Mcc=event_step(Cc,Mcc,thh,g,K)
        if injC is not None and i==0:
            Cc=Cc.copy()
            for j,v in injC: Cc[j]+=eps*v
        sc=Cc[0] if Cc[0]!=0 else 1.0
        Cc=Cc/sc;Mcc=Mcc/sc
        out.append((Cc[:30]/Cc[0]).copy())
    return np.array(out)
ref=run(None)
# measure kernel: H[j,t] = response at depth 1 (canonical) — also record depth 2,3
NJ=15
H1=np.zeros((NJ,T));H2=np.zeros((NJ,T));H3=np.zeros((NJ,T))
for j in range(NJ):
    pt=run([(j,1.0)])
    dd=(pt-ref)/1e-4
    H1[j]=np.abs(dd[:,1]);H2[j]=np.abs(dd[:,2]);H3[j]=np.abs(dd[:,3])
    print(f'  depth {j} kernel measured ({time.time()-t0:.0f}s)',flush=True)
np.savez('data/renewal-kernel.npz',H1=H1,H2=H2,H3=H3)
print()
print('TEST 1 — universality of asymptotic exponent (depth-1 observable):')
print('injdepth  exponent(32-64)  exponent(64-128)')
for j in range(1,NJ):
    def ex(a,b):
        if H1[j,a]>0 and H1[j,b]>0:
            return -np.log(H1[j,b]/H1[j,a])/np.log(b/a)
        return float('nan')
    print(f'{j:6d}    {ex(32,64):+.3f}         {ex(64,128):+.3f}')
print()
print('TEST 2 — factorization H[j,t] ~ A(j)B(t): correlation of normalized shapes')
print('take t-slices at t=64..128, normalize each row by its age-64 value, compare across j:')
Bref=H1[1,64:128]
for j in [1,2,3,5,8,12]:
    Bj=H1[j,64:128]
    if Bj.max()>0 and Bref.max()>0:
        # rescale to match at start
        Bj=Bj/Bj[0];Br=Bref/Bref[0]
        dev=np.abs(Bj-Br).max()/Br.mean()
        print(f'  depth {j}: shape deviation from depth-1 reference {dev:.3f}')
print()
print('TEST 3 — asymptotic amplitude ratios A(j)/A(1) stabilization:')
for j in [2,3,5,8,12]:
    r=H1[j,64:128]/H1[1,64:128]
    print(f'  depth {j}: ratio mean {r.mean():.3f} std/mean {r.std()/r.mean():.3f}')
print('saved data/renewal-kernel.npz')
