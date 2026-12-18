#!/usr/bin/env python3
"""Reproduce the first two-even merger on the lifted 927 family."""
import json

from merger_927_asynchronous_ladder import T


def exclude(n,y,prev,a,p,cap):
    if prev is None:
        stack=[(y,0,0,"")]
    elif y%3!=2:
        return 0,0
    elif prev%2==0:
        stack=[((2*y-1)//3,0,1,"O")]
    elif cap>=2:
        stack=[(4*y,2,0,"EE")]
    else:
        return 0,0
    nodes=precision=0
    while stack:
        x,e,q,w=stack.pop()
        nodes+=1
        precision=max(precision,q+1-p)
        if x<n or 3**p*2**(e+q)<2**a*3**q:
            raise ArithmeticError(("unexcluded visitor",a,x,e,q,w))
        if x%3==0:
            continue
        if e<cap:
            stack.append((2*x,e+1,q,w+"E"))
        if x%3==2:
            stack.append(((2*x-1)//3,e,q+1,w+"O"))
    return nodes,precision


def main():
    n,m=227591071,197305543
    y,prev,p=n,None,0
    nodes=[0,0]
    precision=0
    word=""
    for a in range(52):
        if (y<n)!=(a==51) or (3**p<2**a)!=(a==51):
            raise ArithmeticError("unexpected descent")
        if a<=50:
            cap=2 if a<50 else 1
            k,b=exclude(n,y,prev,a,p,cap)
            nodes[cap-1]+=k
            precision=max(precision,b)
        if a==12:
            x0=y
        if a==14:
            crest=y
        if a==16:
            restart=y
        if a==50:
            z=m
            incoming=""
            for _ in range(7):
                incoming+="O" if z%2 else "E"
                z=T(z)
            if z!=y or incoming!="OOOEOEO" or prev!=2*y:
                raise ArithmeticError("unexpected incoming word")
            if not (3*n<=2*y and 16*y<27*n and
                    3*2**50<=2*3**p and 16*3**p<27*2**50 and y%243==137):
                raise ArithmeticError("the landing band must hold on all lifts")
            merge=[a,7,y,p,incoming]
        if a==51:
            break
        prev=y
        p+=y%2
        word+="O" if y%2 else "E"
        y=T(y)
    if (x0+1)%8!=4 or crest%4!=2 or n%9!=7:
        raise ArithmeticError("unexpected 927 phase")
    ladder=[]
    for k in range(1,2):
        base=((crest+1)//3**(2*k-1)-1)//4
        x,v=base,restart
        delta=0
        hits=[]
        for b in range(1,17):
            delta+=x%2-v%2
            x,v=T(x),T(v)
            if x==v and delta==2*k:
                hits.append(b)
        ladder.append([k,base,hits])
    print(json.dumps({"n":n,"m":m,"descent":[51,y,p],"word":word,"merge":merge,
                      "inverse_nodes_by_cap_1_then_2":nodes,
                      "extra_ternary_precision":precision,"ladder":ladder},indent=2))


if __name__=="__main__":
    main()
