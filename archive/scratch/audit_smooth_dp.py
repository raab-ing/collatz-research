"""Verify the telescoping reduction Phi = phase * G_{t,n}/K_n for the
smooth-extension claim, on small records, with exact (float128-ish via
complex256 not avail; use longdouble/complex256? numpy has clongdouble).

Walk: (pos,w) lattice, w = #up-steps, clearance Z_pos = w - pos*rho.
Survival: w >= minw[pos] = floor(pos/alpha)+1  <=>  Z_pos > 0.
Up-step (w->w+1) prob rho, stay (w->w) prob 1-rho  [prob weights cancel in ratio].

Our twist (scanner): up-step departing (pos,w) picks up
    exp(-i theta * 3^{-Z_pos}),  theta = 2 pi/27,  Z_pos = w - pos*rho.

Smooth claim: with t = pi/18, f(z)=3^{-z},
    D/C = exp(-i t (f(x)-f(y))) * G_{t,n}(x,y)/K_n(x,y),
    G_{t,n} = E_x[ exp(-i t sum_{j=0}^{n-1} f(Z_j)) ; survival, Z_n=y ],
    K_n = G_{0,n}.
i.e. EVERY step departure Z_j (j=0..n-1) gets phase exp(-i t f(Z_j)).
"""
import math, cmath, json
import numpy as np

ALPHA = math.log2(3.0)
rho = 1.0 / ALPHA
p = rho
THETA = 2.0 * math.pi / 27.0
T = math.pi / 18.0   # = 3*theta/4

def minw_upto(n):
    return [math.floor(i / ALPHA) + 1 for i in range(n + 1)]

def dp_record(k, d, s, t=T, twist='up', allstep=False):
    """Return (C, D_twist, Gt, Kprob) at L=k-1-s, w0=d-2.
    All DPs are count-weighted (prob factor constant, cancels).
    twist='up': scanner twist exp(-i theta f(Z_dep)) on up-steps.
    twist='all': every departure gets exp(-i t f(Z_dep)).
    twist='none': untwisted count.
    """
    L = k - 1 - s
    w0 = d - 2
    mw = minw_upto(L)
    wmax = L + 2
    # state arrays indexed by w
    cnt = np.zeros(wmax + 2, dtype=np.clongdouble)
    tw  = np.zeros(wmax + 2, dtype=np.clongdouble)
    gt  = np.zeros(wmax + 2, dtype=np.clongdouble)
    cnt[0] = 1.0 + 0j
    tw[0]  = 1.0 + 0j
    gt[0]  = 1.0 + 0j
    for pos in range(L):
        npos = pos + 1
        m = mw[npos]
        ncnt = np.zeros(wmax + 2, dtype=np.clongdouble)
        ntw  = np.zeros(wmax + 2, dtype=np.clongdouble)
        ngt  = np.zeros(wmax + 2, dtype=np.clongdouble)
        # departure height for a state (pos,w): Z = w - pos*rho
        # phase for up-step twist: exp(-i theta 3^{-Z})
        # phase for all-step G_t:   exp(-i t     3^{-Z})
        # vectorize over w
        widx = np.arange(wmax + 2)
        alive = cnt != 0
        if not alive.any():
            break
        Z = widx - pos * rho
        fZ = np.power(3.0, -Z)          # 3^{-Z}; huge for very negative Z but those are dead
        phase_up = np.exp(-1j * THETA * fZ)
        phase_gt = np.exp(-1j * T * fZ)
        # stay transition (w -> w), allowed if w >= m; NO twist on stay
        src = np.where(alive & (widx >= m))[0]
        ncnt[src] += cnt[src]
        ntw[src]  += tw[src]
        ngt[src]  += gt[src] * phase_gt[src]
        # up transition (w -> w+1), allowed if w+1 >= m
        srcu = np.where(alive & (widx + 1 >= m) & (widx + 1 <= wmax + 1))[0]
        ncnt[srcu + 1] += cnt[srcu]
        ntw[srcu + 1]  += tw[srcu] * phase_up[srcu]
        ngt[srcu + 1]  += gt[srcu] * phase_gt[srcu]
        cnt, tw, gt = ncnt, ntw, ngt
    C = cnt[w0]
    D = tw[w0]
    Gt = gt[w0]
    K = cnt[w0]  # count == prob up to constant factor
    y = w0 - L * rho
    phase = cmath.exp(-1j * T * (1.0 - 3.0 ** (-y)))  # f(0)=1, f(y)=3^{-y}
    return C, D, Gt, K, y, phase, L, w0

recs = [(27, 17), (46, 29), (65, 41), (149, 94), (233, 147), (317, 200), (401, 253), (485, 306)]
print(f"{'k':>5} {'s':>2} {'L':>5} {'w0':>5} | {'Phi=D/C':>28} | {'phase*Gt/C':>28} | diff")
for k, d in recs:
    for s in (3,):
        C, D, Gt, K, y, phase, L, w0 = dp_record(k, d, s)
        Phi = D / C
        pred = phase * Gt / C
        print(f"{k:5d} {s:2d} {L:5d} {w0:5d} | {Phi.real:+.10f}{Phi.imag:+.10f}j | {pred.real:+.10f}{pred.imag:+.10f}j | {abs(Phi-pred):.2e}")
