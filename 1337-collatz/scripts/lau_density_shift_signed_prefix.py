#!/usr/bin/env python3
"""Degree-conditioned signed Chernoff debit for the shifted Tier 1C cylinders."""
from collections import defaultdict
from fractions import Fraction as F
import json

import lau_density_window_ind as window
import lau_density_grand33 as core
from lau_density_shift_prefix_cut import ceil_tail_width

V = core.Iv
ONE = V.from_int(1)


def tail(d, x, sign):
    assert 1 <= x < d and sign in (-1, 1)
    eta = V.from_frac(F(x, 2*d+sign*x))
    v = core.iv_ln(ONE+eta) if sign == 1 else -core.iv_ln(ONE-eta)
    return core.iv_exp(-V.from_int(x)*v - V.from_int(d)*core.iv_ln(ONE-eta.sq())).hi_iv()


def certificate():
    q = window.Q
    assert q == 13 and window.Y_STAR == 481580
    window.X_LO, window.X_HI = F(23911,32768), F(23915,32768)
    w = window.X_HI-window.X_LO
    assert w == F(1,8192)
    hist = defaultdict(F)
    for word, _, weight in window.window_words():
        hist[sum(word)-2*q] += weight
    assert min(hist) == -2 and max(hist) == 23 and sum(hist.values()) < F(3,4)

    D, delta, K = 920, 315, 25
    assert D >= 442
    support_power = 2*D-delta-K-(3**D).bit_length()
    assert support_power == 41
    assert window.X_HI+F(1,2**support_power) < 1

    debit = V.from_int(0)
    for j, weight in sorted(hist.items()):
        debit += V.from_frac(weight) * (tail(D-q,delta+1-j,1) + tail(D-q,delta+1+j,-1))
    bound = F(1,15000000000)
    assert debit.lt(V.from_frac(bound))
    old = core.iv_exact_tilt_deficit(1000-q, 350+1-23)
    assert old.gt(V.from_frac(F(131,10**12)))

    # Isolated prefix- and offset-debit comparison at the certified raw mass.
    assert bound + F(724474,10**9)*F(1,2**(K-1)) < F(11,10**11)
    D0 = 3530000000000
    Xold,Xnew = ceil_tail_width(D0-1000),ceil_tail_width(D0-D)
    Hold = (w/2+F(1,2**34))*(2*(Xold+350)+1)
    Hnew = (w/2+F(1,2**39))*(2*(Xnew+delta)+1)
    assert Hnew+F(1,220) < Hold

    return dict(D0=D0, prefix_length=D, prefix_degree_mask=delta, tail_offset_power=K,
                shift_power=support_power, normalized_prefix_degrees={str(j):str(v) for j,v in sorted(hist.items())},
                signed_prefix_debit_hi=core.fmt_iv_sci_hi(debit,6),
                old_prefix_debit_hi=core.fmt_iv_sci_hi(old,6),
                combined_debit_upper="11/10^11",
                old_independent_suffix_mask=Xold,new_independent_suffix_mask=Xnew,
                H0_new=str(Hnew), H0_absolute_saving_gt="1/220")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
