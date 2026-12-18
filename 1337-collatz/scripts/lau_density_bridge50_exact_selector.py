#!/usr/bin/env python3
"""Exact conductor replay for shortening the fixed-period §30–31 bridge."""
import json
from fractions import Fraction as F
from inspect import getsource

import lau_density_vmvt_seed as bridge


def certificate():
    d = 777 * 2**58
    k = 7071*d//10000
    L = 611412228118192
    assert 3**8 < 2**13 and 3**76 > 2**120

    def margin(length):
        return 2*6395*length**3*(k-1) - 10**7*(d+2)*(d+k+1)*(d+2*k+152)

    assert margin(L - 1) <= 0 < margin(L)
    assert L < 615000000000000
    assert 6395*(12*2**49)**3 < 2*d*d*10**7*19**3
    assert 3**200 < 2**317
    assert 200*(8*k).bit_length()+317*L < 200*2**50
    src = getsource(bridge.verify_w2_theorem)
    marker = '"C_cert": float(C_cert),'
    assert src.count(marker) == 1
    ns = {}
    exec(compile(src.replace(marker, '"C_cert": C_cert,'), "<exact bridge>", "exec"),
         vars(bridge), ns)
    C = bridge.prove_constants()
    row = ns["verify_w2_theorem"]("shorter fixed-period bridge", d, L, k, 50, C)
    assert row["C_cert"] > F(6395, 10**7)
    return {
        "d": str(d), "k": str(k), "L": str(L),
        "coefficient_gt": "6395/10000000",
        "selector_measure_gt": "2^-240", "fourier_parseval_norm_lt": "3^-76",
        "d_lo_crit": row["d_lo_crit"], "d_hi_crit": row["d_hi_crit"],
        "sub_count": row["sub_count"], "tower_ceiling": 50,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
