import sys, time
from fractions import Fraction as Fr
import period4_bp_exact as E
import period4_bp_modq as M
from find_minpoly_qrho import triple_to_fq
q=1000039; rhoq=169241; N=500
# build exact Y at N=500 (reuse diag approach)
pow2=[Fr(1)]
for k in range(N+1): pow2.append(pow2[-1]/2)
rhopow=[(Fr(1),Fr(0),Fr(0))]
for k in range(N): rhopow.append(E.qmul(rhopow[-1],(Fr(0),Fr(1),Fr(0))))
Yex=[]
for ph in E.COEF_S:
    A,B,C=[E.qcs([t])[0] for t in ph]
    prof=[]
    for k in range(N):
        t1=E.qadd(E.qscale(A,pow2[k]), E.qscale(B, Fr(k)*pow2[k]))
        t2=E.qmul(C, rhopow[k])
        prof.append(E.qadd(t1,t2))
    Yex.append(prof)
STEPS=[2,2,1,1]
Dinvex=[]
for i,tk in enumerate(STEPS):
    a=Yex[i]
    if tk==2: D=E.qadd(E.qscale(a[0],Fr(2)),a[1])
    else: D=E.qadd(a[0],a[1])
    Dinvex.append(E.qinv(D))
dE=[(Fr(0),Fr(0),Fr(0))]*N; dE[1]=(Fr(1),Fr(0),Fr(0))
# mod-q
Yq=M.build_Y(q,rhoq,N)
Dinvq=[]
for i,tk in enumerate(STEPS):
    a=Yq[i]; D=(2*a[0]+a[1])%q if tk==2 else (a[0]+a[1])%q
    Dinvq.append(pow(D,q-2,q))
dq=[0]*N; dq[1]=1
def exstep(d):
    for i in range(4):
        a,b,tk=Yex[i],Yex[(i+1)%4],STEPS[i]; Di=Dinvex[i]
        s0,s1=(Fr(2),Fr(1)) if tk==2 else (Fr(1),Fr(1))
        dD=E.qadd(E.qscale(d[0],s0),E.qscale(d[1],s1))
        st=E.stencil(d,tk)
        out=[(Fr(0),Fr(0),Fr(0))]*N
        for k in range(N):
            corr=E.qmul(b[k],dD)
            out[k]=E.qmul(E.qsub(st[k],corr),Di)
        d=out
    return d
def mqstep(d):
    for i in range(4):
        a,b,tk=Yq[i],Yq[(i+1)%4],STEPS[i]; Di=Dinvq[i]
        s0,s1=(2,1) if tk==2 else (1,1)
        dD=(s0*d[0]+s1*d[1])%q
        if tk==2:
            st=[0]*N; st[0]=(2*d[0]+d[1])%q
            for k in range(1,N-1): st[k]=(2*d[k]+d[k+1]+d[k-1])%q
            st[N-1]=(2*d[N-1]+d[N-2])%q
        else:
            st=[0]*N
            for k in range(N-1): st[k]=(d[k]+d[k+1])%q
            st[N-1]=d[N-1]
        d=[((st[k]-b[k]*dD)*Di)%q for k in range(N)]
    return d
t0=time.time()
for p in range(1,201):
    dE=exstep(dE); dq=mqstep(dq)
    if p%50==0: print(f'p={p} t={time.time()-t0:.0f}s',flush=True)
# compare all k at p=200
mism=[]
for k in range(N):
    ex=triple_to_fq(dE[k],rhoq,q)
    if ex!=dq[k]: mism.append(k)
print('p=200 mismatched k count:',len(mism))
print('first mismatched k:',mism[:20])
print('last mismatched k:',mism[-10:] if mism else [])
# check d[1]
print('d[1] exact_modq=',triple_to_fq(dE[1],rhoq,q),'modq=',dq[1])
