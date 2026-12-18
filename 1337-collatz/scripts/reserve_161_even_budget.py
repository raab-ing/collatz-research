"""Necessary even-budget gate for completed nonzero cores at reserve 161."""

import json
import sys


def valuation(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def entrances():
    for k in range(86, 161, 2):
        for j in range(2, 2 + valuation(k)):
            r = k - j - 1
            a = ((1 << k) - 1) // 3**j - (1 << r)
            yield k, 1, j, j, r, a
        for j in range(1 + valuation(k - 2)):
            r = k - j - 3
            a = ((1 << (k - 2)) - 1) // 3**(j + 1) - (1 << r)
            yield k, 2, j, j + 1, r, a


def scan(gate, node_cap):
    k, form, j, s0, r0, a0 = gate
    need = 84
    b0 = r0 + s0 - need
    if a0 % 3 == pow(2, r0, 3):
        return dict(k=k, form=form, j=j, status="locked")
    if b0 == 0 and a0 % 3:
        return dict(k=k, form=form, j=j, status="forced-even")
    powers = [1 << i for i in range(r0 + 1)]
    residues = [p % 3 for p in powers]
    todo = [(r0, a0, s0, b0)]
    nodes, highest = 0, s0
    while todo and nodes < node_cap and highest < need:
        r, a, s, b = todo.pop()
        nodes += 1
        highest = max(highest, s)
        if not r:
            continue
        amod = a % 3
        if b and amod != residues[r]:
            todo.append((r - 1, a - powers[r - 1], s, b - 1))
        if not amod:
            todo.append((r - 1, a // 3, s + 1, b))
    status = "met-necessary-count" if highest >= need else "capped" if todo else "excluded"
    return dict(k=k, form=form, j=j, initial_evens=b0, visited_nodes=nodes,
                highest_odd_count=highest, status=status)


if __name__ == "__main__":
    cap = int(sys.argv[1]) if len(sys.argv) > 1 else 1000000
    if cap < 1:
        raise SystemExit("node cap must be positive")
    print(json.dumps(dict(C=161, needed_odd_count=84, per_entrance_node_cap=cap,
                          rows=[scan(gate, cap) for gate in entrances()]), indent=2))
