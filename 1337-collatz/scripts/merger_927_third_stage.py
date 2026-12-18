#!/usr/bin/env python3
"""Exact low-bit census and extremal bounds for the three 927 continuations."""
import json
from collections import Counter
from fractions import Fraction

from merger_927_asynchronous_ladder import T


def amod(d):
    m=2**d
    a=1
    for h in range(1,d):
        a=(a+2**(h+1)*a*a)%m
    return a


def pair(r,z,depth):
    x,y=r+z,r+9*z
    delta=0
    for j in range(1,depth+1):
        delta+=x%2-y%2
        x,y=T(x),T(y)
        if x==y and delta==2:
            return j,x
    return None


def census(r):
    depth=16
    m=2**depth
    a=amod(depth)
    counts=Counter()
    earliest=None
    z=a*pow(3,223+r,m)%m
    for j in range(m//4):
        result=pair(r,z,depth)
        if result:
            b,y=result
            counts[z%8,b]+=1
            if earliest is None or (b,z%(2**b))<(earliest[0],earliest[1]):
                earliest=[b,z%(2**b),(2*j+r-1)%(2**(b-1))]
        z=(3*z)%m
    return {"r":r,"phase_h":r-1,"h_period":m//2,
            "counts":[[res,b,n] for (res,b),n in sorted(counts.items())],
            "total":sum(counts.values()),"earliest_b_z_h":earliest}


def S(word):
    return sum((Fraction(2**j,3**sum(word[:j])) for j in range(len(word))),Fraction(0))


def extremal(r,d):
    # The two arms share exactly the first v2(3**d-1) parity bits.
    a=3**d-1
    prefix=(a&-a).bit_length()
    m=2**prefix
    pairs=[]
    for u in range(m):
        if u%8 not in (5,7):
            continue
        x,y=r+u,r+3**d*u
        w,v=[],[]
        for _ in range(prefix):
            w.append(x%2)
            v.append(y%2)
            x,y=T(x),T(y)
        if w[:-1]!=v[:-1] or w[-1]==v[-1]:
            raise ArithmeticError("prefix alignment failed")
        pairs.append((S(w),sum(w),S(v),sum(v)))
    limit=(3**d-1)*(4*r+1)
    for b in range(prefix,100):
        ell=b-prefix
        for sl,pl,sh,ph in pairs:
            for high in range(ell+1):
                low=high+ph+d-pl
                if not 0<=low<=ell:
                    continue
                # Earliest odds minimize S; latest odds maximize it.
                lo=sl+Fraction(2**prefix,3**pl)*S([1]*low+[0]*(ell-low))
                hi=sh+Fraction(2**prefix,3**ph)*S([0]*(ell-high)+[1]*high)
                if hi-3**d*lo>=limit:
                    return {"r":r,"gap":d,"shared_bits":prefix-1,
                            "first_clock_not_ruled_out":b}
    raise ArithmeticError("bound past requested range")


def obstruction(r):
    x,y=r+5,r+45
    px=py=0
    c1=c2=meeting=None
    for b in range(1000):
        if x==1 and c1 is None:
            c1=b
        if y==1 and c2 is None:
            c2=b
        if x==y and meeting is None:
            meeting=[b,x,px-py]
        if c1 is not None and c2 is not None:
            return {"r":r,"first_ones":[c1,c2],"first_equal_clock":meeting}
        px+=x%2
        py+=y%2
        x,y=T(x),T(y)
    raise ArithmeticError("reference orbit did not enter the cycle")


def triple_reference(r):
    rows=[]
    for d in (0,20,22):
        x=r+5*3**d
        p=0
        for b in range(1000):
            if x==1:
                rows.append([d,b,p,2*(d+p)-b])
                break
            p+=x%2
            x=T(x)
        else:
            raise ArithmeticError("triple reference did not reach the cycle")
    if len({x[-1] for x in rows})!=3:
        raise ArithmeticError("weighted cycle phases did not separate")
    return {"r":r,"U":5,"d_first_one_odds_phase":rows}


if __name__=="__main__":
    print(json.dumps({"upper_pair":[census(r) for r in (1,2)],
                      "upper_pair_references":[obstruction(r) for r in (1,2)],
                      "triple_references":[triple_reference(r) for r in (1,2)],
                      "lower_pair_bounds":[extremal(r,d) for r in (1,2)
                                           for d in (20,22)]},indent=2))
