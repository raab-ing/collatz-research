"""pdet_cs.py — compute resid(m,s) = logC - m logLam + 1.5 log m for the
sigma-chain at record points, for s = 3..S, to extract c_s (the O(1/m)
coefficient of the raw count C(m,s) = Lam^m m^{-3/2} A_s (1 + c_s/m + ...)).

For record (k,d): m = d-2, L = k-1-s.  Uses log-space DP (accurate at large m).
Phase {alpha m} -> frac(-2alpha)=0.830075 frozen for all s at fixed m.
"""
import math, json, time, sys
import numpy as np
from pdet_dp import ALPHA, LOGLAM
from pdet_logdp import logC_logspace

# records: (k,d).  Use a spread of m for 1/m leverage.
RECS = json.load(open('det_records_kd.json'))
PSEUDO = json.load(open('pdet_pseudorecs.json'))  # [m,k,q] m=d-2

def kd_list():
    out = []
    seen = set()
    for k, d in RECS:
        out.append((k, d)); seen.add(d - 2)
    for m, k, q in PSEUDO:
        if m not in seen:          # avoid duplicating real records
            out.append((k, q)); seen.add(m)
    return out

TARGET_M = None  # set to a set of m values to restrict records

def main(mmax=40000, smax=15):
    global TARGET_M
    rows = []
    t0 = time.time()
    for k, d in kd_list():
        m = d - 2
        if m > mmax or m < 500:
            continue
        if TARGET_M is not None and m not in TARGET_M:
            continue
        ph = (ALPHA * m) % 1.0
        for s in range(3, smax + 1):
            L = k - 1 - s
            H = int(3.2 * math.sqrt(m * math.log(m)) + 80)
            lc, _ = logC_logspace(m, L, H=H)
            resid = lc - m * LOGLAM + 1.5 * math.log(m)
            rows.append((m, s, L, resid, ph))
        print(f"m={m} done ({time.time()-t0:.0f}s)", flush=True)
    json.dump(rows, open('pdet_cs_rows.json', 'w'))
    # per-s fit resid = a0 + c/m + b/m^2  (phase ~ frozen; add pc term)
    ms = np.array([r[0] for r in rows], float)
    ph = np.array([r[4] for r in rows])
    pc = ph - 0.830075
    for s in range(3, smax + 1):
        idx = [i for i, r in enumerate(rows) if r[1] == s]
        mm = ms[idx]; rr = np.array([rows[i][3] for i in idx]); pp = pc[idx]
        if len(mm) < 4:
            continue
        for deg in [1, 2]:
            cols = [np.ones_like(mm), pp]
            if deg == 2:
                cols.append(pp ** 2)
            cols += [1 / mm, 1 / mm ** 2]
            A = np.vstack(cols).T
            coef, _, _, _ = np.linalg.lstsq(A, rr, rcond=None)
            pred = A @ coef
            rms = np.sqrt(np.mean((rr - pred) ** 2))
            ci = 1 + deg + 1 - 1  # index of c: cols order [1,pp,(pp2),1/m,1/m2] -> c at len-2
            ci = len(coef) - 2
            print(f"s={s:2d} deg={deg}: a0={coef[0]:.4f} a1={coef[1]:.2f} "
                  f"c={coef[ci]:.4f} b={coef[ci+1]:.1f} rms={rms:.2e} n={len(mm)}")

if __name__ == '__main__':
    mm = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
    sm = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    main(mm, sm)
