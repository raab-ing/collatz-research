#!/usr/bin/env python3
"""Exact search for O* (E+ O)* O* incoming inverse words."""
import json
from merger_927_asynchronous_ladder import T


def find(y,n):
    H = n*3**(n.bit_length()-1)//2**(n.bit_length()-1)
    starts=[]
    z=y
    r=0
    while True:
        if z<n:
            return (z,"O"*r),0
        if z+1<=H:
            starts.append((z,"O"*r))
        if z%3!=2:
            break
        z=(2*z-1)//3
        r+=1
    seen=set()
    count=0
    while starts:
        z,w=starts.pop()
        if z in seen:
            continue
        seen.add(z)
        count+=1
        x,k=z,0
        while x%3==2 and x>=n:
            x=(2*x-1)//3
            k+=1
        if x<n:
            return (x,w+"O"*k),count
        if z%3==0:
            continue
        e=1
        v=2*z
        while 2*v+2<=3*H:
            if v%3==2:
                m=(2*v-1)//3
                if m+1<=H:
                    starts.append((m,w+"E"*e+"O"))
            v*=2
            e+=1
    return None,count


def main():
    n=1289946015
    y=n
    nodes=0
    pos=None
    for a in range(54):
        if y<n:
            raise ArithmeticError("early descent")
        hit,c=find(y,n)
        nodes+=c
        if hit:
            m,w=hit
            x=m
            for letter in w[::-1]:
                if x%2!=(letter=="O"):
                    raise ArithmeticError("word parity")
                x=T(x)
            if x!=y:
                raise ArithmeticError("endpoint")
            pos=[a,y,m,w]
            break
        y=T(y)
    print(json.dumps({"n":n,"bridge_nodes":nodes,"first":pos},indent=2))

if __name__=="__main__":
    main()
