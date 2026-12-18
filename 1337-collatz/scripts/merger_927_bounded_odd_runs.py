#!/usr/bin/env python3
"""Exact bounded-run inverse search, with no even or odd budget."""
import json

from merger_927_asynchronous_ladder import T


def first_below(y,n,R,B):
    nodes=0
    dead=set()

    def visit(x,k,initial):
        nonlocal nodes
        nodes+=1
        if x<n:
            return x,""
        state=(x,k,initial)
        if not k or x%3==0 or state in dead:
            return None
        e=0 if initial else 1
        while (s:=2**e*x+1)<=B[k]:
            q=0
            while s%3==0:
                s=2*s//3
                q+=1
                if s<=B[k-1]:
                    ans=visit(s-1,k-1,False)
                    if ans:
                        return ans[0],"E"*e+"O"*q+ans[1]
            e+=1
        dead.add(state)
        return None

    return visit(y,R,True),nodes


def screen(n,predescent,R):
    B=[n]
    for _ in range(R):
        j=B[-1].bit_length()-1
        B.append(B[-1]*3**j//2**j)
    y=n
    total=0
    first=None
    starts=[]
    for a in range(predescent):
        if y<n:
            raise ArithmeticError("unexpected early descent")
        hit,nodes=first_below(y,n,R,B)
        total+=nodes
        if hit:
            if first is None:
                first=[a,y,*hit]
            starts.append(a)
        y=T(y)
    if y>=n:
        raise ArithmeticError("expected descent not seen")
    return {"n":n,"descent":predescent,"odd_runs":R,
            "doubled_height_bounds":B,"inverse_states":total,"first":first,"sites":starts}


if __name__=="__main__":
    rows=[screen(n,t,R) for n,t in ((1289946015,54),(10573308525478815,165))
          for R in (1,2,3)]
    rows.extend(screen(10573308525478815,165,R) for R in (4,5))
    print(json.dumps(rows,indent=2))
