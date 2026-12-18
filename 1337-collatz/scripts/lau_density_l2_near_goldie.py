#!/usr/bin/env python3
"""Replay the Track-B near-Goldie head-only splice (§16)."""
import json
from fractions import Fraction as F

import lau_density_l2_coupling as a6


def certificate():
    old = a6.iv_lemma46_layercake
    c, b, lam = F(1941, 1000), F(3, 2), F(9999, 10000)
    assert F(97, 50)/lam**2+F(1, 10**100) < c
    assert 4000*4 < 20000
    assert 6 > c-b > F(1, 4)

    def near_goldie_head(n, logn, X, gamma):
        old_head, rest = old(n, logn, X, gamma)
        iv = a6.Iv.from_frac
        L = iv(gamma)*logn+iv(b)/X-a6.iv_ln(iv(c))
        E = iv(c-b)+iv(c)*L
        head = (iv(F(2))*E+iv(F(2))).sqrt().hi_iv()
        assert head.le_iv(old_head)
        return head, rest

    mass, _ = a6.verify_q8_window_fix2()
    closed_tail = a6.compute_phase3_closed_ret_constant()
    def0 = a6.iv_fixed_len_deficit(16544, 1600)
    a6.iv_lemma46_layercake = near_goldie_head
    try:
        row = a6.verify_full_track(
            "Track B with near-Goldie phase-2 head", 86,
            243*(1 << 77), F(1222, 10000), F(28, 25), mass,
            4412, "(19/32, 20/32]", F(1, 32), F(2, 5),
            F(85, 100), F(85, 100), F(14, 100), 160, def0, closed_tail,
        )
    finally:
        a6.iv_lemma46_layercake = old
    d = int(row["d0"])
    assert d == 41208442851185432118103847
    assert F(row["fix6_phase3_tail"]["Z_final_lo"]) - F(1, 2**29) - F(1, 2**32) > F(1, 2**15)
    assert int(row["fix5_section_8_and_downstream"]["prop_7_4_B_Jc_bit_length"]) < d
    assert 200*4+317*d < 200*2**86
    # The increment of one in the census exponent is dominated by a drop
    # of at least one in d, even after taking ceilings of 25*A/11.
    old_d = 43413009752689179515368662
    assert d < old_d
    assert F(100,11)*(3**2-3) > 2
    return row


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
