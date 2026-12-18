#!/usr/bin/env python3
"""Exact M26 ladder with band-specific nonexpansion budgets."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
import lau_density_b3_ladder as b

BANDS=[
    (26,2098076,None,"26397667/5000000000",None,11),
    (26,2096894,2098076,"5052561/1000000000",661495,11),
    (26,2087446,2096894,"10046513/2000000000",661144,11),
    (26,2010314,2087446,"50421433/10000000000",658791,11),
    (25,1417201,2010314,"10159563/2000000000",639425,11),
    (22,86662,1417201,"56002749/10000000000",490686,11),
    (10,680,86662,"1590498591/10000000000",226675,12),
    (0,0,680,"123496591/10000000000",136462,12),
]


def certificate(path):
    table,sha,_=b.load_tables(path)
    base=b.ROWS[0]
    assert [(h,l,r) for h,l,r,*_ in BANDS]==[(h,l,r) for h,l,r,*_ in base["bands"]]
    LB=F(1335509,10)
    spec=dict(base,m_1=133550,r_hi=LB/(base["D_star"]-1),bands=[v[:5] for v in BANDS])
    initial,bg,bl=b.contraction,b.G_GOOD,b.LN_4E6_HI
    budget={r:t for _,_,r,_,_,t in BANDS}
    def contraction(A,mc,hi,Delta,q,eta):
        t=budget[hi]
        b.G_GOOD=1-F(1,2**t)
        b.LN_4E6_HI=b.ln_hi(2**(t+2))
        return initial(A,mc,hi,Delta,q,eta)
    b.contraction=contraction
    try:
        ok,result=b.check_row(spec,table,True)
    finally:
        b.contraction,b.G_GOOD,b.LN_4E6_HI=initial,bg,bl
    assert ok and result["L"]==LB
    D=2*LB+8
    J=(int(D)+1)//2
    final,margin=b.lemma145(base["A"],J)
    assert D==F(1335549,5) and J==133555 and final
    # At the lower trial L_B, band 4 has no admissible cutoff
    # within its fixed geometry and exception budget.
    low=F(1335508,10)
    q,_=b.paid_mass(25,1417201,table[25])
    A=base["A"]
    mc=639424
    assert not b.pow_lt(F(mc)/low,A,1/q)
    eta=F(507917071,10**11)
    hi,Delta=2010314,23
    rem=1-F(hi+Delta+14,4*mc)-eta
    assert b.pow_lt(rem,A,q/(1-F(1,2048)))
    gaussian=F(49,8)*eta**2*F(mc,hi+Delta)
    assert gaussian*mc<A*b.ln_lo(mc)+b.ln_lo(8192)
    return dict(table_sha256=sha,L_B=str(LB),D_F_eff=str(D),D_F=267110,J_min=J,
                m_1=spec["m_1"],exception_bits=[v[-1] for v in BANDS],
                bands=result["bands"],final_lemma_14_5_margin=b.sci(margin),
                lower_trial=dict(L_B=str(low),band=4,max_m_c=mc,eta_split=str(eta)))


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else b.TABLES
    print(json.dumps(certificate(path),indent=2))
