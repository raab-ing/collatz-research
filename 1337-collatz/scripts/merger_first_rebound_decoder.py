#!/usr/bin/env python3
"""Exact fixed-surplus classification for a fall and its first odd rebound."""
import json


def rational_entry(k):
    # x_0=(1-3**k)/3**k unshifted; s is the current denominator exponent.
    numer, s, clock = 1-3**k, k, 0
    while s:
        if numer % 2:
            s -= 1
            numer = (numer+3**s)//2
        else:
            numer //= 2
        clock += 1
    if numer < 1:
        raise ArithmeticError(("not a positive integer", k, clock, numer))
    twos = (numer & -numer).bit_length()-1
    odd = numer >> twos
    y = (3*odd+1)//2
    h = clock+twos+1+y.bit_length()-1 if y & (y-1) == 0 else None
    return dict(surplus=k, integer_clock=clock, integer=numer,
                odd_core=odd, successor=y, fall=h)


def word_gaps(h):
    # Decode the normalized offset independently over an odd denominator.
    out, k, upper = [], 1, 2**h-1
    while 3**k <= upper:
        z, d, p = upper, 3**k, 0
        for _ in range(h+1):
            if z % 2:
                z = (z-d)//2
            else:
                z, p = (3*z)//2, p+1
        if z == 0 and p == k+1:
            out.append(k)
        k += 1
    return out


def main():
    rows = [rational_entry(k) for k in range(2, 129)]
    if 3**129 <= 2**100-1:
        raise ArithmeticError("decoder comparison omitted a possible surplus")
    by_fall = []
    for h in range(1, 101):
        expected = ([1] if h >= 2 else []) + [r["surplus"] for r in rows if r["fall"] == h]
        got = word_gaps(h)
        if got != expected:
            raise ArithmeticError(("offset classification disagrees", h, expected, got))
        if len(got) > 1:
            by_fall.append([h, got])
    for a, b in zip(rows[::2], rows[1::2]):
        if (a["integer_clock"], a["integer"]) != (b["integer_clock"], b["integer"]):
            raise ArithmeticError(("even-odd pair did not coalesce", a, b))
    print(json.dumps(dict(max_surplus=128, exact_fall_window=100, entries=rows,
                          nontrivial_by_fall=by_fall), separators=(",", ":")))


if __name__ == "__main__":
    main()
