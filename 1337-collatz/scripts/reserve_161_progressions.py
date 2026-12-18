"""Compress reserve-161 first-crossing endpoints into progressions."""
import json
import sys
from collections import defaultdict

C, LIMIT, CAP = 161, 185, 100_000
Q = [3**j for j in range(192)]
P = [2**j for j in range(Q[190].bit_length())]


def forward_envelope(limit=LIMIT):
    mm = [{0: (P[C] - 1, P[C] - 1)}]
    for j in range(1, Q[limit].bit_length()):
        dest = {}
        for s, (lo, hi) in mm[-1].items():
            for ss, c in ((s, P[C] * Q[s]), (s + 1, 0)):
                if ss > limit or P[j] < Q[ss]:
                    continue
                x, y = 2 * lo - c, 2 * hi - c
                if ss in dest:
                    u, v = dest[ss]
                    x, y = min(x, u), max(y, v)
                dest[ss] = (x, y)
        mm.append(dest)
    return mm


def join(groups):
    merged = []
    for (s, stride, _), intervals in groups.items():
        intervals.sort()
        lo, hi = intervals[0]
        for x, y in intervals[1:]:
            if x <= hi + stride:
                hi = max(hi, y)
            else:
                merged.append((s, stride, lo, hi))
                lo, hi = x, y
        merged.append((s, stride, lo, hi))
    return merged


def scan(q, i, mm, cap=CAP, singletons=False):
    m = Q[q - C]
    lo, hi = (-(i - q) * m) // 2 + 1, m - 1
    current = []
    for residue in (2, 4):
        a, b = lo + (residue - lo) % 6, hi - (hi - residue) % 6
        if a <= b:
            current.append((q - 1, 3, a // 2, b // 2))
    peak, visits, stop = len(current), 0, i - 1
    for j in range(i - 1, 0, -1):
        if not current:
            break
        if j == C:
            current = [(s, d * Q[s], lo * Q[s] + 1, hi * Q[s] + 1)
                       for s, d, lo, hi in current]
        groups = defaultdict(list)
        for s, stride, lo, hi in current:
            visits += 1
            for bit in (0, 1):
                x = lo + (stride if lo % 2 != bit else 0)
                y = hi - (stride if hi % 2 != bit else 0)
                ss = s - (bit == 0)
                if x > y or ss not in mm[j - 1]:
                    continue
                d = stride
                if bit:
                    z = Q[max(0, s - C) if j > C else s]
                    x, y = (x + z) // 2, (y + z) // 2
                else:
                    mul = 3 if j > C and s <= C else 1
                    x, y, d = mul * (x // 2), mul * (y // 2), mul * d
                a, b = mm[j - 1][ss]
                mul, bias = (P[C] * Q[min(ss, C)], 0) if j > C else (P[C], -P[j - 1])
                jump = mul * d
                x += d * max(0, (a - mul * x - bias + jump - 1) // jump)
                y -= d * max(0, (mul * y + bias - b + jump - 1) // jump)
                if x <= y:
                    if singletons and x == y:
                        d = 1
                    groups[ss, d, x % d].append((x, y))
        current = join(groups)
        if singletons and any(d != 1 and lo == hi for _, d, lo, hi in current):
            canonical = defaultdict(list)
            for s, d, lo, hi in current:
                d = 1 if lo == hi else d
                canonical[s, d, lo % d].append((lo, hi))
            current = join(canonical)
        stop, peak = j - 1, max(peak, len(current))
        if len(current) > cap:
            return dict(q=q, clock=i, peak=peak, visits=visits, stop=stop, status="cap")
    found = any(s == 0 and lo <= 1 <= hi and (1 - lo) % d == 0
                for s, d, lo, hi in current)
    return dict(q=q, clock=i, peak=peak, visits=visits, stop=stop,
                status="match" if found else "excluded")


def main():
    if sys.argv[1:] not in ([], ['--singletons']):
        raise SystemExit('usage: reserve_161_progressions.py [--singletons]')
    singletons = bool(sys.argv[1:])
    first, limit, cap = (185, 190, 400_000) if singletons else (C + 1, LIMIT, CAP)
    mm = forward_envelope(limit)
    rows = []
    for q in range(first, limit + 1):
        i = Q[q].bit_length() - 1
        if P[i - 1] >= Q[q - 1]:
            rows.append(scan(q, i, mm, cap, singletons))
    print(json.dumps(dict(C=C, limit=limit, layer_cap=cap, rows=rows), indent=2))


if __name__ == "__main__":
    main()
