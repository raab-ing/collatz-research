#!/usr/bin/env python3
"""Replay a finite grid of prefix splits on the §71 contracting-tangent period."""
from inspect import getsource
from functools import lru_cache
from fractions import Fraction
import json
import sys
from types import SimpleNamespace

import lau_density_grand33_tangent_offset as knot
import lau_density_grand33_greedy as greedy
import lau_density_grand33_phase_round as phase


def certificate(L):
    r = (L-60)*125//237
    R = r+1
    # (relative depth, low-shell debit, high-shell debit), in hundredths.
    rows = [(55,25,5),(57,40,8),(59,65,12),(61,95,17),(63,135,24),
            (65,180,32),(67,240,42),(69,310,53),(71,400,65),
            (73,490,78),(75,605,92)]
    grid = [(R, Fraction(0), Fraction(0))]
    grid += [(1+(L-60)*p//100, Fraction(lo,100), Fraction(hi,100)) for p,lo,hi in rows]
    values, paths = [Fraction(0)], [()]
    for j, (split, _, hi) in enumerate(grid[1:],1):
        val, i = max((values[i]+(split-grid[i][0])*(1-hi),i) for i in range(j))
        values.append(val)
        paths.append(paths[i]+(j,))
    end = max(range(len(grid)),key=values.__getitem__)
    J = grid[end][0]
    credit = int(R+values[end])
    splits = tuple(grid[i] for i in paths[end])
    extra = J-R
    low, high = Fraction(0), Fraction(0)
    prev = R
    for split, lo, hi in splits:
        low += (split-prev)*lo
        high += (split-prev)*hi
        prev = split
    diff = low-high
    assert credit == int(J-high) and 0 < extra < credit and J <= L+1
    b = phase.seed.B1
    old = "fixed = (d0//2+71)*unit"
    assert b.count(old) == 1
    b = b.replace(old, f"fixed = (d0//2+71-{credit})*unit")
    b = b.replace("assert first is not None and max_slack > 0",
                  "assert first is not None and max_slack > 0, ('gate',kstar,str(max_slack))")
    old = "                assert deficit >= 0\n                step = deficit//(n-unit)+1"
    assert b.count(old) == 1
    b = b.replace(old, f"""                k_min = (2*d0+2)//3+{extra}-L-1
                step = max(1, deficit//(n-unit)+1, k_min+d0-first_h+1)""")
    old = "    k, critical = first"
    assert b.count(old) == 1
    b = b.replace(old, old+f"\n    assert {J} <= min(k,L+1) and k+L-{J}+1 > m_reg3_max"
                          f"\n    assert 3*(k+L-{extra}+1) >= 2*d0"+f"""
    hcut = (3*d0+1)//2
    steps = d0+k-hcut
    ix1, ix2 = d0//R-v0, hcut//R-v0
    assert steps > 0 and 0 <= ix1 <= ix2 < len(nums)
    assert {diff.denominator}*steps*(nums[ix1]-nums[ix2]) >= {diff.numerator}*2**80, ("telescope", steps, nums[ix1]-nums[ix2], {diff.numerator}, {diff.denominator})
""")
    old = "        nums.append(n)"
    assert b.count(old) == 1
    b = b.replace(old, old+'''
        check_lo = max(hlo,(2*d0+2)//3)
        if check_lo <= hhi:
            high_lo = (3*d0+1)//2-(prefix_R-R)+1
            for split,low_cost,high_cost in prefix_grid:
                for vv in range((check_lo-1)//split,(hhi-1)//split+1):
                    new_lower = prefix_saving(vv, split, rounded_24)
                    assert new_lower >= Fraction(n,2**80)-low_cost, (split,'low',str(Fraction(n,2**80)-new_lower))
                    if min(hhi,(vv+1)*split) >= high_lo:
                        assert new_lower >= Fraction(n,2**80)-high_cost, (split,'high',str(Fraction(n,2**80)-new_lower))
''')
    proxy = SimpleNamespace(**{**vars(phase.seed), "B1": b})

    src = getsource(greedy.certificate)
    old = '    sq = getsource(square.certificate)'
    assert src.count(old) == 1
    sq = getsource(knot.certificate)
    a = "    L = 4548500000"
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
    def prefix_saving(v, J, evaluator):
        ap = (L-(J-1)-60)//2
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
            patched.__globals__["prefix_grid"] = prefix_grid
            patched.__globals__["prefix_saving"] = prefix_saving
''')
    env = {**vars(greedy), "reserve_code": sq, "gate_patch": gate_patch,
           "getsource": lambda f: phase_code.replace(
               "    scope = {**original.__globals__,", "    seed = proxy_seed\n    scope = {**original.__globals__,"
           ) if f is phase.certificate else getsource(f)}
    # Pass the cloned bucket module down to the nested phase namespace.
    old = ', "better_loss": better_loss}'
    assert src.count(old) == 2
    src = src.replace(old, ', "better_loss": better_loss, "proxy_seed": proxy_seed, "prefix_R": prefix_R, "prefix_saving": prefix_saving, "prefix_grid": prefix_grid}')
    old = '    env = {**vars(square),'
    assert src.count(old) == 1
    src = src.replace(old, old+' "TAIL": prefix_tail, "FINITE_EDITS": prefix_finite, "knot_choice": knot_choice,')
    env.update(proxy_seed=proxy, prefix_R=J, prefix_saving=prefix_saving, prefix_tail=knot.TAIL, prefix_finite=knot.FINITE_EDITS,
               prefix_grid=grid[1:], knot_choice=knot.knot_choice)
    exec(compile(src,"<prefix-conditioned H24 seed>","exec"),env)
    ans = env["certificate"](L)
    k = int(ans["seed"]["k"])
    assert L+2 <= 4582000000 and k < 2*(3028050325688-1)
    ans["seed"]["name"] = "Greedy W1 with an optimized finite split grid"
    ans["seed"]["prefix_digits"] = str(J)
    ans["seed"]["net_prefix_credit"] = str(credit)
    ans["seed"]["chosen_chain"] = [[split,str(lo),str(hi)] for split,lo,hi in splits]
    ans["seed"]["grid_rows"] = rows
    ans["seed"]["shell_debit_difference"] = str(diff)
    return ans


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv)>1 else 4546250000
    print(json.dumps(certificate(L), indent=2))
