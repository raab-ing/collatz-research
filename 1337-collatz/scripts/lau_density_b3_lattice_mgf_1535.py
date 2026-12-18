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
    (24, 244204, None, 77076, [(13409479, 5, 2), (20232013, 6, 3), (26022097, 7, 4), (31117916, 8, 5), (35614434, 8, 6), (39719714, 9, 7), (43564012, 10, 8), (47161226, 10, 9), (50477512, 11, 10), (53689983, 12, 11), (56687662, 12, 12), (59584379, 13, 13), (62351467, 13, 14), (65012733, 14, 15), (67582172, 14, 16), (70065420, 15, 17), (72463562, 15, 18), (74810736, 16, 19), (77058995, 16, 20), (79301278, 17, 21), (81417286, 17, 22), (83533294, 17, 23), (113530196, 23, 15)]),
    (24, 243263, 244204, 77044, [(13411460, 5, 2), (20235159, 6, 3), (26026104, 7, 4), (31122573, 8, 5), (35620958, 8, 6), (39726527, 9, 7), (43571043, 10, 8), (47169751, 10, 9), (50486060, 11, 10), (53698532, 12, 11), (56697455, 12, 12), (59594057, 13, 13), (62362294, 13, 14), (65023358, 14, 15), (67593864, 14, 16), (70076846, 15, 17), (72475984, 15, 18), (74822844, 16, 19), (77072036, 16, 20), (79313966, 17, 21), (81430854, 17, 22), (83547741, 17, 23), (113548048, 23, 15)]),
    (24, 237528, 243263, 76808, [(13424915, 5, 2), (20256659, 6, 3), (26053432, 7, 4), (31154194, 8, 5), (35666401, 8, 6), (39773618, 9, 7), (43619257, 10, 8), (47229023, 10, 9), (50545036, 11, 10), (53757046, 12, 11), (56765184, 12, 12), (59660470, 13, 13), (62437213, 13, 14), (65096330, 14, 15), (67674734, 14, 16), (70155295, 15, 17), (72561805, 15, 18), (74905885, 16, 19), (77161988, 16, 20), (79400866, 17, 21), (81524258, 17, 22), (83647649, 17, 23), (113670502, 23, 15)]),
    (24, 204554, 237528, 75370, [(13510425, 5, 2), (20391966, 6, 3), (26224818, 7, 4), (31352149, 8, 5), (35950445, 8, 6), (40067786, 9, 7), (43920317, 10, 8), (47568818, 11, 9), (50913034, 11, 10), (54122084, 12, 11), (57187615, 12, 12), (60074637, 13, 13), (62904357, 13, 14), (65551284, 14, 15), (68178881, 14, 16), (70644309, 15, 17), (73096734, 15, 18), (75423453, 16, 19), (77722601, 16, 20), (79942421, 17, 21), (82106325, 17, 22), (84243259, 18, 23), (114419803, 24, 15)]),
    (22, 75204, 204554, 67101, [(14146547, 5, 2), (21343698, 6, 3), (27405352, 7, 4), (32701054, 8, 5), (37453865, 9, 6), (41806829, 10, 7), (45856144, 11, 8), (49612475, 11, 9), (53112329, 12, 10), (56472373, 13, 11), (59650807, 13, 12), (62669570, 14, 13), (65620972, 14, 14), (68378592, 15, 15), (71106037, 16, 16), (73688514, 16, 17), (76237306, 17, 18), (78667873, 17, 19), (81074747, 18, 20), (83370282, 18, 21), (85663580, 19, 22), (87838298, 19, 23), (118886794, 25, 15)]),
    (19, 1469, 75204, 34644, [(17138600, 9, 2), (25567883, 10, 3), (32665431, 12, 4), (38938463, 14, 5), (44517457, 15, 6), (49643650, 16, 7), (54380090, 18, 8), (58778123, 19, 9), (62922329, 20, 10), (66847486, 21, 11), (70582246, 22, 12), (74150434, 23, 13), (77572029, 24, 14), (80863914, 25, 15), (84040454, 26, 16), (87113953, 27, 17), (90078058, 27, 18), (92953255, 28, 19), (95752495, 29, 20), (98483045, 30, 21), (101150740, 30, 22), (103732907, 31, 23), (137374662, 41, 15)]),
    (0, 0, 1469, 16118, [(8012610, 59, 2), (10677619, 70, 3), (12949605, 80, 4), (14987309, 89, 5), (16846387, 96, 6), (18574308, 103, 7), (20203324, 108, 8), (21755894, 113, 9), (23249127, 117, 10), (24695428, 121, 11), (26104025, 124, 12), (27481589, 126, 13), (28834689, 128, 14), (30167018, 130, 15), (31482860, 132, 16), (32782861, 133, 17), (34071138, 134, 18), (35348792, 135, 19), (36617066, 136, 20), (37877392, 137, 21), (39131457, 138, 22), (40377965, 138, 23), (56798198, 142, 15)]),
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
    LB, A = F(157309,10), F(307,200)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=15730, r_hi=LB/(base["D_star"]-1), C=600,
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
    assert D==F(157349,5) and J==15735 and final
    assert 31470**307 < 7659409930*30220**306 and 31470**307 > 7659409929*30220**306
    return dict(table_sha256=sha,L_B=str(LB),D_F_eff=str(D),A_b=str(A),D_F=31470,J_min=J,
                m_1=spec["m_1"],cutoffs=BANDS,bands=result["bands"],weighted=detail,
                final_lemma_14_5_margin=b.sci(margin))


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else b.TABLES
    print(json.dumps(certificate(path),indent=2))
