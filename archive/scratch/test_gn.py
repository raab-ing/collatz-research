import sys, math, numpy as np
sys.path.insert(0,'scratch')
from fk_dp import dp_tilted, RHO

# g_L(w0) = Z(L,w0)/C(L,w0) = E[e^{-i th B} | tau>L, S_L = w0 - L*rho]
# For O(1) S_L=y, need w0 ~ L*rho + y.  w0 integer; S_L = w0 - L*rho.
# Compute g_L for w0 = round(L*rho)+c, c small -> S_L = c - frac(L*rho) ~ O(1)
# Track convergence of g_L as L grows at RECORD lengths (frac(L rho) -> a_s freezes).

recs = [27,46,65,149,233,317,401,485,1539,2593,3647,4701,5755,6809,7863,8917,9971,11025]
for L in recs:
    # choose w0 so S_L is O(1): w0 = floor(L*rho)+2  -> S_L ~ 2 - frac
    base = int(math.floor(L*RHO))
    for c in [1,2,3]:
        w0 = base + c
        try:
            logC,zre,zim,ls = dp_tilted(L,w0)
        except Exception as e:
            print(L,c,'ERR',e); continue
        g = complex(zre,zim)
        S = w0 - L*RHO
        print(f'L={L:6d} c={c} S_L={S:+.4f} g=({zre:+.5f}{zim:+.5f}i) |g|={abs(g):.5f}')
    print()
