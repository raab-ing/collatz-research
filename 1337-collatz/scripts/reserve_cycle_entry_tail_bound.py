"""Bound arbitrary within-reserve tails after the two cycle entry families."""
import json
from pathlib import Path


def exceeds(d, s, C, f=0):
    t = C - s
    left = 3**f * 2**(t + C) * (3**t + d)
    right = 2**f * 3**t * (3**C + 2**C)
    return left > right


def finite_tails(d, s, C, f_cap):
    todo = [(d, 0, 0)]
    nodes = greatest_t = 0
    smaller_not_excluded = []
    while todo:
        b, f, t = todo.pop()
        nodes += 1
        greatest_t = max(greatest_t, t)
        a = 2**(C + f + t) * 3**(C - s - t)
        if not (a >= 3**C and a + 2**C * b > 3**C + 2**C - 1):
            smaller_not_excluded.append([b, f, t])
        if f < f_cap:
            todo.append((2 * b - 1, f + 1, t))
        if t < C - s and b % 3 == 0:
            todo.append((2 * b // 3, f, t + 1))
    return nodes, greatest_t, smaller_not_excluded


def main():
    three = json.loads(Path("results/reserve-three-cycle-matching.json").read_text())
    eleven = json.loads(Path("results/reserve-eleven-cycle-matching.json").read_text())
    a = [(r["shadow"], r["core_odd_count"], r["minimum_core_clock"]) for r in three["rows"]]
    a += [(r["d"], r["s"], r["min_core"]) for r in eleven["rows"]]
    exceptions = []
    for d, s, c in a:
        C = 5
        while C < c:
            C = 3 * C + 2
        if exceeds(d, s, C):
            continue
        caps = {(-36, 23, 53): 1, (-33, 25, 53): 5}
        f = caps[d, s, C]
        nodes, greatest_t, open_states = finite_tails(d, s, C, f)
        exceptions.append(dict(d=d, s=s, C=C, even_cap=f,
                               larger_f_excluded=exceeds(d, s, C, f+1),
                               greater_reserves_excluded=exceeds(d, s, 3*C+2),
                               visited=nodes, max_tail_odds=greatest_t,
                               residual_states=open_states))
    print(json.dumps(dict(core_entries=len(a), exceptions=exceptions), indent=2))


if __name__ == "__main__":
    main()
