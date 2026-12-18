#!/usr/bin/env python3
"""Exact clock, rounding and cutoff guards for the dyadic exponent-one family."""
import json
from fractions import Fraction as F
from pathlib import Path


def certificate():
    here=Path(__file__).resolve().parent
    narrow=here.parent/"results"/"lau-density-fclosing-adaptive-halfsteps-617121250.json"
    if not narrow.is_file():
        narrow=here/narrow.name
    data=json.loads(narrow.read_text())
    p,s=data["propagation"],data["seed"]
    assert (int(p["D0"]),int(p["d0"]),int(s["k"]),s["short_window"])==(
        200929600000,225708238272,159282923118,617121186)
    raw_acc,raw_ord=map(F,(p["fix_4_5_C_acc_ub"],p["fix_4_5_C_ord_ub"]))
    eps=F(1,10**12)
    assert raw_acc<F(16981,100) and raw_ord<F(43895,100)
    assert F(p["prop_7_1_linear_excess_ub"])<eps
    k=int(s["k"])
    assert (k-3)*2**145>2**71 and 2**145-2**71>2**41+15
    assert F(4,3)**2<2
    cap=[]
    for j,c,r,lin,d in ((1,170,F(16981,100),F(34881,10000),1),
                        (3,439,F(43895,100),F(1046,100),2)):
        z=4*j+r+d
        v=4*j+eps+d
        small=(c-r)*2**20-31*z
        large=10000*(c-r)-z
        linear=10000*(lin-j/F(31,108)-eps)-v
        assert min(small,large,linear)>0
        cap.append(dict(small_index_sublinear_slack=str(small),
                        large_index_sublinear_slack_per_depth=str(large),
                        linear_slack_per_depth=str(linear)))
    m=32
    assert 3**m>4*(10000*m)**2 and 3*m*m>(m+1)**2
    assert 3**m>4*m+30 and 2**40>31*10000
    assert 3**10>7*10+219 and 2*3**10>7
    for j in (10,32):
        for c in (5*j+16,5*j+17):
            assert 2*(c-j-2)>j+1 and 6*(c-j-2)>c+1+2*j
    # Structural examples only: the written cubing identity handles every a.
    witnesses=[]
    for a in (3**10,5*3**10):
        j=10
        t=1<<a
        x=t
        for i in range(1,j+1):
            assert (2*x-1)%3==0
            x=(2*x-1)//3
            assert x>1 and x%3==2 and 3**i*(x+1)==2**i*(t+1)
        assert x*3**j<2**j*t and x*(1<<j)>=t
        witnesses.append(dict(exponent=a,valuation=j,terminal_bit_length=x.bit_length()))
    K=F(3665609,10**6)
    W=85*F(7163,100)*F(1057,1024)*2**87*F(9,28)*F(1226849,10**21)**2/K**2
    base=F(35016518,10**9)
    uniform=F(351097,10**7)
    assert F(350165,10**7)<base<W and base*21<1
    assert F(351096,10**7)<uniform<base*(1+F(2661362,10**9))
    return dict(raw_caps=[str(raw_acc),str(raw_ord)],clock_slacks=cap,
                first_long_exponent=4*int(p["D0"])+4,
                special_family_min_ternary_depth=10,
                growth_threshold=32,structural_examples=witnesses,
                base_annular_coefficient=str(base),uniform_annular_coefficient=str(uniform))


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
