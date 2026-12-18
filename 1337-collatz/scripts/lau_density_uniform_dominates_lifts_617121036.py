#!/usr/bin/env python3
"""Compare the reserve-800 uniform row to every matched lifted row."""
from fractions import Fraction as F
import hashlib
import inspect
import json
from math import isqrt
from pathlib import Path

import lau_density_price_320_617121036 as price

P=Path(__file__).resolve().parents[1]/"results"
S=2**960
K=159292666047
R=155806322790954082782

def compare(v,vector,old_root):
    B,T,z=vector
    cap=(1-v-F(1,2**800))*2**649*S*S/T
    H=isqrt(cap.numerator//cap.denominator)
    H-=int(H*H==cap)
    assert H*H<cap<=(H+1)**2
    assert H*min(w for _,_,w in z)*2**1200>=2**324*S
    assert H*max(w for _,_,w in z)<2**320*S
    assert R>800 and 617120972>1200
    X=F(H*B,2**324*S)
    prior=json.loads((P/"lau-density-price-320-617121036.json").read_bytes())
    checks=0
    for rho in [*range(145,201),400]:
        H0,X0=old_root(v,vector,rho)
        assert (2*(X-X0)-F(2**20,2**rho))*2**1200>4*(K-5)+800-rho
        assert (2**20-2)*2**(1200-rho)>6
        checks+=1
    assert H0==prior["H400"] and B==prior["weighted_sum"]
    return dict(compared_rows=checks,rho=800,scale=S,H800=H,
                weighted_sum=B,beta800="90*2^-773",
                uniform_log_gain="2^-380 M",
                dominates_lift_log_bound=True)

if __name__=="__main__":
    code=inspect.getsource(price.directed_prices)
    marker="    row={}"
    assert code.count(marker)==1
    code=code[:code.index(marker)]+"    return compare(v,vectors[1],root)\n"
    scope=dict(vars(price),compare=compare)
    exec(code,scope)
    price.directed_prices=scope["directed_prices"]
    raw=(P/"lau-density-fclosing-period-probe-617121036.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="82f76cc4d478d93009dddae8eab2112a3d97f82abece07d18638ba262d251e57"
    print(json.dumps(price.replay(json.loads(raw)["seed"]),indent=2))
