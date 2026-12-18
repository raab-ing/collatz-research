#!/usr/bin/env python3
"""Rebuild assigned top-factor price bins at the pinned §430 Fourier row."""
import inspect
import json
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as F, Fraction
from functools import lru_cache
from itertools import accumulate
from math import factorial, isqrt
from pathlib import Path
from textwrap import dedent

import lau_density_grand33_anchor_full as anchor
import lau_density_grand33_greedy as greedy
import lau_density_grand33_phase_round as phase

BINS, Z, ROUND, UNIT = 1024, 2**22, 2**50, 2**80
D, K, J, L = 225708125940, 159104484303, 496011085, 617121160
TOP = 328178069184164998491716670580481978
LAST = 3516024355993579614234575


def patched_evaluator():
    src=inspect.getsource(phase.original)
    for old,new in (
        ("PHASES_12","PHASES"),
        ("ceil_frac(mu * d)","int(mu * d + Fraction(1, 2))"),
        ("ceil_frac(tau * r)","int(tau * r + Fraction(1, 2))"),
        ("decay = Fraction","assert N_b >= 1\n        decay = Fraction"),
        ("Fraction(N_b, r), terms=35","N_b * (Fraction(1, r) + Fraction(1, 2*r*r)), terms=35"),
    ):
        assert src.count(old)==1
        src=src.replace(old,new)
    scope={**phase.original.__globals__,"PHASES":phase.PHASES}
    exec(src,scope)
    return lru_cache(None)(scope["_eval_vmvt_single_d"])


def factor_function(grid,R):
    # Exact coefficient formula of the existing all-short envelope, without
    # re-running propagation, the crossing search, or unused conductor rows.
    g=inspect.getsource(anchor.certificate)
    start=g.index("    def geometry(")
    end=g.index("    def prefix_envelope(",start)
    scope=dict(L=L,Lshort=L-64,R=R,greedy=greedy,Fraction=Fraction,
               improved_depths={1+(L-60)*p//100 for p in (49,51,53,55,57)},
               lru_cache=lru_cache,getsource=inspect.getsource)
    exec(dedent(g[start:end]),scope)
    fn=scope["prefix_saving"]
    evalr=patched_evaluator()
    def segment(depth,v):
        assert depth in grid
        return max(0,min(LAST,(fn(v,depth,evalr,L-64)*UNIT).__floor__()))
    return segment


def reconstruct(seed):
    assert int(seed["k"])==K and seed["projection"]==J
    assert F(seed["actual_top_debit"])*UNIT==LAST
    assert (F(seed["raw_gate"])+K+D//2+103-J)*UNIT==TOP
    R=(L-60)*125//237+1
    grid=sorted({R,*seed["depth_grid"]})
    H=D+K
    xlo=D+2
    m3=min(200*(L-64),D//5)
    segment=factor_function(grid,R)
    values=[]
    for dep in grid:
        start=m3//dep
        row=list(accumulate((segment(dep,v) for v in range(start,(H-1)//dep+1)),min))
        values.append((start,row))
    def point(i):
        x=H-i+1
        j=bisect_left(grid,J-i+1)
        return max(row[(x-1)//dep-a] for dep,(a,row) in zip(grid[j:],values[j:]))
    cuts={1,K}
    cuts.update(J-dep+1 for dep in grid if 1<J-dep+1<K)
    for dep in grid:
        cuts.update(H-v*dep+1 for v in range((xlo-1)//dep+1,(H-1)//dep+1)
                    if 1<H-v*dep+1<K)
    cuts=sorted(cuts)
    assert sum((b-a)*point(a) for a,b in zip(cuts,cuts[1:]))==TOP
    assert point(K-1)==LAST
    pairs=sorted({2,K-3}|{z for c in cuts for z in (c,c-1) if 2<z<K-3})
    counts=Counter()
    for a,b in zip(pairs,pairs[1:]):
        y=point(a)+point(a+1)
        assert y==point(b-1)+point(b)
        counts[-(-y*BINS//UNIT)]+=b-a
    assert sum(counts.values())==K-5
    return sorted(counts.items()),F(point(1),UNIT)


def allocation(seed,counts,first):
    x=F(seed["tail_charged_gate_floor"])*F(1098612288668,10**12)
    v=1/(F(3**67,4900000000*2**74)*sum(x**i/factorial(i) for i in range(13)))
    p0=F(1001073440,10**9)
    assert p0**BINS>3
    ceil=lambda x: -(-x.numerator//x.denominator)
    zpow=[ROUND]
    fbin=ceil(first*BINS)
    for _ in range(max(counts[-1][0],fbin)):
        zpow.append(ceil(zpow[-1]*p0))
    C=lambda j: 1+v*F(zpow[j],ROUND)
    zs=[(j,n,(Z/C(j)).__floor__()) for j,n in counts]
    B=sum(n*z for j,n,z in zs)
    avail=1-v-F(9,2**48)
    def strict_root(q):
        h=isqrt(q.numerator//q.denominator)
        return h-(h*h==q)
    h=strict_root(avail*2**129*Z/B)
    hu=strict_root(avail*2**129/sum(n*C(j) for j,n in counts))
    m=K-5
    gain=2*(F(h*B,2**86)-F(m*2263787477279,2**64))
    saving=1000*(gain//1000)
    assert (gain-saving)*2**145>4*m
    assert min(z for j,n,z in zs)>0 and h*max(z for j,n,z in zs)<2**82
    gap=F(219,220)*F(27,2)*F(681,500)-F(183,10)
    assert gap*2**9>1
    wp=F(9,220*2**48)
    cutoff=next(a for a in range(48,60) if C(fbin)*(F(1,2**a)+F(6,2**145))<wp)
    return dict(first_factor=str(first),first_bin=fbin,
                projection=J,k=K,top_sum_over_2_to_80=TOP, pairs=m,
                bins=len(counts),weighted_sum=B,weighted_numerator=h,
                uniform_numerator=hu,log2_denominator_saving_over_M_gt=saving,
                cutoff_exponent=cutoff,bins_and_inverse_costs=zs)


if __name__=="__main__":
    path=Path(__file__).resolve().parent.parent/"results/lau-density-fclosing-adaptive-quartersteps-500-wide-617121160.json"
    seed=json.loads(path.read_text())["seed"]
    print(json.dumps(allocation(seed,*reconstruct(seed)),indent=2,sort_keys=True))
