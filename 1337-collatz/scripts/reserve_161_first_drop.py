"""Refine the 27 capped entrances for a first drop at clock 163."""
import json
import sys
from pathlib import Path

C, L, S = 161, 163, 101
P = [2**i for i in range(L + 1)]
Q = [3**i for i in range(S + 3)]


def score_ceiling():
    best = [[None] * (S + 1) for _ in range(C + 1)]
    best[C][S] = 0
    for i in range(C - 1, -1, -1):
        for q in range(min(i, S) + 1):
            if P[i] < Q[q]:
                continue
            f = best[i + 1][q]
            g = best[i + 1][q + 1] if q < S else None
            options = [g] if g is not None else []
            if f is not None:
                options.append(f + P[L - i - 1] * Q[q])
            best[i][q] = max(options, default=None)
    return best


def scan(r0, s0, a0, cap):
    todo = [(r0, s0, a0)]
    nodes, highest = 0, 0
    while todo and nodes < cap and highest < S:
        r, s, a = todo.pop()
        nodes += 1
        highest = max(highest, s)
        if not r:
            continue
        m = a % 3
        if r + s > S and m != P[r] % 3:
            todo.append((r - 1, s, a - P[r - 1]))
        if m == 0:
            todo.append((r - 1, s + 1, a // 3))
    status = "hit" if highest == S else "cap" if todo else "excluded"
    return nodes, highest, status


def main(cap):
    old = json.loads(Path("results/reserve-161-even-budget.json").read_text())
    best = score_ceiling()
    rows = []
    for gate in old["rows"]:
        if gate["status"] != "capped":
            continue
        k, form, j = (gate[x] for x in ("k", "form", "j"))
        word = "F" * (C - k) + ("G" * j + "F" if form == 1 else "GF" + "G" * j + "F")
        q, score = 0, 0
        for i, step in enumerate(word, 1):
            if step == "G":
                q += 1
            else:
                score += P[L - i] * Q[q]
            if P[i] < Q[q]:
                raise RuntimeError("entrance is not before a first crossing")
        tail = best[len(word)][q]
        us = [u for u in range(1, 8) if tail is not None
              and score + tail >= P[L] - 4 + 4 * u * Q[S + 2]]
        r = C - len(word)
        k0 = k if form == 1 else k - 2
        a = (P[k0] - 1) // Q[q] - P[r]
        nodes, highest, status = scan(r, q, a, cap)
        rows.append(dict(k=k, form=form, j=j, score_admissible_u=us,
                         visited_nodes=nodes, highest_odd_count=highest, status=status))
    print(json.dumps(dict(C=C, L=L, needed_odd_count=S,
                          per_entrance_node_cap=cap, rows=rows), indent=2))


if __name__ == "__main__":
    cap = int(sys.argv[1]) if len(sys.argv) > 1 else 1000000
    if cap < 1:
        raise SystemExit("node cap must be positive")
    main(cap)
