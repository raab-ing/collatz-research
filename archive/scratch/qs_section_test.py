"""Test whether quasi-stationary pgf p_v(x) -> E_{phi_v}(x) has eigenfunction form.

For constant g=c, E(x) = 1/[Lam(1-x)+x^c] (proved). For Sturmian, test if
E_phi(x) ~ 1/[h(phi)(1-x) + x^{g(phi)}]  with h(phi)=g(phi)+M(phi), M=mean.
If the section were exactly this form, then E'(1)=mu would satisfy a fixed eq.
We measure: for phase-matched large v, the pgf shape p_v(x) on x-grid.
"""
import math, numpy as np
from numba import njit
ALPHA=math.log(3)/math.log(2)

@njit(cache=True)
def dp_pgf(m, g, H, xs):
    """normalized DP; returns pgf values p_v(x)=sum P_v[sig] x^sig at checkpoints.
    We store p_v(x) for v in checkpoints (list) -> array [nchk, nx]."""
    f=np.zeros(H+1); f[0]=1.0
    S=np.zeros(H+2)
    sig=np.arange(H+1,dtype=np.float64)
    # checkpoints: last 200 steps every 25
    chk=list(range(m-200,m,25))
    out=np.zeros((len(chk),len(xs)))
    ci=0
    for v in range(1,m):
        gv=int(g[v-1])
        acc=0.0
        for i in range(H,-1,-1):
            acc+=f[i]; S[i]=acc
        # mu
        muv=0.0
        for i in range(H+1): muv+=i*f[i]
        Z=gv+muv
        for sp in range(H+1):
            lo=sp-gv+1
            if lo<0: lo=0
            if lo>H: f[sp]=0.0
            else: f[sp]=S[lo]/Z
        if ci<len(chk) and v+1==chk[ci]:
            # p_{v+1}(x) = sum f x^sig ; compute on xs
            for j,x in enumerate(xs):
                # sum f[sig]*x^sig
                s=0.0
                xp=1.0
                # direct: sum over sig
                for i in range(H+1):
                    if f[i]!=0.0:
                        s+=f[i]*(x**i)
                out[ci,j]=s
            ci+=1
    return out, chk

def compute_g_word(m,L):
    v=np.arange(1,m+1,dtype=np.float64)
    bl=np.floor(ALPHA*(v-1.0))+1.0
    E=np.minimum(bl,float(L))
    return np.diff(E).astype(np.int64)

if __name__=='__main__':
    m=40000
    k=int(round(m*ALPHA))+4; L=k-1-3
    g=compute_g_word(m,L)
    H=int(4.0*math.sqrt(m*math.log(m))+120)
    xs=np.array([0.3,0.5,0.7,0.85,0.95])
    import time; t=time.time()
    out,chk=dp_pgf(m,g,H,xs)
    print("time",time.time()-t,"chk",chk[:3],"...",chk[-3:])
    # For each checkpoint v (=chk index -> actual v = chk[ci]), phase {alpha(v-1)}
    # compare pgf values; group by phase bin
    phases=(ALPHA*(np.array(chk)-1))%1.0
    gvals=np.array([g[v-1] if v-1<len(g) else 0 for v in chk])
    for i in range(len(chk)):
        print(f"v={chk[i]} g={gvals[i]} phase={phases[i]:.4f} pgf={np.round(out[i],4)}")
    np.save("pgf_checkpoints.npy",out); np.save("pgf_chk_meta.npy",np.array([chk,phases,gvals]))
