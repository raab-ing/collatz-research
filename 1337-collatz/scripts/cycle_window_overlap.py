"""Compare overlap discrepancies by direct lifting and centered modular residues."""
from contextlib import redirect_stdout
from io import StringIO
from fractions import Fraction
from math import gcd

with redirect_stdout(StringIO()):
    from cycle_factor_spacing import D, a, nums
    from cycle_window_congruences import coefficients


def replay(word, numerators, denominator, horizons, coeff):
    r = len(word)
    g = gcd(denominator, numerators[0])
    b = denominator // g
    z = [n//g for n in numerators]
    print(f"period {r}; halving total {sum(word)}; denominator bit length {b.bit_length()}")
    print("H: nonzero seams; longest agreeing run; floor(1000 * max normalized error)")
    for H in horizons:
        ys, ks, us = [], [], []
        for i in range(r):
            k, offset = coeff(i, H)
            m = 1 << (k+1)
            c = (((1 << k)-offset)*pow(3**H, -1, m)) % m
            y = c + m*((2*(z[i]-b*c)+b*m)//(2*b*m))
            u, rem = divmod(b*y-z[i], m)
            if rem:
                raise ArithmeticError(("nonexact scaled error", H, i))
            res = (-z[(i+H)%r]*pow(2*3**H, -1, b)) % b
            if u != (res if 2*res < b else res-b):
                raise ArithmeticError(("direct versus modular error", H, i))
            ys.append(y)
            ks.append(k)
            us.append(u)
        seams = []
        for i in range(r):
            j = (i+1)%r
            d = word[i]
            q, rem = divmod(2**word[(i+H)%r]*us[j]-3*us[i], b)
            step, odd_rem = divmod(3*ys[i]+1, 2**d)
            if rem or odd_rem or step % 2 == 0 or ys[j]-step != (1 << (ks[i]-d+1))*q:
                raise ArithmeticError(("actual versus modular overlap", H, i))
            seams.append(q != 0)
        count = sum(seams)
        last = seams.index(True)
        run = best = 0
        for t in range(1, r+1):
            run = 0 if seams[(last+t)%r] else run+1
            best = max(best, run)
        if 2*3**best >= b:
            raise ArithmeticError(("zero-run bound", H))
        peak = Fraction(2*max(map(abs, us)), b)
        print(f"{H}: {count}; {best}; {(1000*peak).__floor__()}")


def small_coeff(i, h):
    k = c = 0
    for j in range(h):
        c = 3*c + (1 << k)
        k += (1, 3)[(i+j)%2]
    return k, c


replay((1, 3), (5, 11), 7, range(1, 7), small_coeff)
replay(a, nums, D, (1, 2, 4, 8, 13, 14, 16, 32, 64, len(a)), coefficients)
