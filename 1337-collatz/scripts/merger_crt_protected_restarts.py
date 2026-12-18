#!/usr/bin/env python3
"""Exact CRT family with many protected one-halving rises."""
import json,sys


def T(x):
    return (3*x+1)//2 if x%2 else x//2


def build(E,r):
    if E<1 or r<1:
        raise ValueError("positive budget and positive number of rises required")
    K=6*E+4
    L=r*(K+1)
    B=1
    while 2**(E+B)>=3**B:
        B+=1
    M,D=2**(L+1),3**B
    den=3**K-2**(K+1)
    n2=(-1-2**K*pow(den,-1,M))%M
    n=D*(n2*pow(D,-1,M)%M)+D*M
    return n,K,L,B


def main():
    E=int(sys.argv[1]) if len(sys.argv)>1 else 6
    r=int(sys.argv[2]) if len(sys.argv)>2 else 3
    if E>12 or r>12:
        raise ValueError("direct reference replay is intended for E,r<=12")
    n,K,L,B=build(E,r)
    y=n
    prev=None
    nodes=0
    p=0
    original=[]
    for a in range(L+1):
        if y<n or 3**p<2**a:
            raise ArithmeticError("prefix must be expanding")
        if a==0:
            stack=[(y,0)]
        elif y%3!=2:
            stack=[]
        elif prev%2==0:
            stack=[((2*y-1)//3,0)]
        elif E>=2:
            stack=[(4*y,2)]
        else:
            stack=[]
        while stack:
            x,e=stack.pop()
            nodes+=1
            if 0<x<n:
                raise ArithmeticError(("smaller visitor",a,x,e))
            if x%3==0:
                continue
            if e<E:
                stack.append((2*x,e+1))
            if x%3==2:
                stack.append(((2*x-1)//3,e))
        if a==L:
            break
        original.append("O" if y%2 else "E")
        p+=y%2
        prev=y
        y=T(y)
    if "".join(original)!=("O"*K+"E")*r or y%2!=1:
        raise ArithmeticError("incorrect original prefix")
    print(json.dumps(dict(E=E,r=r,K=K,B=B,n=n,end_clock=L,end=y,nodes=nodes),
                     separators=(",",":")))


if __name__=="__main__":
    main()
