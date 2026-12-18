"""
Realizer-vs-threshold experiment for general valuation/parity words.

Parity word w[0..j-1] (w[i]=parity of state n_i, inputs). Realizers n mod 2^j
found by triangular bit-lifting. For contracting words (2^j > 3^s):
descent at word end iff n > T = B_j/(2^j - 3^s).

We compute r_w (least residue) and margin r_w/T for many words:
- one-defect controls 1^U q 1^V  (expect margin >= ~3)
- random multi-defect valuation words
- structured families (barely-contracting: 2^j - 3^s small)
"""
import random
from fractions import Fraction

def parity_word_from_valuations(v):
    """valuation word (v_1..v_k) -> parity bits: per step O then (v_i-1) E's.
    bit=1 odd input, 0 even input."""
    w = []
    for vi in v:
        w.append(1)
        w.extend([0] * (vi - 1))
    return w

def realizer_and_threshold(w):
    """Return (r_w mod 2^j, T Fraction or None, j, s, contracting)."""
    j = len(w)
    s = sum(w)
    n = 0
    si = 0   # odd count so far
    B = 0    # additive constant so far (value = (3^si n + B)/2^i)
    mod = 1
    for i in range(j):
        # constraint: bit i of (3^si * n + B) == w[i]   (n known mod 2^i)
        p3 = pow(3, si, 1 << (i + 1))
        base = (p3 * n + B) % (1 << (i + 1))
        if ((base >> i) & 1) != w[i]:
            n += 1 << i
        # transition i: if odd, B <- 3B + 2^i ; s <- s+1
        if w[i] == 1:
            B = 3 * B + (1 << i)
            si += 1
    r_w = n % (1 << j)
    # final affine: T^j(n) = (3^s n + B)/2^j ; descent iff n > B/(2^j-3^s)
    d2 = 1 << j
    n3 = pow(3, s)
    contracting = d2 > n3
    T = Fraction(B, d2 - n3) if contracting else None
    return r_w, T, j, s, contracting, B

def one_defect_parity(U, q, V):
    return parity_word_from_valuations([1]*U + [q] + [1]*V)

if __name__ == '__main__':
    # control: one-defect words, compare with cst_one_defect.m
    import sys
    sys.path.insert(0, 'F:/.dev/math')
    from cst_one_defect import one_defect_realizer
    print('=== control: one-defect (U,q,V) -> parity realizer vs one_defect_realizer.m ===')
    for (U,q,V) in [(11,5,5),(1,3,1),(3,4,1),(2,4,2),(5,8,3)]:
        w = one_defect_parity(U,q,V)
        r_w,T,j,s,con,B = realizer_and_threshold(w)
        try:
            rr = one_defect_realizer(U,q,V)
            mm = rr.m
        except Exception as e:
            mm = f'ERR {e}'
        marg = (Fraction(r_w,1)/T) if (T and r_w>0) else None
        print(f'  1^{U} {q} 1^{V}: j={j} s={s} r_w={r_w} m_cst={mm} contracting={con} margin={float(marg) if marg else None}')
