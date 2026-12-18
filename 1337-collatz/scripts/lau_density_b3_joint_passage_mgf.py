#!/usr/bin/env python3
"""Exact B3 ladder with a joint raw-index and closing-delay moment."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

# Height, lower/upper gap, joint cutoff in 10^-10, threshold, bits, 100*lambda.
BANDS = [
    (24, 311478, None, 98732732, 98316, 9, 5),
    (24, 310425, 311478, 98482778, 98267, 9, 5),
    (24, 303216, 310425, 98572761, 98002, 9, 5),
    (24, 258668, 303216, 99201248, 96188, 9, 5),
    (22, 91545, 258668, 103651022, 84977, 9, 5),
    (19, 1469, 91545, 121584090, 42823, 10, 9),
    (0, 0, 1469, 52275444, 19874, 12, 30),
]


def certificate(path):
    table, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB, A = F(193949, 10), F(153,100)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=19394, r_hi=LB/(base["D_star"]-1), C=600,
                bands=[(h,l,r,str(F(eta,10**10)),mc) for h,l,r,eta,mc,_,_ in BANDS])
    original, good=b.contraction,b.G_GOOD
    by_hi={r:(bits,F(lam,100)) for _,_,r,_,_,bits,lam in BANDS}
    def contraction(A, mc, hi, Delta, q, eta):
        bits, lam=by_hi[hi]
        w=b.W_TOP if hi is None else F(hi,mc)
        rem=1-w/4-eta-F(Delta+14,4*mc)
        assert 0<lam<F(5,16) and rem>0
        J0=int(rem*mc)
        l145,l145_marg=b.lemma145(A,J0)
        b.G_GOOD=1-F(1,2**bits)
        zg=q*b.pow_bounds(1/rem,A)[1]
        good=b.pow_lt(1/rem,A,b.G_GOOD/q)
        C=F(5,16)/((1-lam)*(F(5,16)-lam))
        c=lam*eta-(w+F(Delta,mc))*lam**2/32
        margin=c*mc-A*b.ln_hi(mc)-b.ln_hi(C*2**bits)
        ok=good and l145 and c*mc>=A and margin>0
        return dict(ok=ok,rem=rem,J0=J0,l145_marg=l145_marg,zg=zg,
                    exc_marg=margin,branch="joint-mgf")
    b.contraction=contraction
    try:
        ok,result=b.check_row(spec,table,True,explicit_top=True)
    finally:
        b.contraction,b.G_GOOD=original,good
    if not ok:
        print(result["bands"],file=sys.stderr)
    assert ok and result["L"] == LB
    D = 2*LB+8
    J = (int(D)+1)//2
    final, margin = b.lemma145(A, J)
    assert D == F(193989,5) and J == 19399 and final
    assert 38798**153*25**100 < 39954**153*24**100
    return dict(table_sha256=sha, L_B=str(LB), D_F_eff=str(D), A_b=str(A), D_F=38798, J_min=J,
                m_1=spec["m_1"], exception_bits=[v[-2] for v in BANDS],
                lambda_values=[str(F(v[-1],100)) for v in BANDS],
                bands=result["bands"], final_lemma_14_5_margin=b.sci(margin))


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else b.TABLES
    print(json.dumps(certificate(path), indent=2))
