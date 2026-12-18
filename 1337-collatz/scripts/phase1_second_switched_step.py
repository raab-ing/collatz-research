"""Exact signed rational census two departures after the negative-five lock."""
from fractions import Fraction as Q
from itertools import product
import json

def forward(x, letter):
    return (x + 1) / 2 if letter == "E" else 3*x / 2

def inverse(x, letter):
    return 2*x - 1 if letter == "F" else 2*x / 3

def main():
    rows = []
    lookup = {}
    limit = 300
    lo, hi = -102, 204
    for phase, center in enumerate((-6, -9, -4)):
        for next_bit in "EO":
            suffix = ("O" if phase == 1 else "E") + next_bit
            y = forward(forward(Q(center), suffix[0]), suffix[1])
            for prefix_tuple in product("FG", repeat=2):
                prefix = "".join(prefix_tuple)
                r = inverse(inverse(y, prefix[0]), prefix[1])
                c = suffix.count("O") - prefix.count("G")
                rows.append([phase, suffix, prefix, str(r), c])
                if r.denominator == 1 and (r != center or c != 0):
                    lookup.setdefault((phase, int(r)), set()).add(c)

    hits = []
    visits = 0
    for a in (0, -4, -6, -9):
        for ell in range(lo, hi+1):
            den = 3**max(0, -ell)
            num = a*den - 3**max(0, ell)
            q = 0
            for t in range(limit):
                if num % 2:
                    num = (num+den)//2
                else:
                    num //= 2
                    if den == 1:
                        num *= 3
                    else:
                        den //= 3
                    q += 1
                visits += 1
                if den == 1:
                    b = 2+t-(t+1)//3
                    for c in lookup.get((t%3, num), ()):
                        if q == b+c-ell:
                            hits.append([t, num, c, a, ell])
    print(json.dumps({"clock_limit_exclusive": limit, "ell_range": [lo, hi],
                      "seeds": 4*(hi-lo+1), "visits": visits,
                      "first_omitted_bound_holds": 9**100 > 112*304*8**100,
                      "rows": rows, "alternate_tags": sorted(hits)}, indent=2))

if __name__ == "__main__":
    main()
