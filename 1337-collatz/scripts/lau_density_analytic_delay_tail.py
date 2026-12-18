#!/usr/bin/env python3
"""Exact analytic tail for the weighted stopped shell and endpoint constants."""
import json
from fractions import Fraction as F
from pathlib import Path


def certificate(finite):
    r=F(9473,10000)
    assert (49*r*r-27)/12>0 and ((49*r*r-27)/12)**2>2
    assert F(140,99)**2<2<F(99,70)**2
    assert 1/((2*F(140,99)-1)*r)<F(58,100)
    assert F(3,2)*(1+F(99,70))/r<F(383,100)
    t=F(27,20)
    x=t/24
    assert r*(1+x+x*x/2)>1 and t*F(641,24)>2
    assert F(3,2)*F(3,4)*F(441,100)*F(13,9)<8
    assert F(168,5)*F(13,9)<49 and 8+F(49*24,641)<10
    q=F(4911,5000)
    assert q**3>r and F(54,25)**3>10
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S=F(294663,2500)
    z=F(166007,250000)
    assert tail<F(353,10000) and finite+tail<S
    assert 3*S**3<2**24*z**3
    L=F(19237,5000)
    w=F(185549,200000)
    c=F(125992105,10**8)
    K=F(2110281,500000)
    assert (1+1/L)**3<2 and L*z*2**8>50 and c**3>2
    A=F(53,100)*8*c*(L/4)*z
    assert A*w+F(16851,20000)*w**(-3)<K
    assert F(951,1000)*A*w+F(481,500)*w**(-3)<K
    assert K*w**3>1
    base=85*F(1057,1024)*2**87*F(9,28)/K**2
    assert F(67,2)*F(334287,10**17)**2*base>91713
    assert F(403,10)*F(199177,10**17)**2*base>39167
    assert 2*33+5+87==158
    return dict(finite_upper=str(finite), analytic_tail_upper="353/10000",
                total_upper=str(S), shell_cube_factor="3*(294663/2500)^3",
                weak_K_upper="(2110281/500000)*2^33",
                coefficient_at_first_hit_67_over_2=91713,
                coefficient_at_first_hit_403_over_10=39167, log2_addend=158)


if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    prior=json.loads((root/"results/lau-density-overshoot-spacing-and-tail.json").read_text())
    finite=F(prior["finite_upper"])
    assert finite==F(123553687,1048576)
    print(json.dumps(certificate(finite),indent=2))
