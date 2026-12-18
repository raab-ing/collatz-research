"""Exact nonzero shadow bound for a fixed post-crest halving depth."""

import argparse
import json
from functools import lru_cache
from merger_27_tail_budget import root


def count(halvings, even_cap):
    d = 2**halvings
    # Labels are integer numerators over d. Stop before following any zero.
    # For a nonzero label, |F(z)| <= (2+d)|z| and |O(z)| = (2/3)|z|.
    # This gives an integer guard on total odds, even without dyadic reduction.
    q_guard = 0
    power, multiplier = 1, (d-1)*(2+d)**even_cap
    while power <= multiplier:
        q_guard += 1
        # Exact bound: 3**q > multiplier*2**q implies size < 1.
        power = 3**q_guard
        multiplier = (d-1)*(2+d)**even_cap*2**q_guard

    @lru_cache(maxsize=None)
    def visit(z, remaining, odd):
        if z == 0:
            return -1
        if odd >= q_guard:
            raise ArithmeticError("nonzero shadow exceeded the size guard")
        best = 0
        if remaining:
            best = max(best, visit(2*z-d, remaining-1, odd))
        if z % 3 == 0:
            best = max(best, 1+visit(2*z//3, remaining, odd+1))
        return best

    q = visit(d-1, even_cap, 0)
    a = q+1
    while 3**(a-q) <= d*2**(a-q):
        a += 1
    return dict(halvings=halvings, incoming_even_cap=even_cap,
                max_odd_before_zero=q, sufficient_rise=a, odd_guard=q_guard)



def short_rise_certificate(bound):
    # Use the actual fixed clock-19 prefix, a prescribed run of a odds,
    # and six forward halvings. The parity class is assumed in the theorem.
    cap, floor, guard = 25, 25, 160
    powers3 = [3**i for i in range(guard + 1)]
    summary = []
    for b in (17, 25):
        total = adverse = 0
        ternary_margin = guard
        max_odds = 0
        for a in range(25, bound):
            u, initial, d12, p0 = root(b, a)
            d = 64*d12
            initial += 63*d12
            base = 4096*d
            shadow_start = 28*d
            nodes = most = errors = 0

            def visit(v, even, odd):
                nonlocal nodes, most, errors
                if odd >= guard:
                    raise ArithmeticError("physical-lift word reached odd guard")
                nodes += 1
                most = max(most, odd)
                den = powers3[odd]
                slope = (u << (even+odd)) - base*den
                if slope < 0 or slope*powers3[floor] + (v-shadow_start)*den < 0:
                    errors += 1
                if even < cap:
                    visit(2*v-d, even+1, odd)
                if v % 3 == 0:
                    visit(2*v//3, even, odd+1)

            visit(initial, 0, 0)
            total += nodes
            adverse += errors
            ternary_margin = min(ternary_margin, p0+floor-most)
            max_odds = max(max_odds, most)
        summary.append(dict(residue=b, rows=bound-25, total_nodes=total,
                            max_incoming_odds=max_odds,
                            min_ternary_margin=ternary_margin,
                            adverse_comparisons=adverse))
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--even-cap", type=int, default=25)
    parser.add_argument("--max-halvings", type=int, default=6)
    parser.add_argument("--short-rises", action="store_true")
    args = parser.parse_args()
    if args.even_cap < 0 or args.max_halvings < 1:
        parser.error("nonnegative even cap and positive halving depth required")
    if args.short_rises:
        if (args.even_cap, args.max_halvings) != (25, 6):
            parser.error("--short-rises uses the fixed two-class certificate at k=6, e=25")
        result = short_rise_certificate(count(6, 25)["sufficient_rise"])
    else:
        result = [count(k, args.even_cap) for k in range(1, args.max_halvings+1)]
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
