#!/usr/bin/env python3
"""Exact nested-tail B3 ladder with the joint passage moment."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

# Height, lower/upper gap, entry threshold, and (10^10 * eta, 100 * lambda, bits).
BANDS = [
    (24, 246878, None, 78178, [(28184045,1,2),(38098616,2,4),(46964885,2,6),(53924367,3,8),(62790636,3,11),(73444755,4,15),(86744159,4,21),(118943369,6,15)]),
    (24, 240974, 246878, 77941, [(28232011,1,2),(38138995,2,4),(47032225,2,6),(53975133,3,8),(62868362,3,11),(73517144,4,15),(86856988,4,21),(119068705,6,15)]),
    (24, 207015, 240974, 76459, [(28537925,1,2),(38395629,2,4),(47461235,2,6),(54297412,3,8),(63363018,3,11),(73976899,4,15),(87575308,4,21),(119864745,6,15)]),
    (22, 75163, 207015, 67934, [(29886182,2,2),(40089426,2,4),(49622328,3,6),(56424491,3,8),(66627735,3,11),(77011321,4,15),(91136546,5,21),(125013873,7,15)]),
    (19, 1450, 75163, 34820, [(34640833,2,2),(48041475,3,4),(58125161,4,6),(66882616,5,8),(78295232,6,11),(91225573,7,15),(107593300,8,21),(144576541,11,15)]),
    (0, 0, 1450, 16243, [(13225281,15,2),(17945716,21,4),(21812979,23,6),(25301565,25,8),(30184435,27,11),(36370790,28,15),(45304304,29,21),(67485229,30,15)]),
]


def certificate(path):
    tab, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB, A = F(158509,10), F(153,100)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=15850, r_hi=LB/(base["D_star"]-1), C=600,
                bands=[(h,l,r,str(F(rows[-1][0],10**10)),mc) for h,l,r,mc,rows in BANDS])
    original, good=b.contraction,b.G_GOOD
    by_hi={r:rows for _,_,r,_,rows in BANDS}
    detail=[]
    def contraction(A, mc, hi, Delta, q, eta):
        w=b.W_TOP if hi is None else F(hi,mc)
        rem0=1-w/4-F(Delta+14,4*mc)
        cuts=by_hi[hi]
        assert all(x[0]<y[0] for x,y in zip(cuts,cuts[1:]))
        lows, highs, tails, margins=[],[],[],[]
        for i,(en,ln,bits) in enumerate(cuts):
            e,z=F(en,10**10),F(ln,100)
            assert 0<z<F(5,16) and rem0>e
            C=F(5,16)/((1-z)*(F(5,16)-z))
            c=z*e-(w+F(Delta,mc))*z*z/32
            assert c>0
            log_target=b.ln_hi(C*2**bits)
            if i==len(cuts)-1:
                assert c*mc>=A
                log_target+=A*b.ln_hi(mc)
            margins.append(c*mc-log_target)
            u,v=b.pow_bounds(1/(rem0-e),A)
            lows.append(u);highs.append(v);tails.append(F(1,2**bits))
        assert min(margins)>0
        rem=rem0-eta
        J0=int(rem*mc)
        l145,l145_marg=b.lemma145(A,J0)
        extra=sum(min(q,t)*(hi-lo) for t,hi,lo in zip(tails,highs[1:],lows))
        zg=q*highs[0]+extra+tails[-1]
        detail.append(dict(Band_hi=hi, weighted_slab_addition_hi=b.sci(extra,True),
                           total_hi=b.dec(zg,10,True),
                           total_slack_lo=b.sci(1-zg), minimum_log_tail_slack=b.sci(min(margins))))
        return dict(ok=l145 and zg<1,rem=rem,J0=J0,l145_marg=l145_marg,zg=zg,
                    exc_marg=min(margins),branch="graded-joint-mgf")
    b.contraction=contraction
    b.G_GOOD=F(1)
    try:
        ok,result=b.check_row(spec,tab,True,explicit_top=True)
    finally:
        b.contraction,b.G_GOOD=original,good
    if not ok:
        print(result["bands"],file=sys.stderr)
    assert ok and result["L"]==LB
    D=2*LB+8
    J=(int(D)+1)//2
    final, margin=b.lemma145(A,J)
    assert D==F(158549,5) and J==15855 and final
    assert 31710**153*100**100 < 38798**153*74**100
    return dict(table_sha256=sha,L_B=str(LB),D_F_eff=str(D),A_b=str(A),D_F=31710,J_min=J,
                m_1=spec["m_1"],cutoffs=BANDS,bands=result["bands"],weighted=detail,
                final_lemma_14_5_margin=b.sci(margin))


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else b.TABLES
    print(json.dumps(certificate(path),indent=2))
