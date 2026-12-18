"""Regenerate the 24 depth-36 prefixes in the 72-bit experiment."""

import random

r = random.Random(720050)
depth = 36
rows = []
while len(rows) < 24:
    n = r.getrandbits(depth) | 3
    x = 9 * (n // 4 + 1)
    q, marker, evens = 2, 1, 0
    for k in range(2, depth):
        if x % 2 == 0:
            marker = (marker | int(306 * (k + 1) >= 485 * q)) & ~2
            q += 1
            evens = 0
            x = 3 * (x // 2)
        elif marker < 2:
            marker *= 2
            evens += 1
            x = (x + 1) // 2
        else:
            break
        if (
            485 * q <= 306 * (k + 1)
            or evens >= 2
            and evens % 2 == 0
            and 306 * k >= 485 * (q - 1)
        ):
            break
    else:
        rows.append((n, depth, q, x, marker, evens))
assert len({row[0] for row in rows}) == len(rows)
for row in rows:
    print(*row)
