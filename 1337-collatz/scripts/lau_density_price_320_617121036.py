#!/usr/bin/env python3
"""Compare exactly directed Fourier prices at 144/160 versus 320 bits."""
from fractions import Fraction as F
from math import factorial, floor, isqrt
import hashlib
import inspect
import json
from pathlib import Path
import lau_density_direct_indexed_617121036 as width

U=2**80
S=2**480
Q=2**320
K=159292666047

def directed_prices(counts,first,delta,ln_hi,v_old):
    lo=2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(180))
    hi=lo+F(8,3*361*2**361)
    u=width.indexed.ceil(hi*Q)
    x=delta*lo
    r0=F(3**67,4900000000*2**74)
    v=F(width.indexed.ceil(Q/(r0*sum(x**j/factorial(j) for j in range(25)))),Q)
    assert v<=v_old
    def price_exp(y):
        t=width.indexed.ceil(F(y*u,U))
        assert 0<=t<=7*Q
        term=total=Q
        for j in range(1,194):
            term=-(-term*t//(j*Q))
            total+=term if j<=192 else 2*term
        return F(total,Q)
    def new(y):
        return 1+v*price_exp(y)
    def old(y):
        return 1+v_old*width.indexed.price(y,ln_hi)
    vectors=[]
    for pricing in (old,new):
        z=[(n,pricing(y)) for y,n in counts]
        z=[(n,C,floor(2**192/C)) for n,C in z]
        vectors.append((sum(n*w for n,C,w in z),sum(n*C*w*w for n,C,w in z),z))
    assert all(C1<=C0 for (_,C0,_),(_,C1,_) in zip(vectors[0][2],vectors[1][2]))
    assert new(first*U)<=old(first*U)
    def root(multiplier,vector,rho):
        B,T,z=vector
        cap=(1-multiplier-F(1,2**rho))*2**649*S*S/T
        H=isqrt(floor(cap))
        H-=int(H*H==cap)
        assert H*H<cap<=(H+1)**2
        assert H*max(w for _,_,w in z)<2**320*S
        assert H*min(w for _,_,w in z)*2**600>=2**324*S
        return H,F(H*B,2**324*S)
    row={}
    for rho in [*range(145,201),400]:
        H0,x0=root(v_old,vectors[0],rho)
        H1,x1=root(v,vectors[1],rho)
        g=2*(x1-x0)
        assert g>0
        e=1
        while (g-F(1,2**e))*2**600<=4*(K-5):
            e+=1
            assert e<500
        row[rho]=(H1,e)
    prior=json.loads((Path(__file__).resolve().parents[1]/"results"/"lau-density-direct-indexed-617121036.json").read_text())
    assert H0==prior["H400"] and vectors[0][0]==prior["weighted_sum"]
    return dict(precision=320,replayed_prices=len(counts),reserves=len(row),
                first_ceil_1e9=floor(new(first*U)*10**9)+1,
                weighted_sum=vectors[1][0],H400=row[400][0],
                log_gain_power_all=max(e for H,e in row.values()),
                log_gain_power_uniform=row[400][1])

def replay(seed):
    code=inspect.getsource(width.indexed.replay)
    marker="    prices=["
    assert code.count(marker)==1
    old_delta="31198983008580727003,2**79"
    assert code.count(old_delta)==1
    code=code.replace(old_delta,"2007994806381607699,2**77")
    code=code[:code.index(marker)]+"    return directed_prices(counts,first,delta,ln_hi,v)\n"
    ns=dict(vars(width.indexed),K=width.K,J=width.J,L=width.L,D=width.D,
            directed_prices=directed_prices)
    exec(code,ns)
    return ns["replay"](seed)

if __name__=="__main__":
    p=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-period-probe-617121036.json"
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="82f76cc4d478d93009dddae8eab2112a3d97f82abece07d18638ba262d251e57"
    print(json.dumps(replay(json.loads(raw)["seed"]),indent=2))
