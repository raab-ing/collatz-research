"""Deep audit of the c_t non-vanishing lemma on the mechanical boundary branch.

Computes the exact carry recurrence
    3^{w_t} x_t + q_t = 2^t v_t,   x_{t+1} = x_t + c_t 2^t,
    c_t = b_t xor (v_t mod 2)
for the mechanical word w_t = min{w : 3^w > 2^t} to large length (gmpy2).

Also verifies the derived closed form for the 2-adic inverse limit

    X = -sum_{k>=1} 2^{alpha_k} / 3^k   (in Z_2),

alpha_k = 0-indexed position of the k-th 1-bit, against x_t residues.
"""

import json
import sys
import time
from gmpy2 import mpz, powmod


def gen_bits(length):
    """b_t for t=0..length-1, w_t = min{w>=0 : 3^w > 2^t} (w_0 = 0)."""
    bits = []
    W = 0            # W(t) = min{w : 3^w > 2^t}; W(0)=0 by convention
    p3 = mpz(1)      # 3^W
    p2 = mpz(1)      # 2^t
    for t in range(length):
        p2 *= 2                     # now 2^{t+1}
        if p3 > p2:
            Wnew = W                # 3^W > 2^{t+1} already -> W(t+1)=W(t)
        else:
            Wnew = W + 1            # need one more power of 3
            p3 *= 3
        bits.append(Wnew - W)
        W = Wnew
    return bits


def carry(length):
    """Exact carry recurrence -> (c_t list, bits, final x,v,q,w)."""
    bits = gen_bits(length)
    x = mpz(0); v = mpz(0); q = mpz(0); w = 0
    p3 = mpz(1)          # 3^w, w = weight so far
    cs = []
    for t, b in enumerate(bits):
        c = b ^ int(v & 1)
        cs.append(c)
        if c:
            x += mpz(1) << t
        if b:
            q = 3 * q + (mpz(1) << t)
            p3 *= 3
            w += 1
            num = 3 * v + 1 + c * p3      # c*3^{w_t+1}; p3 now = 3^{w_t+1}
        else:
            num = v + c * p3              # c*3^{w_t}; p3 = 3^{w_t}
        assert not (num & 1), f"odd numerator t={t}"
        v = num >> 1
    return cs, bits, x, v, q, w


def series_check(length):
    """Verify x_t == -sum_{k: alpha_k<t} 2^{alpha_k} 3^{-k}  (mod 2^t).

    Returns list of mismatching t (empty => identity confirmed).
    """
    bits = gen_bits(length)
    ones = [i for i, b in enumerate(bits) if b]   # alpha_k, k=1.. (1-indexed below)
    mism = []
    x = mpz(0); v = mpz(0); q = mpz(0); w = 0
    p3 = mpz(1)
    oi = 0  # next one-index to consume
    # incremental series sum mod 2^t is awkward (modulus grows); recompute per check
    check_pts = set(range(1, 65)) | set(range(64, length + 1, 256))
    for t in range(1, length + 1):
        tt = t - 1
        b = bits[tt]
        c = b ^ int(v & 1)
        if c:
            x += mpz(1) << tt
        if b:
            q = 3 * q + (mpz(1) << tt)
            p3 *= 3; w += 1
            num = 3 * v + 1 + c * p3
        else:
            num = v + c * p3
        v = num >> 1
        if t in check_pts:
            mod = mpz(1) << t
            inv3 = powmod(mpz(3), -1, mod)
            s = mpz(0); inv3k = mpz(1)
            for k, a in enumerate(ones, start=1):
                if a >= t:
                    break
                inv3k = (inv3k * inv3) % mod
                s = (s + (mpz(1) << a) * inv3k) % mod
            if ((-s) % mod) != (x % mod):
                mism.append(t)
    return mism


def stats(cs):
    n = len(cs)
    ones = sum(cs)
    best = cur = 0; bestpos = -1; curstart = -1
    for i, c in enumerate(cs):
        if c == 0:
            if cur == 0:
                curstart = i
            cur += 1
            if cur > best:
                best = cur; bestpos = curstart
        else:
            cur = 0
    W = 4096
    wins = [sum(cs[s:s + W]) / W for s in range(0, n - W + 1, W)]
    return {
        "length": n,
        "ones": int(ones),
        "density": ones / n,
        "longest_zero_run": best,
        "longest_zero_run_start": bestpos,
        "window_density_min": min(wins) if wins else None,
        "window_density_max": max(wins) if wins else None,
        "last_zero_run": (lambda cs: (len(cs) - 1 - max(i for i, c in enumerate(cs) if c == 1)) if any(cs) else n)(cs),
    }


def main():
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    t0 = time.time()
    cs, bits, x, v, q, w = carry(T)
    st = stats(cs)
    st["seconds"] = round(time.time() - t0, 2)
    st["x_bits"] = int(x).bit_length()
    print(json.dumps(st, indent=2))
    with open("data/cst-ct-deep-audit.json", "w") as f:
        json.dump({"stats": st, "digits": "".join(map(str, cs))}, f)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "series":
        t0 = time.time()
        mism = series_check(int(sys.argv[1]) if len(sys.argv) > 1 else 2000)
        print("series mismatches:", mism[:20], "count:", len(mism), "sec:", round(time.time() - t0, 1))
    else:
        main()
