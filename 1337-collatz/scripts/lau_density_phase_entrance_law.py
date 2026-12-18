#!/usr/bin/env python3
"""Closed entrance cells, exact stopped-prefix masses and common tangents."""
import json
from fractions import Fraction as F
from lau_density_quadratic_record import ceilcbrt
from lau_density_refit_phase_tangents import MIX,ceil_div
from lau_density_phase_mean_constraint import REF_LARGE
from lau_density_shared_overshoot_phase import phase_data
from lau_density_finite_ladder_tail import inverse_window

DEPTH,CELLS=192,256
TICK=2**36

def charges(table,constant,ref,den):
    assert sum(w for _,w in ref)==den
    totals=[constant]*96
    for row in table:
        T=max(1,ceilcbrt(ceil_div(sum(w*row[i] for i,w in ref),den)))
        for i,Y in enumerate(row):
            totals[i]+=ceil_div((2*T**3+Y)<<16,3*T*T)
    return totals

def entrance_cells(depth,cells):
    """The unstopped and ambiguous complement is deliberately not enumerated."""
    p3=[3**i for i in range(depth+1)]
    dmax=p3[-1].bit_length()-1
    den=4**dmax
    gap=F(1,16000*cells)
    all_cells=[]
    for k in range(cells):
        a=F(1,8000)+k*gap
        b=a+gap
        lo,hi=a.numerator,b.numerator
        ld,hd=a.denominator,b.denominator
        prev=[1]+[0]*dmax
        landed={}
        for n in range(1,depth+1):
            at=p3[n]*lo
            bt=p3[n]*hi
            row=[0]*(dmax+1)
            acc=0
            for d in range(1,dmax+1):
                acc+=prev[d-1]
                if not acc:
                    continue
                if bt<=hd<<d:
                    row[d]=acc
                elif at>ld<<d:
                    L=max(0,ceil_div(288*hd<<d,bt)-193)
                    H=min(95,((288*ld)<<d)//at-192)
                    assert L<=H
                    landed[L,H]=landed.get((L,H),0)+(p3[n]*acc)*(1<<(2*(dmax-d)))
            prev=row
        unresolved=den-sum(landed.values())
        assert unresolved>=0
        all_cells.append((landed,unresolved))
    return all_cells,den

def worst_reward(ticks,data):
    high=max(ticks)
    best=(-1,-1)
    for k,(landed,unresolved) in enumerate(data):
        v=unresolved*high+sum(w*max(ticks[l:h+1]) for (l,h),w in landed.items())
        if v>best[0]:
            best=(v,k)
    return best

def reference_from_cell(ticks,data,k):
    landed,unresolved=data[k]
    ref=[0]*96
    ref[ticks.index(max(ticks))]+=unresolved
    for (l,h),w in landed.items():
        i=max(range(l,h+1),key=lambda j:ticks[j])
        ref[i]+=w
    return tuple((i,w) for i,w in enumerate(ref) if w)

def certificate():
    table,c,_,_,_,_,changed=phase_data(MIX,survival=(100,4))
    assert changed==612
    data,den=entrance_cells(DEPTH,CELLS)
    ticks=charges(table,c,REF_LARGE,2**20)
    v,k0=worst_reward(ticks,data)
    J0=F(1553358,15625)
    assert k0==56 and F(v,TICK*den)<J0
    ref=reference_from_cell(ticks,data,k0)
    v,k1=worst_reward(charges(table,c,ref,den),data)
    J1=F(49464301,500000)
    assert k1==56 and F(v,TICK*den)<J1
    assert 1-F(data[k1][1],den)>F(189,200)
    q=F(4911,5000)
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S_U,S_L=F(25077,250),F(24741,250)
    z_U,z_L=F(282557,500000),F(69693,125000)
    assert J1+tail<S_L
    assert 3*S_U**3<2**24*z_U**3 and 3*S_L**3<2**24*z_L**3
    L,w,c0=F(19237,5000),F(48459,50000),F(125992105,10**8)
    A_U,A_L=(2**8*z*L for z in (z_U,z_L))
    assert (1+1/L)**3<2 and A_U>50 and c0**3>2
    assert A_U>A_L and 26**3>16000 and 1-A_U+26*(A_U-A_L)<0
    eta8,cuts,_=inverse_window(128,F(1,8),F(3,16))
    assert cuts==75 and eta8<F(877,1000)
    a_U,a_L=(F(53,100)*8*c0*(L/4)*z for z in (z_U,z_L))
    K=F(370203,100000)
    assert a_L*w+F(16851,20000)*w**-3<K
    assert F(951,1000)*a_U*w+F(877,1000)*w**-3<K
    assert F(51,100)*a_U*w+F(481,500)*w**-3<K and K*w**3>1
    base=85*F(1057,1024)*2**87*F(9,28)/K**2
    assert base*F(619,20)*F(858108,10**21)**2>F(72569,10**7)
    assert base*F(4727,100)*F(260679,10**20)**2>F(102283,10**6)
    assert 2*33+5+87==158
    return dict(entrance_cells=CELLS,last_checked_depth=DEPTH,reference_cell=k0,
                worst_refit_cell=k1,guaranteed_mass_in_worst_cell_lower="189/200",
                conservative_full_law_before_refit=str(J0),
                conservative_full_law_after_refit=str(J1),
                weighted_large_sum_upper=str(S_L),middle_inverse_cap="877/1000",
                weak_K_upper="(370203/100000)*2^33",
                annular_coefficient="72569/10000000",log2_addend=158)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
