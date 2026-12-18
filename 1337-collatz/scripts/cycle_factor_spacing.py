"""Replay a rational control for the repeated-factor diameter bound."""
from collections import Counter
from fractions import Fraction
from math import gcd

WORD = (
    "211121212211211121221112222112121111112222122212221211222212222212121222"
    "222222222212212222122211111121221212212221221222222212111122121112112222"
    "212121222122222122121211212112222222212222121111122122112122121121212122"
    "221222211121221222221122122112212212122212221212112122122112211112111212"
    "111122221221112221"
)
a = tuple(map(int, WORD))
r, s = len(a), sum(a)
D = 2**s - 3**r
nums = []
for i in range(r):
    k = 0
    N = 0
    for j in range(r):
        N += 3**(r-1-j) * 2**k
        k += a[(i+j) % r]
    nums.append(N)
bounds = []
for ell in range(r):  # no length >= r can repeat in this primitive word
    count = Counter((a+a)[i:i+ell] for i in range(r))
    for u, m in count.items():
        if m < 2:
            continue
        k = sum(u)
        L = 2**(k+1)
        for j, e in enumerate(u, 1):
            k -= e
            L = max(L, 3**j * 2**(k+1))
        bounds.append(((m-1)*L, u, m))
required, factor, multiplicity = max(bounds)
width = Fraction(max(nums)-min(nums), D)
print("Odd period and total halving count:", r, s)
print("Distinct phase values:", len(set(nums)))
print("Reduced denominator:", D//gcd(D, nums[0]))
print("Diameter lies between", width.numerator//width.denominator,
      "and", width.numerator//width.denominator+1)
print("Maximum repeated-factor lower bound:", required)
print("Factor and multiplicity:", "".join(map(str,factor)), multiplicity)
