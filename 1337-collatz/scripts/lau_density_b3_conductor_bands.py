#!/usr/bin/env python3
"""Replay a monotone critical-conductor staircase on the pinned §50 schedule."""
from fractions import Fraction as F
from inspect import getsource
import json
import sys
import lau_density_b3_initial_tail as init

START = "    d_lo_crit = (d0 + 2 + r_main) // r1_main - 1"
END = "    # Regime 3b:"
CRITICAL = """\
    # Each critical conductor band has its own verified coefficient.
    bands = 512
    ends = [d0+1+i*(k-1)//bands for i in range(bands+1)]
    assert ends[-1] == d0+k
    nums = []
    for a, b in zip(ends, ends[1:]):
        assert a < b
        dl, dh = (a+1+r_main)//r1_main-1, (b+r_main)//r1_main-1
        raw = universal_C_raw_vmvt(dl,dh)*Fraction(L**3,b**2)
        n = int((raw - Fraction(1,10**10))*2**80)
        assert n > 0
        nums.append(min(n,nums[-1]) if nums else n)
    beta_at_d0 = Fraction(nums[0],2**80)
    assert beta_at_d0 < 10 and 10**10 < 3**25
    d_lo_crit = (d0+2+r_main)//r1_main-1
    d_hi_crit = (d0+k+r_main)//r1_main-1
    staircase_sum = Fraction(sum((b-a)*n for a,b,n in zip(ends,ends[1:],nums)),2**80)

"""


def certificate(L, single=False):
    base = init.base
    core = init.c.certify_seed_tier3B_W2_VMVT

    def edit_bands(fn, changes):
        if fn is not core:
            return original(fn, changes)
        if single:
            changes = [*changes,
                       ("    assert margin > 0\n", "    assert margin < -10**10\n"),
                       ("fmt_iv_sci_lo(Iv.from_frac(margin), 5)",
                        "'-' + fmt_iv_sci_lo(Iv.from_frac(-margin), 5)")]
            return original(fn, changes)
        src = getsource(fn)
        start = src.index(START)
        stop = src.index(END,start)
        changes = [*changes, (src[start:stop], CRITICAL),
                   ("C_cert * Fraction(L ** 3 * (k - 1), (d0 + 2) * (d0 + k + 1))", "staircase_sum"),
                   ('"C_cert_lo": fmt_dec_frac(C_cert, 7, round_up=False),',
                    '"critical_bands": bands, "first_beta": fmt_dec_frac(beta_at_d0, 9, round_up=False),')]
        return original(fn, changes)

    src = getsource(init.certificate)
    old = '"32091875744963, 21240000000"'
    assert src.count(old)==1
    src=src.replace(old, f'"32091875744963, {L}"')
    scope=dict(vars(init))
    exec(compile(src,"<fixed B3 depth>", "exec"),scope)
    original = base.edited
    base.edited = edit_bands
    try:
        return scope["certificate"]()
    finally:
        base.edited = original


if __name__ == "__main__":
    L=int(sys.argv[1]) if len(sys.argv)>1 else 21180000000
    print(json.dumps({"bands": certificate(L), "single_band_obstruction": certificate(L,True)["seed"]["margin_lo"]},indent=2))
