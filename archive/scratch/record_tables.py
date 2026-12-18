"""Finite tables for rate_constants_target.md.
(A) frozen admissibility margins delta_s(J0), clearances z, c_{j',z}, m_s   [Gap L2 on records]
(B) kappa-bar(k)*sqrt(k) row sums                                        [Lambda_eff]
(C) Bbar_j = j^{3/2} * max_y c_{j,y}                                     [upper base table]
c_{L,y}=C(L,w)/mu^L with w = floor(L*rho)+1+m, m=y-eta_L (nonneg int), eta_L=1-frac(L rho).
"""
import math, numpy as np, json, sys
from numba import njit

RHO = 1.0/math.log2(3.0)
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2
UC = RHO/(1-RHO)

def frac(x): return x-math.floor(x)
def etaL(L):
    f=frac(L*RHO); return 1.0-f if f>1e-12 else 0.0

@njit(cache=True)
def pinned_dp(L, MU, RHO):
    """dp[w]=C(L,w)/mu^L for w=0..L+1 (0 outside valid range)."""
    dp=np.zeros(L+2); dp[0]=1.0
    for t in range(1,L+1):
        nd=np.zeros(L+2); thr=int(math.floor(t*RHO))+1
        for wp in range(thr,t+1):
            s=0.0
            if wp<=t-1: s+=dp[wp]
            if wp-1>=0: s+=dp[wp-1]
            nd[wp]=s/MU
        dp=nd
    return dp

def c_lookup(dpL, L, y):
    """c_{L,y} from dp row; y must be eta_L + nonnegative integer."""
    e=etaL(L); m=y-e
    mi=int(round(m))
    if abs(m-mi)>1e-6: return None, m
    w=int(math.floor(L*RHO))+1+mi
    if w<0 or w>=len(dpL): return None, m
    return float(dpL[w]), m

def Gfun(y):
    # G(y)=Vcheck(y)*u_c^{-y}; Vcheck(0)=1, ~3.456*y. Use V_asc from det_killed_dp if avail.
    try:
        from det_killed_dp import V_asc
        return V_asc(y)*UC**(-y)
    except Exception:
        # fallback: V~max(1,3.456*y) crude -- only for estimate
        return max(1.0,3.456*y)*UC**(-y)

# ---------- (A) Gap L2 record tables ----------
def record_tables(J0=50, smax=15):
    a_s={s:frac(-(s+1)*RHO) for s in range(3,smax+1)}
    y_s={s:RHO*(s+1)-2.0 for s in range(3,smax+1)}
    # precompute dp rows for j'<=J0
    dps={j:pinned_dp(j,MU,RHO) for j in range(1,J0+1)}
    out={}
    for s in range(3,smax+1):
        a=a_s[s]; ys=y_s[s]
        delta=1e9; S=0.0; rows=[]
        imax=int(math.ceil(ys))
        for jp in range(1,J0+1):
            etajp=etaL(jp)
            for i in range(0,imax+1):
                if ys-i<=0: continue
                pred=frac(jp*RHO - a)          # = eta_{L-j'} frozen
                marg=abs(pred-(ys-i))
                if marg<delta: delta=marg
                if pred < ys-i:                # admissible
                    z=ys-pred-i                # frozen clearance (>0)
                    c,m=c_lookup(dps[jp],jp,z)
                    if c is None:
                        # z not on coset -> flag
                        rows.append((jp,i,z,None,'OFFCOSET'))
                        continue
                    contrib=UC**(-i)*c
                    S+=contrib
                    rows.append((jp,i,z,c,'ok'))
        Gy=Gfun(ys)
        m_s=0.37*0.98*S/Gy   # a_- * (1-J0/L) ~ *S/G
        out[s]=dict(a=a,y=ys,delta=delta,S=S,m_s=m_s,Gy=Gy,rows=rows)
        print('s=%2d y=%.4f a=%.6f delta=%.4f S=%.4f G=%.4f m_s~%.3f  admiss_pairs=%d'%(
            s,ys,a,delta,S,Gy,m_s,len([r for r in rows if r[4]=='ok'])))
    return out

# ---------- (B) kappa-bar row sums ----------
def kappa_bar_table(kmax=10000):
    ks=np.arange(1,kmax+1)
    # kappa(k,i)=binom(k,ceil(k rho)+i) mu^{-k}; row sum over i>=0 until negligible
    mx=0.0; argmx=0; hist=[]
    for k in ks:
        b0=int(math.ceil(k*RHO))
        s=0.0
        # i=0.. while binom nonnegligible; binom(k,b) via recurrence from b0
        # compute log binom incrementally
        # term_i = C(k,b0+i)*mu^-k ; ratio term_{i+1}/term_i=(k-b0-i)/(b0+i+1)
        # get C(k,b0) via lgamma
        from math import lgamma,log,exp
        lb=lgamma(k+1)-lgamma(b0+1)-lgamma(k-b0+1)
        logterm=lb-k*log(MU)
        term=exp(logterm) if logterm>-700 else 0.0
        i=0
        while term>1e-18 and i<k-b0:
            s+=term
            term*= (k-b0-i)/(b0+i+1)
            i+=1
        kb=s*math.sqrt(k)
        hist.append(kb)
        if kb>mx: mx=kb; argmx=k
    hist=np.array(hist)
    print('kappa_bar*sqrt(k): max=%.4f at k=%d ; min=%.4f ; last(k=%d)=%.4f'%(
        mx,argmx,hist.min(),kmax,hist[-1]))
    print('  >2.0 count:',int((hist>2.0).sum()),'  >1.9:',int((hist>1.9).sum()))
    return hist

# ---------- (C) Bbar_j ----------
def Bbar_table(Lmax=200):
    res=[]
    for L in range(1,Lmax+1):
        dp=pinned_dp(L,MU,RHO)
        # max over valid w (clearance>0): w from floor(L rho)+1 .. L
        wlo=int(math.floor(L*RHO))+1
        seg=dp[wlo:L+2]
        mx=float(seg.max()) if len(seg)>0 else 0.0
        res.append(mx*L**1.5)
    res=np.array(res)
    print('Bbar_j to L=%d: max=%.3f at j=%d; last=%.3f'%(Lmax,res.max(),int(res.argmax())+1,res[-1]))
    print('  first 15:',np.round(res[:15],3))
    return res

if __name__=='__main__':
    which=sys.argv[1] if len(sys.argv)>1 else 'all'
    if which in ('A','all'):
        print('=== (A) record tables J0=50 ===')
        record_tables(50)
    if which in ('B','all'):
        print('=== (B) kappa-bar ===')
        kappa_bar_table(10000)
    if which in ('C','all'):
        print('=== (C) Bbar ===')
        Bbar_table(200)
