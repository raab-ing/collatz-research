#!/usr/bin/env python3
"""Exact nested-tail B3 ladder with the joint passage moment."""
import json
from math import isqrt, factorial
import sys
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

# Height, lower/upper gap, entry threshold, and (10^10 * eta, 400 * lambda, bits).
BANDS = [
    (24, 234746, None, 74330, [(13789353, 5, 2), (20721005, 6, 3), (26596752, 7, 4), (31761765, 8, 5), (36423834, 9, 6), (40568397, 9, 7), (44446055, 10, 8), (48118410, 11, 9), (51509416, 11, 10), (54737357, 12, 11), (57845780, 12, 12), (60748099, 13, 13), (63612632, 14, 14), (66276994, 14, 15), (68930735, 15, 16), (71417473, 15, 17), (73904211, 15, 18), (76240145, 16, 19), (78571462, 16, 20), (80799385, 17, 21), (82993565, 17, 22), (85137762, 18, 23), (115431612, 24, 15)]),
    (24, 229029, 234746, 74111, [(13804052, 5, 2), (20743614, 6, 3), (26625107, 7, 4), (31794362, 8, 5), (36459586, 9, 6), (40616397, 9, 7), (44495172, 10, 8), (48168239, 11, 9), (51569266, 11, 10), (54796758, 12, 11), (57914366, 12, 12), (60815392, 13, 13), (63678611, 14, 14), (66350846, 14, 15), (69002724, 15, 16), (71496811, 15, 17), (73985883, 16, 18), (76324089, 16, 19), (78662295, 16, 20), (80887206, 17, 21), (83087870, 17, 22), (85228849, 18, 23), (115545312, 24, 15)]),
    (24, 196888, 229029, 72677, [(13904828, 5, 2), (20897246, 6, 3), (26817178, 7, 4), (32014858, 8, 5), (36701254, 9, 6), (40940084, 9, 7), (44826397, 10, 8), (48504315, 11, 9), (51972448, 11, 10), (55197028, 12, 11), (58334037, 13, 12), (61268611, 13, 13), (64123141, 14, 14), (66848103, 14, 15), (69487620, 15, 16), (72030917, 15, 17), (74504819, 16, 18), (76889161, 16, 19), (79234277, 17, 20), (81478363, 17, 21), (83722450, 17, 22), (85841999, 18, 23), (116309929, 24, 15)]),
    (22, 71471, 196888, 64617, [(14632139, 5, 2), (21952127, 6, 3), (28110426, 7, 4), (33484242, 8, 5), (38301569, 9, 6), (42708772, 10, 7), (46804357, 11, 8), (50657197, 12, 9), (54232867, 12, 10), (57617597, 13, 11), (60885365, 14, 12), (63950225, 14, 13), (66916719, 15, 14), (69777255, 15, 15), (72509181, 16, 16), (75190934, 16, 17), (77738238, 17, 18), (80262240, 17, 19), (82662920, 18, 20), (85046700, 18, 21), (87330068, 19, 22), (89588386, 19, 23), (120925296, 26, 15)]),
    (19, 1418, 71471, 33144, [(17679372, 9, 2), (26263499, 11, 3), (33524096, 12, 4), (39853199, 14, 5), (45575936, 15, 6), (50767762, 17, 7), (55572464, 18, 8), (60068772, 19, 9), (64301035, 20, 10), (68305422, 21, 11), (72107677, 23, 12), (75739730, 24, 13), (79224709, 25, 14), (82570821, 25, 15), (85796369, 26, 16), (88914708, 27, 17), (91936863, 28, 18), (94872389, 29, 19), (97729606, 30, 20), (100515791, 31, 21), (103214269, 31, 22), (105851493, 32, 23), (139781822, 42, 15)]),
    (0, 0, 1418, 15542, [(8429372, 60, 2), (11143054, 71, 3), (13459760, 81, 4), (15540386, 90, 5), (17441936, 98, 6), (19211316, 104, 7), (20882299, 109, 8), (22476656, 114, 9), (24012115, 118, 10), (25501268, 121, 11), (26952480, 124, 12), (28373809, 127, 13), (29770356, 129, 14), (31147080, 130, 15), (32505421, 132, 16), (33850477, 133, 17), (35183381, 134, 18), (36505275, 135, 19), (37817448, 136, 20), (39121384, 137, 21), (40418832, 138, 22), (41711537, 138, 23), (58539297, 142, 15)]),
]


def tilt_discount(W, z):
    # Both branches are checked at the band threshold, and decay thereafter.
    best=F(1)
    assert 2*F(157,50)*F(57,100)*F(43,100)*F(13,16)**2 > 1/(1-F(1,6*64))
    for v in tuple(F(p,1000) for p in (600,750,850,900,930,950,970,980,990,995)):
        if v*W<64:
            continue
        b1=b.exp_neg_up((1-v)*W*(z/4+z*z/32))
        x=v*W
        root=F(isqrt((x.numerator<<80)//x.denominator),1<<40)
        b2=F(13,16)*(2+z)/(z*root)
        best=min(best,max(b1,b2))
    return best


def certificate(path):
    tab, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB, A = F(151669,10), F(153,100)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=15166, r_hi=LB/(base["D_star"]-1), C=600,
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
            e,z=F(en,10**10),F(ln,400)
            assert 0<z<=F(9,25) and rem0>e
            ez=sum(z**j/factorial(j) for j in range(7))+z**7/(factorial(7)*(1-z/8))
            assert 11*ez<16
            C=5*ez**2/(16-11*ez)
            c=z*e-(w+F(Delta,mc))*z*z/32
            assert c>0
            discount=tilt_discount(w*mc+Delta,z)
            log_target=b.ln_hi(discount*C*2**bits)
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
                    exc_marg=min(margins),branch="absolute-cutoff-tilted-mgf")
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
    assert D==F(151709,5) and J==15171 and final
    assert 30342**153*100**100 < 30752**153*98**100
    return dict(table_sha256=sha,L_B=str(LB),D_F_eff=str(D),A_b=str(A),D_F=30342,J_min=J,
                m_1=spec["m_1"],cutoffs=BANDS,bands=result["bands"],weighted=detail,
                final_lemma_14_5_margin=b.sci(margin))


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else b.TABLES
    print(json.dumps(certificate(path),indent=2))
