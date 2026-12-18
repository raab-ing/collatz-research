#!/usr/bin/env python3
"""Replay the shifted H24 composition with a split geometric degree debit."""
from inspect import getsource
import json
import sys

import lau_density_grand33_wide_many as base


BOOT = [('    alpha_tail_sum = (alpha_J1_base / (Iv.from_int(1) - r_alpha_exact)).hi_iv()\n    beta_tail_sum = (beta_J1_base / (Iv.from_int(1) - r_beta_exact)).hi_iv()', '    one = Iv.from_int(1)\n    rho = (one / g_lo.sqrt()).lo_iv()\n    xi = (Iv.from_int(2)*w_half_iv*(C_Delta_tot-C_D0)/C_H_p3).lo_iv()\n    assert xi.gt(Iv.from_int(0)) and xi.lt(one)\n    half_xi = xi/Iv.from_int(2)\n    alpha_tail_sum = (alpha_J1_base * (one/(one-r_alpha_exact) - half_xi/(one-r_alpha_exact*rho))).hi_iv()\n    ff = (d_J1_iv*log_dJ1_iv).sqrt()\n    kk = Iv.from_frac(Fraction(402,100)*Fraction(85,100))\n    assert (((kk*d_J1_iv*log_dJ1_iv).sqrt()+Iv.from_int(2))/d_J1_iv).lt(Iv.from_frac(Fraction(1,100)))\n    assert log_dJ1_iv.gt(Iv.from_int(8)) and ff.gt(Iv.from_int(2))\n    mix_b0 = (C_H_p3*ff*C_rest_p3/d_J1_iv).hi_iv()\n    deg_b0 = (Iv.from_int(2)*w_half_iv*ff*iv_pow_frac(d_J1_iv,Fraction(-17,20))).hi_iv()\n    r_mix = (iv_pow_frac(g_lo,Fraction(-1,2))*log_grow_fac.sqrt()).hi_iv()\n    beta_tail_sum = (mix_b0*(one/(one-r_mix) - xi/(one-r_mix*rho)) + deg_b0/(one-r_beta_exact)).hi_iv()\n    alpha_J1_base = (alpha_J1_base*(one-half_xi)).hi_iv()'), ('C_Delta_tot = (C_D0 + c_blk_p3 * geom_p3_Delta).hi_iv()', 'C_Delta_tot = (c_blk_p3 * geom_p3_Delta).hi_iv()')] + [
    ('    assert delta0_blk >= 15002 + q_sel and D0_int > delta0_blk',
     '    assert delta0_blk >= 442 and D0_int > delta0_blk'),
    (' + 1000 < -999',' + 28 < -36'),
    ('iv_exact_tilt_deficit(delta0_blk, Delta0_blk + 1)',
     'iv_exact_tilt_deficit(delta0_blk - q_sel, Delta0_blk + 1 - 28)'),
    ('Iv.from_int(3 ** q_sel) * def0_blk','def0_blk'),
    ('Iv.from_int(1) - def_tail - Iv.pow2(-999)',
     'Iv.from_int(1) - def_tail - Iv.pow2(-27)'),
    ('Iv.from_frac(w_frac / 2) + Iv.pow2(-999)',
     'Iv.from_frac(w_frac / 2) + Iv.pow2(-34)'),
]


def certificate(L, propagation_only=False, initial=165):
    # These are the exact prefix cylinders supporting the §153 lower sum.
    import lau_density_window_ind as w
    from fractions import Fraction as F
    w.Q, w.Y_STAR, w.X_LO, w.X_HI, w.DMAX = 36, 11747609622379394, F(191305,262144), F(191306,262144), 100
    P = w.window_words()
    assert len(P) == 22325
    assert sum(wt for _, _, wt in P) == F(59848451430160172630688958977,2**98) < 1
    assert max(abs(sum(v)-2*36) for v, _, _ in P) == 28
    reserve = 4900000000
    assert initial in (165,175)
    mass, h = 4900000000,78
    assert 3**67 > reserve*2**74 and (89*mass)**2 < 2**h
    src = getsource(base.certificate)
    assert src.count('    b = phase.seed.B1\n') == 1
    src = src.replace('    b = phase.seed.B1\n','    b = phase.seed.B1\n    assert b.count(\'                crossed = True\\n                break\') == 1\n    b = b.replace(\'                crossed = True\\n                break\',\'                crossed = True\\n                n_below += 1\\n                if n_below > 48:\\n                    break\')\n    b = b.replace("    crossed = False","    crossed = False\\n    n_below = 0")\n')
    assert src.count('    ans["seed"]["base_unit_crossing_k"] = ans["seed"].pop("max_margin_k")') == 1
    src = src.replace('    ans["seed"]["base_unit_crossing_k"] = ans["seed"].pop("max_margin_k")','    ans["seed"]["last_checked_k"] = ans["seed"].pop("max_margin_k")\n    ans["seed"].pop("last_beta_ge_one")\n    ans["seed"].pop("first_beta_lt_one")')
    # Restrict the projection grid; deleting admissible options only
    # decreases the pointwise certified envelope. A hit remains rigorous.
    old_grid = "range(43,86,2)"
    assert src.count(old_grid)==1
    src=src.replace(old_grid,"(71,73,75,77,79,81)")

    for old, new in (
        ('    sq = getsource(knot.certificate)', r'''    sq = getsource(knot.certificate).replace("F(349141,500000000)","F(38156,10**9)").replace("F(1,240000)", "F(1,4900000000)").replace("240000*2**74","4900000000*2**74").replace("3**58 >","3**67 >").replace("F(17,8), F(15)","F(513,256), F(15)").replace("F(74,10000)","F(850,100000)").replace("F(1,4), F(1)", "F(27,100), F(1)")
    a = '    # Add the comparison'
    boot_choice = '    assert source.count("delta0_blk=16544, Delta0_blk=1600") == 1\n    source = source.replace("delta0_blk=16544, Delta0_blk=1600","delta0_blk=1000, Delta0_blk=350")\n'
    if propagation_only:
        anchor = '    S = seed('
        halt = '    raise StopIteration("H24 propagation only", c._strip_iv_fields(P))\n'
        boot_choice += f"    assert source.count({anchor!r}) == 1\n    source = source.replace({anchor!r}, {halt!r}+{anchor!r}, 1)\n"
    boot_choice += '    assert source.count("q=13, y_star=481580") == 1\n    source = source.replace("q=13, y_star=481580", "q=36, y_star=11747609622379394")\n    assert source.count("S = seed(D0, d, 13,") == 1\n    source = source.replace("S = seed(D0, d, 13,", "S = seed(D0, d, 36,")\n'
    boot_choice += '    assert source.count("width=F(1,8192)") == 1\n    source = source.replace("width=F(1,8192)","width=F(1,262144)")\n'
    boot_choice += '    assert source.count(\'cfg["DF_b"], cfg["A_b"]\') == 1\n    source = source.replace(\'cfg["DF_b"], cfg["A_b"]\', "267293, cfg[\\"A_b\\"]")\n'
    adapt_terminal = '    source = source.replace("43, 305, 1020", "43, 510, 920").replace("max_B_bits=110", "max_B_bits=143").replace("1,10000), reserve_A3", "1,1000000), reserve_A3").replace("== 1326", "== 1431").replace("> 2**110", "> 2**143")\n'
    tag = '    old = "    # Add the comparison"'
    sq = sq.replace(tag, "    g = g.replace(" + repr(a) + ", " + repr(boot_choice+adapt_terminal+a) + ", 1)\n"+tag)
'''),
        ('3620000000000','(571*10**9)'),
        ('4066418400000','641415720000'),
        ('32000000',str(mass)),
        ('"2**63"',f'"2**{h}"'),
        ('"193","204"',f'"193","{141+h}"'),
        ('*knot.FINITE_EDITS[1:]]','*[(old,new.replace("r<200","r<410")) for old,new in knot.FINITE_EDITS[1:]], *DYNAMIC, *BOOT, ("eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()", "eps_A3_lo = Iv.from_frac(Fraction(1,4899999999)).hi_iv()")]'),
    ):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    assert src.count("F(850,100000)") == 1
    src = src.replace("F(850,100000)",f"F({initial},100000)")
    src = src.replace("F(112332,100000)", "F(112333,100000)")
    src = src.replace("Fraction(3*max(0,75-r),150)", "Fraction(3*max(0,104-r),104)")
    assert src.count("kstar-2**38") == 1
    src = src.replace("kstar-2**38", "kstar-2**40")
    tail = """    Z_final_lo = (c_cur.sq() - c_cur*alpha_tail_sum - d_prev*alpha_J1_base - beta_tail_sum).lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-45)), "lagged square-mass budget too small"
    c_final = Z_final_lo.sqrt().lo_iv()

"""
    assert src.count("prefix_tail=knot.TAIL") == 1
    src = src.replace("prefix_tail=knot.TAIL", "prefix_tail="+repr(tail))
    assert src.count("unit//512") == 3 and src.count("Fraction(1,512)") == 1
    src=src.replace("unit//512","16385*(unit//512)").replace("Fraction(1,512)","Fraction(16385,512)")
    scope=dict(vars(base),BOOT=BOOT,propagation_only=propagation_only,DYNAMIC=[('    for _ in range(R_prop_steps + 1):\n        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)\n', ''), ('        d_r, d_next = deltas_prop[r], deltas_prop[r + 1]\n        Q_r = d_r + d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n', '        d_r = deltas_prop[r]\n'), ('        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n', '        bounds = (\n            (LOG2_43_LO*D_cur - Delta_S - 1001)/LOG2_3_HI - d_r,\n            (LOG2_43_LO*(D_cur+d_r) - Delta_S-u_r-2)/2,\n            LOG2_43_LO*d_r -(2*Delta_S+u_r)+d_r-2,\n        )\n        d_next = min(d_r*g_prop_frac//1,*(-((-q)//1)-1 for q in bounds))\n        assert d_next >= d_r\n        deltas_prop.append(d_next)\n        Q_r=d_r+d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n')])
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
    except StopIteration as halt:
        if not propagation_only or halt.args[0] != "H24 propagation only":
            raise
        return {"propagation": halt.args[1], "terminal_mass_gt": f"1/{mass}"}
    finally:
        base.knot.atom_tail=original
    k=int(ans["seed"]["k"])
    assert L+2 <= 4228980000 and k < 2*(2833481334060-1)
    return ans


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if x not in ("--propagation","--p855")]
    print(json.dumps(certificate(int(args[0]) if args else 1236500000, "--propagation" in sys.argv,175 if "--p855" in sys.argv else 165),indent=2))
