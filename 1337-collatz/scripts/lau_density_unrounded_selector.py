#!/usr/bin/env python3
"""Replay the matched selector-mass and cutoff scalar on §433's geometry."""
import json
from fractions import Fraction as F
from math import factorial, floor
from pathlib import Path


def certificate():
    root = Path(__file__).resolve().parents[1] / "results"
    row = json.loads((root / "lau-density-fclosing-adaptive-quartersteps-500-wide-617121160.json").read_text())
    pair = json.loads((root / "lau-density-exact-pair-price.json").read_text())["rows"][1]
    old = json.loads((root / "lau-density-indexed-overlap-617121160.json").read_text())
    g, seed = row["propagation"], row["seed"]
    assert (g["D0"], g["q_sel"], g["y_sel"], seed["short_window"]) == (
        "200929500000", 36, 11747609622379394, 617121096)
    assert (pair["weight_scale"], pair["weighted_sum"], pair["overlap_numerator"]) == (
        2**40, 8986942204746472543246, 157082485069544)
    r = F(3**67, 4900000000 * 2**74)
    assert r*r > 1
    delta = F(seed["tail_charged_gate_floor"])
    x0 = delta * F(1098612288668, 10**12)
    ln_lo = 2 * sum(F(1, 2**(2*j+1)*(2*j+1)) for j in range(24))
    x = delta * ln_lo
    v0 = 1/(r * sum(x0**j/factorial(j) for j in range(13)))
    v = 1/(r * sum(x**j/factorial(j) for j in range(17)))
    assert 0 < v < v0 < 1 and (v0-v)*2**64 > 454767
    loss = F(pair["overlap_numerator"]**2 * pair["weighted_sum"], 2**169)
    reserve = 1 - v - loss
    y = F(old["first_factor"])
    Q = 2**80
    X = -floor(-Q*y*F(109861228867,10**11))
    ln_hi = ln_lo + F(2, 2**49 * 49) / F(3, 4)
    assert ln_hi < F(109861228867, 10**11) and 0 <= X <= 7*Q
    term = total = Q
    for j in range(1, 34):
        term = -(-term*X//(j*Q))
        total += term if j < 33 else 2*term
    C = 1 + v*F(total,Q)
    assert F(13627,10000)**2000 < 2**893
    mass = F(2867419999,10**25)
    assert F(g["Z_final_lo"])-F(g["fix_4_4_T_Jc_ub"]) > mass
    beta_old = [525208, 142135, 333670, 429466, 477338, 500969, 512986, 518861, 521798, 523400]
    rows = []
    for e, prior in zip([None, *range(45,55)], [beta_old[0], 0, *beta_old[1:]]):
        net = 2**48*(reserve-(0 if e is None else C*(F(1,2**e)+F(6,2**145))))
        sr = F(floor(net*10000),10000)
        assert net >= sr > 0
        X = F(3,2)*sr*F(13627,10000)*r*r
        sf = F(floor(X*10000)-1,10000)
        assert (X-sf)*2**14 > 1
        scalar = 85*sf*F(1057,1024)*2**87*F(9,28)*mass**2/F(3665609,10**6)**2
        beta = floor(scalar*10**9)
        assert scalar > F(beta,10**9) > F(prior,10**9)
        rows.append([e,str(sr),str(sf),beta])
    uniform = floor(rows[0][-1]*(1+F(2661362,10**9)))
    assert uniform > 526605
    bad = 2**48*(reserve-C*(F(1,2**44)+F(6,2**145)))
    assert bad < 0
    return dict(rows=rows,uniform_mul_10_9=uniform,
                scaled_v_improvement_lo=floor((v0-v)*2**64),
                scaled_failed_cutoff_44_upper_milli=-floor(-bad*1000))


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
