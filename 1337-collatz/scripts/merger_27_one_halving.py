"""Exact certificate for the two canonical 27-lift one-halving restarts."""
import json
from functools import lru_cache

from merger_27_tail_budget import root

EVENS = 25
FLOOR = 25
ODD_GUARD = 90


@lru_cache(maxsize=None)
def signed(z, e):
    best = signed(2*z+1, e-1) if e else 0
    if z and z % 3 == 0:
        best = max(best, 1+signed(2*z//3, e))
    return best


@lru_cache(maxsize=None)
def nonzero(z, d, e):
    # z/d in lowest dyadic terms; zero terminates a branch.
    best = 0
    if e:
        v, den = (z-d//2, d//2) if d > 1 else (2*z-1, 1)
        if v:
            best = max(best, nonzero(v, den, e-1))
    if z % 3 == 0:
        v, den = (z//3, d//2) if d > 1 else (2*z//3, 1)
        best = max(best, 1+nonzero(v, den, e))
    return best


def doubled(b, cutoff):
    u, v, d, p = root(b, cutoff)
    u *= 2
    v *= 2
    cap = EVENS-2
    powers = [3**i for i in range(ODD_GUARD)]
    nodes = most = adverse = 0

    def visit(num, e, q):
        nonlocal nodes, most, adverse
        if q >= ODD_GUARD:
            raise ArithmeticError("odd guard reached")
        nodes += 1
        most = max(most, q)
        slope = (u << (e+q))-4096*d*powers[q]
        gap = slope*powers[FLOOR]+(num-28*d)*powers[q]
        adverse += slope < 0 or gap < 0
        if e < cap:
            visit(2*num-d, e+1, q)
        if num % 3 == 0:
            visit(2*num//3, e, q+1)

    visit(v, 0, 0)
    return dict(residue=b, nodes=nodes, max_incoming_odds=most,
                min_ternary_margin=p+FLOOR-most, adverse_comparisons=adverse)


if __name__ == "__main__":
    cut = signed(0, EVENS)
    small_cut = signed(0, EVENS-2)
    rows = [nonzero(3**j, 2**(j+1), EVENS) for j in range(cut+1)]
    print(json.dumps(dict(even_cap=EVENS, exponent_floor=FLOOR,
                          restart_cutoff=cut, doubled_cutoff=small_cut,
                          max_nonzero_odds_by_restart_clock=rows,
                          doubled=[doubled(b, small_cut) for b in (17, 25)]),
                     indent=2))
