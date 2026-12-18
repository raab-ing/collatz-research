#!/usr/bin/env python3
"""Exact integer-degree 12-phase envelope for the §53 H24 quadratic count."""
from inspect import getsource
import json
import sys
import lau_density_grand33_quadratic as base

BEGIN = "    d_lo_crit = (d0 + 2 + r_main) // r1_main - 1"
END = "    # Regime 3:"
BUCKETS = """\
    # v=floor((h-1)/R) is constant on each conductor bucket.
    R, a = r1_main, a_main
    m_reg3_max = min(200*L,d0//5)
    lower, upper = m_reg3_max+1, d0+k
    v0, v1 = (lower-1)//R, (upper-1)//R
    assert v0 >= 21 and 10**10 < 3**25
    critical = 0
    nums = []
    for v in range(v0,v1+1):
        hlo,hhi = max(lower,v*R+1),min(upper,(v+1)*R)
        assert hlo <= hhi
        # The third line is smaller until it crosses (v-j)*R.
        j0 = ((2*(v+1)*R+v)//(2*(2*a+R)))+1
        j1 = min(v, ((4*v+2)*R+v)//(4*(a+R)))
        assert 1 <= j0 <= j1 < v
        cnt = j1-j0+1
        sav = ((2*a+R)*(cnt*(j0+j1)//2) - cnt*(v+1)*R
               - Fraction(cnt*v,2) + R*((v-j1-1)*(v-j1)//2))
        s, _, eta, logD = _eval_vmvt_single_d(v)
        loss = (v*frac_log3_hi(9*s)+(2*eta+1)*a
                +2*s*frac_log3_hi_frac(1+PI_HI*v)+2*logD)
        raw = Fraction(sav-loss,2*s*s)
        n = int((raw-Fraction(1,10**10))*2**80)
        assert n > 0
        n = min(n, 9*2**80, nums[-1] if nums else 9*2**80)
        nums.append(n)
        critical += max(0,hhi-max(hlo,d0+2)+1)*n
    d_lo_crit,d_hi_crit=(d0+1)//R,(d0+k-1)//R
    sub_count=v1-v0+1
    staircase_sum=Fraction(critical,2**80)
    beta_at_d0=Fraction(nums[0],2**80)

"""


def certificate(L):
    def edited(fn, changes):
        if fn is base.c.certify_seed_tier3B_W2_VMVT:
            src=getsource(fn)
            start=src.index(BEGIN)
            stop=src.index(END,start)
            gap=src.index("    # Regime 3b:",stop)
            final=src.index("    M_max_int",gap)
            changes=[*changes,(src[start:stop],BUCKETS),(src[gap:final],""),
                     ("C_cert * Fraction(L ** 3 * (k - 1), (d0 + 2) * (d0 + k + 1))","staircase_sum"),
                     ('"reg3b_subintervals": sub_count,','"integer_degree_buckets": sub_count,'),
                     ('"C_cert_lo": fmt_dec_frac(C_cert, 7, round_up=False),',
                      '"last_beta_lo": fmt_dec_frac(Fraction(nums[-1],2**80), 9, round_up=False),')]
        return base.edited(fn,changes)
    src=getsource(base.certificate)
    old="3732809184000,5100000000"
    assert src.count(old)==1
    src=src.replace(old,f"3732809184000,{L}")
    scope={**vars(base),"edited":edited}
    exec(compile(src,"<fixed H24 period>", "exec"),scope)
    return scope["certificate"]()


if __name__=="__main__":
    L=int(sys.argv[1]) if len(sys.argv)>1 else 5040000000
    print(json.dumps(certificate(L),indent=2))
