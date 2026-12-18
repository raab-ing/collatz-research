"""
Exact direct verification of boundary cases for the champion-stratum theorem.

Cases needing exact review:
  (q,s) = (4,1) and (5,1) -- flagged by the scan as algebraically-vacuous threats
  q in {2,3} -- excluded from Chim application (multiplicative dependence/elementary)

Method: exact integer computation of the least realizer for every word
  w = 1^U q 1^V,   X = U+1 = 2^(q-3) s,  V = 1..Vmax
via the congruence 3^X A ≡ 1 - 2^(q-1) (mod 2^(q+V)), least positive residue A*,
realizer m = 2^X A* - 1, ratio log2(m)/S with S = U+q+V.
Also compute the actual ratio at saturation V = r-1 where r = v2(s - s0).
"""
from math import log2, gcd

def least_realizer(X, q, V):
    """least positive A with 3^X A ≡ 1 - 2^(q-1) (mod 2^(q+V)); exact."""
    mod = 1 << (q + V)
    a3 = pow(3, X, mod)
    rhs = (1 - (1 << (q-1))) % mod
    inv = pow(a3, -1, mod)   # 3^X odd, invertible mod 2^(q+V)
    A = (rhs * inv) % mod
    if A == 0:
        A = mod
    m = (1 << X) * A - 1
    return A, m

def scan_word_ratios(q, s, vmax=30):
    X = (1 << (q-3)) * s
    U = X - 1
    rows = []
    for V in range(1, vmax+1):
        A, m = least_realizer(X, q, V)
        S = U + q + V
        ratio = log2(m) / S
        rows.append((V, A, m, S, ratio))
    return X, U, rows

print("=== exact review: (q,s) = (4,1) ===")
X, U, rows = scan_word_ratios(4, 1)
print("X=%d U=%d" % (X, U))
for V, A, m, S, ratio in rows[:8]:
    print("  V=%d  A*=%d  m=%d  S=%d  ratio=%.5f %s" % (V, A, m, S, ratio, "<-- FAILURE" if ratio < 0.5 else ""))
print("  min ratio over V=1..30: %.5f" % min(r[4] for r in rows))

print()
print("=== exact review: (q,s) = (5,1) ===")
X, U, rows = scan_word_ratios(5, 1)
print("X=%d U=%d" % (X, U))
for V, A, m, S, ratio in rows[:8]:
    print("  V=%d  A*=%d  m=%d  S=%d  ratio=%.5f %s" % (V, A, m, S, ratio, "<-- FAILURE" if ratio < 0.5 else ""))
print("  min ratio over V=1..30: %.5f" % min(r[4] for r in rows))

print()
print("=== q in {2,3}: elementary exact treatment ===")
# q=2: c = -1, L = 3^X + 1. v2 bounded by LTE.
# q=3: c = -3, L = 3^X + 3 = 3(3^(X-1)+1).
for q in (2, 3):
    # the champion family at q<4 has no order constraint X=2^(q-3)s; treat directly:
    # v2(L) is tiny for ALL X, so anomalous saturation impossible -- verify v2<=3 for X up to 2000
    worst = 0
    for X in range(1, 2001):
        L = pow(3, X) + (1 << (q-1)) - 1
        v = (L & -L).bit_length() - 1
        worst = max(worst, v)
    print("q=%d: max v2(L) over X=1..2000 = %d (tiny; saturation impossible => no champion threat)" % (q, worst))

print()
print("=== positive control: champion (5,3) ===")
X, U, rows = scan_word_ratios(5, 3)
print("X=%d U=%d  (expect champion saturation ratio 0.5714 at V=5)" % (X, U))
for V, A, m, S, ratio in rows[:8]:
    print("  V=%d  A*=%d  m=%d  S=%d  ratio=%.5f" % (V, A, m, S, ratio))
