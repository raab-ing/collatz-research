#!/usr/bin/env python3
"""Check split residues below the exact large-start threshold."""
import json
from merger_first_split_screened_carry import screen
from fractions import Fraction
from merger_late_four_even_gate import affine

def verify_small():
    out=[]
    for b in (10,11):
        rho=Fraction(2,3)
        best=Fraction(1)
        for e in range(1,b+1):
            q=0
            while 2**e*rho**(q+1)>1:
                q+=1
            best=min(best,2**e*rho**q-1)
        N=-(-2*(2**b-1)*best.denominator//best.numerator)
        emax=b
        while 27*2**(emax+1)<=5*(N-1):
            emax+=1
        qmax=0
        while 243*2**(emax+qmax)>128*3**qmax:
            qmax+=1
        xmax=2**(emax-b)*(243*(N-1)//128)
        exact=[]
        for ell in (1,2):
            row=screen(b,ell,sample=None)
            for g,total,count,shapes in row['gaps']:
                for shape in shapes:
                    def fill(i,t,es):
                        if i==len(shape):
                            expr=""
                            a=t
                            for x in es[::-1]:
                                expr+="O"*(a-x)+"E"
                                a=x
                            expr+="O"*(a+ell)
                            A,B,D,r=affine(expr)
                            r=r or D
                            exact.append((r,expr,g,ell))
                            return
                        pe,po,d=shape[i]
                        es=es+[t]*pe
                        for dd in (range(1,qmax-ell-t+1) if d=="*" else [d or 0]):
                            if t+dd<=qmax-ell:
                                fill(i+1,t+dd,es)
                    fill(0,0,[])
        out.append(dict(b=b,threshold=N,eta=str(best),emax=emax,qmax=qmax,xmax=xmax,
            placements=len(exact),minimum=min(exact),unresolved=sorted(x for x in exact if x[0]<=xmax)[:8],
            total_unresolved=sum(x[0]<=xmax for x in exact)))
    print(json.dumps(out,separators=(",",":")))

if __name__=="__main__":
    verify_small()
