"""Search for a half-period residue collision and display exact controls."""
from math import gcd


def compositions(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for first in range(1, total-parts+2):
            for tail in compositions(total-first, parts-1):
                yield (first, *tail)


def offset(word):
    s = c = 0
    for a in word:
        c = 3*c + 2**s
        s += a
    return c


def first_collision():
    inspected = 0
    for r in range(2, 7):
        for s in range(r, 2*r):
            A, B = 2**s, 3**r
            if A <= B:
                continue
            residues = {}
            for w in compositions(s, r):
                inspected += 1
                c = offset(w)
                z = c % (A+B)
                if z in residues and residues[z] != w:
                    return inspected, residues[z], w
                residues[z] = w
    raise ArithmeticError("no collision in the specified range")


def report(label, u, v):
    if (len(u), sum(u)) != (len(v), sum(v)):
        raise ArithmeticError("the halves do not have equal clocks")
    A, B = 2**sum(u), 3**len(u)
    z = A+B
    c, d = offset(u), offset(v)
    N, D = B*c+A*d, A*A-B*B
    g = gcd(N, D)
    survivor = z//gcd(z, c-d)
    if survivor != gcd(z, D//g):
        raise ArithmeticError("factor formula differs from exact reduction")
    print(f"{label}: U={u}, V={v}")
    print(f"A={A}; B={B}; offsets=({c}, {d}); survivor={survivor}; start={N//g}/{D//g}")


count, u, v = first_collision()
print(f"Compositions inspected: {count}")
report("collision", u, v)
report("same padded suffix", u+(2, 2), v+(2, 2))
report("two unequal paired clocks", (1, 3, 2, 1, 3), (3, 1, 1, 2, 3))
