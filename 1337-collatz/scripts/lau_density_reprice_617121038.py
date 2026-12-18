#!/usr/bin/env python3
"""Reprice exact pairs with 144-bit ceilings at nominal width 617121038, selector period 225708123694."""
import hashlib
import inspect
import json
from math import factorial, floor, isqrt
from pathlib import Path
from types import SimpleNamespace, FunctionType

import lau_density_indexed_overlap_617121160 as base
from lau_density_indexed_overlap_617121160 import F, UNIT
from lau_density_fixed_suffix_mass_transfer import log_interval as log


D,K,J,L=225708123694,159278832761,496059199,617121038
H0=143403234638


S=2**144

def ceil(q):
    return -floor(-q)

def price(y, ln_hi):
    x=ceil(y*ln_hi*S/UNIT)
    assert 0<=x<=7*S
    term=total=S
    for j in range(1,66):
        term=-(-term*x//(j*S))
        total+=term if j<=64 else 2*term
    return F(total,S)


def replay(seed):
    TOP=int((F(seed['raw_gate'])+K+D//2+103-J)*UNIT)
    LAST=int(F(seed['actual_top_debit'])*UNIT)
    scope=dict(vars(base), D=D,K=K,J=J,L=L,TOP=TOP,LAST=LAST)
    scope["factor_function"]=FunctionType(base.factor_function.__code__,scope)
    old="        assert 1 <= j0 <= j1 < v\n        cnt = j1-j0+1"
    new="        j1 = min(v, j1)\n        assert 1 <= j0 and 0 <= j1 <= v\n        cnt = max(0, j1-j0+1)"
    def source(fn):
        src=inspect.getsource(fn)
        if fn is base.anchor.certificate:
            assert src.count(old)==1
            return src.replace(old,new)
        return src
    scope["inspect"]=SimpleNamespace(getsource=source)
    src=inspect.getsource(base.reconstruct)
    key="-(-y*BINS//UNIT)"
    assert src.count(key)==1
    exec(src.replace(key,"y"),scope)
    counts,first=scope["reconstruct"](seed)
    assert sum(n for _,n in counts)==K-5
    lo=2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(72))
    hi=lo+F(8,3*145*2**145)
    ln_hi=F(ceil(hi*S),S)
    delta=F(seed["tail_charged_gate_floor"])
    assert delta==F(31198983008580727003,2**79)
    r0=F(3**67,4900000000*2**74)
    x=delta*lo
    v=F(ceil(2**160/(r0*sum(x**j/factorial(j) for j in range(25)))),2**160)
    prices=[(n,1+v*price(y,ln_hi)) for y,n in counts]
    zs=[(n,C,floor(2**100/C)) for n,C in prices]
    B=sum(n*z for n,C,z in zs)
    T=sum(n*C*z*z for n,C,z in zs)
    mass=F(2640709999,10**25)
    Q=(K-2)*(L-64)-K-206
    l2,u2=log(F(2));l32,u32=log(F(3,2))
    log_lo,log_hi=1+l32/u2,1+u32/l2
    disc=floor(K*log_lo)
    assert disc==floor(K*log_hi)==252450977084
    f=floor(Q*log_lo)
    assert f==floor(Q*log_hi)==155792792611429444372
    assert Q*log_lo-f>F(223,1000) and 11671**1000<10000**1000*2**223
    R=K-50+f
    assert R==155792792770708277083 and R>2**30+214
    xi=F(3,2)*F(11671,10000)*r0*r0
    K_lo=85*sum(F(1,32**i) for i in range(32))*2**87*F(9,28)*mass**2/F(3665609,10**6)**2
    assert K_lo*(xi-F(1,2**32))*2**16>F(83,32)
    reserve,scale=F(1,2**144),2**80
    bound=(1-v-reserve)*2**465*scale**2/T
    H=isqrt(floor(bound))
    H-=int(H*H==bound)
    assert H*H<bound<=(H+1)**2
    a=F(7,4096)
    assert (1-delta*F(11,10))/r0>1-a
    th=(reserve-F(1,2**200))/(2*a+reserve)
    h=F(H,scale)*(1+th)
    z_min,z_max=min(z for _,_,z in zs),max(z for _,_,z in zs)
    assert 0<H*z_min and H*z_min*2**240>=2**232*scale and h*z_max<2**228
    gain=2*(h*B/2**232-F((K-5)*H0,2**64))
    saving=floor(gain)-1
    assert saving>0 and (gain-saving)*2**240>4*(K-5)+170
    old_h=F(4989262386355925978186332533397452180271880024884683749192,2**80)*(1+th)
    old_weighted=7516281503347190764903887965915250345625
    x_old=159293438346-2-old_h*old_weighted/2**232
    x=K-2-h*B/2**232
    assert (x+1)/(3*(x_old-1))<F(333302771,10**9)
    C=floor((1+v*price(first*UNIT,ln_hi))*10**9)+1
    assert 10**9<C<3*10**9
    return dict(k=K,J=J,width=L-64,exact_prices=len(zs),weighted_sum=B,
                exact_top_units=TOP,last_debit_units=LAST,first_price_upper_1e9=C,
                H=H,scale=scale,R=R,discount=disc,beta200="83*2^-173",
                log_gain_over_same_width_pooled_M_gt=saving,
                log_ratio_against_517="less than 333302771/10^9")

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-period-probe-617121038.json"
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="28f330688f72a5cf878d525ac4229692295c00e3be49abc021dc0e943099627a"
    payload=json.loads(raw)
    p,s=payload["propagation"],payload["seed"]
    assert int(p["d0"])==D and int(p["D0"])==200929498001
    assert p["B_bits"]<=139 and p["Jc"]==1431
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"])>F(2640709999,10**25)
    assert F(p["fix_4_5_C_acc_ub"])<=F("169.8074")
    assert F(p["fix_4_5_C_ord_ub"])<=F("438.9456")
    assert F(p["prop_7_1_linear_excess_ub"])<F(1,10**12)
    assert F(int(s["low_shell_surplus_units"]),UNIT)>36
    assert s["credit"]==417763804
    print(json.dumps(replay(s),indent=2))
