"""Compare a landing to its very first odd departure on one dyadic shadow."""
import json
from functools import lru_cache

D = 8192


@lru_cache(maxsize=None)
def odds(z, budget):
    if z == 0:
        raise ArithmeticError("unexpected zero-shadow branch")
    best = odds(2*z-D, budget-1) if budget else 0
    if z % 3 == 0:
        best = max(best, 1+odds(2*z//3, budget))
    return best


def replay(z, word):
    for c in word:
        if c == "F":
            z = 2*z-D
        elif z % 3 == 0:
            z = 2*z//3
        else:
            raise ArithmeticError("illegal shadow odd inverse")
    return z


if __name__ == "__main__":
    cap = 28
    counts = [odds(5461, e) for e in range(cap+1)]
    strict = [e for e, q in enumerate(counts) if 2**(e+q) < 3**q]
    entrance = "FFFFFGFFGFGGF"
    cycle = "GGFFFGGGFGG"
    node = replay(5461, entrance)
    last = replay(node, cycle)
    r = 0
    even, odd = entrance.count("F"), entrance.count("G")
    while 2**(even+odd) >= 3**odd:
        r += 1
        even += cycle.count("F")
        odd += cycle.count("G")
    print(json.dumps(dict(shadow=[5461,D], cap=cap, max_odds=counts,
                          contracting_even_budgets=strict,
                          memoized_nodes=odds.cache_info().currsize,
                          cycle_entrance=entrance, cycle=cycle,
                          entrance_node=[node,D], repeat_endpoint=[last,D],
                          repetitions=r, landing_even_count=even,
                          landing_odd_count=odd,
                          gain_strictly_below_24_over_25=25*2**(even+odd)<24*3**odd),
                     indent=2))
