"""operator_contract.py — does the P-cocycle contract two initial conditions?

P_{v+1}[n] = S_v[n-g_v+1]/Z_v,  S_v(t)=P_v(sigma>=t),  Z_v=g_v+mu_v.
Evolve two monotone dists P, Pt under SAME g-word from different inits.
Track d_v = sum_t |S_v(t)-St_v(t)|  (= W1-type distance for integer laws).
Also track sup_t |S-St| and the mean difference |muP-muPt|.
"""
import math, numpy as np
from numba import njit

ALPHA = math.log(3.0)/math.log(2.0)

def gword(m):
    v = np.arange(1, m+1, dtype=np.float64)
    phi = (ALPHA*(v-1.0)) % 1.0
    return (phi >= 2.0-ALPHA).astype(np.int64) + 1

@njit(cache=True)
def surv(P, H):
    """S(t)=P(sigma>=t), t=0..H+1."""
    S = np.zeros(H+2)
    acc = 0.0
    for t in range(H+1, -1, -1):
        if t <= H:
            acc += P[t]
        S[t] = acc
    return S

@njit(cache=True)
def step(P, gv, H):
    """one cocycle step; returns new P (normalized)."""
    S = surv(P, H)
    mu = 0.0
    for t in range(1, H+1):
        mu += S[t]
    Z = gv + mu
    Pn = np.zeros(H+1)
    for n in range(H+1):
        u = n - gv + 1
        if u <= 0:
            val = 1.0
        elif u > H+1:
            val = 0.0
        else:
            val = S[u]
        Pn[n] = val / Z
    return Pn

@njit(cache=True)
def run(m, g, H, P0, Pt0, chk):
    P = P0.copy(); Pt = Pt0.copy()
    ds = np.zeros(len(chk)); dmu = np.zeros(len(chk)); dsup = np.zeros(len(chk))
    ci = 0
    for v in range(1, m):
        gv = int(g[v-1])
        P = step(P, gv, H)
        Pt = step(Pt, gv, H)
        if ci < len(chk) and (v+1) == chk[ci]:
            SP = surv(P, H); St = surv(Pt, H)
            d1 = 0.0; dmx = 0.0
            for t in range(0, H+2):
                dd = abs(SP[t]-St[t]); d1 += dd
                if dd > dmx: dmx = dd
            muP = 0.0; muT = 0.0
            for t in range(1, H+1):
                muP += SP[t]; muT += St[t]
            ds[ci] = d1; dmu[ci] = abs(muP-muT); dsup[ci] = dmx
            ci += 1
            if ci >= len(chk): break
    return ds, dmu, dsup

if __name__ == '__main__':
    m = 60000
    H = int(4*math.sqrt(m*math.log(m)) + 150)
    g = gword(m)
    # init A: delta_0 ; init B: uniform on {0..4} (monotone)
    P0 = np.zeros(H+1); P0[0] = 1.0
    Pt0 = np.zeros(H+1)
    for i in range(5): Pt0[i] = 0.2
    # also a third: geometric-ish monotone
    Pg0 = np.zeros(H+1); s=0.0
    for i in range(H+1): Pg0[i]=0.7**i; s+=Pg0[i]; Pg0/=s
    chk = np.array(sorted(set(int(x) for x in np.geomspace(50, m-1, 60))))
    ds, dmu, dsup = run(m, g, H, P0, Pt0, chk)
    ds2, dmu2, dsup2 = run(m, g, H, P0, Pg0, chk)
    print(" v        dW1(A,B)   dW1(A,G)   |dmu(A,B)| |dmu(A,G)|  supdiff")
    for i in range(0, len(chk), 6):
        print(f"{chk[i]:7d}  {ds[i]:.3e}  {ds2[i]:.3e}   {dmu[i]:.3e}  {dmu2[i]:.3e}  {dsup[i]:.2e}")
    # fit decay of dW1 in second half
    vv = chk[chk>m//3]; dd = ds[chk>m//3]; dd2 = ds2[chk>m//3]
    good = dd>0
    if good.sum()>3:
        A=np.polyfit(np.log(vv[good]), np.log(dd[good]),1)
        print("log-log slope dW1(A,B):", A[0])
        A=np.polyfit(np.log(vv[good]), np.log(dd2[good]),1)
        print("log-log slope dW1(A,G):", A[0])
    np.save("op_contract_ds.npy", ds); np.save("op_contract_chk.npy", chk)
