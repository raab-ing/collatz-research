#!/usr/bin/env python3
"""Exact three-even first-merger and lift certificate at late clock 34."""
import json
from merger_927_asynchronous_ladder import T
from merger_927_two_even_clock50 import exclude
from merger_late_three_even_gate import affine


def main():
    out=[]
    for n,m,reverse,h in ((34177951,29231087,"EEOOOEOOOO",3),
                           (1535312799,1313093935,"OEOEOEOOOO",10)):
        y,prev,p=n,None,0
        level=nodes=at_end=0
        word=""
        for a in range(36):
            if (y<n)!=(a==35) or (3**p<2**a)!=(a==35):
                raise ArithmeticError("unexpected descent")
            if a<=34:
                k,b=exclude(n,y,prev,a,p,3 if a<34 else 2)
                if a<34:
                    nodes+=k
                else:
                    at_end=k
                level=max(level,b)
            if a==12:
                x0=y
            if a==12+h:
                crest=y
            if a==34:
                z=m
                for step in reversed(reverse):
                    if z%2!=(step=="O"):
                        raise ArithmeticError("incoming parity mismatch")
                    z=T(z)
                A,B,D,r=affine(reverse)
                if (not 1<=m<n or z!=y or p!=22 or A*y+B!=D*m or y%2187!=r
                    or (prev%2==0)!=(reverse[0]=="O")
                    or not 3*n<=2*y or not 128*y<=243*n
                    or not 3*2**34<=2*3**p or not 128*3**p<=243*2**34
                    or not A*3**p<D*2**34):
                    raise ArithmeticError("unexpected landing")
                if r in (155,2153) and (16*y-23<27*n or 16*3**p<27*2**34):
                    raise ArithmeticError("shorter OEOO valid")
                merger=[34,10,y,p,prev,reverse,r]
            if a==35:
                break
            prev=y
            p+=y%2
            word+="O" if y%2 else "E"
            y=T(y)
        if (n-927)%4096 or (x0+1)%2**(h+1)!=2**h or crest%4!=2:
            raise ArithmeticError("not the one-halving 927 route")
        neg_ladder=[]
        for k in range(1,min(3,(h+1)//2)+1):
            c=((crest+1)//3**(2*k-1)-1)//4
            v=T(T(crest))
            delta=0
            good=[]
            for b in range(1,17):
                delta+=c%2-v%2
                c,v=T(c),T(v)
                if c==v and delta==2*k:
                    good.append(b)
            neg_ladder.append(good)
        out.append(dict(n=n,m=m,index=(n-927)//4096,initial_crest_run=h,
                        descent=[35,y,p],merger=merger,word=word,
                        nodes=[nodes,at_end],precision=level,ladder=neg_ladder))
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
