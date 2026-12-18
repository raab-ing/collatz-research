#!/usr/bin/env python3
"""Replay segmented terminal clock bounds for the §46 uniform and §43 local counts."""
from inspect import getsource
import json

import lau_density_b3_quadratic as local
import lau_density_b3_reduced_period as uniform
from lau_density_b3_terminal_clocks import WIDTH, REPLACEMENT

SEGMENTED = """\
    # Reprice only the clocks; keep the original source and mass estimates.
    cuts = [Jc, 2200, 3500, 5500, 9000, 15000, 26000, 46000,
            80000, 140000, 250000]
    H = 900
    assert Jc-J1 >= H and Jc < cuts[1]
    ends = [(d_Jc, D_Jc)]
    dj, Dj = d_Jc, D_Jc
    for lo, hi in zip(cuts, cuts[1:]):
        for _ in range(hi-lo):
            Dj += dj
            dj += (dj+99)//100
        ends.append((dj,Dj))
    w = Iv.from_int(1)/g_lo.sqrt()
    moment = iv_ln(g_lo)*sum((Iv.from_int(r)*iv_pow_int(w,r) for r in range(1,H+1)),
                            Iv.from_int(0))/Iv.from_int(2)
    assert moment.gt(Iv.from_int(0))
    widths = []
    for i, (J, (dj, Dj)) in enumerate(zip(cuts,ends)):
        di, Di = Iv.from_int(dj), Iv.from_int(Dj)
        lam = iv_ln(di)
        rho = Fraction(1,100)+Fraction(d_J1+J,Dj)
        src = (LN43_IV - Iv.from_frac(Fraction(23,100)*rho)*LN2_IV
               - Iv.from_frac(Fraction(1,10**10))).lo_iv()
        assert src.gt(Iv.from_frac(Fraction(286,1000)))
        logratio = Iv.from_int(1)+iv_ln(Iv.from_int(1)/src)/iv_ln(src*Di)
        mask = ((Iv.from_int(27)*(Iv.from_int(1)+Iv.from_int(1)/iv_log2(di))
                 /LN2_IV).sqrt()+Iv.from_int(1)/(di*lam).sqrt())
        G = geom_p3_Delta
        if i+1 < len(ends):
            G = G - moment/iv_ln(Iv.from_int(ends[i+1][0]))
        assert G.gt(Iv.from_int(0))
        width = Iv.from_int(Delta_S)/(di*lam).sqrt()+c_blk_p3*G+mask
        acc = ((LN2_IV/LN43_IV)*width*(Iv.from_frac(rho)*logratio/src).sqrt()).hi_iv()
        widths.append(acc)
    C_acc_up0 = max(widths, key=lambda x: x.hm).hi_iv()
"""
ACCELERATED = "    C_acc_up = ((LN2_IV / LN43_IV) * C_width_Dj * (log_D_ratio / c_src_lo).sqrt()).hi_iv()\n"
RECEIPT_LINE = '        "C_acc": C_acc_int,\n'


def reclock(mod, is_local):
    def edited(fn, changes):
        if fn is mod.c.certify_composed_theorem:
            changes = [(a,b) for a,b in changes if a != WIDTH]
            changes += [(WIDTH, SEGMENTED),
                        (ACCELERATED, "    C_acc_up = C_acc_up0\n"),
                        (RECEIPT_LINE, RECEIPT_LINE
                         + '        "segment_clock_acc_upper": [fmt_iv_hi(a, 6) for a in widths],\n')]
        return mod.edited(fn, changes)

    src = getsource(mod.certificate)
    old = 'assert P["C_acc"] == 172 and P["C_ord"] == 443'
    changes = []
    if is_local:
        old = 'assert P["C_acc"] == 187 and P["C_ord"] == 483'
        changes = [(", 875, max_B_bits=108)", ", 935, max_B_bits=109)"),
                   ('P["Jc"] == 1156', 'P["Jc"] == 1216')]
    changes.append((old, 'assert P["C_acc"] == 170 and P["C_ord"] == 439'))
    for a,b in changes:
        assert src.count(a) == 1
        src = src.replace(a,b)
    scope = {**vars(mod), "edited": edited}
    exec(compile(src,"<segmented B3 terminal clock splice>","exec"), scope)
    data = scope["certificate"]()
    if is_local:
        assert int(data["count"]["local_A"]) > 2**109
    return data


if __name__ == "__main__":
    print(json.dumps({"uniform": reclock(uniform, False),
                      "local": reclock(local, True)}, indent=2))
