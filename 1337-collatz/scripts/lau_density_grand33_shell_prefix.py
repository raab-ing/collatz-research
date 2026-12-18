#!/usr/bin/env python3
"""Replay shell-specific prefix losses on the §66 adaptive period."""
from inspect import getsource
from functools import lru_cache
from fractions import Fraction
import json
import sys
from types import SimpleNamespace

import lau_density_grand33_adaptive_offset as adaptive
import lau_density_grand33_greedy as greedy
import lau_density_grand33_phase_round as phase


def certificate(L):
    r = (L-60)*125//237
    R = r+1
    J = (L-60)*3//5+1
    extra = J-R
    credit_old = (3*R+2*J)//5
    credit = (7*J+R)//8
    ap = (L-(J-1)-60)//2
    assert 0 < extra < credit and ap >= 1000 and J <= L+1
    b = phase.seed.B1
    old = "fixed = (d0//2+71)*unit"
    assert b.count(old) == 1
    b = b.replace(old, f"fixed = (d0//2+71-{credit})*unit")
    old = "    k, critical = first"
    assert b.count(old) == 1
    b = b.replace(old, old+f"\n    assert {J} <= min(k,L+1) and k+L-{J}+1 > m_reg3_max"
                          f"\n    assert 3*(k+L-{extra}+1) >= 2*d0"+f"""
    hcut = (3*d0+1)//2
    steps = d0+k-hcut
    ix1, ix2 = d0//R-v0, hcut//R-v0
    assert steps > 0 and 0 <= ix1 <= ix2 < len(nums)
    assert 40*steps*(nums[ix1]-nums[ix2]) >= 19*{extra}*2**80
    assert critical-k*unit-fixed < ({credit-credit_old}-100000000)*unit
""")
    old = "        nums.append(n)"
    assert b.count(old) == 1
    b = b.replace(old, old+'''
        check_lo = max(hlo,(2*d0+2)//3)
        if check_lo <= hhi:
            for vv in range((check_lo-1)//prefix_R,(hhi-1)//prefix_R+1):
                new_lower = prefix_saving(vv, rounded_24)
                assert new_lower >= Fraction(n,2**80)-Fraction(3,5)
                high_lo = (3*d0+1)//2-(prefix_R-R)+1
                if min(hhi,(vv+1)*prefix_R) >= high_lo:
                    assert new_lower >= Fraction(n,2**80)-Fraction(1,8)
''')
    proxy = SimpleNamespace(**{**vars(phase.seed), "B1": b})

    src = getsource(greedy.certificate)
    old = '    sq = getsource(square.certificate)'
    assert src.count(old) == 1
    sq = getsource(adaptive.certificate)
    a = "    L = 4599500000"
    assert sq.count(a) == 1
    sq = sq.replace(a, "    L = 4702700000")  # §61 wrapper replaces this sentinel.
    src = src.replace(old, "    sq = reserve_code")
    a = '    old = \'    new_buckets = seed.B1.replace(old, new)\''
    assert src.count(a) == 1
    src = src.replace(a, '''    gate_old = "    def with_phase(fn, changes):"
    assert src.count(gate_old) == 1
    src = src.replace(gate_old, gate_patch)
'''+a)
    gate_patch = f"""    def with_phase(fn, changes):
        if fn is seed.base.c.certify_seed_tier3B_W2_VMVT:
            gate = "req_sum_beta = Fraction(k) + Fraction(d0,2) + 71"
            assert sum(n.count(gate) for _,n in changes) == 1
            changes = [(o,n.replace(gate,gate+" - {credit}")) for o,n in changes]
"""

    @lru_cache(maxsize=None)
    def prefix_saving(v, evaluator):
        j0 = (2*(v+1)*J+v)//(2*(2*ap+J))+1
        j1 = ((4*v+2)*J+v)//(4*(ap+J))
        assert 1 <= j0 <= j1 < v
        cnt = j1-j0+1
        sav = ((2*ap+J)*(cnt*(j0+j1)//2)-cnt*(v+1)*J
               -Fraction(cnt*v,2)+J*((v-j1-1)*(v-j1)//2))
        s,_,eta,logD = evaluator(v)
        loss = (v*greedy.frac_log3_hi(9*s)+(2*eta+1)*ap
                +2*s*greedy.frac_log3_hi_frac(1+greedy.PI_HI*v)+2*logD)
        return Fraction(sav-loss,2*s*s)-Fraction(1,10**10)

    hook = '            patched.__globals__["rounded_24"] = scope["_eval_vmvt_single_d"]'
    assert getsource(phase.certificate).count(hook) == 1
    phase_code = getsource(phase.certificate).replace(hook,hook+'''
            from functools import lru_cache
            patched.__globals__["rounded_24"] = lru_cache(maxsize=None)(patched.__globals__["rounded_24"])
            patched.__globals__["prefix_R"] = prefix_R
            patched.__globals__["prefix_saving"] = prefix_saving
''')
    env = {**vars(greedy), "reserve_code": sq, "gate_patch": gate_patch,
           "getsource": lambda f: phase_code.replace(
               "    scope = {**original.__globals__,", "    seed = proxy_seed\n    scope = {**original.__globals__,"
           ) if f is phase.certificate else getsource(f)}
    # Pass the cloned bucket module down to the nested phase namespace.
    old = ', "better_loss": better_loss}'
    assert src.count(old) == 2
    src = src.replace(old, ', "better_loss": better_loss, "proxy_seed": proxy_seed, "prefix_R": prefix_R, "prefix_saving": prefix_saving}')
    old = '    env = {**vars(square),'
    assert src.count(old) == 1
    src = src.replace(old, old+' "TAIL": prefix_tail, "FINITE_EDITS": prefix_finite,')
    env.update(proxy_seed=proxy, prefix_R=J, prefix_saving=prefix_saving, prefix_tail=adaptive.TAIL, prefix_finite=adaptive.FINITE_EDITS)
    exec(compile(src,"<prefix-conditioned H24 seed>","exec"),env)
    ans = env["certificate"](L)
    k = int(ans["seed"]["k"])
    assert L+2 <= 4599500000 and k < 2*(2953639330726-1)
    ans["seed"]["name"] = "Greedy integer W1 with conductor-shell prefix losses"
    ans["seed"]["prefix_digits"] = str(J)
    ans["seed"]["net_prefix_credit"] = str(credit)
    ans["seed"]["two_split_factor_loss_bound"] = ["3/5", "1/8"]
    return ans


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv)>1 else 4594650000
    print(json.dumps(certificate(L), indent=2))
