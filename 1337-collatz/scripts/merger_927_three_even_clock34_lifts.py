#!/usr/bin/env python3
"""Ternary first-clock profiles for the two three-even clock-34 families."""
from collections import defaultdict
import json
from merger_927_asynchronous_ladder import T
from merger_927_two_even_clock50 import exclude
from merger_927_two_even_gate import fresh


def profile(n):
    y,prev,p=n,None,0
    first=[None]*4
    precision=0
    for a in range(35):
        for cap in range(4):
            if first[cap] is not None:
                continue
            w,_=fresh(n,y,prev,cap)
            if w is not None:
                m,e,q,w=w
                if 3**p*2**(e+q)>2**a*3**q:
                    raise ArithmeticError(("visitor not preserved",n,a,e,q,w))
                first[cap]=(a,w)
                precision=max(precision,q-p)
            else:
                _,b=exclude(n,y,prev,a,p,cap)
                precision=max(precision,b)
        prev=y
        p+=y%2
        y=T(y)
    if y>=n:
        raise ArithmeticError("first descent not at 35")
    return tuple(first),precision


def main():
    result={}
    for n0 in (34177951,1535312799):
        leaves=[]
        todo=[(0,0)]
        while todo:
            t,b=todo.pop()
            n=n0+2**35*t
            label,need=profile(n)
            if need>b:
                if b==6:
                    raise ArithmeticError((n0,t,need))
                todo.extend((t+i*3**b,b+1) for i in range(3))
            else:
                leaves.append((t,b,label))
        level=max(b for t,b,label in leaves)
        groups=defaultdict(list)
        for t,b,label in leaves:
            groups[label].extend(range(t,3**level,3**b))
        if sum(map(len,groups.values()))!=3**level:
            raise ArithmeticError("incomplete disjoint partition")
        normalized={}
        summaries=[]
        for label,values in groups.items():
            mod=3**level
            physical=sorted({(n0+2**35*t)%mod for t in values})
            if len(physical)!=len(values):
                raise ArithmeticError('overlapping classes')
            for r in physical:
                if r in normalized:
                    raise ArithmeticError('overlapping groups')
                normalized[r]=(tuple(None if z is None else z[0] for z in label),
                               None if label[3][0]==34 else label[3][1])
            for h in range(level+1):
                rr=sorted({r%3**h for r in physical})
                if len(rr)*3**(level-h)==len(physical):
                    break
            summaries.append([label,len(values),3**h,rr if len(rr)<=10 else 'complement'])
        if len(normalized)!=729:
            raise ArithmeticError('not a full profile')
        if result and normalized!=prior:
            raise ArithmeticError('physical profiles differ')
        prior=normalized
        result[n0]=dict(level=level,leaves=len(leaves),groups=sorted(summaries,key=str))
    print(json.dumps(result,separators=(",",":")))


if __name__=="__main__":
    main()
