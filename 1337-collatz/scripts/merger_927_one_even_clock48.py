#!/usr/bin/env python3
"""Exact one-even fresh visitor and its timed exclusion on a 927 cylinder."""
import json

from merger_927_asynchronous_ladder import T


def search(n,y,prev,a,p,e_cap):
    if y%3!=2:
        return 0,0
    if prev%2==0:
        stack=[((2*y-1)//3,0,1)]
    elif e_cap>=2:
        stack=[(4*y,2,0)]
    else:
        return 0,0
    nodes,precision=0,0
    while stack:
        x,e,q=stack.pop()
        nodes+=1
        precision=max(precision,q+1-p)
        if x<n or 3**p*2**(e+q)<2**a*3**q:
            raise ArithmeticError(("earlier or cheaper visitor",a,x,e,q))
        if x%3==0:
            continue
        if e<e_cap:
            stack.append((2*x,e+1,q))
        if x%3==2:
            stack.append(((2*x-1)//3,e,q+1))
    return nodes,precision


def main():
    n,m=1289946015,994038207
    y,p=n,0
    nodes,precision=[0,0],[0,0]
    word=""
    for a in range(1,55):
        prev=y
        p+=y%2
        word+="O" if y%2 else "E"
        y=T(y)
        if (y<n)!=(a==54) or (3**p<2**a)!=(a==54):
            raise ArithmeticError("unexpected descent clock")
        if a==12:
            x0=y
        if a==21:
            crest=y
        if a==23:
            restart=y
        if a==48:
            z=m
            incoming=""
            for _ in range(8):
                incoming+="O" if z%2 else "E"
                z=T(z)
            if z!=y or incoming.count("E")!=1:
                raise ArithmeticError("inconsistent visitor")
            merge=[a,8,y,p,incoming]
        if a<54:
            nn,bb=search(n,y,prev,a,p,0)
            nodes[0]+=nn
            precision[0]=max(precision[0],bb)
        if a<48:
            nn,bb=search(n,y,prev,a,p,1)
            nodes[1]+=nn
            precision[1]=max(precision[1],bb)
    # The zero-clock target is divisible by three even before lifting.
    if n%3!=0 or (x0+1)%1024!=512 or crest%4!=2:
        raise ArithmeticError("not the protected one-halving phase")
    ladder=[]
    for k in range(1,5):
        base=((crest+1)//3**(2*k-1)-1)//4
        x,v=base,restart
        delta=0
        hits=[]
        for b in range(1,17):
            delta+=x%2-v%2
            x,v=T(x),T(v)
            if x==v and delta==2*k:
                hits.append(b)
        if hits:
            raise ArithmeticError("short ladder already succeeds")
        ladder.append([k,base,hits])
    print(json.dumps({"n":n,"m":m,"descent":[54,y,p],"word":word,"merge":merge,
                      "inverse_nodes":nodes,"extra_ternary_precision":precision,
                      "ladder":ladder},indent=2))


if __name__=="__main__":
    main()
