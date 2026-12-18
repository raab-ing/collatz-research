#!/usr/bin/env python3
"""Exact witnesses on both sides of the mixed four-even height threshold."""
import json
from merger_927_asynchronous_ladder import T
from merger_927_two_even_clock50 import exclude
from merger_late_four_even_gate import affine

CASES=((52413343,49082087,18,1,"EEOOEOOOEOOO",2),
       (513590175,347064815,46,31,"EEOOEOOOEOOOO",2),
       (1359807391,1033769703,35,34,"EEOOOEOOOEOOO",5))


def main():
    result=[]
    for n,m,descent,clock,w,h in CASES:
        y,p,prev=n,0,None
        nodes=[0,0]
        precision=0
        length=len(w)
        q=w.count("O")
        for a in range(descent+1):
            if (y<n)!=(a==descent) or (3**p<2**a)!=(a==descent):
                raise ArithmeticError(("incorrect descent",n,a,y,p))
            if a<descent:
                cap=4 if a<clock else 3
                k,b=exclude(n,y,prev,a,p,cap)
                nodes[4-cap]+=k
                precision=max(precision,b)
            if a==12:
                x0=y
            if a==12+h:
                crest=y
            if a==clock:
                A,B,D,_=affine(w)
                z=m
                for c in reversed(w):
                    if z%2!=(c=="O"):
                        raise ArithmeticError("illegal witness")
                    z=T(z)
                if (z!=y or A*y+B!=D*m or not 1<=m<n
                    or not 3*n<=2*y or not 128*y<=243*n
                    or not 3*2**a<=2*3**p or not 128*3**p<=243*2**a
                    or not A*3**p<D*2**a or prev%2==0):
                    raise ArithmeticError(("unexpected landing",n,y))
                u,v,d,_=affine(w[:12])
                prefix,rem=divmod(u*y+v,d)
                if rem or (prefix<n)!=(q==8):
                    raise ArithmeticError(("wrong tier",n,y))
                if q==9 and u*3**p<d*2**a:
                    raise ArithmeticError("eight-odd failure does not persist")
                precision=max(precision,q-p)
                mp=p
                arrival=[a,y,p,w,prefix]
            if a==descent:
                break
            prev=y
            p+=y%2
            y=T(y)
        if (n-927)%4096 or (x0+1)%2**(h+1)!=2**h or crest%4!=2:
            raise ArithmeticError("not a one-halving 927 start")
        result.append(dict(n=n,m=m,arrival=arrival,descent=[descent,y,p],
                           nodes_4_then_3=nodes,precision=precision,
                           exponents_start=[descent,precision],
                           exponents_source=[descent-clock+length,mp-q+precision]))
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
