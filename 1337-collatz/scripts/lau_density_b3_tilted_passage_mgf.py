#!/usr/bin/env python3
"""Exact nested-tail B3 ladder with the joint passage moment."""
import json
from math import isqrt
import sys
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

# Height, lower/upper gap, entry threshold, and (10^10 * eta, 100 * lambda, bits).
BANDS = [
    (24, 238386, None, 75476, [(21414827, 2, 2), (26006666, 2, 3), (30598504, 2, 4), (35190342, 2, 5), (39782181, 2, 6), (43944990, 3, 7), (47006216, 3, 8), (50067441, 3, 9), (53128667, 3, 10), (56189892, 3, 11), (59251118, 3, 12), (62312343, 3, 13), (65240580, 4, 14), (67536499, 4, 15), (69832418, 4, 16), (72128337, 4, 17), (74424257, 4, 18), (76720176, 4, 19), (79016095, 4, 20), (81312014, 4, 21), (83607933, 4, 22), (85903852, 4, 23), (115335071, 6, 15)]),
    (24, 232585, 238386, 75256, [(21417417, 2, 2), (26022679, 2, 3), (30627941, 2, 4), (35233202, 2, 5), (39838464, 2, 6), (43973376, 3, 7), (47043550, 3, 8), (50113725, 3, 9), (53183900, 3, 10), (56254074, 3, 11), (59324249, 3, 12), (62394423, 3, 13), (65293165, 4, 14), (67595796, 4, 15), (69898427, 4, 16), (72201058, 4, 17), (74503689, 4, 18), (76806320, 4, 19), (79108951, 4, 20), (81411582, 4, 21), (83714213, 4, 22), (86016843, 4, 23), (115450111, 6, 15)]),
    (24, 199825, 232585, 73801, [(21431837, 2, 2), (26127892, 2, 3), (30823948, 2, 4), (35520003, 2, 5), (40216059, 2, 6), (44159041, 3, 7), (47289744, 3, 8), (50420448, 3, 9), (53551152, 3, 10), (56681855, 3, 11), (59812559, 3, 12), (62943263, 3, 13), (65639611, 4, 14), (67987638, 4, 15), (70335666, 4, 16), (72683694, 4, 17), (75031722, 4, 18), (77379749, 4, 19), (79727777, 4, 20), (82075805, 4, 21), (84423832, 4, 22), (86684694, 5, 23), (116212774, 6, 15)]),
    (22, 72363, 199825, 65584, [(21573549, 2, 2), (26857972, 2, 3), (32142395, 2, 4), (37426818, 2, 5), (41871326, 3, 6), (45394274, 3, 7), (48917223, 3, 8), (52440171, 3, 9), (55963120, 3, 10), (59486069, 3, 11), (62855967, 4, 12), (65498179, 4, 13), (68140390, 4, 14), (70782601, 4, 15), (73424813, 4, 16), (76067024, 4, 17), (78709236, 4, 18), (81351447, 4, 19), (83630191, 5, 20), (85743960, 5, 21), (87857730, 5, 22), (89971499, 5, 23), (121140536, 6, 15)]),
    (19, 1421, 72363, 33592, [(25160101, 3, 2), (32038199, 3, 3), (38916297, 3, 4), (44252316, 4, 5), (49410889, 4, 6), (53980137, 5, 7), (58106996, 5, 8), (62233855, 5, 9), (66360713, 5, 10), (70448943, 6, 11), (73887992, 6, 12), (77327041, 6, 13), (80766090, 6, 14), (83821541, 7, 15), (86769297, 7, 16), (89717053, 7, 17), (92664809, 7, 18), (95612566, 7, 19), (98560322, 7, 20), (101162635, 8, 21), (103741922, 8, 22), (106321209, 8, 23), (139955929, 10, 15)]),
    (0, 0, 1421, 15752, [(11143363, 19, 2), (13380625, 20, 3), (15574925, 21, 4), (17629924, 22, 5), (19569296, 23, 6), (21415097, 24, 7), (23189364, 25, 8), (24916452, 26, 9), (26608904, 26, 10), (28257015, 27, 11), (29866107, 28, 12), (31437670, 28, 13), (33009233, 28, 14), (34580796, 28, 15), (36101497, 29, 16), (37618868, 29, 17), (39136239, 29, 18), (40653609, 29, 19), (42170980, 29, 20), (43688351, 29, 21), (45205722, 29, 22), (46723093, 29, 23), (66402391, 30, 15)]),
]


def tilt_discount(W, z):
    # Both branches are checked at the band threshold, and decay thereafter.
    best=F(1)
    assert 2*3*F(12,25)*F(43,100) > 1/(1-F(1,6*64))
    for v in (F(1,5),F(7,20),F(1,2),F(13,20),F(4,5)):
        if v*W<64:
            continue
        b1=b.exp_neg_up((1-v)*W*z*z/32)
        x=v*W
        root=F(isqrt((x.numerator<<80)//x.denominator),1<<40)
        b2=(2+z)/(z*root)
        best=min(best,max(b1,b2))
    return best


def certificate(path):
    tab, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB, A = F(153719,10), F(153,100)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=15371, r_hi=LB/(base["D_star"]-1), C=600,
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
                    exc_marg=min(margins),branch="tilted-graded-mgf")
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
    assert D==F(153759,5) and J==15376 and final
    assert 30752**153*100**100 < 31710**153*96**100
    return dict(table_sha256=sha,L_B=str(LB),D_F_eff=str(D),A_b=str(A),D_F=30752,J_min=J,
                m_1=spec["m_1"],cutoffs=BANDS,bands=result["bands"],weighted=detail,
                final_lemma_14_5_margin=b.sci(margin))


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else b.TABLES
    print(json.dumps(certificate(path),indent=2))
