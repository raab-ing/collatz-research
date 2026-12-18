"""Replay the dyadic shadow at the exact bounded-even cutoff on 27 lifts."""

import argparse
import json

RESIDUES = (5, 9, 17, 21, 25)
EVEN_CAP, EXPONENT_FLOOR, ODD_GUARD = 24, 25, 90
POW3 = [3**i for i in range(ODD_GUARD + 1)]


def signed_cutoff(z, even):
    best = 0
    if even < EVEN_CAP:
        best = signed_cutoff(2*z+1, even+1)
    if z and z % 3 == 0:
        best = max(best, 1 + signed_cutoff(2*z//3, even))
    return best


def root(b, tail):
    # x determines parity only through clock 19. The rest is imposed all-odd.
    modulus = 2**19
    x = (27 + 4096*pow(3, b, modulus)) % modulus
    u, v, d, p = 4096, 28, 1, 0
    for i in range(19 + tail):
        if i >= 19 or x % 2:
            u, v, p = 3*u, 3*v, p+1
        else:
            v += d
        x = (3*x+1)//2 if x % 2 else x//2
        d *= 2
    return u, v, d, p


def enumerate_words(b, tail, half_shifted=False):
    u, initial, d, p0 = root(b, tail)
    if half_shifted:
        d *= 2
    nodes = max_odd = equal_slope = bad = 0
    initial_t = POW3[EXPONENT_FLOOR]

    def visit(v, e, q):
        nonlocal nodes, max_odd, equal_slope, bad
        if q >= ODD_GUARD:
            raise ArithmeticError("odd safety guard reached")
        nodes += 1
        max_odd = max(max_odd, q)
        slope = (u << (e+q)) - (4096*d)*POW3[q]
        gap = slope*initial_t + (v-28*d)*POW3[q]
        if slope == 0:
            equal_slope += 1
        if slope < 0 or gap < 0:
            bad += 1
        if e < EVEN_CAP:
            visit(2*v-d, e+1, q)
        if v % 3 == 0:
            visit(2*v//3, e, q+1)

    visit(initial, 0, 0)
    return dict(residue=b, outgoing_odds=p0, nodes=nodes, max_incoming_odds=max_odd,
                ternary_margin=p0+EXPONENT_FLOOR-max_odd,
                equal_slope=equal_slope, adverse_comparisons=bad)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--half-shifted", action="store_true",
                        help="audit the second-halving companion in the two unresolved classes")
    half = parser.parse_args().half_shifted
    residues = (17, 25) if half else RESIDUES
    cutoff = signed_cutoff(0, 0)
    print(json.dumps(dict(even_cap=EVEN_CAP, exponent_floor=EXPONENT_FLOOR,
                          signed_cutoff=cutoff,
                          rows=[enumerate_words(b, cutoff, half) for b in residues]),
                     indent=2))


if __name__ == "__main__":
    main()
