#!/usr/bin/env python3
"""Exact absolute-cutoff B3 ladder with a sharper tilted lattice factor."""
import json
from math import isqrt, factorial
import sys
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

# Height, lower/upper gap, entry threshold, and (10^10 * proposed eta, 400 * lambda, bits).
BANDS = [
    (24, 234489, None, 74031, [(13669488, 5, 2), (20634484, 6, 3), (26534935, 7, 4), (31719047, 8, 5), (36396360, 9, 6), (40557663, 9, 7), (44446122, 10, 8), (48127520, 11, 9), (51532223, 11, 10), (54766717, 12, 11), (57887694, 12, 12), (60794715, 13, 13), (63663376, 14, 14), (66338499, 14, 15), (68995181, 15, 16), (71491963, 15, 17), (73985329, 16, 18), (76326062, 16, 19), (78666795, 16, 20), (80895440, 17, 21), (83098483, 17, 22), (85242876, 18, 23), (115591784, 24, 15)]),
    (24, 233612, 234489, 73985, [(13672499, 5, 2), (20639170, 6, 3), (26540836, 7, 4), (31725844, 8, 5), (36403823, 9, 6), (40567714, 9, 7), (44456407, 10, 8), (48137953, 11, 9), (51544772, 11, 10), (54779168, 12, 11), (57902086, 12, 12), (60808831, 13, 13), (63677211, 14, 14), (66353998, 14, 15), (69010283, 15, 16), (71508617, 15, 17), (74001497, 16, 18), (76343685, 16, 19), (78685874, 16, 20), (80913879, 17, 21), (83118291, 17, 22), (85262001, 18, 23), (115615656, 24, 15)]),
    (24, 227970, 233612, 73765, [(13687152, 5, 2), (20661926, 6, 3), (26569486, 7, 4), (31758856, 8, 5), (36440088, 9, 6), (40616396, 9, 7), (44506270, 10, 8), (48188584, 11, 9), (51605564, 11, 10), (54839549, 12, 11), (57971781, 12, 12), (60877255, 13, 13), (63744344, 14, 14), (66429114, 14, 15), (69083549, 15, 16), (71589334, 15, 17), (74079938, 16, 18), (76429111, 16, 19), (78778285, 16, 20), (81003273, 17, 21), (83214260, 17, 22), (85354743, 18, 23), (115731491, 24, 15)]),
    (24, 196005, 227970, 72350, [(13785374, 5, 2), (20813110, 6, 3), (26759196, 7, 4), (31977067, 8, 5), (36679544, 9, 6), (40937532, 9, 7), (44835051, 10, 8), (48522316, 11, 9), (52006124, 11, 10), (55237316, 12, 11), (58380013, 13, 12), (61327850, 13, 13), (64186376, 14, 14), (66923654, 14, 15), (69565862, 15, 16), (72120655, 15, 17), (74596230, 16, 18), (76991348, 16, 19), (79337334, 17, 20), (81591562, 17, 21), (83836011, 18, 22), (85965005, 18, 23), (116492660, 24, 15)]),
    (22, 71182, 196005, 64334, [(14501320, 5, 2), (21859968, 6, 3), (28046920, 7, 4), (33442877, 8, 5), (38277858, 9, 6), (42699482, 10, 7), (46807078, 11, 8), (50670081, 12, 9), (54261480, 12, 10), (57653717, 13, 11), (60928005, 14, 12), (64006347, 14, 13), (66977659, 15, 14), (69850778, 15, 15), (72586185, 16, 16), (75279734, 16, 17), (77829454, 17, 18), (80364560, 17, 19), (82766800, 18, 20), (85161066, 18, 21), (87445302, 19, 22), (89713554, 19, 23), (121104779, 26, 15)]),
    (19, 1413, 71182, 33010, [(17500195, 9, 2), (26126445, 11, 3), (33417557, 12, 4), (39771090, 14, 5), (45515203, 15, 6), (50722663, 17, 7), (55543477, 18, 8), (60054289, 19, 9), (64299684, 20, 10), (68315420, 22, 11), (72124458, 23, 12), (75766363, 24, 13), (79260446, 25, 14), (82620141, 25, 15), (85853609, 26, 16), (88979315, 27, 17), (92008343, 28, 18), (94950295, 29, 19), (97813535, 30, 20), (100605379, 31, 21), (103314811, 31, 22), (105957020, 32, 23), (139947273, 42, 15)]),
    (0, 0, 1413, 15479, [(8259772, 60, 2), (10989375, 71, 3), (13334899, 81, 4), (15409588, 90, 5), (17320122, 97, 6), (19097497, 104, 7), (20775786, 109, 8), (22377044, 114, 9), (23919021, 118, 10), (25414405, 121, 11), (26871668, 124, 12), (28298904, 127, 13), (29701203, 129, 14), (31083561, 130, 15), (32447486, 132, 16), (33798040, 133, 17), (35136391, 134, 18), (36463685, 135, 19), (37781216, 136, 20), (39090474, 137, 21), (40393217, 138, 22), (41691183, 138, 23), (58576159, 142, 15)]),
]


def tilt_discount(W, z):
    # Both branches are checked at the band threshold, and decay thereafter.
    best=F(1)
    assert F(65,64)*F(109,200)<F(277,500)
    assert F(1,2)-F(9,50)/3-F(9,50)**3/24>0
    assert 2*F(157,50)*F(277,500)*F(223,500)*F(201,250)**2 > 1/(1-F(1,6*64))
    for v in tuple(F(p,1000) for p in (600,750,850,900,930,950,970,980,990,995)):
        if v*W<64:
            continue
        b1=b.exp_neg_up((1-v)*W*(z/4+z*z/32))
        x=v*W
        root=F(isqrt((x.numerator<<80)//x.denominator),1<<40)
        u=z/2
        cutoff=u-u*u/2+u**3/6-u**4/24
        assert cutoff>z/(2+z)
        b2=F(201,250)/(cutoff*root)
        best=min(best,max(b1,b2))
    return best


def certificate(path):
    tab, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB, A = F(151059,10), F(153,100)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=15105, r_hi=LB/(base["D_star"]-1), C=600,
                bands=[(h,l,r,str(F(rows[-1][0],10**10)),mc) for h,l,r,mc,rows in BANDS])
    original, good=b.contraction,b.G_GOOD
    by_hi={r:rows for _,_,r,_,rows in BANDS}
    detail=[]
    def contraction(A, mc, hi, Delta, q, eta):
        w=b.W_TOP if hi is None else F(hi,mc)
        rem0=1-w/4-F(Delta+14,4*mc)
        cuts=by_hi[hi]
        assert all(x[0]<y[0] for x,y in zip(cuts,cuts[1:]))
        lows, highs, tails, margins, certified_etas=[],[],[],[],[]
        for i,(en,ln,bits) in enumerate(cuts):
            e,z=F(en,10**10),F(ln,400)
            assert 0<z<=F(9,25) and rem0>e
            ez=sum(z**j/factorial(j) for j in range(7))+z**7/(factorial(7)*(1-z/8))
            assert 11*ez<16
            C=5*ez**2/(16-11*ez)
            discount=tilt_discount(w*mc+Delta,z)
            log_target=b.ln_hi(discount*C*2**bits)
            if i==len(cuts)-1:
                log_target+=A*b.ln_hi(mc)
            exact_eta=(log_target/mc+(w+F(Delta,mc))*z*z/32)/z
            e=max(e, F((exact_eta*10**10)//1+1,10**10))
            assert rem0>e
            if i: assert e>last, (hi,i,e,last)
            last=e
            certified_etas.append(int(e*10**10))
            c=z*e-(w+F(Delta,mc))*z*z/32
            assert c>0
            if i==len(cuts)-1:
                assert c*mc>=A
            margins.append(c*mc-log_target)
            u,v=b.pow_bounds(1/(rem0-e),A)
            lows.append(u);highs.append(v);tails.append(F(1,2**bits))
        assert min(margins)>0
        rem=rem0-last
        J0=int(rem*mc)
        l145,l145_marg=b.lemma145(A,J0)
        extra=sum(min(q,t)*(hi-lo) for t,hi,lo in zip(tails,highs[1:],lows))
        zg=q*highs[0]+extra+tails[-1]
        detail.append(dict(Band_hi=hi, weighted_slab_addition_hi=b.sci(extra,True),
                           total_hi=b.dec(zg,10,True), certified_etas10=certified_etas,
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
    assert D==F(151099,5) and J==15110 and final
    assert 30220**153*1000**100 < 30342**153*995**100
    return dict(table_sha256=sha,L_B=str(LB),D_F_eff=str(D),A_b=str(A),D_F=30220,J_min=J,
                m_1=spec["m_1"],cutoffs=BANDS,bands=result["bands"],weighted=detail,
                final_lemma_14_5_margin=b.sci(margin))


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else b.TABLES
    print(json.dumps(certificate(path),indent=2))
