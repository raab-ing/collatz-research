#!/usr/bin/env python3
"""Protect the entire one-halving 927 ladder against early unequal clocks."""
import json
from fractions import Fraction


def T(x):
    return (3*x+1)//2 if x%2 else x//2


def main():
    n=10573308525478815
    x,a,p=n,0,0
    original={}
    while x>=n and a<=165:
        f=Fraction(3**p,2**a)
        if f<1 or x in original:
            raise ArithmeticError(("invalid reference prefix",a,x,f))
        original[x]=(a,f)
        p+=x%2
        x=T(x)
        a+=1
    if a!=165 or x>=n or 3**p>=2**a:
        raise ArithmeticError("the specified descent did not occur")
    x0=n
    for _ in range(12):
        x0=T(x0)
    D=165
    rows=[]
    for k in range(1,15):
        offset=11+2*k
        m=(x0+1)//2**(2*k-1)-1
        gamma=Fraction(3**8,2**offset)
        if not 0<m<n or not 0<gamma<1:
            raise ArithmeticError("invalid ladder seed")
        y,b,q=m,0,0
        maxv=-1
        candidates=0
        equal_slopes=0
        while y!=1 and b<=2000:
            if y in original:
                raise ArithmeticError(("reference contact",k,b,original[y][0]))
            slope=gamma*Fraction(3**q,2**b)
            for z,(a,f) in original.items():
                if f==slope:
                    equal_slopes+=1
                    continue
                change=Fraction(y-z,1)/(f-slope)
                if change>0 and change.denominator==1:
                    delta=change.numerator
                    maxv=max(maxv,(delta&-delta).bit_length()-1)
                    candidates+=1
            q+=y%2
            y=T(y)
            b+=1
        if y!=1 or not Fraction(3,2)*gamma<m:
            raise ArithmeticError("post-1 slope bound failed")
        D=max(D,offset+b,maxv+1)
        rows.append(dict(k=k,source=m,first_one=b,seed_offset=offset,
                         positive_integer_crossings=candidates,
                         largest_crossing_v2=maxv,equal_slope_pairs=equal_slopes))
    print(json.dumps(dict(reference=n,first_descent=165,descent_value=x,
                          protected_from_binary_precision=D,arms=rows),indent=2))


if __name__=="__main__":
    main()
