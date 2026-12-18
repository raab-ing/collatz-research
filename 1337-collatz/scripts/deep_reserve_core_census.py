"""Exact census of deep-reserve inverse cores and their maximal pure tails."""

import json
import sys


def census(C):
    powers = [3**i for i in range(C + 1)]
    modulus = 1 << C
    w = pow(powers[C], -1, modulus)
    if w % 3 == 0:
        w += modulus
    Z = 1 + (powers[C] * w - 1) // modulus
    multiples = [p * w for p in powers]
    place = [modulus >> i for i in range(C + 1)]
    row = dict(
        C=C,
        w_min=str(w),
        Z_min=str(Z),
        prefixes=0,
        core_words=0,
        nonzero_core_max_s=0,
        nonzero_core_max_s_plus_tail=0,
        early_slope_drops=0,
        early_physical_candidates=0,
        tail_slope_drops=0,
        tail_physical_candidates=0,
    )

    def visit(l, a, s):
        if l:
            row["prefixes"] += 1
            slope_drop = (1 << l) < powers[s]
            row["early_slope_drops"] += slope_drop
            row["early_physical_candidates"] += (
                slope_drop or a + multiples[C - s] < Z * place[l]
            )
        if l == C:
            row["core_words"] += 1
            if a == 0:
                t = C - s
            else:
                t, b = 0, a
                while b % 3 == 0:
                    t += 1
                    b //= 3
                row["nonzero_core_max_s"] = max(row["nonzero_core_max_s"], s)
                row["nonzero_core_max_s_plus_tail"] = max(
                    row["nonzero_core_max_s_plus_tail"], s + t
                )
            slope_drop = (1 << (C + t)) < powers[s + t]
            row["tail_slope_drops"] += slope_drop
            row["tail_physical_candidates"] += (
                slope_drop or ((a + multiples[C - s]) << t) < powers[t] * Z
            )
            return
        visit(l + 1, a - place[l + 1], s)
        if a % 3 == 0:
            visit(l + 1, a // 3, s + 1)

    visit(0, modulus - 1, 0)
    return row


if __name__ == "__main__":
    hs = [int(h) for h in sys.argv[1:]] or [2, 3, 4]
    if any(h < 2 for h in hs):
        raise SystemExit("reserve parameters h must be at least 2")
    print(json.dumps([census(2 * 3 ** (h - 1) - 1) for h in hs], indent=2))
