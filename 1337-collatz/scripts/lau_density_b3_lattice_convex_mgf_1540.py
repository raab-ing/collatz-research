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
    (24, 253947, None, 80150, [(13149922, 5, 2), (19842467, 6, 3), (25531676, 7, 4), (30473462, 7, 5), (34870758, 8, 6), (38928860, 9, 7), (42732931, 10, 8), (46192181, 10, 9), (49486266, 11, 10), (52631038, 11, 11), (55561559, 12, 12), (58444267, 12, 13), (61110179, 13, 14), (63770407, 14, 15), (66241300, 14, 16), (68712193, 14, 17), (71035699, 15, 18), (73341865, 15, 19), (75554451, 16, 20), (77716482, 16, 21), (79844617, 17, 22), (81879470, 17, 23), (111565445, 23, 15)]),
    (24, 252998, 253947, 80119, [(13151423, 5, 2), (19844952, 6, 3), (25534872, 7, 4), (30478570, 7, 5), (34876149, 8, 6), (38934451, 9, 7), (42738657, 10, 8), (46199245, 10, 9), (49493293, 11, 10), (52639283, 11, 11), (55569644, 12, 12), (58453467, 12, 13), (61119130, 13, 14), (63779120, 14, 15), (66250969, 14, 16), (68722817, 14, 17), (71045962, 15, 18), (73353021, 15, 19), (75565211, 16, 20), (77728079, 16, 21), (79855791, 17, 22), (81891431, 17, 23), (111580201, 23, 15)]),
    (24, 247175, 252998, 79881, [(13162946, 5, 2), (19864012, 6, 3), (25559372, 7, 4), (30517799, 7, 5), (34917525, 8, 6), (38977335, 9, 7), (42782553, 10, 8), (46253452, 10, 9), (49547181, 11, 10), (52702543, 11, 11), (55631644, 12, 12), (58517861, 13, 13), (61187783, 13, 14), (63845901, 14, 15), (66325115, 14, 16), (68804328, 14, 17), (71124667, 15, 18), (73438600, 15, 19), (75647708, 16, 20), (77817020, 16, 21), (79941445, 17, 22), (81983151, 17, 23), (111693275, 23, 15)]),
    (24, 213172, 247175, 78421, [(13236714, 5, 2), (19984734, 6, 3), (25713979, 7, 4), (30758346, 8, 5), (35177743, 8, 6), (39246879, 9, 7), (43058333, 10, 8), (46593851, 10, 9), (49885492, 11, 10), (53074459, 12, 11), (56020724, 12, 12), (58898858, 13, 13), (61618487, 13, 14), (64264820, 14, 15), (66790191, 14, 16), (69261249, 15, 17), (71618261, 15, 18), (73955327, 16, 19), (76165025, 16, 20), (78374724, 16, 21), (80478508, 17, 22), (82558224, 17, 23), (112401304, 23, 15)]),
    (22, 79309, 213172, 69894, [(13798054, 5, 2), (20848071, 6, 3), (26795355, 7, 4), (31999413, 8, 5), (36677019, 9, 6), (40967079, 10, 7), (44933927, 10, 8), (48569174, 11, 9), (52035533, 12, 10), (55341239, 12, 11), (58417546, 13, 12), (61419283, 14, 13), (64252746, 14, 14), (67002805, 15, 15), (69647370, 15, 16), (72202386, 16, 17), (74681665, 16, 18), (77083964, 17, 19), (79417404, 17, 20), (81699119, 18, 21), (83902923, 18, 22), (86088791, 19, 23), (116762249, 25, 15)]),
    (19, 1526, 79309, 36307, [(16727908, 8, 2), (24959773, 10, 3), (31962273, 12, 4), (38081449, 13, 5), (43589809, 15, 6), (48582880, 16, 7), (53215068, 17, 8), (57543785, 18, 9), (61614779, 19, 10), (65464964, 20, 11), (69124469, 21, 12), (72618134, 22, 13), (75966628, 23, 14), (79187292, 24, 15), (82294790, 25, 16), (85301606, 26, 17), (88218438, 27, 18), (91046777, 27, 19), (93781834, 28, 20), (96451088, 29, 21), (99060805, 30, 22), (101606310, 30, 23), (134908395, 40, 15)]),
    (0, 0, 1526, 16767, [(7717442, 58, 2), (10331477, 69, 3), (12571795, 79, 4), (14562207, 87, 5), (16375397, 95, 6), (18058759, 101, 7), (19642861, 107, 8), (21151028, 112, 9), (22599599, 116, 10), (24000814, 120, 11), (25364029, 123, 12), (26696705, 125, 13), (28004237, 128, 14), (29290878, 129, 15), (30559501, 131, 16), (31814901, 132, 17), (33056366, 134, 18), (34287606, 135, 19), (35509823, 136, 20), (36724395, 137, 21), (37931401, 137, 22), (39131202, 138, 23), (55111411, 142, 15)]),
]


def tilt_discount(W, z):
    # Both branches are checked at the band threshold, and decay thereafter.
    best=F(1)
    assert F(65,64)*F(109,200)<F(277,500)
    assert F(1,2)-F(9,50)/3-F(9,50)**3/24>0
    assert 2*F(157,50)*F(277,500)*F(223,500)*F(201,250)**2 > 1/(1-F(1,6*64))
    if W<64:return best
    u=z/2
    cutoff=u-u*u/2+u**3/6-u**4/24
    assert cutoff>z/(2+z)
    F0=F(201,250)/cutoff
    root=F(isqrt((W.numerator<<80)//W.denominator),1<<40)
    edge=b.exp_neg_up((W-64)*(z/4+z*z/32))*max(F(1),F0/8)
    return min(F(1),max(edge,F0/root))


def certificate(path):
    tab, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB, A = F(163649,10), F(77,50)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=16364, r_hi=LB/(base["D_star"]-1), C=600,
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
    assert D==F(163689,5) and J==16369 and final
    assert 32738<44542
    assert 6050069865*31470**307 < 32738**308 < 6050069866*31470**307
    assert 6807346414*30220**153 < 32738**154 < 6807346415*30220**153
    return dict(table_sha256=sha,L_B=str(LB),D_F_eff=str(D),A_b=str(A),D_F=32738,J_min=J,
                m_1=spec["m_1"],cutoffs=BANDS,bands=result["bands"],weighted=detail,
                final_lemma_14_5_margin=b.sci(margin))


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else b.TABLES
    print(json.dumps(certificate(path),indent=2))
