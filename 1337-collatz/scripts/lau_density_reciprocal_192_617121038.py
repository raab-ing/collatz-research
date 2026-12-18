#!/usr/bin/env python3
"""Reprice indexed overlap with 192-bit directed reciprocals."""
from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path

import lau_density_direct_reserve_617121038 as previous

S=previous.Snew
def allocation(v,T,B,zs,old_scale,K):
    a=[(n,C) for n,C,z in zs]
    rows=[*range(145,201),400]
    def weights(bits):
        z=[(n,C,(2**bits/C).__floor__()) for n,C in a]
        return sum(n*C*w*w for n,C,w in z),sum(n*w for n,C,w in z),z
    def root(bits,rho,charge,z):
        q=(1-v-F(1,2**rho))*2**(265+2*bits)*S*S/charge
        H=isqrt(q.numerator//q.denominator)
        H-=int(H*H==q)
        assert H*H<q<=(H+1)**2
        assert 0<H*min(w for _,_,w in z) and H*min(w for _,_,w in z)*2**600>=2**(132+bits)*S
        assert H*max(w for _,_,w in z)<2**(128+bits)*S
        return H

    old_charge,old_weight,old_z=weights(100)
    charge,weight,z=weights(192)
    assert (old_charge,old_weight)==(T,B)
    bounds={}
    H100,H192={},{}
    for rho in rows:
        H100[rho]=root(100,rho,old_charge,old_z)
        H192[rho]=root(192,rho,charge,z)
        gain=2*(F(H192[rho]*weight,2**324*S)-F(H100[rho]*B,2**232*S))
        assert gain>0
        b=1
        while (gain-F(1,2**b))*2**600<=4*(K-5):
            b+=1
            assert b<420
        bounds[rho]=b
    return dict(reciprocal_bits=192,repriced_rows=len(rows),scale=S,
                new_weighted_sum=weight,H200=H192[200],H400=H192[400],
                all_log_gain_exponent=max(bounds.values()),
                uniform_log_gain_exponent=bounds[400])

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-period-probe-617121038.json"
    raw=path.read_bytes()
    assert previous.hashlib.sha256(raw).hexdigest()=="28f330688f72a5cf878d525ac4229692295c00e3be49abc021dc0e943099627a"
    previous.direct=allocation
    print(json.dumps(previous.replay(json.loads(raw)["seed"]),indent=2))
