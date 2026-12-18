"""
Finite threat scan for the champion-stratum effective theorem — exact version.

Theorem target: for every q >= 4 and odd positive s, the saturated zero-lift
A0=1 one-defect configuration cannot have ratio < 1/2.

Exact threat condition (no approximation, derivation in CHIM_VERIFICATION.md):
  failure requires  v2(s - s0) >= T(q,s) := 2^(q-3) s - q + 2,
  s0 = log(1-2^(q-1))/log(3^(2^(q-3))) in Z_2,
AND (by Chim Thm 2.1, p=2) failure impossible when 2^(q-3) s + 1 >= ChimBound(q).

Precision argument (digit collapse): threats need s0's bits to start as
[bits of s][zeros up to T-1]. In the whole range s < 2^28, so positions >= 28
of the pattern are zero. Let j = first nonzero bit of s0 at positions >= 28.
Then any threat has T <= j. Computed precision B > j decides everything.
If no such j exists within B (anomalous long zero run), precision is extended.
"""
import numpy as np
import time
from math import log

ln2 = log(2.0); ln3 = log(3.0)
bracket = 2*ln2 + 4.85
P = 4250.0*2.0/(ln2**3)*bracket
H = 180.0*bracket*ln2
K = P*H*ln3

def v2i(n):
    if n == 0: return 10**18
    return (n & -n).bit_length() - 1

def chim_bound(q):
    return K * log(2.0**(q-1) - 1.0)

def compute_s0(q, B):
    from s0_compute import compute_s0 as cs0
    return cs0(q, B)[0]

def first_nonzero_bit_from(s0, pos, B):
    """first bit position >= pos where s0 (mod 2^B) is nonzero; None if all zero"""
    hi = s0 >> pos
    if hi == 0:
        return None
    return pos + v2i(hi)

def scan_q(q, B=4096, batchlog=22):
    bound = chim_bound(q)
    smax = int((bound - 1.0) / 2.0**(q-3))
    if smax < 1:
        return [], 0, 0.0, 'no candidates (Chim excludes all s>=1)'
    t0 = time.time()
    s0 = compute_s0(q, B)
    j = first_nonzero_bit_from(s0, 28, B)
    audit = ''
    if j is None:
        # extend precision - essentially never happens
        B2 = B * 4
        s0 = compute_s0(q, B2)
        j = first_nonzero_bit_from(s0, 28, B2)
        audit = 'EXTENDED precision to %d bits' % B2
        if j is None:
            return [], 0, time.time()-t0, 'INCONCLUSIVE: zero run beyond %d bits' % B2
        B = B2
    else:
        audit = 'first nonzero bit >=28 at j=%d (threats need T <= %d)' % (j, j)
    s0low = s0 & ((1 << 64) - 1)
    threats = []
    checked = 0
    step = 1 << batchlog
    pow2 = 1 << (q - 3)
    for start in range(1, smax + 2, step):
        stop = min(start + step, smax + 2)
        s = np.arange(start, stop, 2, dtype=np.uint64)
        if s.size == 0:
            break
        checked += s.size
        X = s * np.uint64(pow2)
        T = X.astype(np.int64) - (q - 2)
        mpos = np.maximum(T, 1).astype(np.uint64)
        mpos = np.minimum(mpos, 64)
        mask = (np.uint64(1) << mpos) - np.uint64(1)
        isbig = T >= 64
        mask[isbig] = np.uint64((1 << 64) - 1)
        mism = np.bitwise_xor(s, np.uint64(s0low)) & mask
        surv = np.nonzero(mism == 0)[0]
        for idx in surv:
            ss = int(s[idx]); TT = int(T[idx])
            if TT <= 0:
                threats.append((q, ss, TT, 'boundary T<=0: needs exact review'))
            elif TT <= 64:
                threats.append((q, ss, TT, 'THREAT low-word exact'))
            elif TT <= B:
                diff = (ss - s0) % (1 << TT)
                if diff == 0:
                    threats.append((q, ss, TT, 'THREAT deep-limb exact'))
                # else excluded by bits 64..TT-1
            else:
                # T > B: impossible unless zero-run; audit guards this
                if TT <= j:
                    diff = (ss - s0) % (1 << TT)
                    if diff == 0:
                        threats.append((q, ss, TT, 'THREAT deep-limb exact'))
                else:
                    pass  # excluded: bit j nonzero within required zero window
    return threats, checked, time.time() - t0, audit

if __name__ == '__main__':
    import sys
    qlo = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    qhi = int(sys.argv[2]) if len(sys.argv) > 2 else 34
    all_threats = []
    total_checked = 0
    t00 = time.time()
    for q in range(qlo, qhi + 1):
        thr, n, dt, audit = scan_q(q)
        total_checked += n
        print("q=%2d  cand=%10d  %6.2fs  threats=%d  [%s]" % (q, n, dt, len(thr), audit))
        for t in thr:
            print("   !! ", t)
        all_threats.extend(thr)
    print("total candidates:", total_checked, " total time: %.1fs" % (time.time() - t00))
    print("TOTAL THREAT CANDIDATES:", len(all_threats))
