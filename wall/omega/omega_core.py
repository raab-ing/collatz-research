"""Exact machinery for Hypothesis Omega (one-defect uniform realizer floor).

Hypothesis Omega (de Jesus, realizer-floors-v1):
    log2 m(1^U q 1^V) >= beta * S for all U,V >= 1, q >= 2,
where S = U + q + V and beta > 1/2 is uniform.

Exact reduction (proved in REDUCTION.md):
    With X = U+1 and M = q+V, the least realizer is m = 2^X A* - 1 where
    A* is the least positive residue of 3^{-X}(1 - 2^{q-1}) mod 2^M.
    The threat cases are anomalous valuations v2(a 3^X + 2^{q-1} - 1) >= q+V
    with small a.
"""
from math import log2

def least_residue(X, q, V):
    """Least positive A with 3^X A == 1 - 2^(q-1) (mod 2^(q+V)). Exact."""
    M = q + V
    mod = 1 << M
    c = (1 - (1 << (q - 1))) % mod
    inv3X = pow(pow(3, X, mod), -1, mod)
    return (inv3X * c) % mod or mod  # positive rep; 0 impossible since c odd

def realizer_bits(X, q, V):
    """Exact bit length log2-ish of least realizer m = 2^X A* - 1."""
    A = least_residue(X, q, V)
    m = (1 << X) * A - 1
    return m.bit_length(), m, A

def ratio(X, q, V):
    """log2 m / S exactly comparable: returns float ratio (bit-length based)."""
    bl, m, A = realizer_bits(X, q, V)
    U = X - 1
    S = U + q + V
    # refine one fractional bit using top of m
    return bl / S, bl, S, A, m

def scan_fixed_Xq(X, q, Vmax):
    """Scan all V in [1, Vmax] for fixed X,q in O(Vmax) using nested residues.

    A*(V) is the reduction mod 2^(q+V) of the full residue mod 2^(q+Vmax).
    Yields (V, A*, bitlength_of_m).
    """
    Mmax = q + Vmax
    mod = 1 << Mmax
    c = (1 - (1 << (q - 1))) % mod
    inv3X = pow(pow(3, X, mod), -1, mod)
    Afull = (inv3X * c) % mod
    for V in range(1, Vmax + 1):
        smallmod = 1 << (q + V)
        A = Afull % smallmod
        if A == 0:
            A = smallmod
        # m = 2^X A - 1, bit length = X + bitlen(A) - 1 + 1 adjustment-free:
        # 2^X A has bitlen X + A.bit_length(); minus 1 keeps bitlen unless A=1 (power of two boundary)
        bl = X + A.bit_length() - (1 if A == 1 else 0)
        # exact: m = 2^X A - 1; if A=1: m = 2^X - 1 bitlen X; else bitlen X + A.bit_length()
        # check A=1 case: bl should be X. formula above: X + 1 - 1 = X correct.
        # A>1: 2^X A - 1 >= 2^(X + bitlen(A) - 1): bitlen = X + bitlen(A) - 1 + 1? verify small: A=3,X=1: m=5 bitlen 3; X+bitlen(A)=1+2=3 correct without adjustment
        if A != 1:
            bl = X + A.bit_length()
        yield V, A, bl

def verify_orbit(X, q, V, m):
    """Simulate accelerated Syracuse orbit of m and confirm valuation word
    is exactly 1^U q 1^V where U = X-1. Returns (ok, observed_word)."""
    U = X - 1
    x = m
    word = []
    total = U + 1 + V
    for _ in range(total):
        if x % 2 == 0:
            return False, word  # valuation words live on odd inputs
        v = (3 * x + 1).bit_length()
        # v2 exact:
        val = 3 * x + 1
        v2 = (val & -val).bit_length() - 1
        word.append(v2)
        x = val >> v2
    expect = [1]*U + [q] + [1]*V
    return word == expect, word
