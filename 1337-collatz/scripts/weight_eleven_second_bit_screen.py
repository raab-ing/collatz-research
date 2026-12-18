#!/usr/bin/env python3
"""Finite second-higher-bit screen in the last weight-eleven groups."""
import argparse
import json

FLOOR = 1 << 71
KEYS = ((27,45),(27,46),(27,49),(71,44))


def step(n):
    return (3*n+1)//2 if n&1 else n//2


def sigma(n,cap):
    x=n
    for j in range(1,cap+1):
        x=step(x)
        if x<n:
            return j
    raise RuntimeError("unresolved partial-start descent")


def witness(y,d,reverse_cap):
    mod=1<<d
    n=y+mod*max(0,(FLOOR-y+mod-1)//mod)
    x=n
    q=0
    for a in range(1,d+1):
        q+=x&1
        x=step(x)
        if x<n:
            return dict(kind="descent",a=a,target=x,q=q)
        todo=[(x,0,0)]
        while todo:
            w,b,r=todo.pop()
            if w<n and (1<<b)*3**(q-r)<=1<<a:
                return dict(kind="merger",a=a,b=b,q=q,r=r,target=x,seed=w)
            if b<min(a,reverse_cap):
                todo.append((2*w,b+1,r))
                if r<q and w%3==2:
                    todo.append(((2*w-1)//3,b+1,r+1))
    return None


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reverse-cap",type=int,default=8)
    p.add_argument("--cap",type=int,default=2000)
    args=p.parse_args()
    rows=[]
    for u,p in KEYS:
        root=u+(1<<p)
        j=sigma(root,args.cap)
        bits=[]
        for s in range(p+1,j):
            y=root+(1<<s)
            bits.append(dict(bit=s,witness=witness(y,s+1,args.reverse_cap)))
        rows.append(dict(parent=u,first_bit=p,first_descent=j,seconds=bits))
    print(json.dumps(dict(cap=args.cap,reverse_cap=args.reverse_cap,floor=FLOOR,
                          rows=rows),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
