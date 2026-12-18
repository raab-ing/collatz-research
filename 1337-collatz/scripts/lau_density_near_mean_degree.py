#!/usr/bin/env python3
"""Exact §39 near-mean degree tail and capped-selector bridge replay."""
from fractions import Fraction as F
from inspect import getsource
import json

import lau_density_composed as c
import lau_density_vmvt_seed as w


def sharper(d, u):
    V = c.Iv
    assert d >= 2**60 and 128 <= u+1 <= d//64
    dv = V.from_int(d)
    x = V.from_int(u+1)
    g = x.sq() / (V.from_int(4)*dv + V.from_int(2)*x)
    gp = x*(V.from_int(4)*dv+x)/(V.from_int(2)*(V.from_int(2)*dv+x).sq())
    return (V.from_frac(F(5,4))*dv.sqrt()/x*c.iv_exp(-g)*(V.from_int(1)+V.from_int(1)/gp)+V.pow2(-200)).hi_iv()


def certificate():
    win = c.verify_module_2_windows()[2]
    cfg = c.FOURIER_PROFILES["B5"]
    D0 = 233 << 59
    original = c.iv_cumdeg_deficit_sum
    c.iv_cumdeg_deficit_sum = sharper
    try:
        row = c.certify_composed_theorem(
            "q13 at 233*2^59, near-mean degree tail",
            cfg["DF_b"], cfg["A_b"], cfg["DF_o"], cfg["A_o"],
            win, D0, F(1232,10000), F(11225,10000), F(8), F(24),
            F(14,100), F(848,1000), F(122,1000), 68, 184, 476,
            reserve_A3_frac=F(1,500), assert_B_lt_122=True,
        )
    finally:
        c.iv_cumdeg_deficit_sum = original
    d = row["d0_int"]
    assert d == 150863007058018825981
    assert row["eps_A3_lo_iv"].gt(c.Iv.pow2(-13))
    assert (row["Z_final_lo_iv"] - c.Iv.pow2(-29)).gt(c.Iv.pow2(-15))
    assert row["lin_exc_Jc_up_iv"].lt(c.Iv.from_frac(F(1,10**12)))
    assert 3**13 < 2**21 and 3**38 > 2**60
    assert F(64,127)**2*F(101,100)**2*F(127,378) < F(9,100)
    assert F(256,127) < F(65,32) and F(3,5)*F(65,32) < F(5,4)
    assert 2**60 > 210*16512 and 518 < 2**10 and D0 > 1024
    k, L = 7071*d//10000, 469838695538374
    def slack(length):
        return 2*6395*length**3*(k-1)-10**7*(d+2)*(d+k+1)*(d+2*k+76)
    assert slack(L-1) <= 0 < slack(L)
    namespace = {}
    needle = '"C_cert": float(C_cert),'
    source = getsource(w.verify_w2_theorem)
    assert source.count(needle) == 1
    exec(compile(source.replace(needle, '"C_cert": C_cert,'), "<conductor envelope>", "exec"),
         vars(w), namespace)
    b = namespace["verify_w2_theorem"]("shorter q13 bridge", d, L, k, 50, w.prove_constants())
    assert b["C_cert"] > F(6395, 10**7)
    rho = c.Iv.from_int(k)*c.iv_log2(c.Iv.from_int(3))
    discount = rho.floor_lo_int()
    assert rho.lt(c.Iv.from_int(discount+1))
    assert 185+2*(4*D0+5)+4*(k-1) < 2*k*3**100
    assert 3**200 < 2**317 and 200*(8*k).bit_length()+317*L < 200*2**50
    assert k < 108048733135670070372 and L+2 < 473863040470809
    return {
        "propagation": c._strip_iv_fields(row),
        "bridge": {
            "L": str(L), "k": str(k), "coefficient_gt": "6395/10000000",
            "d_lo_crit": b["d_lo_crit"], "d_hi_crit": b["d_hi_crit"],
            "sub_count": b["sub_count"], "seed_log2_discount": str(discount),
            "denominator_log2_addend": 185, "tower_ceiling": 50,
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
