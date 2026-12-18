#!/usr/bin/env python3
"""Certify a twenty-even incoming obstruction through the first descent."""
from fractions import Fraction
import argparse
import json
from pathlib import Path


def signed_caps(budget):
    caps = [0]*(budget+1)
    pending = [(0, 0, 0)]
    while pending:
        z, e, q = pending.pop()
        caps[e] = max(caps[e], q)
        if e < budget:
            pending.append((2*z+1, e+1, q))
        if z and z % 3 == 0:
            pending.append((2*z//3, e, q+1))
    for i in range(1, budget+1):
        caps[i] = max(caps[i], caps[i-1])
    return caps


def first_below_shift(x, threshold, e_max, caps):
    seen = set()

    def visit(X, e):
        if X <= threshold:
            return X-1, ""
        if (X, e) in seen:
            return None
        seen.add((X, e))
        pure = [X]
        while pure[-1] % 3 == 0:
            pure.append(2*pure[-1]//3)
        a = len(pure)-1
        if pure[-1] <= threshold:
            return pure[-1]-1, "O"*a
        if e:
            for j in range(a, max(-1, a-caps[e]-1), -1):
                hit = visit(2*pure[j]-1, e-1)
                if hit is not None:
                    return hit[0], "O"*j+"E"+hit[1]
        return None

    hit = visit(x+1, e_max)
    return hit, len(seen)


def largest_contraction(emin, emax):
    best = Fraction(0)
    for f in range(emin, emax+1):
        A = Fraction(2)**f
        while A >= 1:
            A *= Fraction(2, 3)
        while A*Fraction(3, 2) < 1:
            A *= Fraction(3, 2)
        best = max(A, best)
    return best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase-witness", type=Path,
                        default=Path("results/merger-927-restart-pairs.json"))
    parser.add_argument("--budget", type=int, default=20)
    args = parser.parse_args()
    n = json.loads(args.phase_witness.read_text())["unequal_phase"]["start"]
    emax, horizon = args.budget, 165
    caps = signed_caps(emax)
    x, p, A, B, D = n, 0, 1, 0, 1
    precision, nodes, theta = 0, 0, Fraction(0)
    max_outgoing_even = 0
    sites = []
    for a in range(horizon+1):
        if x < n:
            break
        if A < D:
            raise SystemExit("nonexpanding forward coefficient before expected descent")
        if a == horizon:
            raise SystemExit("no strict descent by chosen horizon")
        theta = max(theta, Fraction(B, A))
        max_outgoing_even = max(max_outgoing_even, a-p)
        q0 = 0
        while (x+1)*2**(emax+q0) >= 2*3**q0:
            q0 += 1
        precision = max(precision, q0-p)
        hit, count = first_below_shift(x, n, emax, caps)
        nodes += count
        if hit:
            sites.append([a, hit[0], hit[1]])
        if x % 2:
            x = (3*x+1)//2
            A, B, p = 3*A, 3*B+D, p+1
        else:
            x //= 2
        D *= 2
    ratio = largest_contraction(-max_outgoing_even, emax)
    print(json.dumps({"start": n, "first_descent": [a, x],
                      "descent_coefficient_below_one": A < D,
                      "incoming_even_budget": emax, "signed_caps": caps,
                      "reverse_nodes": nodes, "smaller_visitor_sites": sites,
                      "required_ternary_precision": precision,
                      "max_outgoing_even": max_outgoing_even,
                      "max_forward_offset_over_slope": str(theta),
                      "largest_contraction": str(ratio),
                      "transport_gap_suffices": ratio*(n+theta) < n}, indent=2))


if __name__ == "__main__":
    main()
