#!/usr/bin/env python3
"""Replay the prefix-conditioned Fourier gate on §62 propagation."""
from inspect import getsource
import json
import sys
from types import SimpleNamespace

import lau_density_grand33_exact_reserve as reserve
import lau_density_grand33_greedy as greedy
import lau_density_grand33_phase_round as phase


def certificate(L):
    r = (L-60)*125//237
    J = r+1
    b = phase.seed.B1
    old = "fixed = (d0//2+71)*unit"
    assert b.count(old) == 1
    b = b.replace(old, "fixed = (d0//2+71-R)*unit")
    old = "    k, critical = first"
    assert b.count(old) == 1
    b = b.replace(old, old+"\n    assert 1 <= R <= min(k,L+1) and k+L-R+1 > m_reg3_max")
    old = "    assert first is not None and max_slack > 0"
    assert b.count(old) == 1
    b = b.replace(old, old+"\n    assert max_slack < R-1900000000")
    proxy = SimpleNamespace(**{**vars(phase.seed), "B1": b})

    src = getsource(greedy.certificate)
    old = '    sq = getsource(square.certificate)'
    assert src.count(old) == 1
    sq = getsource(reserve.certificate)
    a = "    L = 4691000000"
    assert sq.count(a) == 1
    sq = sq.replace(a, "    L = 4702700000")  # §61 wrapper replaces this sentinel.
    src = src.replace(old, "    sq = reserve_code")
    a = '    old = \'    new_buckets = seed.B1.replace(old, new)\''
    assert src.count(a) == 1
    src = src.replace(a, '''    gate_old = "    def with_phase(fn, changes):"
    assert src.count(gate_old) == 1
    src = src.replace(gate_old, gate_patch)
'''+a)
    gate_patch = """    def with_phase(fn, changes):
        if fn is seed.base.c.certify_seed_tier3B_W2_VMVT:
            gate = "req_sum_beta = Fraction(k) + Fraction(d0,2) + 71"
            assert sum(n.count(gate) for _,n in changes) == 1
            changes = [(o,n.replace(gate,gate+" - r1_main")) for o,n in changes]
"""
    env = {**vars(greedy), "reserve_code": sq, "gate_patch": gate_patch,
           "getsource": lambda f: getsource(f).replace(
               "    scope = {**original.__globals__,", "    seed = proxy_seed\n    scope = {**original.__globals__,"
           ) if f is phase.certificate else getsource(f)}
    # Pass the cloned bucket module down to the nested phase namespace.
    old = ', "better_loss": better_loss}'
    assert src.count(old) == 2
    src = src.replace(old, ', "better_loss": better_loss, "proxy_seed": proxy_seed}')
    env["proxy_seed"] = proxy
    exec(compile(src,"<prefix-conditioned H24 seed>","exec"),env)
    ans = env["certificate"](L)
    k = int(ans["seed"]["k"])
    assert L+2 <= 4691000000 and k < 2*(3110787825313-1)
    ans["seed"]["name"] = "Greedy integer W1 with prefix-conditioned Fourier lifts"
    ans["seed"]["prefix_digits"] = str(J)
    return ans


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv)>1 else 4687600000
    print(json.dumps(certificate(L), indent=2))
