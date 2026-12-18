#!/usr/bin/env python3
"""Exact first-split collision on a positive original trajectory."""
import json
from merger_927_asynchronous_ladder import T
from merger_late_four_even_gate import affine

N=3383554897563
Y=5709748889639
LEFT="EEOOOEOEEOOOEEEEOOEEOOOOOEEEOOOEOOOOOOOOOO"
RIGHT="EEOOOEOOEOOOEOEOOEOOEOEOOEOOEOOEOEOOEOOEOO"
P="EEOOOEO"


def dfs(y,cap,scale=(16,27)):
    stack=[(y,0,0,"")]
    best=(y,"")
    minimum_slope=None
    nodes=precision=0
    while stack:
        x,e,q,w=stack.pop()
        nodes+=1
        precision=max(precision,q+1)
        if x<best[0]:
            best=(x,w)
        A,D=2**(e+q),3**q
        if A*scale[1]<D*scale[0]:
            minimum_slope=[w,A,D,x]
        if x%3==0:
            continue
        if e<cap:
            stack.append((2*x,e+1,q,w+"E"))
        if x%3==2:
            stack.append(((2*x-1)//3,e,q+1,w+"O"))
    return best,nodes,precision,minimum_slope


def main():
    n,y=N,Y
    A,B,D,r=affine(LEFT)
    a,b,d,s=affine(RIGHT)
    m1=(A*y+B)//D
    m2=(a*y+b)//d
    e,q=LEFT.count("E"),LEFT.count("O")
    Q=0
    while 243*2**(e+Q)>128*3**Q:
        Q+=1
    if (A,D,r)!=(a,d,s) or y%D!=r or m1-m2!=4 or not 1<=m2<m1<n:
        raise ArithmeticError("collision arithmetic")
    if LEFT[:len(P)]!=P or RIGHT[:len(P)]!=P or LEFT[len(P)]==RIGHT[len(P)]:
        raise ArithmeticError("not the specified first split")
    if (e-P.count("E"),q,Q)!=(12,27,28):
        raise ArithmeticError(("wrong terminal count",e,q,Q))
    z=n
    original=""
    previous=[]
    precision=0
    for j in range(14):
        p=original.count("O")
        if (z<n)!=(j==13) or (3**p<2**j)!=(j==13):
            raise ArithmeticError(("unexpected descent",j,z))
        if j==13:
            break
        if j==4 and (z!=y or original!="OOEO" or not (3*n<=2*y and 128*y<=243*n)):
            raise ArithmeticError("not the actual fresh landing")
        cap=e if j<4 else e-1
        scale=(2**j,3**p)
        best,k,exp,slope=dfs(z,cap,scale)
        if best[0]!=n or slope is not None:
            raise ArithmeticError(("cheaper witness or nonpersisting lower slope",j,best,slope))
        if j==4 and best[1]!="OEOO":
            raise ArithmeticError("incorrect minimum ancestor")
        previous.append([j,z,p,cap,k,exp,best[1]])
        precision=max(precision,exp-p)
        original+="O" if z%2 else "E"
        z=T(z)
    for w,m in [(LEFT,m1),(RIGHT,m2)]:
        x=m
        p=0
        for j,c in enumerate(reversed(w),1):
            if x%2!=(c=="O"):
                raise ArithmeticError("wrong witness parity")
            p+=x%2
            if 3**p<=2**j:
                raise ArithmeticError("witness prefix does not expand")
            x=T(x)
        if x!=y or 16*3**p<=27*2**len(w):
            raise ArithmeticError("wrong endpoint or transfer coefficient")
    exclusion_precision=precision
    precision=max(precision,q-3)
    if precision!=24 or exclusion_precision!=23 or not 2**38<3**24:
        raise ArithmeticError("lift parameters")
    print(json.dumps(dict(n=n,y=y,m=[m1,m2],common=P,cap=e,odd=q,cutoff=Q,
        precision=precision,exclusion_precision=exclusion_precision,previous=previous,original=original,descent=[13,z,original.count("O")],
        incoming=[LEFT,RIGHT]),separators=(",",":")))


if __name__=="__main__":
    main()
