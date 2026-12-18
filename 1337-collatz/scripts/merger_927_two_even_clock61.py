#!/usr/bin/env python3
"""Reproduce the first wider-band two-even merger on a lifted 927 family."""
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
    n,m=95912863,88793211
    y,prev,p=n,None,0
    nodes=[0,0]
    precision=0
    word=""
    for a in range(63):
        if (y<n)!=(a==62) or (3**p<2**a)!=(a==62):
            raise ArithmeticError("unexpected descent")
        if a<=61:
            cap=2 if a<61 else 1
            k,b=exclude(n,y,prev,a,p,cap)
            nodes[cap-1]+=k
            precision=max(precision,b)
        if a==12:
            x0=y
        if a==15:
            crest=y
        if a==17:
            restart=y
        if a==61:
            z=m
            incoming=""
            for _ in range(7):
                incoming+="O" if z%2 else "E"
                z=T(z)
            if z!=y or incoming!="OOEOOEO" or prev!=2*y:
                raise ArithmeticError("unexpected incoming word")
            if not (16*y-23>=27*n and 128*y<=243*n and
                    27*2**61<=16*3**p and 128*3**p<=243*2**61 and y%243==236):
                raise ArithmeticError("the landing band must hold on all lifts")
            merge=[a,7,y,p,incoming]
        if a==62:
            break
        prev=y
        p+=y%2
        word+="O" if y%2 else "E"
        y=T(y)
    if (x0+1)%16!=8 or crest%4!=2 or n%9 in (2,4,5,8):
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
    print(json.dumps({"n":n,"m":m,"descent":[62,y,p],"word":word,"merge":merge,
                      "inverse_nodes_by_cap_1_then_2":nodes,
                      "extra_ternary_precision":precision,"ladder":ladder},indent=2))


if __name__=="__main__":
    main()
