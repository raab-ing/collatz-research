#!/usr/bin/env python3
"""Replay two class splits for a longer projected prefix at §64 period."""
from inspect import getsource
from functools import lru_cache
from fractions import Fraction
import json
import sys
from types import SimpleNamespace

import lau_density_grand33_small_mass as mass
import lau_density_grand33_greedy as greedy
import lau_density_grand33_phase_round as phase


def certificate(L):
    r = (L-60)*125//237
    R = r+1
    J = (L-60)*3//5+1
    extra = J-R
    credit = (3*R+2*J)//5
    ap = (L-(J-1)-60)//2
    assert 0 < extra < credit and ap >= 1000 and J <= L+1
    b = phase.seed.B1
    old = "fixed = (d0//2+71)*unit"
    assert b.count(old) == 1
    b = b.replace(old, f"fixed = (d0//2+71-{credit})*unit")
    old = "    k, critical = first"
    assert b.count(old) == 1
    b = b.replace(old, old+f"\n    assert {J} <= min(k,L+1) and k+L-{J}+1 > m_reg3_max"
                          f"\n    assert 3*(k+L-{extra}+1) >= 2*d0")
    old = "        nums.append(n)"
    assert b.count(old) == 1
    b = b.replace(old, old+'''
        check_lo = max(hlo,(2*d0+2)//3)
        if check_lo <= hhi:
            for vv in range((check_lo-1)//prefix_R,(hhi-1)//prefix_R+1):
                assert prefix_saving(vv, rounded_24) >= Fraction(n,2**80)-Fraction(3,5)
''')
    old = "    assert first is not None and max_slack > 0"
    assert b.count(old) == 1
    b = b.replace(old, old+f"\n    assert max_slack < {credit-R-100000000}")
    proxy = SimpleNamespace(**{**vars(phase.seed), "B1": b})

    src = getsource(greedy.certificate)
    old = '    sq = getsource(square.certificate)'
    assert src.count(old) == 1
    sq = getsource(mass.certificate)
    a = "    L = 4687400000"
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
    src = src.replace(old, old+' "TAIL": prefix_tail,')
    env.update(proxy_seed=proxy, prefix_R=J, prefix_saving=prefix_saving, prefix_tail=mass.TAIL)
    exec(compile(src,"<prefix-conditioned H24 seed>","exec"),env)
    ans = env["certificate"](L)
    k = int(ans["seed"]["k"])
    assert L+2 <= 4687400000 and k < 2*(3101819251467-1)
    ans["seed"]["name"] = "Greedy integer W1 with prefix-conditioned Fourier lifts"
    ans["seed"]["prefix_digits"] = str(J)
    ans["seed"]["net_prefix_credit"] = str(credit)
    ans["seed"]["two_split_factor_loss_bound"] = "3/5"
    return ans


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv)>1 else 4683725000
    print(json.dumps(certificate(L), indent=2))
