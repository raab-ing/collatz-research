"""Count first balanced-return cylinders of (x,9x-1) by fixed odd budget."""

from collections import Counter
from fractions import Fraction
import json

MAX_BUDGET = 6


def count_budget(p):
    powers = [3**j for j in range(p+1)]
    modulus = powers[-1]
    bound = 4*p*(p+1)
    layer = Counter({(modulus, 0, 0, 1): 1})
    counts = Counter()
    for h in range(1, bound+1):
        following = Counter()
        for (d, alpha, beta, s), multiplicity in layer.items():
            for e in (0, 1):
                f = (e+d) % 2
                A, B = alpha+e, beta+f
                if A > p or B > p:
                    continue
                left = 9*powers[p-A] if e else 0
                right = powers[p-B] if f else 0
                D = (d+left-right)//2
                lift = (e-s) % 2
                S = (powers[e]*(s+powers[alpha]*lift)+e)//2
                if D == 0:
                    continue
                if A == B and D == powers[p-A]:
                    if A == p:
                        counts[h,S] += multiplicity
                    continue
                if A == B == p and D < 0:
                    continue
                following[D,A,B,S] += multiplicity
        layer = following
        if not layer:
            break
    hist = Counter()
    weights = Counter()
    for (h,s), n in sorted(counts.items()):
        hist[h] += n
        weights[s % modulus] += Fraction(n*modulus, 2**h)
    arg, mass = max(sorted(weights.items()), key=lambda item:item[1], default=(0, Fraction(0)))
    return dict(p=p, clock_bound=bound, hist=sorted(hist.items()),
                max_asymptotic_weight=f"{mass.numerator}/{mass.denominator}",
                at_residue=arg, modulus=modulus)


if __name__ == "__main__":
    print(json.dumps([count_budget(p) for p in range(1, MAX_BUDGET+1)], indent=2))
