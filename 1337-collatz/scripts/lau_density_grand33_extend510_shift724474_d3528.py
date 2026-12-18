#!/usr/bin/env python3
"""Replay the 420-block H24 composition at the narrowed period."""
from inspect import getsource
import json
import sys

import lau_density_grand33_wide_many as base


BOOT = [
    ('    assert delta0_blk >= 15002 + q_sel and D0_int > delta0_blk',
     '    assert delta0_blk >= 442 and D0_int > delta0_blk'),
    (' + 1000 < -999',' + 28 < -36'),
    ('iv_exact_tilt_deficit(delta0_blk, Delta0_blk + 1)',
     'iv_exact_tilt_deficit(delta0_blk - q_sel, Delta0_blk + 1 - 23)'),
    ('Iv.from_int(3 ** q_sel) * def0_blk','def0_blk'),
    ('Iv.from_int(1) - def_tail - Iv.pow2(-999)',
     'Iv.from_int(1) - def_tail - Iv.pow2(-27)'),
    ('Iv.from_frac(w_frac / 2) + Iv.pow2(-999)',
     'Iv.from_frac(w_frac / 2) + Iv.pow2(-34)'),
]


def certificate(L):
    reserve = 4900000000
    mass = 3200000000
    assert 3**67 > reserve*2**74 and (89*mass)**2 < 2**77
    src = getsource(base.certificate)
    for old, new in (
        ('    sq = getsource(knot.certificate)', r'''    sq = getsource(knot.certificate).replace("F(349141,500000000)","F(724474,10**9)").replace("F(1,240000)", "F(1,4900000000)").replace("240000*2**74","4900000000*2**74").replace("3**58 >","3**67 >").replace("F(17,8), F(15)","F(513,256), F(15)").replace("F(74,10000)","F(845,100000)").replace("F(1,4), F(1)", "F(31,100), F(1)")
    a = '    # Add the comparison'
    boot_choice = '    assert source.count("delta0_blk=16544, Delta0_blk=1600") == 1\n    source = source.replace("delta0_blk=16544, Delta0_blk=1600","delta0_blk=1000, Delta0_blk=350")\n'
    adapt_terminal = '    source = source.replace("43, 305, 1020", "43, 510, 920").replace("max_B_bits=110", "max_B_bits=143").replace("1,10000), reserve_A3", "1,1000000), reserve_A3").replace("== 1326", "== 1431").replace("> 2**110", "> 2**143")\n'
    tag = '    old = "    # Add the comparison"'
    sq = sq.replace(tag, "    g = g.replace(" + repr(a) + ", " + repr(boot_choice+adapt_terminal+a) + ", 1)\n"+tag)
'''),
        ('3620000000000','(3528*10**9)'),
        ('4066418400000','3963072960000'),
        ('32000000',str(mass)),
        ('"2**63"','"2**77"'),
        ('"193","204"','"193","218"'),
        ('*knot.FINITE_EDITS[1:]]','*knot.FINITE_EDITS[1:], *DYNAMIC, *BOOT, ("eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()", "eps_A3_lo = Iv.from_frac(Fraction(1,4899999999)).hi_iv()")]'),
    ):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    src = src.replace("F(112332,100000)", "F(112333,100000)")
    src = src.replace("Fraction(3*max(0,75-r),150)", "Fraction(27*max(0,75-r),1200)")
    assert src.count("kstar-2**38") == 1
    src = src.replace("kstar-2**38", "kstar-2**40")
    tail = """    Z_final_lo = (c_cur.sq() - c_cur*alpha_tail_sum - d_prev*alpha_J1_base - beta_tail_sum).lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-45)), "lagged square-mass budget too small"
    c_final = Z_final_lo.sqrt().lo_iv()

"""
    assert src.count("prefix_tail=knot.TAIL") == 1
    src = src.replace("prefix_tail=knot.TAIL", "prefix_tail="+repr(tail))
    assert src.count("unit//512") == 3 and src.count("Fraction(1,512)") == 1
    src=src.replace("unit//512","4609*(unit//512)").replace("Fraction(1,512)","Fraction(4609,512)")
    scope=dict(vars(base),BOOT=BOOT,DYNAMIC=[('    for _ in range(R_prop_steps + 1):\n        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)\n', ''), ('        d_r, d_next = deltas_prop[r], deltas_prop[r + 1]\n        Q_r = d_r + d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n', '        d_r = deltas_prop[r]\n'), ('        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n', '        bounds = (\n            (LOG2_43_LO*D_cur - Delta_S - 1001)/LOG2_3_HI - d_r,\n            (LOG2_43_LO*(D_cur+d_r) - Delta_S-u_r-2)/2,\n            LOG2_43_LO*d_r -(2*Delta_S+u_r)+d_r-2,\n        )\n        d_next = min(d_r*g_prop_frac//1,*(-((-q)//1)-1 for q in bounds))\n        assert d_next >= d_r\n        deltas_prop.append(d_next)\n        Q_r=d_r+d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n')])
    exec(compile(src,"<fixed-reserve wide spacing>","exec"),scope)
    original = base.knot.atom_tail
    atom = getsource(original)
    for o,n in (("step=d//x","m=129 if power==1 else 257\n    step=d//((16 if power==1 else 32)*x)"),("range(7)","range(m)"),("if i==6:","if i==m-1:")):
        assert atom.count(o)==1, o
        atom=atom.replace(o,n)
    tail_scope=dict(vars(base.knot))
    exec(compile(atom,"<nineteen signed slabs>","exec"),tail_scope)
    base.knot.atom_tail=tail_scope["atom_tail"]
    try:
        ans = scope["certificate"](L)
    finally:
        base.knot.atom_tail=original
    k=int(ans["seed"]["k"])
    assert L+2 <= 4228980000 and k < 2*(2833481334060-1)
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(int(sys.argv[1]) if len(sys.argv)>1 else 4160000000),indent=2))
