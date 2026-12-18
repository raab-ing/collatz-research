#!/usr/bin/env python3
"""Match the quarter-step seed with a pooled overlap and selected first-exponent debit."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, floor, isqrt
from pathlib import Path
import json
from lau_density_fixed_suffix_mass_transfer import log_interval as log

def replay():
    path = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-period-probe-617121034-lower.json"
    j = json.loads(path.read_text())
    p,s = j["propagation"],j["seed"]
    ell,k,d,J = s["short_window"],int(s["k"]),int(p["d0"]),s["projection"]
    assert (ell,k,d,J,s["credit"]) == (617120970,159277609870,225708121446,496059196,417763804)
    assert (int(p["D0"]),int(p["delta_1"]),p["Jc"],p["B_bits"]) == (200929496000,24778625446,1431,139)
    assert F(p["fix_4_5_C_acc_ub"]) < F("169.81")
    assert F(p["fix_4_5_C_ord_ub"]) < F("438.95")
    assert F(p["prop_7_1_linear_excess_ub"]) < F(1,10**12)
    delta,c = F(s["tail_charged_gate_floor"]),F(s["actual_top_debit"])
    assert delta == F(411145436454754045,2**78) > 0 and c < 3
    assert F(int(s["low_shell_surplus_units"]),2**80) > 36
    P = F(24415,1000)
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
    assert disc==floor(k*hi)==252449038848
    R=k-2-48+f
    assert 14<=R<2**71
    mass=F(2381599999,10**25)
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
    ko=159292288111
    assert (ko-2)*2**(240-4)>2**71+1
    assert 10*(2*k+1)<21*(ko-2)
    old_raw=path.with_name("lau-density-continuous-cutoffs-617121035.json").read_bytes()
    assert sha256(old_raw).hexdigest()=="710ebd59be197f43ba0918e3fa6661dc6ee132d74a97f41626dd2db80ee4d478"
    old=json.loads(old_raw)
    l3=2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(180))
    xx=F(5759883295548084033,2**79)*l3
    v_old=F(-floor(-2**320/(r0*sum(xx**i/factorial(i) for i in range(25)))),2**320)
    a_old=1-v_old-F(1,2**1600)
    vlo=F(old["reciprocal_sum_floor_lattice_numerator"],2**1024)
    vhi=vlo+F(ko-5,2**1024)
    # §544 extends §542's optimizer by less than 2^-1578.
    a0=a_old+F(1,2**1600)
    assert a_old>a0/4 and 2*vhi<a0*2**44
    lam0=F(isqrt(floor(2*a_old*vlo*2**1200)),2**600)
    lam1=F(isqrt(floor(2*a_old*vhi*2**1200))+1,2**600)+F(1,2**1578)
    eps=F(1,2**500)
    x=k-2-F(m*h,2**64)
    low=(x-eps)/(3*(ko-2-lam0+eps))
    high=(x+eps)/(3*(ko-2-lam1-eps))
    a,b=floor(10**20*low),floor(10**20*high)+1
    assert F(a,10**20)<low<high<F(b,10**20)<F(1,3)
    return dict(width=ell,k=k,delta=str(delta),c=str(c),p_top=str(p_top),h=h,Q=Q,f=f,R=R,discount=disc,
                exponent_fraction_milli=frac,power_lower_numerator=r,rows=rows,
                legal_reserve=">512q/2^48",selected_atom=f"{price}q",log2_denominator_ratio_interval_1e20=[a,b])

if __name__ == "__main__":
    print(json.dumps(replay(),indent=2))
