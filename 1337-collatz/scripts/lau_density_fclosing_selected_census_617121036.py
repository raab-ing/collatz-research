#!/usr/bin/env python3
"""Match the quarter-step seed with a pooled overlap and selected first-exponent debit."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, floor, isqrt
from pathlib import Path
import json
from lau_density_fixed_suffix_mass_transfer import log_interval as log

def replay():
    path = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-period-probe-617121036.json"
    j = json.loads(path.read_text())
    p,s = j["propagation"],j["seed"]
    ell,k,d,J = s["short_window"],int(s["k"]),int(p["d0"]),s["projection"]
    assert (ell,k,d,J,s["credit"]) == (617120972,159292666047,225708123694,496059198,417763799)
    assert (int(p["D0"]),int(p["delta_1"]),p["Jc"],p["B_bits"]) == (200929498001,24778625693,1431,139)
    assert F(p["fix_4_5_C_acc_ub"]) < F("169.81")
    assert F(p["fix_4_5_C_ord_ub"]) < F("438.95")
    assert F(p["prop_7_1_linear_excess_ub"]) < F(1,10**12)
    delta,c = F(s["tail_charged_gate_floor"]),F(s["actual_top_debit"])
    assert delta == F(2007994806381607699,2**77) > 0 and c < 3
    assert F(int(s["low_shell_surplus_units"]),2**80) > 36
    P = F(244148112,10**7)
    assert log(P/16)[0]+4*log(F(2))[0] > c*log(F(3),n=60)[1]
    x=delta*(2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(24)))
    v=1/(F(3**67,4900000000*2**74)*sum(x**i/factorial(i) for i in range(17)))
    p_top=F(s["raw_gate"])+k+d//2+103-J
    m=k-5
    assert 0 < p_top < m*c
    T=m*(1+v)+v*(P**2-1)*p_top/c
    r0=F(3**67,4900000000*2**74)
    assert r0>1
    h=isqrt(floor((1-v-F(512,2**48))*2**129/T))
    assert 0<h<2**60 and 1-v-F(h*h,2**129)*T>F(512,2**48)
    assert 1-v-F((h+1)**2,2**129)*T<=F(512,2**48)
    price=floor(1+v*P)+1
    assert 1+v*P<price<=26
    Q=(k-2)*ell-k-206
    l2,u2=log(F(2));l32,u32=log(F(3,2));lo,hi=1+l32/u2,1+u32/l2
    f=floor(Q*lo)
    assert f==floor(Q*hi)
    disc=floor(k*lo)
    assert disc==floor(k*hi)==252472902324
    R=k-2-48+f
    assert 14<=R<2**71
    mass=F(2640709999,10**25)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"])>mass
    frac=floor(1000*(Q*lo-f))
    assert Q*lo-f>F(frac,1000)
    a,b=10000,20000
    bound=10000**1000*2**frac
    while b-a>1:
        mid=(a+b)//2
        if mid**1000<bound:
            a=mid
        else:
            b=mid
    r=a
    assert F(r,10000)**1000<2**frac
    rows=[]
    for e in [None, *[e for e in range(47,39,-1) if 512>price*(F(1,2**e)+F(6,2**145))*2**48]]:
        net=F(512) if e is None else 512-price*(F(1,2**e)+F(6,2**145))*2**48
        y=F(3,2)*net*F(r,10000)*r0**2
        sf=F(floor(y*10000)-1,10000)
        assert y-sf>F(1,2**14)
        scalar=85*sf*sum(F(1,32**i) for i in range(32))*2**87*F(9,28)*mass**2/F(3665609,10**6)**2
        beta=floor(scalar*10**9)
        assert scalar*10**9>beta>0 and 21*beta<10**9
        uni=floor(beta*(1+F(2663507662498,10**15)+F(9,4**6)**13))
        assert 21*uni<10**9
        rows.append(dict(e=e,seed_factor=str(sf),beta=beta,uniform=uni))
    ko=159278832761
    assert (ko-2)*2**(240-4)>2**71+1
    assert 10*(2*k+1)<21*(ko-2)
    old_path = path.with_name("lau-density-direct-indexed-617121037.json")
    old_raw = old_path.read_bytes()
    assert sha256(old_raw).hexdigest() == "c696062e54a6fc3f3744118ef1d230395d34f2283ea48c2803488de5f89c64ea"
    old = json.loads(old_raw)
    eps = F(1,2**500)
    x = k-2-F(m*h,2**64)
    xo = ko-2-F(old["H400"]*old["weighted_sum"],2**804)
    assert F(33336228996352789106,10**20) < (x-eps)/(3*(xo+eps))
    assert (x+eps)/(3*(xo-eps)) < F(33336228996352789107,10**20)
    return dict(width=ell,k=k,delta=str(delta),c=str(c),p_top=str(p_top),h=h,Q=Q,f=f,R=R,discount=disc,
                exponent_fraction_milli=frac,power_lower_numerator=r,rows=rows,
                legal_reserve=">512q/2^48",selected_atom=f"{price}q",log2_denominator_ratio_interval_1e20=[33336228996352789106,33336228996352789107])

if __name__ == "__main__":
    print(json.dumps(replay(),indent=2))
