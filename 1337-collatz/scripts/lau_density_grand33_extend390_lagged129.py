#!/usr/bin/env python3
"""Replay the finer signed slabs with a lagged square-mass handoff."""
from inspect import getsource
import json
import sys

import lau_density_grand33_wide_many as base


def certificate(L, old_cap=False, old_floor=False):
    reserve = 1630000000
    mass = 7270000000
    assert 3**66 > reserve*2**74 and (89*mass)**2 < 2**79
    src = getsource(base.certificate)
    for old, new in (
        ('    sq = getsource(knot.certificate)', r'''    sq = getsource(knot.certificate).replace("F(1,240000)", "F(1,1630000000)").replace("240000*2**74","1630000000*2**74").replace("3**58 >","3**66 >").replace("F(17,8), F(15)","F(67,32), F(15)").replace("F(74,10000)","F(810,100000)").replace("F(1,4), F(1)", "F(3,10), F(1)")
    a = '    # Add the comparison'
    adapt_terminal = '    source = source.replace("43, 305, 1020", "43, 390, 920").replace("max_B_bits=110", "max_B_bits=123").replace("1,10000), reserve_A3", "1,100000), reserve_A3").replace("== 1326", "== 1311").replace("> 2**110", "> 2**123")\n'
    tag = '    old = "    # Add the comparison"'
    sq = sq.replace(tag, "    g = g.replace(" + repr(a) + ", " + repr(adapt_terminal+a) + ", 1)\n"+tag)
'''),
        ('3620000000000','(14349*25*10**7)'),
        ('4066418400000','4029629670000'),
        ('32000000',str(mass)),
        ('"2**63"','"2**79"'),
        ('"193","204"','"193","220"'),
        ('*knot.FINITE_EDITS[1:]]','*knot.FINITE_EDITS[1:], *DYNAMIC, ("eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()", "eps_A3_lo = Iv.from_frac(Fraction(1,1629999999)).hi_iv()")]'),
    ):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    src = src.replace("F(112332,100000)", "F(112333,100000)")
    src = src.replace("Fraction(3*max(0,75-r),150)", "Fraction(53*max(0,75-r),2400)")
    assert src.count("kstar-2**38") == 1
    src = src.replace("kstar-2**38", "kstar-2**40")
    tail = """    Z_final_lo = (c_cur.sq() - c_cur*alpha_tail_sum - d_prev*alpha_J1_base - beta_tail_sum).lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-45)), "lagged square-mass budget too small"
    c_final = Z_final_lo.sqrt().lo_iv()

"""
    if old_cap:
        tail = base.knot.TAIL
        if not old_floor:
            tail = tail.replace("Iv.pow2(-32)", "Iv.pow2(-45)")
    assert src.count("prefix_tail=knot.TAIL") == 1
    src = src.replace("prefix_tail=knot.TAIL", "prefix_tail="+repr(tail))
    assert src.count("unit//512") == 3 and src.count("Fraction(1,512)") == 1
    src=src.replace("unit//512","4097*(unit//512)").replace("Fraction(1,512)","Fraction(4097,512)")
    scope=dict(vars(base),DYNAMIC=[('    for _ in range(R_prop_steps + 1):\n        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)\n', ''), ('        d_r, d_next = deltas_prop[r], deltas_prop[r + 1]\n        Q_r = d_r + d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n', '        d_r = deltas_prop[r]\n'), ('        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n', '        bounds = (\n            (LOG2_43_LO*D_cur - Delta_S - 1001)/LOG2_3_HI - d_r,\n            (LOG2_43_LO*(D_cur+d_r) - Delta_S-u_r-2)/2,\n            LOG2_43_LO*d_r -(2*Delta_S+u_r)+d_r-2,\n        )\n        d_next = min(d_r*g_prop_frac//1,*(-((-q)//1)-1 for q in bounds))\n        assert d_next >= d_r\n        deltas_prop.append(d_next)\n        Q_r=d_r+d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n')])
    exec(compile(src,"<fixed-reserve wide spacing>","exec"),scope)
    original = base.knot.atom_tail
    atom = getsource(original)
    for o,n in (("step=d//x","m=65 if power==1 else 129\n    step=d//((8 if power==1 else 16)*x)"),("range(7)","range(m)"),("if i==6:","if i==m-1:")):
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
    print(json.dumps(certificate(int(sys.argv[1]) if len(sys.argv)>1 else 4205400000, old_cap="--old-cap" in sys.argv[2:], old_floor="--old-floor" in sys.argv[2:]),indent=2))
