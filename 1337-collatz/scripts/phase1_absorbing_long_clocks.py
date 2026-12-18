"""Exact long-clock EEEEO absorbing-target classifications through a clock bound."""
from fractions import Fraction
import json
import sys

NEGATIVE_CYCLES = {-4,-6,-9,-16,-24,-36,-54,-81,-40,-60,-90,-135,-67,-33}

def first_zero(a, ell, limit):
    den = 3**max(0,-ell)
    x = a*den - 3**max(0,ell)
    even = 0
    for d in range(limit+1):
        if x == 0:
            return d, even
        if x > 0 or (den == 1 and x in NEGATIVE_CYCLES):
            return None
        if d == limit:
            return None
        if x%2:
            x=(x+den)//2
            even+=1
        else:
            x//=2
            if den>1:
                den//=3
            else:
                x*=3

def saving(a, ell):
    h={-4:0,-6:1,-9:2}[a]
    c=Fraction(3)**ell * Fraction(2,3)**h
    gain=Fraction(9,8)
    k=0
    while c*gain<8:
        c*=gain
        k+=1
    return k

def main():
    hi=int(sys.argv[1]) if len(sys.argv)>1 else 1200
    max_r=(hi-2)//3
    clocks={}
    candidates=0
    for a in (0,-4,-6,-9):
        bounds=(0,2*max_r+3) if a==0 else (-max_r-1,-1)
        for ell in range(bounds[0],bounds[1]+1):
            candidates+=1
            hit=first_zero(a,ell,hi+1)
            if hit is None:
                continue
            d,e=hit
            for c in (0,-1):
                r=e+c-ell
                t=3*r+2
                if 75<=t<=hi and d<=t+1:
                    if a==0:
                        cost=[0,r+4+ell]
                    else:
                        cost=[1,r+4+ell-saving(a,ell)]
                    clocks.setdefault(t,[]).append([a,ell,c,d,e,cost])
    rows=[{"t":t,"minimum":min(row[-1] for row in tags),"tags":sorted(tags)}
          for t,tags in sorted(clocks.items())]
    small=[[a,ell,first_zero(a,ell,100)] for a in (-4,-6,-9) for ell in range(6)]
    print(json.dumps({"through":hi,"candidate_seeds":candidates,
        "short_nonzero_labels_nonnegative_exponents":small,
        "eligible_clock_count":len(rows),"rows":rows},separators=(",",":")))

if __name__=="__main__":
    main()
