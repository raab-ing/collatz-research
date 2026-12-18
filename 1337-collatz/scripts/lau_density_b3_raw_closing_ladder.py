#!/usr/bin/env python3
"""Exact B3 ladder with split raw and closing first-passage tails."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

# Height, lower and upper gap, raw cutoff, closing cutoff, base threshold, bits.
BANDS = [
    (24, 320975, None, 98318467, 6870508, 101579, 9),
    (24, 313432, 320975, 98095033, 6570093, 101313, 9),
    (24, 266341, 313432, 98729348, 6687759, 99415, 9),
    (22, 92233, 266341, 102931740, 7533936, 87561, 9),
    (19, 1411, 92233, 120690057, 14887099, 43645, 10),
    (0, 0, 1411, 32409950, 32044425, 20466, 12),
]


def certificate(path):
    table, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB, A = F(199729, 10), F(153,100)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=19972, r_hi=LB/(base["D_star"]-1), C=600,
                bands=[(h,l,r,str(F(alpha,10**10)),mc) for h,l,r,alpha,beta,mc,bits in BANDS])
    original, good=b.contraction,b.G_GOOD
    by_hi={r:(F(beta,10**10),bits) for _,_,r,_,beta,_,bits in BANDS}
    def contraction(A, mc, hi, Delta, q, alpha):
        beta,bits=by_hi[hi]
        w=b.W_TOP if hi is None else F(hi,mc)
        rem=1-w/4-alpha-beta-F(Delta+14,4*mc)
        assert alpha*mc>1 and rem>0
        J0=int(rem*mc)
        l145,l145_marg=b.lemma145(A,J0)
        b.G_GOOD=1-F(1,2**bits)
        zg=q*b.pow_bounds(1/rem,A)[1]
        good=b.pow_lt(1/rem,A,b.G_GOOD/q)
        c1=8*(alpha-F(1,mc))**2/(w+F(Delta,mc))
        c2=beta*b.ln_lo(F(16,11))
        logm=A*b.ln_hi(mc)
        a=c1*mc-logm-b.ln_hi(2**(bits+1))
        e=c2*mc-logm-b.ln_hi(F(16,11)*2**(bits+1))
        ok=good and l145 and c1*mc>=A and c2*mc>=A and min(a,e)>0
        return dict(ok=ok,rem=rem,J0=J0,l145_marg=l145_marg,zg=zg,
                    exc_marg=min(a,e),branch="raw" if a<e else "closing")
    b.contraction=contraction
    try:
        ok,result=b.check_row(spec,table,True,explicit_top=True)
    finally:
        b.contraction,b.G_GOOD=original,good
    assert ok and result["L"] == LB
    D = 2*LB+8
    J = (int(D)+1)//2
    final, margin = b.lemma145(A, J)
    assert D == F(199769,5) and J == 19977 and final
    assert 2**33*39954**153*25**100 < 44542**154*24**100
    return dict(table_sha256=sha, L_B=str(LB), D_F_eff=str(D), A_b=str(A), D_F=39954, J_min=J,
                m_1=spec["m_1"], exception_bits=[v[-1] for v in BANDS],
                closing_cutoffs=[str(F(v[4],10**10)) for v in BANDS],
                bands=result["bands"], final_lemma_14_5_margin=b.sci(margin))


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else b.TABLES
    print(json.dumps(certificate(path), indent=2))
