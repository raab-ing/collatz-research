#!/usr/bin/env python3
"""Certify wider cutoffs with the §431 budget retained by §433."""
from fractions import Fraction as F
from math import factorial, floor
from pathlib import Path
import json

def certificate():
    root=Path(__file__).resolve().parents[1]/"results"
    p=json.loads((root/"lau-density-indexed-overlap-617121160.json").read_text())
    q=json.loads((root/"lau-density-fclosing-adaptive-quartersteps-500-wide-617121160.json").read_text())
    k=p["k"]
    assert k==159104484303 and p["first_bin"]==65 and sum(n for _,n,_ in p["bins_and_inverse_costs"])==k-5
    B=sum(n*z for _,n,z in p["bins_and_inverse_costs"])
    h=p["weighted_numerator"]
    assert B==p["weighted_sum"]==34265704477712623 and h==157120894943412
    x=F(q["seed"]["tail_charged_gate_floor"])*F(1098612288668,10**12)
    v=1/(F(3**67,4900000000*2**74)*sum(x**i/factorial(i) for i in range(13)))
    reserve=1-v-F(h*h*B,2**151)
    assert reserve*2**48 > F(48114,5000)
    T=2**50
    for _ in range(65):
        T=-(-T*1001073440//10**9)
    assert F(1001073440,10**9)**1024>3
    C=1+v*F(T,2**50)
    mass=F(2867419999,10**25)
    g=q["propagation"]
    assert F(g["Z_final_lo"])-F(g["fix_4_4_T_Jc_ub"])>mass
    R=155622290937824368054
    assert R>=13
    rows=[]
    assert F(13627,10000)**2000 < 2**893
    for e in [None, 49, 48, 47, 46, 45]:
        net=(reserve-(0 if e is None else C*(F(1,2**e)+F(6,2**145))))*2**48
        if net<=0:
            assert e==45
            rows.append(dict(cutoff_divisor_exponent=e,directed_reserve_upper_milli=-floor(-1000*net)))
            continue
        r=F(floor(net*1000),1000)
        X=F(3,2)*r*F(13627,10000)
        sf=F(floor(X*10000)-1,10000)
        gap=X-sf
        assert net>r and gap*2**14>1
        scalar=85*sf*F(1057,1024)*2**87*F(9,28)*mass**2/F(3665609,10**6)**2
        beta=floor(scalar*10**9)
        uniform=floor(beta*(1+F(2661362,10**9)))
        assert scalar>F(beta,10**9)>0
        assert F(beta)*(1+F(2661362,10**9))>uniform>0
        if e is None:
            assert uniform>524792
        rows.append(dict(cutoff_divisor_exponent=e,net_reserve_over_q_mul_2_48=str(r),
                         seed_factor=str(sf),deletion_margin=str(gap),
                         beta_mul_10_9=beta,uniform_mul_10_9=uniform))
    return dict(k=k,B=B,h=h,rows=rows)

if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
