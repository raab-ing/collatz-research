"""Classify the first twelve overdrawn odd counts at reserve 161."""
import json
from reserve_161_core_exclusion import C, reverse

LIMIT = 173
Q = [3**i for i in range(LIMIT + 1)]
P = [2**i for i in range(Q[-1].bit_length())]


def check(i, s, b):
    while i > C:
        if b % 2:
            b = (b + Q[max(0, s - C)]) // 2
        else:
            if not s:
                return "under"
            b = b // 2 if s > C else (3 * b) // 2
            s -= 1
        i -= 1
        if P[i] < Q[s]:
            return "earlier"
    status, _, _, _ = reverse(C, s, b * Q[s])
    return dict(odd_underflow="under", earlier_crossing="earlier",
                wrong_start="wrong", match="match")[status]


def main():
    rows = []
    for q in range(C + 1, LIMIT + 1):
        i = Q[q].bit_length() - 1
        if P[i - 1] < Q[q - 1]:
            continue
        m = Q[q - C]
        row = dict(q=q, clock=i, endpoints=0, earlier=0, under=0, wrong=0, matches=[])
        for b in range(m - 1, (-(i - q) * m) // 2, -2):
            if 2 * b <= -(i - q) * m or b % 3 == 0:
                continue
            row["endpoints"] += 1
            status = check(i, q, b)
            if status == "match":
                row["matches"].append(str(b))
            else:
                row[status] += 1
        rows.append(row)
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
