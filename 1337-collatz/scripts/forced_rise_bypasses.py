#!/usr/bin/env python3
"""Replay the two signed templates and their fall-length selectors."""
import json

rows=[]
for gap, d, b in [([4,3],13,140043), ([6,0,3],17,67740059)]:
    f=sum(gap)
    w=1
    trace=[]
    for e in gap:
        numerator=(w << (e+1))+1
        w, rem=divmod(numerator,3)
        if rem:
            raise ArithmeticError("illegal signed odd inverse")
        trace.append(w)
    k=(1 << f)+1-w
    mod=3**d
    order=2*3**(d-1)
    residue=pow(2,b,mod)
    rows.append(dict(gaps=gap, shadow_trace=trace, shift_constant=k, odd_tail=d,
                     fall_class=[b,order], power_mod=residue,
                     congruence_left=k*residue % mod, congruence_right=pow(2,f,mod),
                     fall_mod_486=b%486, slope=[1 << (f+d),mod],
                     slope_below_2_over_3=3*(1 << (f+d))<2*mod))
print(json.dumps(rows,indent=2))
