#!/usr/bin/env python3
"""Replay the H24 square-mass tail with blockwise finite offset cutoffs."""
from inspect import getsource
import json
import lau_density_grand33_phase_round as phase
import lau_density_grand33_small_guard as guard

TAIL = """    # §41 square-mass budget without a fixed fraction floor.
    eta = (c_cur / Iv.from_int(30)).lo_iv()
    assert d_prev.le_iv(eta)
    H = (c_cur + eta).hi_iv()
    Z_final_lo = (c_cur.sq() - H * alpha_tail_sum - beta_tail_sum).lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-26))
    c_final = Z_final_lo.sqrt().lo_iv()
    assert (H * alpha_J1_base + beta_J1_base).le_iv(Iv.from_int(2)*eta*c_final)

"""


FINITE_EDITS = [('        M_ret_up, M_rest_up = iv_pythagorean_chain(\n            d_r, Q_r, DF_b, A_b, KNOT_RATIOS_14, X_exp_frac\n        )\n        def_sum_up = iv_cumdeg_deficit_sum(d_r, u_r)\n        alphas.append((H_r_up.sqrt() * M_ret_up).hi_iv())\n        betas.append((H_r_up * M_rest_up + w_half_iv * def_sum_up).hi_iv())\n', '        def_sum_up = iv_cumdeg_deficit_sum(d_r,u_r)\n        choices = []\n        for ex in [Fraction(j,100) for j in (100,102,104,105,106,108,110)] if r<65 else (Fraction(21,20),):\n            u,v = iv_pythagorean_chain(d_r,Q_r,DF_b,A_b,KNOT_RATIOS_14,ex)\n            choices.append(((H_r_up.sqrt()*u).hi_iv(),\n                            (H_r_up*v+w_half_iv*def_sum_up).hi_iv()))\n        alphas.append(choices)\n'), ('    a0_iv, b0_iv = alphas[0], betas[0]\n    d0_init_iv = Iv.from_frac(d0_init_frac)\n', '    d0_init_iv = Iv.from_frac(d0_init_frac)\n    def endpoint(x):\n        return Fraction(x.hm)*(Fraction(2)**x.he)\n    def initial_loss(ab):\n        ar,br=ab\n        return endpoint(ar.sq()/(Iv.from_int(4)*d0_init_iv.sq())*M0_eff_lo+\n                ar*M0_eff_lo.sqrt()+br)\n    a0_iv,b0_iv=min(alphas[0],key=initial_loss)\n'), ('        ar, br = alphas[r], betas[r]\n', '        ar,br=min(alphas[r],key=lambda ab:endpoint(ab[0]*(c_cur+d_prev)+ab[1]))\n')]


def certificate():
    L = 4599500000
    fn = guard.r.base.c.certify_composed_theorem
    p = getsource(fn)
    tail = p[p.index("    c_half = "):p.index("    # 5. Downstream")]
    g = getsource(guard.certificate)
    for old,new in [
        ("4250000000000","4100000000000"),
        ("4773600000000","4605120000000"),
        ("1,55","1,115"),
        ("F(19,8), F(15)","F(19,8), F(123,8)"),
        ("9500000","10400000"),
    ]:
        assert g.count(old) == 1
        g = g.replace(old,new)
    g = g.replace('    # Add the comparison',
                  '    source = source.replace("V.from_frac(F(1,120000))", "V.from_frac(F(1,240000))")\n'
                  '    source = source.replace("F(7,1000)", "F(74,10000)")\n'
                  '    # Add the comparison', 1)
    old = "    # Add the comparison"
    assert g.count(old) == 1
    anchor = "        (WIDTH, SEGMENTED),"
    repl = "".join("        ("+repr(a)+","+repr(b)+"),\n"
                   for a,b in [(tail,TAIL),*FINITE_EDITS]) + anchor
    g = g.replace(old, f"    assert source.count({anchor!r}) == 1\n"
                       f"    source = source.replace({anchor!r}, {repl!r})\n\n" + old)
    src = getsource(phase.certificate)
    env = {**vars(phase),
           "getsource": lambda f: g if f is guard.certificate else getsource(f)}
    exec(compile(src,"<H24 square-tail composition>","exec"),env)
    ans = env["certificate"](L)
    ans["seed"]["name"] = "Rounded 24-phase W1 integer-degree envelope with weak-L2 selector"
    k = int(ans["seed"]["k"])
    assert L+3 <= 4683725000 and k < 2*(3334039901257-1)
    assert 3**58 > 240000*2**74
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
