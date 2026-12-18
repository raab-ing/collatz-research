#!/usr/bin/env python3
"""Exact B3 ladders for the lowered Fourier constant D_F^eff(A_b = 173/100).

    python3 scripts/lau_density_b3_ladder.py | cmp - results/lau-density-b3-ladder.json

Input: results/lau-density-b3-tables.json (or the path given as the only argument).  For every
height H and class s in {1, 3, 5, 7} that a row below uses, it stores rational upper bounds
(q_H, D_H): q_H is the mean paid mass of Lau (11.1) and Def. 11.6 on the orbit 9^k s mod 2^H plus
the tail (H^2+3H+4)/2^(H+2), and D_H is the range sum of Lemma 13.11(4).  Each stored value is the
larger of the outputs of two independent rigorous programs, orbit25.c and orbaud.c.  The tables
are inputs certified by those programs.  This script checks that every stored value is that
maximum and that all four classes are present, and does not recompute the tables.

Rows (band specs from lane b3-h25, results/specs_multi.json, specs_pub.json, spec_pub_nogeo.json):
  M26  A = 173/100, heights <= 26, multi-threshold B3.5 with the geometric lift;
  M24  A = 173/100, heights <= 24, the same structure;
  P25  A = 173/100, heights <= 25, the published B3.5 structure (no lift, one band at D_*);
  W2   the published H <= 24 ladder (D_F^eff = 10267294567/12500), as a regression row.

Obligations (L = r_hi (D_* - 1); claim Q_m <= L^A for 0 <= m <= J):
  (B0) 1 <= m_1 <= L                                  Lemma 11.15(1) for m <= m_1
  (W)  white factor < 1 for every m >= m_1            B3.1(1), z = 133/3125, t = 32A/(31m)
  per band i (gaps [lo_i, hi_i), height H_i, cutoff eta_i, threshold mu_i):
       g_i = floor(153 lo_i/485) + 1 with the lift (omega < m log2 9 < 485m/153), else 1;
       m_c = max(mu_i, m_1, ceil(153 lo_i/485)) with the lift, else max(mu_i, m_1);
  (C_i) Z_good < 998999/10^6 and Z_exc < 10^-6 for every m >= m_c   B3.2-B3.4, Lemma 14.5
  (B_i) q_i ((m_c-1)/L)^A < 1 if max(m_1+1, g_i) <= m_c-1          Lemma 11.12(1), B3.6
  (F)  (C/2+1) D_F >= 8 D_* + 4C with D_F = r_hi (2 D_* + C); Lemma 14.5 at J_min.
The top band uses w = 485/153 and mu = m_1; the H = 0 band is Lemma 12.10 (q = 0.96338641).

Every decision uses int and fractions.Fraction only.  e and ln are enclosed by rational series with
outward rounding, x^A with A = p/q is compared through integer powers, and printed margins are
rigorous lower bounds rounded towards zero slack.  S_eff = (A log2 D_F + 64/5)/(A - 1/2) is the
tower-engine score used to compare rows; it decides nothing here.
"""
import hashlib
import json
import sys
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path

TABLES = Path(__file__).resolve().parents[1] / "results" / "lau-density-b3-tables.json"


# ---------------------------------------------------------------------------------------------
# exact enclosures of e, ln and x^A
# ---------------------------------------------------------------------------------------------
def floor_grid(x, den):
    return F(x.numerator * den // x.denominator, den)


E_LO = sum(F(1, factorial(k)) for k in range(26))
E_HI = E_LO + F(2, factorial(26))                    # sum_{k >= 26} 1/k! < 2/26!
E_LO_C = floor_grid(E_LO, 10**40)


def exp_lo(y):
    """Lower bound of e^y for y >= 0."""
    assert y >= 0
    k = y.numerator // y.denominator
    f = floor_grid(y - k, 10**40)
    s, t = F(0), F(1)
    for j in range(31):
        s += t
        t = t * f / (j + 1)
    return E_LO_C ** k * s


def exp_neg_up(y):
    """Upper bound of e^-y for y >= 0."""
    assert y >= 0
    if y > 100:                                       # e^-y = 2^(-y/ln 2) <= 2^-floor(y/ln2_hi)
        y = min(y, F(3000))
        return F(1, 2 ** ((y / LN2[1]).numerator // (y / LN2[1]).denominator))
    if y <= 1:
        s, t = F(0), F(1)
        for j in range(13):
            s += t
            t = t * y / (j + 1)
        return 1 / s
    return 1 / exp_lo(y)


def _ln1m(v, N=400, P=10**60):
    """(lower, upper) of -ln(1-v) = sum_{k>=1} v^k/k for 0 <= v <= 1/2."""
    assert 0 <= v <= F(1, 2)
    a, b = v.numerator, v.denominator
    pl = ph = P
    lo = hi = 0
    for k in range(1, N + 1):
        pl = pl * a // b
        ph = -(-ph * a // b)
        lo += pl // k
        hi += -(-ph // k)
    return F(lo, P), F(hi, P) + F(ph, P) * v / ((N + 1) * (1 - v))


LN2 = _ln1m(F(1, 2))


def ln_bounds(x):
    """(lower, upper) of ln x for rational x > 0."""
    assert x > 0
    if x < 1:
        lo, hi = ln_bounds(1 / x)
        return -hi, -lo
    k = max(x.numerator.bit_length() - x.denominator.bit_length() - 1, 0)
    while x >= 2 ** (k + 1):
        k += 1
    u = x / 2 ** k
    lo, hi = _ln1m(1 - 1 / u)
    return k * LN2[0] + lo, k * LN2[1] + hi


def ln_lo(x):
    return ln_bounds(F(x))[0]


def ln_hi(x):
    return ln_bounds(F(x))[1]


def iroot(n, k):
    """floor(n^(1/k)) for integers n >= 0, k >= 1."""
    if n < 2:
        return n
    r = 1 << -(-n.bit_length() // k)
    while True:
        s = ((k - 1) * r + n // r ** (k - 1)) // k
        if s >= r:
            break
        r = s
    while r ** k > n:
        r -= 1
    while (r + 1) ** k <= n:
        r += 1
    return r


def pow_bounds(x, A, d=40):
    """(lower, upper) of x^A on the 10^-d grid, for rational x > 0 and A = p/q > 0."""
    p, q = A.numerator, A.denominator
    num, den = x.numerator ** p * 10 ** (q * d), x.denominator ** p
    lo = iroot(num // den, q)
    top = -(-num // den)
    hi = iroot(top, q)
    if hi ** q < top:
        hi += 1
    return F(lo, 10 ** d), F(hi, 10 ** d)


def pow_lt(base, A, rhs):
    """base^A < rhs exactly (base, rhs > 0, A = p/q > 0)."""
    p, q = A.numerator, A.denominator
    return base.numerator ** p * rhs.denominator ** q < rhs.numerator ** q * base.denominator ** p


assert 9 ** 306 < 2 ** 970                                       # log2 9 < 485/153
assert F(2718281828459045, 10**15) < E_LO_C < E_HI < F(2718281828459046, 10**15)
assert F(693147180559945, 10**15) < LN2[0] < LN2[1] < F(693147180559946, 10**15)
assert F(2302585092994045, 10**15) < ln_lo(10) < ln_hi(10) < F(2302585092994046, 10**15)
assert F(152018, 10**4) < ln_lo(4 * 10**6) < ln_hi(4 * 10**6) < F(152019, 10**4)
assert F(3269017372, 1000) < exp_lo(F(15)) and exp_neg_up(F(15)) < F(30590233, 10**14)
assert ln_lo(F(9)) / ln_hi(F(2)) < F(485, 153)


# ---------------------------------------------------------------------------------------------
# printing (no floats): decimals and three-digit scientific strings, rounded as stated
# ---------------------------------------------------------------------------------------------
def dec(x, d, up=False):
    n = x.numerator * 10 ** d
    v = -(-n // x.denominator) if up else n // x.denominator
    sign, v = ("-" if v < 0 else ""), abs(v)
    return f"{sign}{v // 10 ** d}.{v % 10 ** d:0{d}d}"


def exact_dec(x):
    for d in range(61):
        if (x.numerator * 10 ** d) % x.denominator == 0:
            return dec(x, d) if d else str(x.numerator // x.denominator)
    raise ValueError(x)


def sci(x, up=False):
    """x with three significant digits, rounded down (up=False) or up."""
    if x == 0:
        return "0"
    if x < 0:
        return "-" + sci(-x, not up)
    e = len(str(x.numerator)) - len(str(x.denominator))
    while F(10) ** e > x:
        e -= 1
    while F(10) ** (e + 1) <= x:
        e += 1
    m = x / F(10) ** (e - 2)
    n = -(-m.numerator // m.denominator) if up else m.numerator // m.denominator
    if n == 1000:
        n, e = 100, e + 1
    return f"{n // 100}.{n % 100:02d}e{e:+03d}"


# ---------------------------------------------------------------------------------------------
# tables
# ---------------------------------------------------------------------------------------------
PROGRAMS = ("orbit25", "orbaud")


def load_tables(path):
    raw = path.read_bytes()
    doc = json.loads(raw)
    T, spread = {}, {}
    for e in doc["tables"]:
        H, s = int(e["H"]), int(e["s"])
        v = {p: (F(e[p]["q"]), F(e[p]["D"])) for p in PROGRAMS}
        for i, key in ((0, "q"), (1, "D")):
            a, b = v["orbit25"][i], v["orbaud"][i]
            assert a > 0 and b > 0
            assert F(e[key]) == max(a, b), (H, s, key)
            assert e[key + "_from"] == ("orbit25" if a > b else "orbaud" if b > a else "equal"), (H, s, key)
            d = abs(a - b)
            sp = spread.setdefault(H, [F(0), F(0)])
            sp[i] = max(sp[i], d)
        assert F(e["q"]) > F(H * H + 3 * H + 4, 2 ** (H + 2))      # q includes the c > H tail
        assert s not in T.get(H, {}), (H, s)
        T.setdefault(H, {})[s] = (F(e["q"]), F(e["D"]))
    for H in T:
        assert sorted(T[H]) == [1, 3, 5, 7], (H, sorted(T[H]))     # all four classes, no symmetry
    summary = [dict(H=H, max_abs_dq=sci(spread[H][0], True), max_abs_dD=sci(spread[H][1], True))
               for H in sorted(T)]
    return T, hashlib.sha256(raw).hexdigest(), summary


# ---------------------------------------------------------------------------------------------
# B3 pieces
# ---------------------------------------------------------------------------------------------
W_TOP = F(485, 153)                    # top band: omega < m log2 9 < 485m/153
Z_WHITE = F(133, 3125)                 # white cancellation z
Q_L1210 = 1 - F(3661359, 10**8)        # Lemma 12.10: one passage keeps at most 1 - d_pass
G_GOOD = F(998999, 10**6)
LN_4E6_HI = ln_hi(4 * 10**6)           # Z_exc < 10^-6  <=>  4 m^A e^{-cm} < 10^-6
LN_128_11_HI = ln_hi(F(128, 11))
PB = 38


def paid_mass(H, w, tab):
    """Upper bound on the paid continuation mass Pi_{w+H-2} for every black point with gap >= w,
    rounded up to 10^-40, and the class s attaining the maximum."""
    assert 4 <= H <= 128 and w >= max(680, 16 * H + 100)
    assert (9 * w) // 32 + (H - 1) // 2 <= (5 * w + 16) // 16      # j <= J along the continuation
    assert F(w, 32) - 1 >= (H - 1) // 2                            # and for every larger gap
    y = min(2 * (w // 32), 3000)                                   # perturbation <= 2^-38
    assert y > ln_hi((16384 + 9 * H * 2 ** H) * 2 ** PB)
    r = isqrt(2 * (3 * (w - (H - 1)) - 1))
    assert r >= 1
    vals = {s: q + D / r for s, (q, D) in tab.items()}
    s_max = max(sorted(vals), key=lambda s: vals[s])
    val = vals[s_max] + 4 * exp_neg_up(F(2 * w, 289))
    return F(-(-val.numerator * 10**40 // val.denominator), 10**40), s_max


def lemma145(A, J0):
    """Generalised Lemma 14.5 for every integer J >= J0: (ok, lower bound of the log margin)."""
    marg = F(5 * J0, 512) - (A + 1) * ln_hi(J0) - LN_128_11_HI
    ok = F(32) * A / (31 * J0) <= F(1, 1024) and J0 >= F(512) * (A + 1) / 5 and marg > 0
    return ok, marg


def white(A, m1):
    """White factor e^{-z+13t/4} + (16/11) m^A e^{-5m/512} at m = m_1, nonincreasing in m."""
    t = F(32) * A / (31 * m1)
    assert Z_WHITE > F(13, 4) * t
    v = exp_neg_up(Z_WHITE - F(13, 4) * t) + F(16, 11) * pow_bounds(F(m1), A)[1] * exp_neg_up(F(5 * m1, 512))
    return (t <= F(1, 1024) and m1 >= F(512) * A / 5 and v < 1), v


def contraction(A, mc, hi, Delta, q, eta):
    """Z_good + Z_exc <= 0.999 for every m >= mc and every black boundary point in the band."""
    wfac = W_TOP if hi is None else F(hi, mc)
    rem = 1 - wfac / 4 - eta - F(Delta + 14, 4 * mc)
    assert rem > 0
    J0 = rem.numerator * mc // rem.denominator                     # Lemma 14.5 at J >= floor(rem mc)
    l145, l145_marg = lemma145(A, J0)
    good = pow_lt(1 / rem, A, G_GOOD / q)                          # q rem^-A < 0.998999
    zg = q * pow_bounds(1 / rem, A)[1]
    cg = F(49, 8) * eta ** 2 / (wfac + F(Delta, mc))               # Gaussian rate
    ce = F(37, 800) * eta                                          # exponential rate
    c = min(cg, ce)
    mono = c * mc >= A                                             # m^A e^{-cm} nonincreasing
    exc_marg = c * mc - A * ln_hi(mc) - LN_4E6_HI
    ok = l145 and good and mono and exc_marg > 0
    return dict(ok=ok, rem=rem, J0=J0, l145=l145, l145_marg=l145_marg, good=good, zg=zg, mono=mono,
                exc_marg=exc_marg, branch="gauss" if cg < ce else "exp")


def check_row(spec, T, lift, *, explicit_top=False):
    A, Ds, m1, r_hi, C = spec["A"], spec["D_star"], spec["m_1"], spec["r_hi"], spec["C"]
    L = r_hi * (Ds - 1)
    bands = spec["bands"]
    assert bands[0][2] is None and (bands[0][4] is None or (lift and explicit_top)) and bands[-1][1] == 0
    for a, b in zip(bands, bands[1:]):
        assert a[1] == b[2] and b[1] < b[2]                        # gapless partition of [0, inf)
    if spec["kind"] == "P":                                        # published B3.5 structure
        assert not lift and bands[1][4] == Ds and all(b[4] == m1 for b in bands[2:])
    b0 = 1 <= m1 and m1 <= L
    w_ok, w_val = white(A, m1)
    rows, exact, ok = [], [], b0 and w_ok
    for i, (H, lo, hi, eta, mu) in enumerate(bands):
        eta = F(eta)
        if H == 0:
            q, Delta, s_max = Q_L1210, 0, None
        else:
            q, s_max = paid_mass(H, lo, T[H])
            Delta = H - 2
        g_strict = 153 * lo // 485 + 1 if lift else 1
        g_ceil = -(-153 * lo // 485) if lift else 0
        mu = m1 if i == 0 and mu is None else mu
        mc = max(mu, m1, g_ceil)
        r = contraction(A, mc, hi, Delta, q, eta)
        lo_m = max(m1 + 1, g_strict)
        row = dict(H=H, lo=lo, hi=hi, eta=str(eta), mu=mu, m_c=mc, binding_s=s_max, q_ub=dec(q, 10, True),
                   rem_lb=dec(r["rem"], 8), J0=r["J0"], Z_good_ub=dec(r["zg"], 8, True),
                   Z_good_slack=sci(G_GOOD - r["zg"]), exc_margin=sci(r["exc_marg"]), exc_branch=r["branch"],
                   lemma_14_5_margin=sci(r["l145_marg"]), base_range=None)
        b_ok, blm = True, None
        if lo_m <= mc - 1:
            x = F(mc - 1) / L
            b_ok = pow_lt(x, A, 1 / q)                             # q ((m_c-1)/L)^A < 1
            blm = A * ln_lo(1 / x) - ln_hi(q)
            row.update(base_range=[lo_m, mc - 1], base_log_margin=sci(blm),
                       base_q_rise=sci(pow_bounds(1 / x, A)[0] - q))
        row["ok"] = bool(r["ok"] and b_ok)
        ok = ok and row["ok"]
        rows.append(row)
        exact.append(dict(Z_good_slack=G_GOOD - r["zg"], exc_margin=r["exc_marg"], base_log_margin=blm))
    DF = r_hi * (2 * Ds + C)
    fin_slack = (F(C, 2) + 1) * DF - 8 * Ds - 4 * C
    J_min = (DF.numerator // DF.denominator + 1) // 2
    l145, l145_marg = lemma145(A, J_min)
    ok = ok and fin_slack >= 0 and l145
    return ok, dict(L=L, b0=b0, white_ok=w_ok, white_ub=w_val, bands=rows, exact=exact, DF=DF, final_slack=fin_slack,
                    J_min=J_min, l145=l145, l145_marg=l145_marg)


def certificate(spec, T):
    lift = spec["kind"] == "M"
    ok, r = check_row(spec, T, lift)
    A, DF = spec["A"], r["DF"]
    DF_b = -(-DF.numerator // DF.denominator)
    assert DF == spec["claim"], (spec["id"], DF)
    l2 = ln_bounds(DF)
    log2DF = (l2[0] / LN2[1], l2[1] / LN2[0])
    S = [(A * x + F(64, 5)) / (A - F(1, 2)) for x in log2DF]
    lb = ln_bounds(F(15, 2) * DF_b)
    bands = r["bands"]
    tight = {}
    for key in ("Z_good_slack", "exc_margin", "base_log_margin"):
        i = min((i for i, e in enumerate(r["exact"]) if e[key] is not None), key=lambda i: r["exact"][i][key])
        tight[key] = dict(band=i, H=bands[i]["H"], value=bands[i][key])
        if key == "base_log_margin":
            tight[key]["q_rise"] = bands[i]["base_q_rise"]
    out = dict(
        id=spec["id"], structure=spec["structure"], spec_source=spec["source"], A=str(A), D_star=spec["D_star"],
        m_1=spec["m_1"], r_hi=str(spec["r_hi"]), C=spec["C"],
        heights=sorted({b[0] for b in spec["bands"] if b[0] > 0}),
        D_F_eff=str(DF), D_F_eff_decimal=exact_dec(DF), DF_b=DF_b,
        log2_D_F_eff=[dec(log2DF[0], 6), dec(log2DF[1], 6, True)],
        log2_B_F_at_DF_b=[dec(A * lb[0] / LN2[1], 5), dec(A * lb[1] / LN2[0], 5, True)],
        S_eff=[dec(S[0], 5), dec(S[1], 5, True)],
        checks={"1<=m_1<=L": r["b0"], "white_at_m_1": r["white_ok"], "bands": all(b["ok"] for b in bands),
                "final": r["final_slack"] >= 0, "lemma_14_5_at_J_min": r["l145"]},
        all_ok=bool(ok),
        binding=dict(tight, L_minus_m_1=dec(r["L"] - spec["m_1"], 4), white_ub=dec(r["white_ub"], 8, True),
                     final_slack=dec(r["final_slack"], 2), J_min=r["J_min"],
                     lemma_14_5_at_J_min_margin=dec(r["l145_marg"], 2)),
        bands=bands)
    if lift:
        nok, nr = check_row(spec, T, False)
        out["without_lift_failing_bands"] = [i for i, b in enumerate(nr["bands"]) if not b["ok"]]
    return out


# ---------------------------------------------------------------------------------------------
# rows: (H, lo, hi, eta, mu) per band, top band first; mu = None for the top band
# ---------------------------------------------------------------------------------------------
A173 = F(173, 100)
ROWS = [
    dict(id="M26", kind="M", structure="multi-threshold B3.5 with the geometric lift",
         source="b3-h25 results/specs_multi.json: A=173/100 Hmax=26 Htop=26 [multi-threshold B3.5]",
         A=A173, D_star=661875, m_1=133641, r_hi=F(201914273, 10**9), C=40, claim=F(26729209545467, 10**8),
         bands=[(26, 2098076, None, "547887/100000000", None),
                (26, 2096894, 2098076, "547881/100000000", 661875),
                (26, 2087446, 2096894, "273981/50000000", 661594),
                (26, 2010314, 2087446, "548643/100000000", 659239),
                (25, 1417201, 2010314, "554331/100000000", 639860),
                (22, 86662, 1417201, "602901/100000000", 491020),
                (10, 680, 86662, "325929/50000000", 226829),
                (0, 0, 680, "564603/100000000", 136554)]),
    dict(id="M24", kind="M", structure="multi-threshold B3.5 with the geometric lift",
         source="b3-h25 results/specs_multi.json: A=173/100 Hmax=24 Htop=24 [multi-threshold B3.5]",
         A=A173, D_star=1040238, m_1=211144, r_hi=F(202978379, 10**9), C=40, claim=F(105574941290891, 250000000),
         bands=[(24, 3297474, None, "441459/100000000", None),
                (24, 3295992, 3297474, "441457/100000000", 1040238),
                (24, 3267888, 3295992, "44151/10000000", 1039875),
                (24, 2782590, 3267888, "110639/25000000", 1032837),
                (24, 411364, 2782590, "3693/800000", 911195),
                (10, 680, 411364, "131253/25000000", 358376),
                (0, 0, 680, "365287/100000000", 215747)]),
    dict(id="P25", kind="P", structure="published B3.5 (no lift; band b at D_*, other bands at m_1)",
         source="b3-h25 results/specs_pub.json: A=173/100 Hmax=25 Htop=25 [published structure]",
         A=A173, D_star=978491, m_1=217968, r_hi=F(222759559, 10**9), C=40, claim=F(217972678836649, 500000000),
         bands=[(25, 3024625, None, "465269/50000000", None),
                (24, 663110, 3024625, "448871/100000000", 978491),
                (24, 572091, 663110, "457267/50000000", 217968),
                (19, 14934, 572091, "84673/10000000", 217968),
                (0, 0, 14934, "361741/100000000", 217968)]),
    dict(id="W2", kind="P", structure="published B3.5, the published H <= 24 ladder (regression)",
         source="b3-h25 spec_pub_nogeo.json: published A1.73 (W2 ladder); grand33 DF_b = 821384",
         A=A173, D_star=1777251, m_1=410685, r_hi=F(5777, 25000), C=40, claim=F(10267294567, 12500),
         bands=[(24, 5100528, None, "1/140", None),
                (23, 637566, 5100528, "1/140", 1777251),
                (22, 79695, 637566, "1/200", 410685),
                (21, 9961, 79695, "1/200", 410685),
                (0, 0, 9961, "1/500", 410685)]),
]


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else TABLES
    T, sha, spread = load_tables(path)
    rows = [certificate(spec, T) for spec in ROWS]
    assert all(r["all_ok"] for r in rows)
    assert rows[-1]["DF_b"] == 821384 and dec(F(rows[-1]["D_F_eff"]), 4, True) == "821383.5654"
    print(json.dumps(dict(
        claim="Exact B3 ladders at A_b = 173/100 for the lowered Fourier constant D_F^eff",
        tables=dict(file=path.name, sha256=sha, rule="each value = max(orbit25.c, orbaud.c); all four classes",
                    spread_between_programs=spread),
        DF_b={r["id"]: r["DF_b"] for r in rows},
        rows=rows), indent=2))


if __name__ == "__main__":
    main()
