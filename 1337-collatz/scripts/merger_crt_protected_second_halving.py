#!/usr/bin/env python3
"""Replay an explicit repeated restart followed by a protected second halving."""
import json,sys
from merger_crt_protected_restarts import T


def cylinder(w):
    n,x,stride,M=0,0,1,1
    for c in w:
        if x%2!=(c=="O"):
            n+=M
            x+=stride
        M*=2
        x=T(x)
        if c=="O":
            stride*=3
    return n,M


def main():
    E=int(sys.argv[1]) if len(sys.argv)>1 else 4
    r=int(sys.argv[2]) if len(sys.argv)>2 else 3
    if not 1<=E<=10 or not 1<=r<=8:
        raise ValueError("direct replay ranges are 1<=E<=10 and 1<=r<=8")
    K,J=6*E+10,E
    B=1
    while 2**(E+B)>=3**B:
        B+=1
    w=("O"*K+"E")*r+"O"*J+"EE"
    a2,M=cylinder(w+"O")
    D=3**B
    n=D*(a2*pow(D,-1,M)%M)+M*D
    x=n
    prev=None
    p=0
    nodes=0
    for a in range(len(w)+1):
        if x<n or 3**p<2**a:
            raise ArithmeticError("prefix not expanding")
        if not a:
            stack=[(n,0)]
        elif x%3!=2:
            stack=[]
        elif prev%2==0:
            stack=[((2*x-1)//3,0)]
        elif E>=2:
            stack=[(4*x,2)]
        else:
            stack=[]
        while stack:
            z,e=stack.pop()
            nodes+=1
            if z<n:
                raise ArithmeticError(("unexpected smaller visitor",a,z,e))
            if z%3==0:
                continue
            if e<E:
                stack.append((2*z,e+1))
            if z%3==2:
                stack.append(((2*z-1)//3,e))
        if a==len(w):
            break
        if x%2!=(w[a]=="O"):
            raise ArithmeticError(("bad prescribed word",a,x))
        prev=x
        p+=x%2
        x=T(x)
    if x%2!=1:
        raise ArithmeticError("terminal fall did not have exactly two halvings")
    print(json.dumps(dict(E=E,r=r,K=K,J=J,B=B,n=n,end_clock=len(w),end=x,nodes=nodes),
                     separators=(",",":")))
if __name__=="__main__":main()
