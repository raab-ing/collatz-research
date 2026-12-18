#!/usr/bin/env python3
"""Tighten only the B3 seed's arithmetic sum on the pinned §48 schedule."""
from inspect import getsource
import json
import lau_density_b3_square_mass as base

OLD = "Fraction(4, d_lo) + Fraction(1, r1_main)"
NEW = """(1 + alpha_main) / (4*d_lo*d_lo)
            + (Fraction(1, d_lo) + Fraction(1, 2*r1_main))
              * (2*alpha_main/(1+2*alpha_main) + Fraction(1,d_lo))"""


def certificate(L, tier):
    def edited(fn, changes):
        if fn is base.c.certify_seed_tier3B_W2_VMVT:
            changes = [*changes, (OLD, NEW)]
        return base.edited(fn, changes)

    src = getsource(base.certificate)
    changes = [
        ("33183436144452, 21880000000", f"33183436144452, {L}"),
        ("P[\"eps_A3_lo_iv\"], L, k, 36)", f"P[\"eps_A3_lo_iv\"], L, k, {tier})"),
        ("200*(8*k).bit_length()+317*L < 200*2**36", f"200*(8*k).bit_length()+317*L < 200*2**{tier}"),
        ("L+2 <= 22650000000", "L+2 <= 21880000000"),
        ("(89*5500)**2 < 2**39", "(89*5500)**2 < 2**38"),
        ("180+8*D0+10", "179+8*D0+10"),
        ('"uniform_log2_addend": 180', '"uniform_log2_addend": 179'),
    ]
    for a,b in changes:
        assert src.count(a)==1
        src=src.replace(a,b)
    scope={**vars(base),"edited":edited}
    exec(compile(src,"<B3 summation>", "exec"), scope)
    return scope["certificate"]()


if __name__ == "__main__":
    import sys
    L = int(sys.argv[1]) if len(sys.argv)>1 else 21678000000
    print(json.dumps(certificate(L,35),indent=2))
