#!/usr/bin/env python3
"""Replay an endpoint-packing bound on the summed §425 pair price."""
import json
from fractions import Fraction as F
from math import factorial, isqrt

m=159095110455-5
p=328166736883149839283001215973009257
c=3516024422989513113932259
n,r=divmod(p,c)
assert n<m and 2*r<2**80
P=F(244148111,10**7)
delta=F(752269779348315706935511,2**80)
x=delta*F(1098612288668,10**12)
v=1/(F(3**67,4900000000*2**74)*sum(x**j/factorial(j) for j in range(13)))
new=m*(1+v)+v*(n*(P**2-1)+2)
rhs=(1-v-F(9,2**48))*2**129/new
h=isqrt(rhs.numerator//rhs.denominator)
assert h*h<rhs<=(h+1)**2 and h-3458086484044==2
# With a difference of two in h, the floor difference is >M/2**63 - 1.
# M>2**145 implies a net two-sided exponent saving >m*M/2**63.
assert h < 2**60
print(json.dumps({"complete_endpoint_count":n,"residual_exponent":str(F(2*r,2**80)),
                  "new_overlap_numerator":h, "increment_over_426":2},
                 indent=2,sort_keys=True))
