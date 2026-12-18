#!/usr/bin/env python3
"""Exact lift precision and inverse slope gap for the opposite 927 phase."""
from fractions import Fraction
import json
import sys


def main():
    n=10573308525478815
    ecap=int(sys.argv[1])
    y,A,B,D,p=n,1,0,1,0
    theta=Fraction(0)
    precision=0
    max_e_orig=0
    for a in range(165):
        if y<n or A<D or A*n+B!=D*y:
            raise ArithmeticError("bad original prefix")
        theta=max(theta,Fraction(B,A))
        max_e_orig=max(max_e_orig,a-p)
        q=0
        while (y+1)*2**(ecap+q)>n*3**q:
            q+=1
        precision=max(precision,q-p)
        if y%2:
            y=(3*y+1)//2
            A,B,p=3*A,3*B+D,p+1
        else:
            y//=2
        D*=2
    if (y,p)!=(9437829151263479,104) or A>=D:
        raise ArithmeticError("not the expected first descent")
    R=Fraction(0)
    for j in range(-max_e_orig,ecap+1):
        Rj=Fraction(2)**j
        while Rj>=1:
            Rj*=Fraction(2,3)
        while Rj*Fraction(3,2)<1:
            Rj*=Fraction(3,2)
        R=max(R,Rj)
    if R*(n+theta)>=n:
        raise ArithmeticError("slope gap too weak")
    print(json.dumps(dict(start=n,cap=ecap,precision=precision,max_forward_even=max_e_orig,
                          theta=str(theta),largest_contraction=str(R),
                          gap=str(n-R*(n+theta)),descent=[165,y,p]),separators=(",",":")))


if __name__=="__main__":
    main()
