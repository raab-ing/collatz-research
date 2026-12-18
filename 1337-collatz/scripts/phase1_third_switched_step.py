"""Exact signed rational census three departures after the negative-five lock."""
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
    limit = 528
    lo, hi = -180, 360
    min_ratio = Q(2048, 2187)
    periodic = {0, -4, -6, -9}
    x = Q(-16)
    cycle = []
    while x not in periodic:
        cycle.append(int(x))
        periodic.add(int(x))
        x = forward(x, "E" if x % 2 else "O")
    nonperiodic = {}
    for phase, center in enumerate((-6, -9, -4)):
        for tail in product("EO", repeat=2):
            suffix = ("O" if phase == 1 else "E") + "".join(tail)
            y = Q(center)
            for letter in suffix:
                y = forward(y, letter)
            for prefix_tuple in product("FG", repeat=3):
                prefix = "".join(prefix_tuple)
                r = y
                for letter in prefix:
                    r = inverse(r, letter)
                c = suffix.count("O") - prefix.count("G")
                rows.append([phase, suffix, prefix, str(r), c])
                if r.denominator == 1 and (r != center or c != 0):
                    lookup.setdefault((phase, int(r)), []).append((suffix, prefix, c))
                    if r not in periodic:
                        orbit = [int(r)]
                        for _ in range(30):
                            v = orbit[-1]
                            if v in periodic:
                                break
                            orbit.append((v+1)//2 if v % 2 else 3*v//2)
                        nonperiodic[int(r)] = orbit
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
                    for suffix, prefix, c in lookup.get((t%3, num), ()):
                        if q == b+c-ell:
                            hits.append([t, suffix, prefix, num, c, a, ell])
    print(json.dumps({"clock_limit_exclusive": limit, "ell_range": [lo, hi],
        "visits": visits, "cycle": cycle, "cycle_return": int(x),
        "first_omitted_bound_fails": 3**16 * min_ratio**3 > 250*(33*16+34),
        "rows": rows, "nonperiodic_paths": nonperiodic, "alternate_tags": sorted(hits)}, indent=2))

if __name__ == "__main__":
    main()
