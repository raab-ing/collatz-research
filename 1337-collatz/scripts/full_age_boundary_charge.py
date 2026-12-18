"""Exact finite full-age boundary-strand upper bound; no orbit simulation."""

K = D = 128
MOD = 13122  # 2 * 3**8
# q = (A * a + B) / C; last column is the weight in units of 1/32.
ROWS = [(9, -1, 1, 36), (36, -4, 1, 72), (9, -1, 2, 18),
        (27, -5, 2, 54), (27, -1, 1, 27)]
EXTRAS = {(0, 0, 3), (0, 2, 3), (0, 3, 3)}


def bound(extra):
    w = [[0] * MOD for _ in range(D + 1)]
    for k in range(K + 1):
        nine = 9**k
        eight = 8**k
        e = 0
        while (eight << e) < nine * (k + 1)**2:
            e += 1
        first = max(4, min(k + 4, 3 + e))
        scale = nine * 8**(K - k)
        for j, (a, b, c, factor) in enumerate(ROWS):
            if j == 4 and k <= 2:
                continue  # already counted in S_2
            y0, dy = (3, 4) if j == 3 else (1, 2)
            start = ((a * nine * y0 + b) // c) % MOD
            step = (a * nine * dy // c) % MOD
            residues = [start]
            r = (start + step) % MOD
            while r != start:
                residues.append(r)
                r = (r + step) % MOD
            ages = list(range(first, D + 1))
            if extra and (k, j, 3) in EXTRAS:
                ages.append(3)
            for d in ages:
                for r in residues:
                    w[d][r] += factor * scale

    v = [0] * MOD
    for d in range(D, 2, -1):
        v = [(w[d][r] << (D - d))
             + max(v[2 * r % MOD], v[(2 * r - 1) % MOD])
             for r in range(MOD)]
    numerator = max(
        max(v[(8 * m + j) % MOD] for j in range(1, 5))
        + max(v[(8 * m + j) % MOD] for j in range(5, 9))
        for m in range(MOD // 2)
    )
    return numerator, (32 * 8**K) << D


if __name__ == "__main__":
    for label, extra in [("default", False), ("extra-age-three", True)]:
        n, d = bound(extra)
        print(label, n, d)
