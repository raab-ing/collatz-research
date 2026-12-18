"""detpllt_probe15.py — log C(m,s)/m convergence along records (log-space DP, H cap).
Also: does C(m,s) satisfy approximate recursion along record denominators?
"""
import math, json
ALPHA=math.log(3)/math.log(2); RHO=1/ALPHA
MU=1.9318131065; LAM=MU**ALPHA
print("log Lam =",math.log(LAM)," Lam=",LAM)
def ceil_div(a,b): return -((-a)//b)
def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=ceil_div(k*(v-1),d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E
def logC_H(E,H):
    m=len(E); NEG=-1e300
    f=[NEG]*(H+1); f[0]=0.0
    def lse2(a,b):
        if a==NEG: return b
        if b==NEG: return a
        if a<b: a,b=b,a
        return a+math.log1p(math.exp(b-a))
    for v in range(1,m):
        gv=E[v]-E[v-1]
        S=[NEG]*(H+2)
        for i in range(H,-1,-1): S[i]=lse2(f[i],S[i+1])
        nf=[NEG]*(H+1)
        for sp in range(0,H+1):
            lo=max(0,sp-gv+1)
            if lo<=H: nf[sp]=S[lo]
        f=nf
    r=NEG
    for x in f:
        r=lse2(r,x)
    return r
recs=json.load(open('det_records_kd.json'))
for k,d in recs:
    if k<4000 or k>30000: continue
    for s in [3,7,12]:
        L=k-1-s; m=d-2
        lc=logC_H(E_list(k,d,L,m),400)
        print(f"k={k:6d} s={s:2d} m={m:6d}: logC={lc:.3f} logC/m={lc/m:.5f} (target {math.log(LAM):.5f})  logC-m*logLam={lc-m*math.log(LAM):.3f}")
