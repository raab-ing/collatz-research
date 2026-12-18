"""Find minimum reserve core clocks into the three signed cycle phases."""
import json

LIMIT = 20_000
PHASES = ((-4, "FGG"), (-6, "GFG"), (-9, "GGF"))
P = [1]
for _ in range(LIMIT):
    P.append(3 * P[-1])


def minimum_core(d, s):
    y, t = 1 + d * P[s], 0
    while s:
        if y == 0 or y >= P[s]:
            return None
        if y & 1:
            gap = y - P[s]
            count = (gap & -gap).bit_length() - 1
            y = P[s] + (gap >> count)
            t += count
        else:
            y //= 2
            s -= 1
            t += 1
    return t if y == 1 else None


def main():
    rows = []
    for d, word in PHASES:
        for s in range(LIMIT + 1):
            c = minimum_core(d, s)
            if c is None:
                continue
            rd = []
            for r in range(3):
                g = word[:r].count("G")
                C = 5
                while C < max(c, s + g):
                    C = 3 * C + 2
                R = (C - s - g) // 2
                i, q = C + 3 * R + r, s + 2 * R + g
                rd.append(dict(r=r, clock=i, odd_count=q,
                               slope_above_33_over_32=2**(i + 5) > 33 * 3**q))
            rows.append(dict(shadow=d, core_odd_count=s, minimum_core_clock=c,
                             first_deep_reserve=C, remainders=rd))
    print(json.dumps(dict(max_core_odds=LIMIT, rows=rows), indent=2))


if __name__ == "__main__":
    main()
