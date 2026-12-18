#!/usr/bin/env python3
"""Match the quarter-step seed with a pooled overlap and selected first-exponent debit."""
from fractions import Fraction as F
from math import factorial, floor
from pathlib import Path
import json
from lau_density_fixed_suffix_mass_transfer import log_interval as log

def replay():
    path = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-adaptive-quartersteps-500-wide-617121160.json"
    j = json.loads(path.read_text())
    p,s = j["propagation"],j["seed"]
    ell,k,d,J = s["short_window"],int(s["k"]),int(p["d0"]),s["projection"]
    assert (ell,k,d,J,s["credit"]) == (617121096,159104484303,225708125940,496011085,417623044)
    assert (int(p["D0"]),int(p["delta_1"]),p["Jc"],p["B_bits"]) == (200929500000,24778625940,1431,139)
    assert F(p["fix_4_5_C_acc_ub"]) < F("169.81")
    assert F(p["fix_4_5_C_ord_ub"]) < F("438.95")
    assert F(p["prop_7_1_linear_excess_ub"]) < F(1,10**12)
    delta,c = F(s["tail_charged_gate_floor"]),F(s["actual_top_debit"])
    assert delta == F(48120556478738016419137,2**77) > 0 and c < 3
    assert F(int(s["low_shell_surplus_units"]),2**80) > 36
    P,z = F(244148111,10**7),F(1098612288668,10**12)
    assert log(P/16)[0]+4*log(F(2))[0] > c*log(F(3),n=60)[1]
    assert log(F(3),n=60)[0] > z
    x=delta*z
    v=1/(F(3**67,4900000000*2**74)*sum(x**i/factorial(i) for i in range(13)))
    p_top=F(s["raw_gate"])+k+d//2+103-J
    m=k-5
    assert 0 < p_top < m*c
    T=m*(1+v)+v*(P**2-1)*p_top/c
    h=2263787477279
    assert 0<h<2**60 and 1-v-F(h*h,2**129)*T>F(9,2**48)
    assert 1-v-F((h+1)**2,2**129)*T<=F(9,2**48)
    assert 1+v*P<19 and 19*(F(1,2**58)+F(6,2**145))<F(9,480*2**48)
    Q=(k-2)*ell-k-206
    l2,u2=log(F(2));l32,u32=log(F(3,2));lo,hi=1+l32/u2,1+u32/l2
    f=floor(Q*lo)
    assert f==floor(Q*hi) and Q*lo-f>F(893,2000)
    disc=floor(k*lo)
    assert disc==floor(k*hi)==252174641316
    R=k-2-48+f
    assert R==155622290937824368054 and 13<=R<2**71
    assert F(681,500)**2000<2**893
    g=F(479,480)*F(27,2)*F(681,500)-F(183,10)
    assert g*2**13>1
    mass=F(2867419999,10**25)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"])>mass
    beta=F(488685,10**9)
    assert 85*F(183,10)*F(1057,1024)*2**87*F(9,28)*mass**2/F(3665609,10**6)**2>beta
    assert beta*(1+F(2661362,10**9))>F(489985,10**9)
    assert (4*k+1)*2**23<3*(159095110455-2)*3**15
    return dict(width=ell,k=k,delta=str(delta),p_top=str(p_top),h=h,Q=Q,f=f,R=R,discount=disc,
                legal_reserve=">9q/2^48",cutoff="floor(M/2^58)",selected_atom="19q",
                nonperiodic_gap=str(g),nonperiodic_seed_factor="183/10",
                beta="488685/10^9",uniform="489985/10^9",log2_denominator_ratio="<2^-23")

if __name__ == "__main__":
    print(json.dumps(replay(),indent=2))
