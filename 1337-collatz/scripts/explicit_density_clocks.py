#!/usr/bin/env python3
"""Exact checks for the sharpened step clocks in research/lau-density-clocks.md.

Every numerical inequality used in that note, in exact integer / Fraction
arithmetic. Floats appear only in four display fields, never in a check.
Prints a JSON summary; exits 1 on the first failed check.

Replay: python3 scripts/explicit_density_clocks.py | cmp - results/explicit-density-clocks.json
"""
from fractions import Fraction as F
from math import isqrt
import json
import sys

results = {}


def check(name, cond):
    if not cond:
        print(json.dumps({"FAILED": name}))
        sys.exit(1)
    results[name] = True


# ---------------------------------------------------------------- logarithms
def log_enclosure(y, n):
    """[lo, hi] with lo < log y < hi for rational y > 1 (atanh series, Lau Lemma A.1(2))."""
    r = (y - 1) / (y + 1)
    r2 = r * r
    s, p = F(0), r
    for k in range(n):
        s += p / (2 * k + 1)
        p *= r2
    lo = 2 * s
    hi = lo + 2 * p / ((2 * n + 1) * (1 - r2))
    return lo, hi


l43 = log_enclosure(F(4, 3), 60)      # log(4/3)
l32 = log_enclosure(F(3, 2), 70)      # log(3/2)
l2 = (l43[0] + l32[0], l43[1] + l32[1])           # 2 = (4/3)(3/2)
l3 = (l43[0] + 2 * l32[0], l43[1] + 2 * l32[1])   # 3 = (4/3)(3/2)^2
l6 = (l2[0] + l3[0], l2[1] + l3[1])
l9 = (2 * l3[0], 2 * l3[1])
check("log2 enclosure matches Lau A.1(3)", F(693147180, 10**9) < l2[0] and l2[1] < F(347, 500))
check("log(4/3) enclosure matches (8.1)", F(287682, 10**6) < l43[0])
check("enclosures are tight", l43[1] - l43[0] < F(1, 10**80) and l2[1] - l2[0] < F(1, 10**80))

# derived ratios as intervals
L2 = (l2[0] / l43[1], l2[1] / l43[0])        # log2 / log(4/3)
L6 = (l6[0] / l43[1], l6[1] / l43[0])        # log6 / log(4/3)
lg3 = (l3[0] / l2[1], l3[1] / l2[0])         # log2(3)
inv43 = (1 / l43[1], 1 / l43[0])             # 1/log(4/3)
three43 = (3 / l43[1], 3 / l43[0])           # 3/log(4/3)


def sqrt_hi(q, digits=60):
    sc = 10 ** digits
    u = F(isqrt(q.numerator * sc * sc // q.denominator) + 1, sc)
    assert u * u >= q
    return u


def sqrt_lo(q, digits=60):
    sc = 10 ** digits
    v = F(isqrt(q.numerator * sc * sc // q.denominator), sc)
    assert v * v <= q
    return v


# ----------------------------------------------- Lemma 15.7' (mask failure)
# exp(-M^2/(4D)) with M^2 >= 27 delta ceil(log2 delta), D < 8 delta/5:
# exponent >= (135/32) ceil(log2 delta) >= (135/32) log delta / log 2 > 6 log delta.
check("135/32 > 6 log 2", F(135, 32) > 6 * l2[1])
for d in (256, 257, 1000, 16544, 2**40, 2**344 + 1):
    check(f"d_hi - 1 < 8 delta/5 at {d}", 5 * (d + (3 * d) // 5 - 1) < 8 * d)

# ------------------------------------------------ Lemma 8.2' error terms
d0s = 16544  # delta_0
check("12*delta_0 > 5*39705", 12 * d0s > 5 * 39705)
check("e_delta >= 166", (d0s + 99) // 100 == 166)
check("block error ratio < 1/2", F(102, 100) * F(1, 2**398) < F(1, 2) and 12 * 166 > 5 * 398)
check("2*u_0 < 2^-39690", 16 * d0s < 15 * 2**15)
# E + E_s < 2^-39690 + 2^-66177 < min(log 2, log 6 / 3): trivially
check("E+E_s < log 2 and 3(E+E_s) < log 6",
      F(1, 2**39690) + F(1, 2**66177) < l2[0] and 3 * (F(1, 2**39690) + F(1, 2**66177)) < l6[0])
for m in range(1, 400):
    check_val = (3 ** m).bit_length() <= 2 * m      # B0(m) = bitlen(3^m) <= 2m
    if not check_val:
        check(f"B0({m}) <= 2m", False)
results["B0(m) <= 2m for m < 400 (general: 3^m < 4^m)"] = True

# ------------------------------------------------ scales (Lemma 8.1')
check("101^209 > 8*100^209", 101 ** 209 > 8 * 100 ** 209)
check("23000 >= 110*209", 23000 >= 110 * 209)
check("16544 > 2^14", d0s > 2 ** 14)
deltas = [d0s]
for i in range(23000):
    deltas.append(deltas[-1] + (deltas[-1] + 99) // 100)
dJ = deltas[23000]
check("delta_23000 in (2^344, 2^345)", 2 ** 344 < dJ < 2 ** 345)
dsum = sum(deltas)  # delta_Sigma at j = 23000 (sum over i <= j)
check("scale-sum sandwich at 23000",
      101 * dJ - 100 * d0s - 99 * 23000 <= dsum <= 101 * dJ - 100 * d0s)


def lc(d):
    k = (d - 1).bit_length()  # ceil(log2 d) for d >= 2
    return min(isqrt(32 * d * k - 1) + 1, (3 * d) // 5 - 1)


lcsum = sum(lc(d) for d in deltas[:23000])  # sum over i < j
kJ = (dJ - 1).bit_length()
check("ceil(log2 delta_23000) = 345", kJ == 345)
check("1/(sqrt(g)-1) < 401/2  (101*401^2 > 100*403^2)", 101 * 401 ** 2 > 100 * 403 ** 2)
check("ell^c_Sigma < (401/2) sqrt(32 S^2) + j at 23000",
      F(max(0, lcsum - 23000)) ** 2 < F(401, 2) ** 2 * 32 * dJ * kJ)
check("(100 d0 + 99 i)/delta_i decreasing", F(100 * d0s + 99, 100 * d0s) < F(101, 100))
check("(i+1)/delta_i decreasing for i >= 100", F(102, 101) * F(100, 101) < 1)
check("i/sqrt(delta_i) decreasing for i >= 201", 202 ** 2 * 100 < 201 ** 2 * 101)
check("j/S_j < 2^-161 at 23000", 23000 ** 2 * 2 ** 322 < 2 ** 344 * 344)
check("1/S_j < 2^-176 at 23000", 2 ** 352 < 2 ** 344 * 344)

# ------------------------------------------------ rho (Lemma 8.3')
eta = F(100 * d0s + 99 * 23000, 2 ** 344)
jterm = F(2 * 23000 + 2, 2 ** 344)
rho = (101 - eta) * l43[0] - (F(23, 100) + jterm) * l2[1]
check("rho > 28.896", rho > F(28896, 1000))
check("rho > 2", rho > 2)

# ------------------------------------------------ master constants C_s, C_o
s32, s27 = sqrt_hi(F(32)), sqrt_hi(F(27))
ej, e1 = F(1, 2 ** 161), F(1, 2 ** 176)
A_acc = F(401, 2) * s32 + L2[1] * s27 + ej + L2[1] * e1
A_ord = (1 + lg3[1]) * (F(401, 2) * s32 + ej) + L6[1] * (s27 + e1)
conv = sqrt_hi(1 / (rho * l2[0]))
C_s, C_o = A_acc * conv, A_ord * conv
check("C_s < 257", C_s < 257)
check("C_o < 663", C_o < 663)
results["C_s_upper"] = str(round(float(C_s), 4))
results["C_o_upper"] = str(round(float(C_o), 4))

# ------------------------------------------------ zero-change linear clocks (mask floor(delta/8) kept)
r345 = sqrt_hi(F(345, 2 ** 344))  # sqrt(ceil(log2 d)/d) for d > 2^344, decreasing
small_s = (F(401, 2) * s32 * r345 + F(23000, 2 ** 344)) / rho
small_o = (1 + lg3[1]) * small_s
c_s0 = inv43[1] + L2[1] / (8 * rho) + small_s
c_o0 = three43[1] + L6[1] / (8 * rho) + small_o
check("zero-change Syracuse clock < 3.4865", c_s0 < F(34865, 10000))
check("zero-change ordinary clock < 10.4552", c_o0 < F(104552, 10000))
results["zero_change_cs_upper"] = str(round(float(c_s0), 7))
results["zero_change_co_upper"] = str(round(float(c_o0), 7))

# ------------------------------------------------ linear clocks from the sublinear bound at D_A
# u >= (2^(2^163) - 5) log 2 > 2^(2^163 - 1) =: U0; log(U0)/U0 < 2^(164 - 2^163);
# 663 sqrt(log u/u) < 2^(10 + 82 - 2^162) < 2^(-2^161).
check("3 log 2 > 2", 3 * l2[0] > 2)
check("log 2 < 1", l2[1] < 1)
check("663 < 2^10 and 92 - 2^162 < -2^161", 663 < 2 ** 10 and 92 - 2 ** 162 < -(2 ** 161))
check("decimal 3.4760595 above floor + 2^-160", inv43[1] + F(1, 2 ** 160) < F(34760595, 10 ** 7))
check("decimal 10.4281785 above floor + 2^-160", three43[1] + F(1, 2 ** 160) < F(104281785, 10 ** 7))

# ------------------------------------------------ large seed (a >= 2*3^d0), budgets of Prop 7.4
# d0 = 5*2^160. Budgets: t1 < 2^(7*3^d0) t.
check("175/11 < 16", F(175, 11) < 16)
check("212 < 3^d0/11 (as 3^d0 > 2^352)", 212 * 11 < 2 ** 352)
check("2^352 + 5 < 9*3^d0 (as 3^d0 > 2^352)", 2 ** 352 + 5 < 9 * 2 ** 352)
check("66177 < 3^11 <= 3^d0", 66177 < 3 ** 11)
check("buffer: 2*log2/log(4/3) > 4", 2 * L2[0] > 4)
check("buffer: 2*log6/log(4/3) > 12", 2 * L6[0] > 12)
# exact floor range u <= u1 = 9^d0 / (2^14 d0): u ln u <= 9^d0 ln9 / 2^14
check("257^2 ln 9 <= 16 * 2^14", 257 ** 2 * l9[1] <= 16 * 2 ** 14)
check("663^2 ln 9 <= 144 * 2^14", 663 ** 2 * l9[1] <= 144 * 2 ** 14)
# u1 > log(D_A/32): log2 u1 >= d0 log2 9 - 14 - log2 d0 > 2^163 + 1, via 9^5 > 2^9
check("9^5 > 2^9", 9 ** 5 > 2 ** 9)
check("9*2^160 - 14 - 163 > 2^163 + 1", 9 * 2 ** 160 - 177 > 2 ** 163 + 1)
# epsilon_1 = 2^180 3^-d0: 663 * 2^7 * d0 * sqrt(ln 9) < 2^180  <=>  663*2^7*5*sqrt(ln9) < 2^20
check("663*2^7*5*sqrt(ln 9) < 2^20", 663 * 2 ** 7 * 5 * sqrt_hi(l9[1]) < 2 ** 20)
check("257*2^7*5*sqrt(ln 9) < 2^20", 257 * 2 ** 7 * 5 * sqrt_hi(l9[1]) < 2 ** 20)

# ------------------------------------------------ floor clock for all N, seed growing with N
check("257 log(4/3)/log 2 < 107", 257 < 107 * L2[0])
check("663 log(4/3)/log 6 < 107", 663 < 107 * L6[0])
check("(25/11)*107*log 2 < 169", F(25, 11) * 107 * l2[1] < 169)
check("66180 + 4*3^d0 + 1 < 5*3^d0", 66181 < 3 ** 11)
# 2^(2^163 - 1) > 16*3^d0: 2^163 - 1 > 4 + (317/200) d0 (log2 3 < 317/200)
check("log2 3 < 317/200", lg3[1] < F(317, 200))
check("2^163 - 1 > 4 + (317/200)*5*2^160", 2 ** 163 - 1 > 4 + F(317, 200) * 5 * 2 ** 160)

results["all_checks"] = "PASS"
results["count"] = sum(1 for v in results.values() if v is True)
print(json.dumps(results, indent=1))
sys.exit(0)
