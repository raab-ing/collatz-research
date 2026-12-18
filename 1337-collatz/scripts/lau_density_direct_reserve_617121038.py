#!/usr/bin/env python3
"""Solve the exact indexed reserve inequality at the pinned §524 prices."""
import hashlib
import inspect
import json
from math import isqrt
from pathlib import Path
from fractions import Fraction as F
import lau_density_reprice_617121038 as indexed

Snew=2**480
def direct(v,T,B,zs,old_scale,K):
    def root(rho):
        cap=(1-v-F(1,2**rho))*2**465*Snew**2/T
        assert cap>0
        H=isqrt(cap.numerator//cap.denominator)
        H-=int(H*H==cap)
        assert H*H<cap<=(H+1)**2
        assert H*min(z for _,_,z in zs)*2**600>=2**232*Snew
        assert H*max(z for _,_,z in zs)<2**228*Snew
        return H

    rows={rho:root(rho) for rho in range(145,201)}
    rows[400]=root(400)
    old_h=F(4964623424865938326338233359780748140233768276812934267488,2**80)
    slack=F(1,2**144)
    for rho in range(145,201):
        theta=(slack-F(1,2**rho))/(F(14,4096)+slack)
        assert F(rows[rho],Snew)>old_h*(1+theta)
    fixed=F(2*B,2**232)*(F(rows[200],Snew)-old_scale)
    extended=F(2*B*(rows[400]-rows[200]),2**232*Snew)
    def power(lower,fee):
        exponent=1
        while (lower-F(1,2**exponent))*2**600<=4*(K-5)+fee:
            exponent+=1
            assert exponent<420
        return exponent
    return dict(repriced_rows=len(rows),source_weighted_sum=B,
                fixed_reserve=200,H200=rows[200],
                uniform_reserve=400,H400=rows[400],scale=Snew,
                fixed_log_gain_exponent=power(fixed,0),
                extra_log_gain_exponent=power(extended,200))

def replay(seed):
    code=inspect.getsource(indexed.replay)
    marker="    return dict(k=K,"
    assert code.count(marker)==1
    code=code[:code.index(marker)]+"    return direct(v,T,B,zs,h,K)\n"
    scope=dict(vars(indexed),direct=direct)
    exec(code,scope)
    return scope["replay"](seed)

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results"/"lau-density-fclosing-period-probe-617121038.json"
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="28f330688f72a5cf878d525ac4229692295c00e3be49abc021dc0e943099627a"
    print(json.dumps(replay(json.loads(raw)["seed"]),indent=2))
