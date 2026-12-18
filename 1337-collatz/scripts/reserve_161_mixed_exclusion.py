"""Exclude reserve-161 first crossings using at most 161 odd inverses."""
import json
from reserve_161_core_exclusion import C, reverse

P = [2**i for i in range(257)]
Q = [3**i for i in range(C + 1)]


def check(i, q, d):
    while i > C:
        if d % 2 == 0:
            if not q:
                return "under"
            d = 3 * d // 2
            q -= 1
        else:
            d = (d + 1) // 2
        i -= 1
        if P[i] < Q[q]:
            return "earlier"
    status, _, _, _ = reverse(i, q, d * Q[q])
    return dict(odd_underflow="under", earlier_crossing="earlier",
                wrong_start="wrong", match="match")[status]


def main():
    rows = []
    q = 101
    for i in range(C + 1, 256):
        while P[i] > Q[q]:
            q += 1
        if P[i - 1] < Q[q - 1]:
            continue
        row = dict(clock=i, q=q, candidates=0, earlier=0, under=0, wrong=0, match=0)
        d = 0
        while 2 * d > -(i - q):
            row[check(i, q, d)] += 1
            row["candidates"] += 1
            d -= 1
        rows.append(row)
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
