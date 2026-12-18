#!/usr/bin/env python3
"""Replay a rounded 24-phase shift schedule on the fixed §57 period."""
from fractions import Fraction
from inspect import getsource
import json
import sys
import lau_density_grand33_small_guard as guard
import lau_density_grand33_retuned_seed as seed
from lau_density_grand33 import _eval_vmvt_single_d as original

PHASES = [
    (51595, 12266),
    (54626, 12082),
    (57579, 11920),
    (60447, 11793),
    (63220, 11706),
    (65903, 11760),
    (68495, 11786),
    (70986, 11814),
    (73361, 11852),
    (75614, 11881),
    (77757, 12094),
    (79787, 12208),
    (81707, 12499),
    (83513, 12645),
    (85207, 13055),
    (86790, 13239),
    (88264, 13802),
    (89630, 13995),
    (90894, 14769),
    (92054, 15016),
    (93117, 16006),
    (94081, 16274),
    (94960, 17590),
    (95744, 17910),
]
PHASES = [(Fraction(m, 100000), Fraction(n, 100000)) for m, n in PHASES]


def certificate(L):
    scope = {**original.__globals__, "PHASES": PHASES}
    src = getsource(original)
    for old, new in [
        ("PHASES_12", "PHASES"),
        ("ceil_frac(mu * d)", "int(mu * d + Fraction(1, 2))"),
        ("ceil_frac(tau * r)", "int(tau * r + Fraction(1, 2))"),
        ("decay = Fraction", "assert N_b >= 1\n        decay = Fraction"),
        ("Fraction(N_b, r), terms=35",
         "N_b * (Fraction(1, r) + Fraction(1, 2*r*r)), terms=35"),
    ]:
        assert src.count(old) == 1
        src = src.replace(old, new)
    exec(compile(src, "<rounded 24-phase schedule>", "exec"), scope)
    src = getsource(guard.certificate)
    old = 'return scope["certificate"](4720000000)'
    assert src.count(old) == 1
    src = src.replace(old, 'return scope["certificate"](L)')
    old = '    scope={**vars(r), "getsource":'
    assert src.count(old) == 1
    src = src.replace(old, '    scope={**vars(r), "B1": new_buckets, "getsource":')
    old = 's, _, eta, logD = _eval_vmvt_single_d(v)'
    new = 's, _, eta, logD = rounded_24(v)'
    assert seed.B1.count(old) == 1
    new_buckets = seed.B1.replace(old, new)
    # The namespace produced by the base textual editor is a fresh clone.
    # Provide rounded_24 to that clone, not to the unchanged short regimes.
    old = '    scope={**vars(r),'
    src = src.replace(old, '    scope={**vars(r), "base": proxy,')
    from types import SimpleNamespace
    def with_phase(fn, changes):
        patched = seed.base.edited(fn, changes)
        if fn is seed.base.c.certify_seed_tier3B_W2_VMVT:
            patched.__globals__["rounded_24"] = scope["_eval_vmvt_single_d"]
        return patched
    proxy = SimpleNamespace(**{**vars(seed.base), "edited": with_phase})
    env = {**vars(guard), "new_buckets": new_buckets, "proxy": proxy, "L": L}
    exec(compile(src, "<24-phase H24 bridge>", "exec"), env)
    result = env["certificate"]()
    # At least two fewer powers of 3 in L and less than twice §57's k
    # imply that even our upper bound 8*k*3^L beats its lower bound.
    assert L+2 <= 4720000000
    assert int(result["seed"]["k"]) < 2*(2873865035507-1)
    return result


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 4707310000
    print(json.dumps(certificate(L), indent=2))
