"""
Exact constants for the champion-stratum effective theorem, using
Chim (J. Number Theory 266 (2025) 295-349), Theorem 2.1, p=2 case.

Line-verified against the published PDF (page 299, eq. 2.4-2.6):
  v_p(Lambda) < C (p/(p-1)) gD^4/(log p)^3 (Z1 log p/(2D) + 4.85 + log D) H logA1 logA2
  H = max(log b' + log log p, 1000 log p / D, 180 (Z1 log p/(2D) + 4.85 + log D) log p)
  b' = b1/(D logA2) + b2/(D logA1)
  p=2: C=4250, Z1=4.

Application: Lambda = 3^X - c, c = 1 - 2^(q-1), alpha1=3, b1=X, alpha2=c, b2=1.
  K = Q(3,c) = Q  => [K:Q]=1, f=1, e=1, D=1.
  v2(3)=0, v2(c)=0 (c odd for q>=2) => units hypothesis (2.2) OK.
  g=1: v2(3-1)=1>0 and v2(c-1)=v2(-2^(q-1))=q-1>0 => alpha_i already principal units.
  Multiplicative independence: c = -(2^(q-1)-1) is never +/-3^k for q>=4
  (2^a - 3^b = 1 has only a=2,b=1 i.e. q=3). q in {2,3} handled elementarily.
  h(3) = log 3; h(c) = log(2^(q-1)-1). logA1 = log 3; logA2 = log(2^(q-1)-1).
"""
from math import log, ceil, floor

ln2 = log(2.0); ln3 = log(3.0)

# --- prefactor P (exact formula, p=2, D=1, g=1) ---
C = 4250.0; Z1 = 4.0
bracket = Z1*ln2/2.0 + 4.85 + log(1.0)          # = 2 ln2 + 4.85 = 6.236294...
P = C * (2.0/1.0) * 1.0 / (ln2**3) * bracket
print("bracket =", bracket)
print("P =", P)

# --- H: three arguments of the max ---
H_mid = 1000.0*ln2                              # 693.147...
H_third = 180.0*bracket*ln2                     # ~778
print("H_mid   =", H_mid)
print("H_third =", H_third)
# first term log b' + log log 2: check the crossover scale later; in practice H = H_third.
H = H_third
print("H used  =", H, "(dominated by third term whenever log b' + lnln2 < H)")

# --- full constant K so that v2(L) < K*(q-1) ---
# v2(L) < P * H * logA1 * logA2, logA2 = log(2^(q-1)-1) < (q-1) ln2
K = P * H * ln3 * ln2
print("K = P*H*ln3*ln2 =", K)
print("i.e. v2(L) < %.6e * (q-1)   [strictly, with log(2^(q-1)-1) in place of (q-1)ln2]" % K)

# --- threat threshold ---
# failure of the ratio-1/2 floor in the saturated zero-lift A0=1 stratum requires
#   v2(L) > X + 1  where X = 2^(q-3) s, s odd  (derived from ratio = X/(X+q+r-2) < 1/2
#   and r = v2(L) - q + 1; see ONE_DEFECT_ANALYSIS.md -- exact bookkeeping in validator)
# failure impossible when  2^(q-3) s + 1 >= P*H*ln3*log(2^(q-1)-1)
def chim_bound(q):
    return P * H * ln3 * log(2.0**(q-1) - 1.0)

def smax(q):
    # largest odd s for which a threat is not excluded by Chim
    bound = chim_bound(q)
    # need 2^(q-3) s + 1 < bound  =>  s < (bound - 1)/2^(q-3)
    val = (bound - 1.0) / 2.0**(q-3)
    return val

print()
print(" q   Chim bound B(q)     s_max(q) (= B/2^(q-3))     bits")
total = 0
for q in range(4, 42):
    sm = smax(q)
    odd_count = int(sm // 2) + 1 if sm >= 1 else 0
    if sm >= 1:
        total += odd_count
    print("%2d   %.4e      %.4e   %5.1f bits, ~%d odd candidates" % (
        q, chim_bound(q), sm, (log(max(sm,1e-9))/ln2), odd_count))
print()
print("q0: smallest q with s_max < 1 (no threat possible at any s>=1):")
for q in range(4, 60):
    if smax(q) < 1.0:
        print("  q0 =", q, " s_max =", smax(q))
        break
print("approx total odd candidates q=4..q0-1: %.3e" % total)
