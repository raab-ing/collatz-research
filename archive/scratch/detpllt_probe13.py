"""detpllt_probe13.py — log-space DP: log C_H(m) - log C(m) for record (5755,3631).
Exact = cap sigma at 800 (safe). Truncated = hard wall at H.
Tests whether effective H grows with m and quantifies the -3/2 mechanism.
"""
import math
ALPHA=math.log(3)/math.log(2)
def ceil_div(a,b): return -((-a)//b)
def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=ceil_div(k*(v-1),d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def logC_H(E,H):
    """log of count with sigma capped at H (hard wall). DP in log space."""
    m=len(E)
    NEG=-1e300
    f=[NEG]*(H+1); f[0]=0.0  # log count, sigma=0 ->1
    def lse(a,b):
        if a==NEG: return b
        if b==NEG: return a
        if a<b: a,b=b,a
        return a+math.log1p(math.exp(b-a))
    for v in range(1,m):
        gv=E[v]-E[v-1]
        # suffix log-sums: S[lo] = lse_{s>=lo} f[s]
        S=[NEG]*(H+2)
        for i in range(H,-1,-1): S[i]=lse(f[i],S[i+1])
        nf=[NEG]*(H+1)
        for sp in range(0,H+1):
            lo=max(0,sp-gv+1)
            if lo<=H: nf[sp]=S[lo]
        f=nf
    return max(f[i] for i in range(H+1)) if False else lse_all(f)

def lse_all(f):
    NEG=-1e300; r=NEG
    for x in f:
        if x==NEG: continue
        if r==NEG or x>r: 
            if r==NEG: r=x
            else: r=r+math.log1p(math.exp(x-r))
        else:
            r=r+math.log1p(math.exp(x-r))
    return r

k,d,s=5755,3631,3
L=k-1-s; m=d-2
E=E_list(k,d,L,m)
print("m=",m)
logC_exact=logC_H(E,800)
print(f"logC(exact,H=800)={logC_exact:.4f}")
for H in [20,40,60,80,120,160,240,400]:
    lc=logC_H(E,H)
    print(f"  H={H:3d}: logC_H={lc:.4f}  log(C_H/C)={lc-logC_exact:.4f}  C_H/C~{math.exp(lc-logC_exact):.3e}")
