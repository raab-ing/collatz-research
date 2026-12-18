"""Dyadic shadow census for the half-start before the second fall."""
import json
from functools import lru_cache

from merger_27_one_halving import signed


@lru_cache(maxsize=None)
def census(n, d, e):
    # A node is n/d in lowest dyadic terms. Return the maximum number
    # of odd inverses on a nonzero prefix, and whether zero is reachable.
    if n == 0:
        return 0, True
    best, zero = 0, False
    if e:
        x, dx = (n-d//2, d//2) if d > 1 else (2*n-1, 1)
        best, zero = census(x, dx, e-1)
    if n % 3 == 0:
        x, dx = (n//3, d//2) if d > 1 else (2*n//3, 1)
        count, hit = census(x, dx, e)
        best, zero = max(best, 1+count), zero or hit
    return best, zero


if __name__ == "__main__":
    e = 25
    j = signed(0, e)
    n, d = 3**j, 2**(j+2)
    q, zero = census(n, d, e)
    a = max(1, q-j)
    while 3**(a+j-q) <= 4*2**(a+j-q):
        a += 1
    print(json.dumps(dict(incoming_even_cap=e, localization_clock=j,
                          shadow_numerator=n, shadow_denominator=d,
                          shadow_zero_reachable=zero, max_incoming_odds=q,
                          minimum_sufficient_first_rise=a), indent=2))
