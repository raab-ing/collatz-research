#!/usr/bin/env python3
"""Check the mixed visitor's minimum run count at its fixed reference."""
import json
import sys
from functools import lru_cache

from merger_927_asynchronous_ladder import T


def search(n,R,residue):
    B=[n]
    for _ in range(R):
        j=B[-1].bit_length()-1
        B.append(B[-1]*3**j//2**j)
    visited=0
    @lru_cache(maxsize=650000)
    def visit(x,k,entry):
        # entry 0: first odd immediately; 1: at least one doubling (fresh
        # competitor if true predecessor was odd, usual later block otherwise).
        nonlocal visited
        visited+=1
        if x<n:
            return x,""
        if k==0 or x%3==0:
            return None
        e=entry
        if (2**e*x)%3!=2:
            if entry==0:
                return None
            e+=1
        z=2**e*x
        while z+1<=B[k]:
            s,q=z+1,0
            while s%3==0:
                s=2*s//3
                q+=1
                if s<=B[k-1]:
                    w=visit(s-1,k-1,1)
                    if w:
                        return w[0],"E"*e+"O"*q+w[1]
            if entry==0:
                break
            z*=4
            e+=2
        return None
    y=n
    first=None
    for a in range(1,112):
        prev,y=y,T(y)
        if y<n:
            break
        if a%4!=residue or y%3!=2:
            continue
        w=visit(y,R,prev%2)
        if w:
            first=[a,y,*w]
            break
    if first is None and (a!=111 or y>=n):
        raise ArithmeticError("descent not verified")
    return {"n":n,"run_cap":R,"clock_mod_4":residue,"nodes":visited,"result":first,"descended_or_hit":a}


if __name__=="__main__":
    n,m=180500631575004063,178071159596635807
    y,x=n,m
    word=""
    for _ in range(10):
        y=T(y)
    for _ in range(29):
        word+="O" if x%2 else "E"
        x=T(x)
    if x!=y or not (0<m<n):
        raise ArithmeticError("witness failed")
    cap=6
    row=search(n,cap,int(sys.argv[1]))
    print(json.dumps({"known_witness":[n,m,10,29,y,word],
                      "known_odd_runs":sum(c=="O" and (j==0 or word[j-1]=="E")
                                           for j,c in enumerate(word)),
                      "screen":row},indent=2))
