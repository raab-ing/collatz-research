"""Match the eleven phases of the negative-seventeen shortcut cycle."""
import json
from reserve_three_cycle_matching import LIMIT, minimum_core

CYCLE = (-16, -24, -36, -54, -81, -40, -60, -90, -135, -67, -33)


def phases():
    for k, d in enumerate(CYCLE):
        word = []
        for t in range(len(CYCLE)):
            cur, prev = CYCLE[(k - t) % 11], CYCLE[(k - t - 1) % 11]
            if prev == 2 * cur - 1:
                word.append("F")
            elif 3 * prev == 2 * cur:
                word.append("G")
            else:
                raise RuntimeError("invalid signed cycle")
        yield d, "".join(word)


def main():
    rows = []
    for d, word in phases():
        for s in range(LIMIT + 1):
            c = minimum_core(d, s)
            if c is None:
                continue
            checks = []
            for r in range(len(word)):
                g = word[:r].count("G")
                C = 5
                while C < max(c, s + g):
                    C = 3 * C + 2
                R = (C - s - g) // 7
                i, q = C + len(word) * R + r, s + 7 * R + g
                a, b = 2**i, 3**q
                checks.append(dict(remainder=r, first_deep_reserve=C, clock=i, odds=q,
                                   clears_max_offset=(a - b) * 3**C > 136 * b * 2**C))
            rows.append(dict(d=d, s=s, min_core=c, cycle_word=word, checks=checks))
    print(json.dumps(dict(limit=LIMIT, rows=rows), indent=2))


if __name__ == "__main__":
    main()
