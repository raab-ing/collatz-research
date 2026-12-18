#!/usr/bin/env python3
"""Exact large-barrier sweep with reverse survival through delay 384 with two-bin survival caps."""
import json
from fractions import Fraction as F
from lau_density_phase_boundary_sweep import phase_sweep_data,sweep
from lau_density_refit_phase_tangents import MIX
from lau_density_phase_entrance_law import DEPTH,REF_LARGE,TICK,charges
from lau_density_shared_overshoot_phase import phase_data
from lau_density_finite_ladder_tail import inverse_window


def certificate():
    table,c,_,_,_,_,changed=phase_data(MIX,survival=(100,4))
    assert changed==612
    data,den=phase_sweep_data(DEPTH)
    assert len(data)==217 and sum(len(e) for *_,e in data)==7915
    _,_,_,ref=sweep(charges(table,c,REF_LARGE,2**20),data)
    old,k0,e0,ref=sweep(charges(table,c,ref,den),data)
    assert (k0,e0)==(49,0) and len(ref)==64
    assert F(old,den*TICK)<F(98848491,10**6)

    table,c,_,_,_,_,changed=phase_data(ref,survival=(384,2))
    assert changed==618
    v,k,e,_=sweep(charges(table,c,ref,den),data)
    J=F(9763395907,10**8)
    assert F(v,den*TICK)<J and (k,e)==(49,0)
    q=F(4911,5000)
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S,zL,zU=F(4883458587,50000000),F(137561837,250000000),F(282557,500000)
    assert J+tail<S and 3*S**3<2**24*zL**3
    L,w,c0=F(19237,5000),F(972373,10**6),F(125992105,10**8)
    Au,Al=(2**8*L*z for z in (zU,zL))
    assert (1+1/L)**3<2 and c0**3>2 and Au>50
    assert Au>Al and 26**3>16000 and 1-Au+26*(Au-Al)<0
    inv,cuts,_=inverse_window(320,F(1,8000),F(3,16000))
    eta=F(842529,10**6)
    assert cuts==177 and inv<eta
    au,al=(F(53,100)*8*c0*(L/4)*z for z in (zU,zL))
    K=F(3665609,1000000)
    assert max(al*w+eta*w**-3,F(951,1000)*au*w+F(877,1000)*w**-3,
               F(51,100)*au*w+F(481,500)*w**-3)<K
    assert K*w**3>1
    coeff=F(168654,10**7)
    mass=F(1226849,10**21)
    scalar=85*F(69,2)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2
    assert F(168540,10**7)<coeff<scalar and coeff<1
    assert 2*33+5+87==158
    return dict(phase_survival_last_delay=384,bins_per_survival_group=2,recipe_support=64,
                new_recipe_changes=618,worst_open_cell=k,worst_transition=e,
                finite_large_shell_bound=str(J),large_shell_sum_upper=str(S),
                z_L=str(zL),weak_K_upper=f"({K})*2^33",
                annular_coefficient=str(coeff),same_seed_width=617121236,log2_addend=158)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
