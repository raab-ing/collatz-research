"""Directed seed-only replay for the §536 indexed allocation (Collatz dot 2)."""
import json
from fractions import Fraction as F

S = 1 << 256
Q, f, R, rho = 98302844742869129487, 155806322631661416785, 155806322790954082782, 1600

def log_bounds(b):
    lo = sum(2*S // ((2*j+1)*b**(2*j+1)) for j in range(128))
    assert F(2*S*b*b, 257*b**257*(b*b-1)) < 1
    return lo, lo+129

l2, u2 = log_bounds(3)
l32, u32 = log_bounds(5)
assert f > Q
lo, hi = Q*l32-(f-Q)*u2, Q*u32-(f-Q)*l2
assert 0 < lo <= hi < S
e = term = S
for j in range(1, 65):
    term = term*lo//(S*j)
    e += term
m = e // (1 << 176)
assert m == 1537110186367929896248810
r0 = F(3**67, 4900000000*2**74)
assert R > rho-48+128
xi = F(3,2)*F(m,2**80)*r0*r0
K = 85*sum(F(1,32**i) for i in range(32))*2**87*F(9,28)*F(2640709999,10**25)**2/F(3665609,10**6)**2
coefficient = K*(xi-F(1,2**128))*2**21
b = int(coefficient*10**12)
assert b == 90885287249650 and F(b,10**12) < coefficient
assert 90*10**12 < b < 91*10**12
assert b**72 > 2*(90*10**12)**72
assert 21*F(b,10**12*2**1573) < 1
print(json.dumps({"mantissa_numerator":m,"mantissa_denominator_pow2":80,
                  "deletion_debit_pow2":128,"seed_numerator":b,
                  "seed_decimal_denominator":10**12,"seed_denominator_pow2":1573,
                  "log2_gain_lower":"1/72"},indent=2,sort_keys=True))
