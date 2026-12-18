#!/usr/bin/env python3
"""Exact joint sweep of finite first-hit phases and certified large-shell scalar."""
from fractions import Fraction as F
import json
from lau_density_phase_entrance_law import charges, REF_LARGE, TICK, DEPTH
from lau_density_finite_ladder_tail import inverse_window
from lau_density_refit_phase_tangents import MIX
from lau_density_shared_overshoot_phase import phase_data

def phase_sweep_data(depth):
    p3=[3**n for n in range(depth+1)]
    dmax=p3[-1].bit_length()-1
    den=4**dmax
    a0,b0=F(1,8000),F(3,16000)
    cuts=sorted({a0,b0}|{F(1<<d,p) for p in p3[1:] for d in range(1,p.bit_length()) if a0<=F(1<<d,p)<=b0})
    intervals=[(a,b,True) for a,b in zip(cuts,cuts[1:])]+[(a,a,False) for a in cuts]
    out=[]
    for a,b,op in intervals:
        base=[0]*96
        events={}
        prev=[1]+[0]*dmax
        for p in p3[1:]:
            at,bt=p*a.numerator,p*b.numerator
            row=[0]*(dmax+1)
            acc=0
            for d in range(1,dmax+1):
                acc+=prev[d-1]
                if not acc:
                    continue
                if bt<=b.denominator<<d:
                    row[d]=acc
                elif at>a.denominator<<d or (op and at==a.denominator<<d):
                    w=(p*acc)<<(2*(dmax-d))
                    ceil_edge=((288*a.denominator)<<d)
                    j=max(0,min(95,(ceil_edge-(1 if op else 0))//at-192))
                    base[j]+=w
                    while op and j>0:
                        x=F(288<<d,p*(192+j))
                        if x>=b:break
                        assert x>a
                        events.setdefault(x,[]).append((j,w))
                        j-=1
                else:
                    raise ArithmeticError("crossing status must be fixed")
            prev=row
        out.append((a,b,base,den-sum(base),[events[x] for x in sorted(events)]))
    return out,den

def sweep(ticks,data):
    high=max(ticks)
    high_ix=ticks.index(high)
    best=(-1,-1,-1)
    for k,(_,_,base,unresolved,events) in enumerate(data):
        v=unresolved*high+sum(w*t for w,t in zip(base,ticks))
        if v>best[0]:best=(v,k,0)
        for e,deltas in enumerate(events,1):
            v+=sum(w*(ticks[j-1]-ticks[j]) for j,w in deltas)
            if v>best[0]:best=(v,k,e)
    v,k,e=best
    _,_,base,unresolved,events=data[k]
    ref=base[:]
    ref[high_ix]+=unresolved
    for deltas in events[:e]:
        for j,w in deltas:
            ref[j]-=w;ref[j-1]+=w
    return v,k,e,tuple((j,w) for j,w in enumerate(ref) if w)

def certificate():
    old,c,_,_,_,_,changed=phase_data(MIX,survival=(100,4))
    assert changed==612
    data,den=phase_sweep_data(DEPTH)
    transitions=sum(len(e) for *_,e in data)
    assert len(data)==217 and transitions==7915
    first,k0,e0,ref=sweep(charges(old,c,REF_LARGE,2**20),data)
    assert F(first,den*TICK)<F(99353499,10**6)
    direct,k1,e1,ref=sweep(charges(old,c,ref,den),data)
    J0=F(98848491,10**6)
    assert F(direct,den*TICK)<J0
    assert (k0,e0,k1,e1)==(49,0,49,0)
    assert all(unresolved>=0 for _,_,_,unresolved,_ in data)
    # Reference law chooses one valid tuple of cutoff recipes. It is not
    # substituted for the actual law in the subsequent supremum.
    assert len(ref)==64
    rows,cnew,_,_,_,_,new_count=phase_data(ref,survival=(100,4))
    assert new_count==617
    v,k3,e3,_=sweep(charges(rows,cnew,ref,den),data)
    J=F(9838257967,10**8)
    assert F(v,den*TICK)<J and (k3,e3)==(49,0)

    q=F(4911,5000)
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S,Z=F(246044481,2500000),F(13861623,25000000)
    zU=F(282557,500000)
    assert J+tail<S and 3*S**3<2**24*Z**3
    inv,cuts,_=inverse_window(320,F(1,8000),F(3,16000))
    eta=F(842529,10**6)
    assert cuts==177 and inv<eta
    L,w,c0=F(19237,5000),F(24263,25000),F(125992105,10**8)
    A_U,A_L=(2**8*L*z for z in (zU,Z))
    assert A_U>A_L and 26**3>16000 and 1-A_U+26*(A_U-A_L)<0
    assert (1+1/L)**3<2 and A_U>50 and c0**3>2
    aU,aL=(F(53,100)*8*c0*(L/4)*z for z in (zU,Z))
    K=F(1843331,500000)
    assert max(aL*w+eta*w**-3,F(951,1000)*aU*w+F(877,1000)*w**-3,
               F(51,100)*aU*w+F(481,500)*w**-3)<K
    assert K*w**3>1
    base=85*F(1057,1024)*2**87*F(9,28)/K**2
    coef=F(73175,10**7)
    assert base*F(619,20)*F(858108,10**21)**2>coef
    assert coef>F(72569,10**7) and coef<1 and 2*33+5+87==158
    return dict(crossing_cells_and_points=len(data),phase_transitions=transitions,
                last_checked_depth=DEPTH,old_recipe_bound=str(J0),recipe_support=64,
                new_recipe_changes=new_count,worst_cell=k3,worst_transition=e3,
                repriced_finite_bound=str(J),large_sum_upper=str(S),large_inverse_cap=str(eta),
                large_inverse_depth=320,weak_K_upper="(1843331/500000)*2^33",
                annular_coefficient=str(coef),log2_addend=158)

if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
