#!/usr/bin/env python3
"""Exact uniform inverse blocks and their use on the 27 shadow."""
import json

from collatz_27_unbounded_even_budget import T, shadow


def blocks():
    # At level k the current root is known modulo 3**(k+1).
    prior=[None,0,0]
    tables=[prior]
    rows=[]
    for k in range(1,9):
        mod=3**(k+1)
        table=[None]*mod
        for r in range(1,mod):
            if r%3==0:
                continue
            best,z=3*k+1,r
            for d in range(3*k+1):
                if d>=best:
                    break
                if z%3==2 and (v:=prior[((2*z-1)//3)%len(prior)]) is not None:
                    best=min(best,d+v)
                z=2*z%mod
            if best>3*k:
                raise ArithmeticError("unit guarantee failed")
            table[r]=best
        worst=max(v for v in table if v is not None)
        rows.append({"odd_block":k,"modulus":mod,"max_doublings":worst,
                     "maximizers":[r for r,v in enumerate(table) if v==worst]})
        prior=table
        tables.append(table)
    return tables,rows


def suffix(x,step,tables):
    word=""
    for k in range(8,0,-1):
        r=x%len(tables[k])
        cost=tables[k][r]
        for d in range(cost+1):
            z=2**d*x
            if z%3==2:
                w=(2*z-1)//3
                v=tables[k-1][w%len(tables[k-1])]
                if v is not None and d+v==cost:
                    word+="E"*d+"O"
                    x,step=w,2**(d+1)*step//3
                    break
        else:
            raise ArithmeticError("minimal decision missing")
    return x,step,word


def lift(E,tables):
    q=8*((2*E+15)//8)
    B,L=q-1,2*q
    x,step=41,3**q*2**58
    word=""
    for _ in range(q//8):
        x,step,w=suffix(x,step,tables)
        word+=w
    mod=3**L
    u=(-x-1)*pow(step,-1,mod)%mod
    n=27+2**59*3**B*u
    m=(x+step*u+1)*2**L//mod-1
    word+="O"*L
    if not E<word.count("E")<=13*q//8 or not 0<m<n:
        raise ArithmeticError("unexpected cost")
    y=m
    for c in word[::-1]:
        if y%2!=(c=="O"):
            raise ArithmeticError("wrong inverse word")
        y=T(y)
    if y!=T(n):
        raise ArithmeticError("no merger")
    return {"budget":E,"exponent_bound":B+L,"cost":word.count("E"),
            "n":n,"m":m,"reverse":word}


if __name__=="__main__":
    tables,rows=blocks()
    print(json.dumps({"finite_shadow":shadow(),"uniform_blocks":rows,
                      "examples":[lift(E,tables) for E in (0,1,9,20)]},indent=2))
