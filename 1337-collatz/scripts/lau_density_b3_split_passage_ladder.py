#!/usr/bin/env python3
"""Exact B3 ladder with the smaller one-passage mass above the six exceptions."""
import json
import sys
from inspect import getsource
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

BANDS = [
    (24, 359254, None, "848779/78125000", 113460, 9),
    (24, 355842, 359254, "108004601/10000000000", 113343, 9),
    (24, 332027, 355842, "108286627/10000000000", 112484, 9),
    (24, 209476, 332027, "110308707/10000000000", 106487, 9),
    (19, 14328, 209476, "123824257/10000000000", 75595, 10),
    (-1, 56, 14328, "95475389/5000000000", 26386, 9),
    (0, 0, 56, "54683499/2500000000", 22813, 9),
]


def certificate(path):
    table, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB = F(222669, 10)
    A=F(77,50)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=22266, r_hi=LB/(base["D_star"]-1),
                C=520, bands=[v[:5] for v in BANDS])
    src=getsource(b.check_row)
    old="        if H == 0:\n"
    assert src.count(old)==1
    src=src.replace(old,"""        if H == -1:
            assert lo >= 17
            q, Delta, s_max = F(77, 100), 0, None
        elif H == 0:
""")
    scope=vars(b).copy()
    exec(compile(src,"<split single-passage bands>","exec"),scope)
    good, ln = b.G_GOOD, b.LN_4E6_HI
    budget = {r: bits for _, _, r, _, _, bits in BANDS}
    def contraction(A, mc, hi, Delta, q, eta):
        bits=budget[hi]
        b.G_GOOD=scope["G_GOOD"]=1-F(1,2**bits)
        b.LN_4E6_HI=b.ln_hi(2**(bits+2))
        return b.contraction(A,mc,hi,Delta,q,eta)
    scope["contraction"]=contraction
    try:
        ok,result=scope["check_row"](spec,table,True,explicit_top=True)
    finally:
        b.G_GOOD,b.LN_4E6_HI=good,ln
    assert ok and result["L"] == LB
    D = 2*LB+8
    J = (int(D)+1)//2
    final, margin = b.lemma145(A, J)
    assert D == F(222709,5) and J == 22271 and final
    assert F(37,160)>F(23,100)
    assert F(61817834604121,268435456000000)>F(23,100)
    assert F(3927606451461,16777216000000)>F(23,100)
    assert 2**(33*19)*44542**770*25**500 < 61620**789*24**500
    assert 2**(34*19)*44542**770 < 61620**789
    assert 2**(35*19)*44542**770 > 61620**789
    return dict(table_sha256=sha, L_B=str(LB), D_F_eff=str(D), A_b=str(A), D_F=44542, J_min=J,
                m_1=spec["m_1"], exception_bits=list(budget.values()),
                bands=result["bands"], final_lemma_14_5_margin=b.sci(margin))


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else b.TABLES
    print(json.dumps(certificate(path), indent=2))
