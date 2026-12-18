"""
Exact stratum-minimum certification — champion ratio rho* = log2(4095)/21.

Stratum: q >= 4, s odd positive, X = 2^(q-3) s, A0 = 1 zero-lift family.
Saturation (V = r-1, r = v2(s - s0) >= 2):
    ratio = log2(2^X - 1) / (X + q + r - 2)
Failure of ratio >= rho* requires
    r > B1(q,X) := log2(2^X-1)/rho* - X - q + 2
              ~= 0.7500514*X - q + 2      (since 21/log2(4095) = 1.7500514)
R_min(q,X) = floor(B1) + 1  (smallest integer r making ratio < rho*)

Chim exclusion: failure needs v2(L) = r + q - 1 >= R_min + q - 1 >= B(q).
Digit collapse: threat needs s0 == s mod 2^R_min; s < 2^28 so bits 28..R_min-1
of s0 must vanish -> possible only when R_min <= j (first nonzero bit >= 28).
"""
import numpy as np
import time
from math import log, floor

ln2 = log(2.0); ln3 = log(3.0)
bracket = 2*ln2 + 4.85
P = 4250.0*2.0/(ln2**3)*bracket
H = 180.0*bracket*ln2
K = P*H*ln3

RHO_STAR = log(4095.0)/ln2/21.0     # exact champion ratio log2(4095)/21 (float)
INV_RHO = 21.0*ln2/log(4095.0)       # = 21/log2(4095) = 1.7500514...

def v2i(n):
    if n == 0: return 10**18
    return (n & -n).bit_length() - 1

def chim_bound(q):
    return K * log(2.0**(q-1) - 1.0)

def compute_s0(q, B):
    from s0_compute import compute_s0 as cs0
    return cs0(q, B)[0]

def first_nonzero_bit_from(s0, pos, B):
    hi = s0 >> pos
    if hi == 0: return None
    return pos + v2i(hi)

from math import log1p
def log2m1(X):
    """log2(2^X - 1) = X + log2(1 - 2^-X); stable for all X >= 1"""
    return X + log1p(-2.0**(-X))/ln2

def B1_threshold(q, X):
    """real threshold: failure needs r > B1. Returns (B1, borderline_flag)."""
    # log2(2^X-1)/rho* - X - q + 2 = (X - delta)*INV_RHO - X - q + 2
    # delta = -log2(1-2^-X) ~ 2^-X/ln2, negligible but include via float
    l = X + log(1.0 - 2.0**(-X))/ln2   # log2(2^X-1); for X>50 the -2^-X underflows to 0 -> l=X exact in float, true value differs by <2^-50/ln2 ~ 1e-15 relative — fine
    b = l*INV_RHO - X - q + 2.0
    frac = b - floor(b)
    borderline = (frac < 1e-6) or (frac > 1.0 - 1e-6)
    return b, borderline

def R_min(q, X):
    """smallest integer r such that ratio < rho* (i.e. r > B1)."""
    b, _ = B1_threshold(q, X)
    return int(floor(b)) + 1

def ratio_at_sat(q, X, r):
    return log2m1(X)/(X + q + r - 2)

def scan_q(q, B=8192, batchlog=22):
    # generous s_max: failure possible only while R_min + q - 1 < B(q)
    # R_min ~ 0.7500514 X - q + 3  =>  need 0.7500514 X + 2 < B(q)
    # X = 2^(q-3) s  =>  s < (B(q)-2)/(0.7500514*2^(q-3)); add margin, verify boundary exactly
    bound = chim_bound(q)
    smax_guess = int((bound - 2.0)/(0.7500514 * 2.0**(q-3))) + 4
    # exact boundary check: find largest s where exclusion fails; verify smax_guess covers it
    def excluded(s):
        X = (1 << (q-3)) * s
        rm = R_min(q, X)
        return (rm + q - 1) >= bound - 1e-9   # v2(L) >= B(q) -> Chim excludes
    # shrink/grow to true boundary with binary search on odd s
    lo, hi = 1, smax_guess
    while lo <= hi:
        mid = ((lo + hi)//2) | 1
        if mid > hi: mid = hi if hi % 2 == 1 else hi - 1
        if mid < 1: break
        if excluded(mid):
            hi = mid - 2
        else:
            lo = mid + 2
    smax = max(1, hi) + 20   # safety margin: per-s test is the real filter
    # verify next odd s beyond margin IS excluded (boundary certificate)
    nxt = smax + 2
    boundary_ok = excluded(nxt)
    # if margin landed inside non-excluded region, walk forward until excluded
    while not boundary_ok and nxt < smax_guess*4:
        smax = nxt; nxt += 2; boundary_ok = excluded(nxt)
    if smax < 1:
        return [], 0, 0.0, 'no candidates (Chim excludes all s>=1)', smax, boundary_ok
    t0 = time.time()
    s0 = compute_s0(q, B)
    j = first_nonzero_bit_from(s0, 28, B)
    audit = ''
    if j is None:
        B2 = B*4; s0 = compute_s0(q, B2)
        j = first_nonzero_bit_from(s0, 28, B2)
        audit = 'EXTENDED precision to %d bits' % B2
        if j is None:
            return [], 0, time.time()-t0, 'INCONCLUSIVE: zero run beyond %d bits' % B2, smax, boundary_ok
        B = B2
    else:
        audit = 'j=%d (threats need R_min <= %d)' % (j, j)
    s0low = s0 & ((1 << 64) - 1)
    threats = []; checked = 0; borderline = []
    step = 1 << batchlog
    pow2 = 1 << (q - 3)
    for start in range(1, smax + 2, step):
        stop = min(start + step, smax + 2)
        s = np.arange(start, stop, 2, dtype=np.uint64)
        if s.size == 0: break
        checked += s.size
        X = s.astype(np.float64) * pow2
        # B1 per element; log2(2^X-1) = X + log1p(-2^-X)/ln2 exact in float64
        lX = X + np.log1p(-np.exp2(-X))/ln2
        B1 = lX*INV_RHO - X - q + 2.0
        Rm = np.floor(B1).astype(np.int64) + 1
        # threat iff v2(s - s0) >= Rm ; v2 computed via bit trick on (s xor s0low) for Rm<=64
        mpos = np.minimum(Rm, 64)
        mask = (np.uint64(1) << mpos.astype(np.uint64)) - np.uint64(1)
        isbig = Rm > 64
        mask[isbig] = np.uint64((1 << 64) - 1)
        mism = np.bitwise_xor(s, np.uint64(s0low)) & mask
        surv = np.nonzero(mism == 0)[0]
        for idx in surv:
            ss = int(s[idx]); TT = int(Rm[idx]); XX = pow2*ss
            if TT <= j or TT <= B:
                # need exact v2(s-s0) check at depth TT
                diff = (ss - s0) % (1 << TT) if TT <= B else None
                if TT <= B and diff == 0:
                    threats.append((q, ss, XX, TT, 'candidate'))
                elif TT > B:
                    threats.append((q, ss, XX, TT, 'DEEP candidate needs ext precision'))
            # else: excluded by nonzero bit of s0 in window
        # collect borderline B1 values (R_min ambiguous by +-1)
        frac = B1 - np.floor(B1)
        bl = np.nonzero((frac < 1e-6) | (frac > 1 - 1e-6))[0]
        for idx in bl:
            borderline.append((q, int(s[idx]), int(pow2*s[idx])))
    return threats, checked, time.time()-t0, audit, smax, boundary_ok, borderline

if __name__ == '__main__':
    import sys
    qlo = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    qhi = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    all_t = []; total = 0; t00 = time.time(); all_bl = []
    for q in range(qlo, qhi+1):
        thr, n, dt, audit, smax, bok, bl = scan_q(q)
        total += n; all_bl += bl
        print("q=%2d smax=%12d cand=%10d %6.2fs thr=%d bok=%s [%s]" %
              (q, smax, n, dt, len(thr), bok, audit))
        for t in thr: print("   !!", t)
        all_t += thr
    print("total candidates:", total, " time: %.1fs" % (time.time()-t00))
    print("TOTAL CANDIDATES:", len(all_t), " borderline:", len(all_bl))
    for b in all_bl[:50]: print("   ~bl", b)
