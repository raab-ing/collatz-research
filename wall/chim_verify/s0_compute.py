"""
2-adic computation of s0 = log(c)/log(T)  (in Z_2, a unit)
  T = 3^(2^(q-3)),  c = 1 - 2^(q-1),  q >= 4.
Both T,c in 1 + 8Z_2 for q >= 4 (check: T-1 has v2 = q-1 >= 3 hmm q-1>=3 for q>=4 yes;
c - 1 = -2^(q-1), v2 = q-1 >= 3). log series converges; isometry domain.

Method: log(1+x) = sum_{n>=1} (-1)^(n+1) x^n / n, computed mod 2^B.
Term n: write n = 2^a m (m odd). x^n / n = (x^n / 2^a) * m^{-1} mod 2^B.
v2(x^n/n) = n*v2(x) - a >= B  =>  truncate.
Division by 2^a exact because v2(x^n) = n v2(x) >= a whenever term nonzero mod 2^B.
"""
import sys

def v2(n):
    if n == 0: return 10**18
    return (n & -n).bit_length() - 1

def log2adic(u, B):
    """compute log(u) mod 2^B for u in 1+4Z2; u given mod 2^(B+slack) as int"""
    x = (u - 1)  # small int mod 2^big; keep full precision int
    M = 1 << (B + 64)   # working modulus with slack
    x %= M
    ax = v2(x) if x else 10**18
    if ax < 2:
        raise ValueError("outside isometry domain")
    res = 0
    xn = x % M
    n = 1
    sign = 1
    while True:
        val = n*ax - v2(n)
        if val >= B + 32:
            break
        # term = sign * x^n / n   mod 2^(B+64)
        a = v2(n); m = n >> a
        # xn / 2^a : exact since v2(xn) = n*ax >= a (as val >= a? need care when val<B+32 ensures relevance)
        xn_int = xn
        # strip exact low zeros
        assert (xn_int % (1<<a)) == 0 or val >= B+32, "inexact division"
        t = (xn_int >> a) % M
        inv = pow(m, -1, M)
        term = (t * inv) % M
        if sign > 0:
            res = (res + term) % M
        else:
            res = (res - term) % M
        sign = -sign
        n += 1
        xn = (xn * x) % M
    return res % (1 << B)

def Tval(q, B):
    # T = 3^(2^(q-3)) mod 2^B
    return pow(3, 1 << (q-3), 1 << B)

def cval(q, B):
    return (1 - (1 << (q-1))) % (1 << B)

def compute_s0(q, B):
    slack = 64
    BB = B + slack
    T = Tval(q, BB)
    c = cval(q, BB)
    lT = log2adic(T, BB)
    lc = log2adic(c, BB)
    # s0 = lc / lT mod 2^B : lT has exact valuation q-1 (odd part invertible)
    a = v2(lT)
    # strip common valuation: lc/lT = (lc/2^a) / (lT/2^a) hmm both integers mod 2^..
    lT_stripped = lT >> a
    lc_stripped = lc >> a   # exact? v2(lc) = q-1 = a as well -- yes by isometry
    inv = pow(lT_stripped % (1 << B), -1, 1 << B)
    s0 = (lc_stripped % (1 << B)) * inv % (1 << B)
    return s0, lT % (1 << B), lc % (1 << B)

# ---- validation 1: isometry check v2(T^s - c) = v2(s - s0) + q - 1 on random small s
import random
random.seed(1)
print("=== validation: isometry + champion structure ===")
for q in [4,5,6,7]:
    B = 512
    s0, lT, lc = compute_s0(q, B)
    print(f"q={q}: s0 mod 2^64 = {s0 % (1<<64):#x}")
    # check champion q=5 s=3
    if q == 5:
        print("  s0 mod 64 =", s0 % 64, " (expect 3 for champion)   mod 128 =", s0 % 128)
    # random spot checks of the isometry
    Tfull = pow(3, 1 << (q-3), 1 << 400)
    cfull = (1 - (1 << (q-1))) % (1 << 400)
    ok = True
    for _ in range(30):
        s = random.randrange(1, 2000, 2)
        L = (pow(Tfull, s, 1 << 400) - cfull) % (1 << 400)
        vv = v2(L)
        diff = (s - s0) % (1 << 400)
        pred = v2(diff) + q - 1
        if vv != pred:
            ok = False
            print(f"  MISMATCH q={q} s={s}: v2(T^s-c)={vv} pred={pred}")
    print(f"  isometry spot-check (30 random odd s): {'PASS' if ok else 'FAIL'}")

# ---- validation 2: the champion (U,q,V)=(11,5,5) ---
print()
print("=== champion check: q=5, s=3, expect v2(s-s0)=6, v2(L)=10 ===")
q = 5; s = 3; B = 512
s0, _, _ = compute_s0(q, B)
diff = (s - s0) % (1 << 400)
print("v2(3 - s0) =", v2(diff), "(expect 6)")
X = (1 << (q-3)) * s
L = pow(3, X, 1 << 400) + (1 << (q-1)) - 1
print("v2(L) =", v2(L % (1<<400)), "(expect 10)")
