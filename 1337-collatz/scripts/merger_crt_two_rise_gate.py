#!/usr/bin/env python3
"""Exact decoder and scaled-ray certificates for two equal rises, cap 28."""
import json
import sys


def decode(d, cutoff):
    """Follow z=-x-1, with x a negative shortcut iterate."""
    z, e, clock = 3**d, 0, 0
    seen = set()
    while z and e <= cutoff and z not in seen:
        seen.add(z)
        if z % 2:
            z, e = (z-1)//2, e+1
        else:
            z = 3*z//2
        clock += 1
    kind = "zero" if z == 0 else "cap" if e > cutoff else "cycle"
    return dict(d=d, kind=kind, clock=clock, evens=e, last=z,
                k=e-d-1 if kind == "zero" else None)


def ray(H, cap):
    """All necessary first-F depths; arbitrary reverse G count."""
    nodes = 0
    max_depth = max(0, 3*(cap-1))
    for j in range(max_depth+1):
        stack = [(H*3**j, 2**j, 0, 0)]
        while stack:
            z, den, e, q = stack.pop()
            nodes += 1
            if q > j and 2**(e+q-j) < 3**(q-j):
                raise ArithmeticError(("contracting ray", H, j, e, q, z, den))
            if e < cap:
                if den > 1:
                    stack.append((z-den//2, den//2, e+1, q))
                else:
                    stack.append((2*z-1, 1, e+1, q))
            if (not j or e) and z % 3 == 0:
                if den > 1:
                    stack.append((z//3, den//2, e, q+1))
                else:
                    stack.append((2*z//3, 1, e, q+1))
    return dict(H=H, cap=cap, max_depth=max_depth, nodes=nodes)


def no_strict_ray(u):
    """Exhaust every possible strictly contracting formal source, no F cap."""
    H, direct, pairs, max_d = 2**u, 0, 0, 0
    for source in range(1, H):
        v, p, e = source, 0, 0
        seen = {}
        while v not in seen:
            if p+e > 1000:
                raise ArithmeticError(("physical cycle was not reached", source))
            seen[v] = p, e
            for j in range(u+1):
                if v == 3**j*2**(u-j):
                    direct += 1
                    if p > j and 2**(e+p-j) < 3**(p-j):
                        raise ArithmeticError(("integer-ray contraction", u, source, v))
            d = u
            while 3**d*2**(p+e) < H*3**p:
                residual = 3**d-v
                if residual >= 0:
                    pairs += 1
                    max_d = max(max_d, d)
                    evens = 0
                    labels = set()
                    while residual and evens <= d-u and residual not in labels:
                        labels.add(residual)
                        if residual % 2:
                            residual, evens = (residual-1)//2, evens+1
                        else:
                            residual = 3*residual//2
                    if not residual and evens == d-u:
                        raise ArithmeticError(("dyadic-ray contraction", u, source, v, d))
                d += 1
            if v % 2:
                v, e = (v+1)//2, e+1
            else:
                v, p = 3*v//2, p+1
        p0, e0 = seen[v]
        if not 3**(p-p0) < 2**(p+e-p0-e0):
            raise ArithmeticError(("noncontracting physical cycle", source, v))
    return dict(H=H, sources=H-1, direct=direct, candidates=pairs, max_d=max_d)


def first_collision_gate():
    """Exclude a 99-odd surplus when the alternate word has <=3 E."""
    cap, scale = 102, 3**99
    counts = [0, 0, 0]
    clocks = [0, 0, 0]

    def visit(n, den, previous, depth):
        label, f, clock = n, 0, 0
        while label and f <= cap:
            if label % 2:
                label, f = (label-den)//2, f+1
            else:
                label = 3*label//2
            clock += 1
        if not label and f <= cap:
            raise ArithmeticError(("possible first offset collision", n, den, f))
        counts[depth] += 1
        clocks[depth] = max(clocks[depth], clock)
        if depth < 2:
            for t in range(previous+1, clock):
                new_den = 3**(t-depth-1)
                visit(n*(new_den//den)+scale*2**t, new_den, t, depth+1)

    visit(scale, 1, 0, 0)
    return dict(odd_gap=99, max_actual_evens=cap,
                alternate_evens=[1, 2, 3], checked=counts,
                maximum_exclusion_clocks=clocks)


def main():
    E = int(sys.argv[1]) if len(sys.argv) == 2 else 28
    if E not in (28, 138, 141):
        raise ValueError("recorded certificate caps are 28, 138 and 141")
    rows = [decode(d, E-1) for d in range(E-2)]
    possible = [(r["d"], r["k"], r["evens"]) for r in rows
                if r["kind"] == "zero" and r["evens"] < E and r["k"] >= 1]
    expected = [(6, 6, 13), (7, 6, 14)]
    if E == 141:
        expected += [(38, 99, 138), (39, 99, 139)]
    if possible != expected:
        raise ArithmeticError(("unexpected two-cut candidates", possible))
    data = dict(E=E, decoded=rows, candidates=possible,
                rays=[ray(64, 14), ray(128, 14)] if E == 28
                else [no_strict_ray(6), no_strict_ray(7)])
    if E >= 138:
        nxt = decode(38, 138)
        if (nxt["kind"], nxt["clock"], nxt["evens"], nxt["k"]) != ("zero", 271, 138, 99):
            raise ArithmeticError(("next candidate", nxt))
        data["next_candidate"] = nxt
        actual = "EEOEEOOEEEOEEEEEEEEEOOEEEEEE"
        alternate = "EEOOOOOOOEEOEEOOEEOEEOEEEEEE"
        def offset(word):
            b = 0
            for i, c in enumerate(word):
                b = b + 2**i if c == "E" else 3*b
            return len(word), word.count("O"), b
        records = [offset(actual), offset(alternate)]
        if records != [(28, 6, 273692115), (28, 12, 273692115)]:
            raise ArithmeticError(("incorrect offset collision", records))
        data["same_offset"] = dict(actual=actual, alternate=alternate, records=records)
    if E == 141:
        data["first_collision_gate"] = first_collision_gate()
    print(json.dumps(data, separators=(",", ":")))


if __name__ == "__main__":
    main()
