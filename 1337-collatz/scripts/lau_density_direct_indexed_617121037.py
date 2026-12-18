#!/usr/bin/env python3
"""Transfer direct 192-bit indexed overlap to the byte-matched nominal 037 row."""
from fractions import Fraction as F
import hashlib
import inspect
import json
from math import isqrt
from pathlib import Path

import lau_density_reprice_617121038 as indexed

K,J,L,D=159278832761,496059198,617121037,225708123694
S=2**480
R=155792792518257300001
MASS=F(2640709999,10**25)

def allocation(v,T,B,zs,first_price,seed):
    r0=F(3**67,4900000000*2**74)
    xi=F(3,2)*F(14865,10000)*r0*r0
    l2,u2=indexed.log(F(2)); l32,u32=indexed.log(F(3,2))
    log_lo,log_hi=1+l32/u2,1+u32/l2
    Q=(K-2)*(L-64)-K-206
    f=155792792358978467290
    assert f<=Q*log_lo<=Q*log_hi<f+1
    assert K-50+f==R and Q*log_lo-f>F(572,1000)
    assert 14865**1000<10000**1000*2**572
    assert 252450977084<=K*log_lo<=K*log_hi<252450977085
    K_lo=85*sum(F(1,32**i) for i in range(32))*2**87*F(9,28)*MASS**2/F(3665609,10**6)**2
    assert K_lo*(xi-F(1,2**32))*2**16>F(53,16)
    z=[(n,C,(2**192/C).__floor__()) for n,C,_ in zs]
    weight=sum(n*w for n,C,w in z)
    charge=sum(n*C*w*w for n,C,w in z)
    def root(rho):
        cap=(1-v-F(1,2**rho))*2**649*S*S/charge
        H=isqrt(cap.numerator//cap.denominator)
        H-=int(H*H==cap)
        assert H*H<cap<=(H+1)**2
        assert 0<H*min(w for _,_,w in z)
        assert H*min(w for _,_,w in z)*2**600>=2**324*S
        assert H*max(w for _,_,w in z)<2**320*S
        return H
    roots={rho:root(rho) for rho in [*range(145,201),400]}
    X=F(roots[400]*weight,2**324*S)
    gain=2*(X-F((K-5)*143403234638,2**64))
    save=gain.__floor__()-1
    assert save>0 and (gain-save)*2**600>4*(K-5)+400
    old_weight=37209040634778778610442103978633759406855189016880472624535858937860
    old_H=12819898233607479829570265180144328839742528971849496121429906074927823810742840625417768939165901088654764014488443542383999699809838184627541661401696758063975879232761941972725
    X_old=F(old_H*old_weight,2**324*S)
    eps=F(1,2**500)
    lo=(K-2-X-eps)/(3*(K-2-X_old+eps))
    hi=(K-2-X+eps)/(3*(K-2-X_old-eps))
    units=10**20
    hi_n=(hi*units).__floor__()+1
    lo_n=(lo*units).__floor__()
    assert hi_n<units//2 and 10**9<first_price<3*10**9 and R>2**30+414
    return dict(width=L-64,projection=J,exact_prices=len(z),rows=len(roots),
                H400=roots[400],weighted_sum=weight,first_price_upper_1e9=first_price,
                R=R,beta400="53*2^-372",gain_over_pooled_M_gt=save,
                ratio_lower_numerator_1e20=lo_n,ratio_upper_numerator_1e20=hi_n)

def replay(payload):
    p,s=payload["propagation"],payload["seed"]
    assert (int(p["d0"]),int(p["D0"]),s["short_window"],s["credit"])==(D,200929498001,L-64,417763804)
    assert p["Jc"]==1431 and p["B_bits"]<=139
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"])>MASS
    assert F(p["fix_4_5_C_acc_ub"])<=F("169.8074")
    assert F(p["fix_4_5_C_ord_ub"])<=F("438.9456")
    assert F(p["prop_7_1_linear_excess_ub"])<F(1,10**12)
    assert F(int(s["low_shell_surplus_units"]),indexed.UNIT)>36
    code=inspect.getsource(indexed.replay)
    marker="    mass=F("
    assert code.count(marker)==1
    code=code[:code.index(marker)]+("    C=floor((1+v*price(first*UNIT,ln_hi))*10**9)+1\n"
                                    "    return allocation(v,T,B,zs,C,seed)\n")
    scope=dict(vars(indexed),K=K,J=J,L=L,D=D,allocation=allocation)
    exec(code,scope)
    return scope["replay"](s)

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-period-probe-617121037.json"
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="f4144d02269d404559bacc61fff4e1dc36f4a9d395f374eba8d4aa88dc062cec"
    print(json.dumps(replay(json.loads(raw)),indent=2))
