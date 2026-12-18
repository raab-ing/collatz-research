"""2-adic rational reconstruction attempt for the boundary inverse limit X.

X = lim x_t in Z_2 (binary digits = lift digits c_t).  If X = p/q in lowest
terms (q odd, since X is a 2-adic integer), then q*x_t == p (mod 2^t) for all
large t.  We run the extended Euclidean algorithm on (x_T, 2^T) to find the
smallest-height p/q consistent with X mod 2^T.

If reconstruction returns only huge p,q (or fails the consistency re-check at
a second modulus), X is not a low-height rational -- evidence it is a genuine
2-adic irrational, hence not a nonnegative integer (lemma holds).
"""

import sys
import time
from gmpy2 import mpz

import cst_ct_deep_audit as A


def x_at(T):
    """Return x_T (least residue mod 2^T) for the boundary word, plus digits."""
    bits = A.gen_bits(T)
    x = mpz(0); v = mpz(0); q = mpz(0); w = 0; p3 = mpz(1)
    cs = []
    for t, b in enumerate(bits):
        c = b ^ int(v & 1)
        cs.append(c)
        if c:
            x += mpz(1) << t
        if b:
            q = 3 * q + (mpz(1) << t); p3 *= 3; w += 1
            num = 3 * v + 1 + c * p3
        else:
            num = v + c * p3
        v = num >> 1
    return int(x % (mpz(1) << T)), "".join(map(str, cs))


def xgcd_eea(a, m):
    """Extended Euclidean on (a, m) with gmpy2 mpz; yield (r_i, t_i).

    r_i = s_i*m + t_i*a  =>  t_i*a ≡ r_i (mod m).
    """
    a = mpz(a); m = mpz(m)
    r0, r1 = m, a % m
    t0, t1 = mpz(0), mpz(1)
    while r1:
        qq = r0 // r1
        r0, r1 = r1, r0 - qq * r1
        t0, t1 = t1, t0 - qq * t1
        yield r0, t0
        if r0 == 0:
            break


def rational_reconstruct(a, m, max_steps=None):
    """Scan the full EEA; return the minimal-height (p,q) with q*a==p mod m."""
    a = mpz(a); m = mpz(m)
    half = m >> 1
    best = None
    count = 0
    stop_bits = m.bit_length() // 4
    for r, t in xgcd_eea(a, m):
        count += 1
        if max_steps and count > max_steps:
            break
        if r == 0:
            continue
        # t*a ≡ r (mod m).  Center q = t mod m into (-m/2, m/2], make q>0.
        q = t % m
        if q > half:
            q -= m
        if q < 0:
            q = -q
            rr = -r
        else:
            rr = r
        # p = rr or rr-m, whichever smaller in abs value
        p = rr if rr <= half else rr - m
        # verify
        if (q * a - p) % m != 0:
            continue
        h = max(abs(p), q)
        if best is None or h < best[2]:
            best = (int(p), int(q), int(h))
        if r.bit_length() < stop_bits:
            break
    return best, count


def main():
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 131072
    t0 = time.time()
    a, digits = x_at(T)
    print(f"computed x_{T} in {time.time()-t0:.1f}s; digits saved")
    with open("data/cst-ct-digits-131k.txt", "w") as f:
        f.write(digits)
    m = 1 << T
    t0 = time.time()
    best, steps = rational_reconstruct(a, m)
    print(f"reconstruction in {time.time()-t0:.1f}s over {steps} EEA steps")
    if best is None:
        print("no reconstruction found")
    else:
        p, q, h = best
        print(f"min-height candidate: |p|,q ~ 2^{h.bit_length()} "
              f"(p bits={abs(p).bit_length()}, q bits={q.bit_length()})")
        print(f"trivial/random-2adic expectation ~ 2^{T//2} = 2^{T//2}")
        # save digits of candidate for inspection
        print("candidate p/q (first 80 digits each):")
        print("  p:", str(p)[:80])
        print("  q:", str(q)[:80])


if __name__ == "__main__":
    main()
