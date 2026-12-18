#!/usr/bin/env python3
"""Exact earliest shallow merger across the 81 ternary 927 lifts."""
import json
from merger_927_asynchronous_ladder import T
from merger_927_two_even_clock50 import exclude
from merger_927_two_even_gate import fresh


def main():
    results=[]
    for t in range(81):
        n=227591071+2**51*t
        y,prev,p=n,None,0
        first=[None,None]
        max_extra=0
        for a in range(51):
            for j in range(2):
                if first[j] is None:
                    w,_=fresh(n,y,prev,j+1)
                    if w:
                        m,e,q,word=w
                        slope=(3**p*2**(e+q),2**a*3**q)
                        if slope[0]>=slope[1]:
                            raise ArithmeticError("selected visitor does not persist")
                        first[j]=[a,m,word]
                        max_extra=max(max_extra,q-p)
                    else:
                        _,b=exclude(n,y,prev,a,p,j+1)
                        max_extra=max(max_extra,b)
            if a==50 and y%243!=137:
                raise ArithmeticError("landing residue changed")
            prev=y
            p+=y%2
            y=T(y)
        if max_extra>4 or y>=n:
            raise ArithmeticError(("unproved persistence",t,max_extra))
        results.append([t,n%27,[u[0] if u else None for u in first], [u[2] if u else None for u in first],max_extra])
    print(json.dumps(results,separators=(",",":")))


if __name__=="__main__":
    main()
