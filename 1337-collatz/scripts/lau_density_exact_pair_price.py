#!/usr/bin/env python3
"""Directed exact-pair prices on the §431/432 seed row."""
import inspect
import json
from math import factorial, isqrt
from pathlib import Path

import lau_density_indexed_overlap_617121160 as old
from lau_density_indexed_overlap_617121160 import F, UNIT

Z = 2**40


def exact_histogram(seed):
    source = inspect.getsource(old.reconstruct)
    key = "-(-y*BINS//UNIT)"
    assert source.count(key) == 1
    scope = dict(vars(old))
    exec(source.replace(key, "y"), scope)
    return scope["reconstruct"](seed)


def price_exponential(y):
    # Fixed-point Taylor sum through 32, with a geometric upper tail.
    x = -(-y*109861228867//10**11)
    assert 0 <= x <= 7*UNIT
    term = total = UNIT
    for j in range(1, 34):
        term = -(-term*x//(j*UNIT))
        total += term if j <= 32 else 2*term
    return F(total, UNIT)


def certificate(seed, baseline):
    counts, first = exact_histogram(seed)
    u = F(1, 2)
    ln_upper = 2*sum(u**(2*j+1)/(2*j+1) for j in range(24))
    ln_upper += 2*u**49/(49*(1-u*u))
    assert ln_upper < F(109861228867, 10**11)
    x = F(seed["tail_charged_gate_floor"])*F(1098612288668,10**12)
    v = 1/(F(3**67,4900000000*2**74)*sum(x**i/factorial(i) for i in range(13)))
    h0, B0 = (baseline[k] for k in ("weighted_numerator", "weighted_sum"))
    assert h0 == 157120894943412 and B0 == 34265704477712623
    Q0 = F(h0*h0*B0, 2**151)
    def row(zscale, first_price=False):
        vals = [(n, zscale//(1+v*price_exponential(y))) for y,n in counts]
        B = sum(n*z for n,z in vals)
        q = Q0*2**129*zscale/B
        h = isqrt(q.numerator//q.denominator)
        assert h*h <= q < (h+1)**2
        assert min(z for n,z in vals)>0 and h*max(z for n,z in vals)<2**60*zscale
        assert 1-v-F(h*h*B,2**129*zscale) >= 1-v-Q0
        if first_price:
            P0=2**50
            for j in range(baseline["first_bin"]):
                P0=-(-P0*1001073440//10**9)
            assert price_exponential(first*UNIT) <= F(P0,2**50)
        gain = 2*(F(h*B,2**64*zscale)-F(h0*B0,2**86))
        saving = gain.__floor__()
        assert (gain-saving)*2**145>4*(old.K-5)
        return dict(weight_scale=zscale,weighted_sum=B,overlap_numerator=h,
                    log2_denominator_saving_over_M_gt=saving)
    return dict(exact_pair_values=len(counts), largest_pair_times_2_to_80=counts[-1][0], pairs=sum(n for _,n in counts),
                first_price_no_higher=True, legal_budget_no_higher=True,
                rows=[row(2**22),row(Z,True)])


if __name__ == "__main__":
    base = Path(__file__).resolve().parent.parent/"results"
    seed = json.loads((base/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121160.json").read_text())["seed"]
    previous = json.loads((base/"lau-density-indexed-overlap-617121160.json").read_text())
    print(json.dumps(certificate(seed, previous), indent=2, sort_keys=True))
