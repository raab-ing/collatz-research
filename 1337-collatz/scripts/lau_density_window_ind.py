#!/usr/bin/env python3
"""Independent, coupling-free lower bound for the H24 Tier 1C window mass M_0.

Quantity (the input `win["M0_lo"]` of `certify_composed_theorem` in
scripts/lau_density_grand33.py):

    M_0(D) = 3^q * P( x_lo < off(W_{<=D}) <= x_hi,  [off(W_{<=q})]_q = y )

for q = 13, y = 481580, (x_lo, x_hi] = (5978/8192, 5979/8192] and the level-0
block length D = 16544.  Here W is an i.i.d. word of Geometric(1/2) letters on
{1, 2, ...} and off(a_1..a_n) = sum_i 3^(i-1) 2^-(a_1+...+a_i) (Lau, Section 3).
Write F_n(x) = P(off(W_{<=n}) <= x).

Facts used (all elementary except (L4), which is Lau's Lemma 4.3):
  (L1) off(a w') = 2^-a (1 + 3 off(w')), so for n >= 2 and x > 0
       F_n(x) = sum_{a >= 1} 2^-a F_{n-1}((2^a x - 1)/3), with F_{n-1}(v) = 0 for v <= 0;
       for n = 1 the right side, with F_0 = 0 on (-oo, 0] and 1 on (0, oo), is <= F_1(x).
  (L2) For n >= 1 and 0 < u < 1/2: F_n(u) = F_n(2u)/2 (a_1 = 1 forces off >= 1/2).
  (L3) F_n is nondecreasing in x, and nonincreasing in n (prefix offsets grow).
  (L4) Lau, Lemma 4.3: P(off(W_{<=n}) >= x) <= 7/(x+2) for all n, x >= 0,
       hence F_n(x) >= base(x) := 1 - 7/(x+2).
  (L5) Splitting off the first q letters w, with wt(w) = 3^q 2^-deg(w):
       M_0(D) = sum_{|w|=q, [off w]_q = y} wt(w) (F_{D-q}(u_hi) - F_{D-q}(u_lo)),
       u = (x - off(w))/wt(w); every term is >= 0, so any subset of words gives a lower bound.

Tables on a grid xi_k = n_k/S of [1/2, 2^MT] (scale SC = 2^48, step functions):
  LOWER L: start from base, iterate L <- max(L, T_lo L) (floor grid index, floor
    rounding, base above the grid, an analytic lower bound for letters a > AREL).
    By induction on D with (L1)-(L4), every iterate satisfies L <= F_D for all D >= 0.
    The script re-certifies the final L directly: L <= max(base, T_lo L) at every grid
    point, recomputed by a separate plain loop; that inequality alone implies
    L <= F_D for every D by induction on D.
  UPPER U: U^(1) = 1 >= F_1; U^(n) = min(1, T_hi U^(n-1)) (ceil grid index, ceil
    rounding, 1 above the grid, tail 2^-AREL).  By induction U^(n) >= F_n, and by
    (L3) U^(n) >= F_D for all D >= n.  No coupling or supersolution lemma is used.
    A coarse-to-fine cascade prolongs tables by floor index (lower) and ceil index
    (upper), which preserves both properties; each sweep counts as one level.
Evaluation: per word, F(u_hi) - F(u_lo) >= lo(u_hi) - hi(u_lo), optionally after
unfolding (L1) up to DEPTH more letters.  Valid when D - q - DEPTH >= N_LEVELS.

Arithmetic: integers and Fractions only; the sweeps pack 64-bit lanes into Python
integers (each lane stays below 2^50, asserted through max(table) <= SC).
Replay:  python3 scripts/lau_density_window_ind.py | cmp - results/lau-density-window-ind.json
"""
import bisect
import hashlib
import json
import sys
from array import array
from fractions import Fraction
from itertools import repeat
from operator import add, itemgetter, rshift

Q, Y_STAR = 13, 481580
X_LO, X_HI = Fraction(5978, 8192), Fraction(5979, 8192)
D_BLOCK = 16544                     # delta0_blk of the composition
S = 1 << 28                         # grid numerators: xi = n / S
SC = 1 << 48                        # table scale
MT = 25                             # grid covers [1/2, 2^MT]
AREL = 13                           # letters a <= AREL use the table; a > AREL analytic
SHCAP = 40                          # total shifts >= SHCAP: lower drops, upper adds ceil(SC/2^sh)
LEVELS = ((1024, 200), (4096, 60), (16384, 64))
DEPTH, DMAX, UCAP, WTH, VCAP = 5, 60, 4000, Fraction(1, 4), 64
SMALL = 2000                        # groups shorter than this use the plain list path
BO = sys.byteorder
assert array('Q').itemsize == 8


def e_of(m):
    """Step exponent on octave [2^m, 2^(m+1)): step = (S/RES) * 2^e."""
    return max(0, m) if m <= 2 else (3 * m) // 2 - 2


def make_grid(res):
    h0 = S // res
    g, n = [], S // 2
    for m in range(-1, MT):
        top = S << (m + 1) if m >= 0 else S
        step = h0 << e_of(m)
        while n < top:
            g.append(n)
            n += step
    g.append(n)
    assert g[0] * 2 == S and g[-1] == S << MT and S in g
    assert all(g[i] < g[i + 1] for i in range(len(g) - 1))
    return g


def base_grid(n):
    """floor(SC * base(n/S)), base(x) = 1 - 7/(x+2) = (x-5)/(x+2), clipped at 0."""
    return max(0, SC * (n - 5 * S) // (n + 2 * S))


def base_letter(p3, a):
    """floor(SC * base(p) / 2^a) for p = p3/(3S): base = (p3 - 15S)/(p3 + 6S)."""
    return max(0, SC * (p3 - 15 * S) // ((p3 + 6 * S) << a))


def tail_lo(n):
    """floor(SC * (2^-AREL - 7/(x 4^AREL))), x = n/S: lower bound for sum_{a>AREL} 2^-a base(p_a),
    since p_a + 2 >= 2^a x / 3 gives base(p_a) >= 1 - 21/(2^a x)."""
    return max(0, SC * ((n << AREL) - 7 * S) // (n << (2 * AREL)))


def letter_target(n, a):
    """For x = n/S and letter a: None if p = (2^a x - 1)/3 <= 0, else (s, P3) with
    P3 = 3 S 2^s p and 2^s p >= 1/2 (s minimal)."""
    r = (n << a) - S
    if r <= 0:
        return None
    s = 0
    while 2 * (r << s) < 3 * S:
        s += 1
    return s, r << s


def make_plan(grid):
    G, nmax = len(grid), grid[-1]
    g3 = [3 * v for v in grid]
    c_lo = [tail_lo(n) for n in grid]
    c_hi = [-(-SC >> AREL)] * G
    groups = {}
    for a in range(1, AREL + 1):
        cur, ks = None, []
        for k, n in enumerate(grid):
            r = (n << a) - S
            if r <= 0:
                continue
            s = 0
            while 2 * (r << s) < 3 * S:
                s += 1
            p3 = r << s
            if p3 > 3 * nmax:
                assert s == 0
                c_lo[k] += base_letter(p3, a)
                c_hi[k] += -(-SC >> a)
                continue
            sh = a + s
            if sh >= SHCAP:
                c_hi[k] += -(-SC >> sh)
                continue
            if s != cur:
                assert (a, s) not in groups
                cur, ks = s, []
                groups[(a, s)] = [k, ks]
            assert k == groups[(a, s)][0] + len(ks)
            ks.append(p3)
    for key, (k0, ks) in groups.items():
        groups[key] = [k0, [bisect.bisect_right(g3, p) - 1 for p in ks], [bisect.bisect_left(g3, p) for p in ks]]
    big, small, nel = [], [], 0
    for (a, s), (k0, il, ih) in sorted(groups.items()):
        n, sh = len(il), a + s
        nel += n
        if n >= SMALL:
            ones = int.from_bytes(array('Q', [1] * n).tobytes(), BO)
            big.append((k0, sh, itemgetter(*il), itemgetter(*ih),
                        ones * ((1 << (64 - sh)) - 1), ones * ((1 << sh) - 1)))
        else:
            small.append((k0, k0 + n, sh, il, ih))
    pack = lambda v: int.from_bytes(array('Q', v).tobytes(), BO)
    return dict(G=G, big=big, small=small, C_LO=pack(c_lo), C_HI=pack(c_hi), nel=nel)


def unpack(x, G):
    b = array('Q')
    b.frombytes(x.to_bytes(8 * G, BO))
    return b.tolist()


def sweep_lo(L, P):
    acc = P["C_LO"]
    for k0, sh, gl, gh, mask, addc in P["big"]:
        x = int.from_bytes(array('Q', gl(L)).tobytes(), BO)
        acc += ((x >> sh) & mask) << (64 * k0)
    T = unpack(acc, P["G"])
    for k0, k1, sh, il, ih in P["small"]:
        T[k0:k1] = map(add, T[k0:k1], map(rshift, map(L.__getitem__, il), repeat(sh)))
    L = list(map(max, L, T))
    assert max(L) <= SC
    return L


def ceil_shift(v, sh):
    return -((-v) >> sh)


def sweep_hi(U, P):
    acc = P["C_HI"]
    for k0, sh, gl, gh, mask, addc in P["big"]:
        x = int.from_bytes(array('Q', gh(U)).tobytes(), BO)
        acc += (((x + addc) >> sh) & mask) << (64 * k0)
    T = unpack(acc, P["G"])
    for k0, k1, sh, il, ih in P["small"]:
        T[k0:k1] = map(add, T[k0:k1], map(ceil_shift, map(U.__getitem__, ih), repeat(sh)))
    U = list(map(min, T, repeat(SC, len(T))))
    assert min(U) >= 0
    return U


def plain_T(grid, V, upper):
    """Direct per-point evaluation of T_lo (upper=False) or T_hi (upper=True), written
    independently of the packed sweeps (own index search, own constants)."""
    nmax, out = grid[-1], []
    for n in grid:
        acc = -(-SC >> AREL) if upper else tail_lo(n)
        for a in range(1, AREL + 1):
            t = letter_target(n, a)
            if t is None:
                continue
            s, p3 = t
            if p3 > 3 * nmax:
                acc += -(-SC >> a) if upper else base_letter(p3, a)
                continue
            sh = a + s
            if sh >= SHCAP:
                acc += -(-SC >> sh) if upper else 0
                continue
            if upper:
                c = -((-p3) // 3)                       # ceil(p') in units of 1/S
                acc += ceil_shift(V[bisect.bisect_left(grid, c)], sh)
            else:
                acc += V[bisect.bisect_right(grid, p3 // 3) - 1] >> sh
        out.append(min(acc, SC) if upper else acc)
    return out


def build_tables():
    grid = L = U = None
    levels, n_sweeps = [], 0
    for res, ns in LEVELS:
        g = make_grid(res)
        P = make_plan(g)
        b0 = [base_grid(n) for n in g]
        if grid is None:
            L, U = b0, [SC] * len(g)
        else:
            L = [max(b0[k], L[bisect.bisect_right(grid, n) - 1]) for k, n in enumerate(g)]
            U = [U[bisect.bisect_left(grid, n)] for n in g]
        grid = g
        for _ in range(ns):
            L = sweep_lo(L, P)
        for _ in range(ns - 1):
            U = sweep_hi(U, P)
        U_prev = U
        U = sweep_hi(U, P)
        assert U == plain_T(grid, U_prev, True), "packed upper sweep disagrees with plain T_hi"
        n_sweeps += ns
        levels.append({"res": res, "sweeps": ns, "grid_points": len(g), "table_terms_per_sweep": P["nel"]})
    T = plain_T(grid, L, False)
    assert all(L[k] <= max(base_grid(n), T[k]) for k, n in enumerate(grid)), "lower certificate fails"
    assert all(l <= u for l, u in zip(L, U))
    return grid, L, U, levels, n_sweeps + 1


def make_evaluator(grid, L, U):
    """Step-function bounds: lo(u) <= F_D(u) for every D >= 1; hi(u) >= F_D(u) for D >= n_levels;
    diff(ul, uh, depth) <= F_n(uh) - F_n(ul) whenever n - depth >= n_levels."""
    nmax = grid[-1]

    def lo(u):
        if u <= 0:
            return Fraction(0)
        s = 0
        while u < Fraction(1, 2):
            u *= 2
            s += 1
        t = u * S
        if t >= nmax:
            b = 1 - Fraction(7) / (u + 2)
            return max(Fraction(L[-1], SC), b) / (1 << s)
        j = bisect.bisect_right(grid, t.numerator // t.denominator) - 1
        return Fraction(L[j], SC << s)

    def hi(u):
        if u <= 0:
            return Fraction(0)
        s = 0
        while u < Fraction(1, 2):
            u *= 2
            s += 1
        t = u * S
        if t > nmax:
            return Fraction(1, 1 << s)
        j = bisect.bisect_left(grid, -((-t.numerator) // t.denominator))
        return Fraction(U[j], SC << s)

    def diff(ul, uh, depth):
        if uh <= 0 or uh <= ul:
            return Fraction(0)
        if ul <= 0:
            return lo(uh)
        d = max(Fraction(0), lo(uh) - hi(ul))
        if depth == 0 or uh - ul >= WTH or ul > VCAP:
            return d
        acc = Fraction(0)
        for a in range(1, 80):
            vh = (uh * (1 << a) - 1) / 3
            if vh <= 0:
                continue
            vl = (ul * (1 << a) - 1) / 3
            if vl > VCAP:
                break
            acc += diff(vl, vh, depth - 1) / (1 << a)
        return max(d, acc)

    return lo, hi, diff


def window_words():
    """Distinct words w, |w| = q, [off w]_q = y, off(w) < x_hi, deg(w) <= DMAX, pruned when the
    image of x_hi is already beyond UCAP (a subset suffices for a lower bound).
    Returns (w, off(w), wt(w)) with off and the residue recomputed from the definition."""
    M = 3 ** Q
    words, stack = [], [(0, Y_STAR % M, 0, 0, ())]
    while stack:
        i, r, N, deg, w = stack.pop()
        if N * X_HI.denominator >= (X_HI.numerator << deg):
            continue
        if i == Q:
            words.append((w, N, deg))
            continue
        rem = Q - i
        if r % 3 == 0:
            continue
        a = 1 if r % 3 == 2 else 2
        while deg + a + (rem - 1) <= DMAX:
            Nn, dn = (N << a) + 3 ** i, deg + a
            v = Fraction((X_HI.numerator << dn) - Nn * X_HI.denominator, X_HI.denominator * 3 ** (i + 1))
            if v > 0 and v * Fraction(2, 3) ** (rem - 1) > UCAP + 1:
                break
            stack.append((i + 1, (((1 << a) * r - 1) // 3) % (3 ** (rem - 1)), Nn, dn, w + (a,)))
            a += 2
    words.sort()
    assert len({w for w, _, _ in words}) == len(words)
    out = []
    for w, N, deg in words:
        off, dsum = Fraction(0), 0
        for i, a in enumerate(w):
            dsum += a
            off += Fraction(3 ** i, 1 << dsum)
        assert len(w) == Q and dsum == deg and off == Fraction(N, 1 << deg)
        assert (N - pow(2, deg, M) * Y_STAR) % M == 0      # [off(w)]_q = y
        out.append((w, off, Fraction(M, 1 << deg)))
    return out


def main():
    grid, L, U, levels, n_levels = build_tables()
    i1 = grid.index(S)
    gap1 = Fraction(max(U[k] - L[k] for k in range(i1 + 1)), SC)
    lo, hi, diff = make_evaluator(grid, L, U)
    words = window_words()
    m0, m0_up, used, maxdeg = Fraction(0), Fraction(0), 0, 0
    for w, off, wt in words:
        ul, uh = (X_LO - off) / wt, (X_HI - off) / wt
        d = diff(ul, uh, DEPTH)
        if d > 0:
            m0 += wt * d
            used += 1
            maxdeg = max(maxdeg, sum(w))
        m0_up += wt * (hi(uh) - lo(ul))                     # same words, upper (sanity only)

    def dec(x, k):              # floor to k decimals, as a string
        v = x.numerator * 10 ** k // x.denominator
        return f"{v // 10 ** k}.{v % 10 ** k:0{k}d}"

    d_min = Q + DEPTH + n_levels
    assert D_BLOCK >= d_min
    pin = Fraction(m0.numerator * 10 ** 9 // m0.denominator, 10 ** 9)
    assert pin <= m0 and pin > Fraction(576722, 10 ** 9)
    width = X_HI - X_LO
    h = lambda v: hashlib.sha256(" ".join(map(str, v)).encode()).hexdigest()
    out = {
        "name": "Independent coupling-free Tier 1C window certificate",
        "window": {"q": Q, "y_star": Y_STAR, "interval": "(5978/8192, 5979/8192]", "width": str(width)},
        "quantity": "3^q (F_{D,q}(y, x_hi) - F_{D,q}(y, x_lo)), F_{D,q}(r,x) = P(off(W_{<=D}) <= x, [off(W_{<=q})]_q = r)",
        "inputs": {"offset_tail": "Lau Lemma 4.3: P(off(W_{<=n}) >= x) <= 7/(x+2)",
                   "coupling": "none (upper tables iterate F_1 <= 1 for n_levels levels)"},
        "tables": {"S": S, "SC_bits": 48, "xi_max": f"2^{MT}", "AREL": AREL, "SHCAP": SHCAP,
                   "levels": levels, "n_levels": n_levels,
                   "lower_certificate": "L <= max(base, T_lo L) at every grid point (plain recomputation)",
                   "upper_check": "last packed sweep of each level equals plain T_hi",
                   "gap1_ub": dec(gap1 + Fraction(1, 10 ** 9), 9),
                   "sha256_lower": h(L), "sha256_upper": h(U)},
        "evaluation": {"depth": DEPTH, "deg_max": DMAX, "u_cap": UCAP, "unfold_width": str(WTH),
                       "unfold_vcap": VCAP, "words_enumerated": len(words), "words_positive": used,
                       "max_deg_positive": maxdeg},
        "valid_for_D_ge": d_min,
        "composition_D": D_BLOCK,
        "M0_lo_exact": f"{m0.numerator}/{m0.denominator}",
        "M0_lo_dec_lo": dec(m0, 12),
        "density_lo": dec(m0 / width, 6),
        "M0_pin": f"{pin.numerator}/{pin.denominator}",
        "M0_pin_dec": dec(pin, 9),
        "same_words_upper_dec_up": dec(m0_up + Fraction(1, 10 ** 12), 12),
        "ratio_to_published_576722e-9": dec(pin / Fraction(576722, 10 ** 9), 6),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
