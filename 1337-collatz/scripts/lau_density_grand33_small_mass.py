#!/usr/bin/env python3
"""Replay the H24 square-mass tail with a lower terminal mass floor."""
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


def certificate():
    L = 4687400000
    fn = guard.r.base.c.certify_composed_theorem
    p = getsource(fn)
    tail = p[p.index("    c_half = "):p.index("    # 5. Downstream")]
    g = getsource(guard.certificate)
    for old,new in [
        ("4250000000000","4220000000000"),
        ("4773600000000","4739904000000"),
        ("1,55","1,115"),
        ("F(19,8), F(15)","F(19,8), F(123,8)"),
        ("9500000","55000000"),
        ("2**60","2**65"),
        ('"201"','"206"'),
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
    repl = "        (" + repr(tail) + "," + repr(TAIL) + "),\n" + anchor
    g = g.replace(old, f"    assert source.count({anchor!r}) == 1\n"
                       f"    source = source.replace({anchor!r}, {repl!r})\n\n" + old)
    src = getsource(phase.certificate)
    env = {**vars(phase),
           "getsource": lambda f: g if f is guard.certificate else getsource(f)}
    exec(compile(src,"<H24 square-tail composition>","exec"),env)
    ans = env["certificate"](L)
    ans["seed"]["name"] = "Rounded 24-phase W1 integer-degree envelope with weak-L2 selector"
    k = int(ans["seed"]["k"])
    assert L+3 <= 4687600000 and k < 2*(3286588583236-1)
    assert 3**58 > 240000*2**74
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
