"""cfe_cycle_lemma_probe.py — test exact cycle-lemma formula for pinned count.

T-walk: steps {-d (down), +(k-d) (up)} = kw_t - t d. Killed at <=0.
Path length L=k-1-s, #up-steps u=d-2 (w_L=w0=d-2), total sum
S = u*(k-d) - (L-u)*d = (s+1)d - 2k = T_L.

Conjecture (generalized ballot / Raney cycle lemma):
    C(L,w0) = (S/L) * binom(L, u)   if S>0, else 0.

We DP the exact count and compare.
"""
import math, sys
from math import comb, gcd

def rat_ballot_dp(L,k,d,w0):
    """exact DP count of {0,+1} w-paths staying k*w > t*d, ending w0."""
    dp={0:1}
    for t in range(1,L+1):
        nd={}
        thr_num = t*d  # need k*w > t*d  <=>  w > t*d/k
        for w,c in dp.items():
            for dw in (0,1):
                nw=w+dw
                if k*nw > thr_num:
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp.get(w0,0)

def T_dp(L,k,d,u):
    """DP on T-walk directly: steps {-d, +(k-d)}, count seqs staying >0,
    ending with exactly u ups. T_t = k w_t - t d. Returns dict height->count
    but we want the specific endpoint; count all paths staying >0 with u ups.
    Do DP over (t, T) -> count, steps down=-d up=+(k-d)."""
    # heights can be negative intermediate? no, killed. Range bounded.
    from collections import defaultdict
    dp={(0,0):1}  # (time implicit) use dict height->count per time
    cur={0:1}
    for t in range(1,L+1):
        nd=defaultdict(int)
        for h,c in cur.items():
            # down step
            if h-d>0 or t==L:  # stay >0 required for t<L? require >0 all t incl L since T_L>0
                pass
            # we require h'>0 for all t=1..L
            for hs,sgn in ((h-d,'d'),(h+(k-d),'u')):
                if hs>0:
                    nd[hs]+=c
        cur=dict(nd)
    return cur

def cycle_pred(L,k,d,s):
    u=d-2
    S=(s+1)*d-2*k
    if S<=0 or u<0 or u>L: return 0,S,u
    # S/L * binom(L,u) must be integer
    return S*comb(L,u)//L if (S*comb(L,u))%L==0 else (S*comb(L,u)/L, S,u)

RECS=[(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147),(317,200),(401,253),(485,306)]

print("=== exact w-DP vs cycle-lemma prediction (S/L)*binom(L,u) ===")
for k,d in RECS:
    for s in [3,4,5,8,12]:
        L=k-1-s; w0=d-2
        if L<=0 or w0<=0 or w0>L: continue
        C=rat_ballot_dp(L,k,d,w0)
        u=d-2; S=(s+1)*d-2*k
        pred_num=S*comb(L,u)
        exact_div = pred_num%L==0
        pred = pred_num//L if exact_div else pred_num/L
        ok = (C==pred) if exact_div else abs(C-pred)<1e-9
        flag = "OK " if ok else "FAIL"
        print(f"{flag} (k,d)=({k:4d},{d:4d}) s={s:2d} L={L:4d} u={u:3d} S={S:5d} C={C} pred={pred} int={exact_div}")
    print()
