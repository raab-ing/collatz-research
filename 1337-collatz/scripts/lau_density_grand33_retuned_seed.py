#!/usr/bin/env python3
"""Retune the §55 H24 inverse-step count by the exact unit crossing."""
from inspect import getsource
import json
import sys
import lau_density_grand33_initial_tail as base
from lau_density_grand33_integer_degree import BEGIN, END, BUCKETS as B0

B1 = B0.replace("    critical = 0", "    critical = 0\n    kstar = 1\n    crossed = False\n    first = None\n    unit = 2**80\n    fixed = (d0//2+71)*unit\n    assert d0 % 2 == 0")
B1 = B1.replace(
    "        critical += max(0,hhi-max(hlo,d0+2)+1)*n",
    """\
        if hhi >= d0+2:
            if n < 2**80:
                crossed = True
                break
            first_h = max(hlo,d0+2)
            span = hhi-first_h+1
            if first is None and n > unit:
                deficit = fixed+(first_h-1-d0)*unit-critical
                assert deficit >= 0
                step = deficit//(n-unit)+1
                if step <= span:
                    first = (first_h+step-1-d0,critical+step*n)
            kstar = hhi-d0
            critical += span*n
    assert crossed and 3 <= kstar < k
    max_slack = Fraction(critical-kstar*unit-fixed,unit)
    assert first is not None and max_slack > 0
    k, critical = first
    assert 3 <= k <= kstar and (k-1)*3**100 > max(4*D0_int,3*k)""")
B1 = B1.replace("    sub_count=v1-v0+1", "    sub_count=len(nums)")


def certificate(L):
    def edited(fn, changes):
        if fn is base.c.certify_seed_tier3B_W2_VMVT:
            src=getsource(fn)
            start=src.index(BEGIN)
            stop=src.index(END,start)
            gap=src.index("    # Regime 3b:",stop)
            final=src.index("    M_max_int",gap)
            changes=[*changes,(src[start:stop],B1),(src[gap:final],""),
                     ("C_cert * Fraction(L ** 3 * (k - 1), (d0 + 2) * (d0 + k + 1))","staircase_sum"),
                     ('"reg3b_subintervals": sub_count,','"integer_degree_buckets_including_crossing": sub_count,'),
                     ('"C_cert_lo": fmt_dec_frac(C_cert, 7, round_up=False),',
                      '"last_beta_ge_one": fmt_dec_frac(Fraction(nums[-2],2**80), 12, round_up=False),\n'
                      '        "first_beta_lt_one": fmt_dec_frac(Fraction(nums[-1],2**80), 12, round_up=True),\n'
                      '        "max_margin_k": str(kstar),\n'
                      '        "max_margin_lo": fmt_iv_sci_lo(Iv.from_frac(max_slack), 6),')]
        return base.edited(fn,changes)
    src=getsource(base.certificate)
    for a,b in [("3415123296000,4850000000",f"d,{L}"),
                ('    disk = V.from_int(k)', '    k = int(S["k"])\n    assert k < 2*(3415123296000-1) and L+2 <= 4850000000\n    disk = V.from_int(k)')]:
        assert src.count(a)==1
        src=src.replace(a,b)
    scope={**vars(base),"edited":edited}
    exec(compile(src,"<retuned H24 period>", "exec"),scope)
    return scope["certificate"]()


if __name__=="__main__":
    L=int(sys.argv[1]) if len(sys.argv)>1 else 4755000000
    print(json.dumps(certificate(L),indent=2))
