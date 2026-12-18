#!/usr/bin/env python3
"""Find actual 927 lifts whose first <=2-even visitor uses exactly two evens."""
import json
import sys
from merger_927_asynchronous_ladder import T


def fresh(n,y,prev,cap):
    if prev is None:
        stack=[(y,0,0,"")]
    elif y%3!=2:
        return None,0
    elif prev%2==0:
        stack=[((2*y-1)//3,0,1,"O")]
    elif cap>=2:
        stack=[(4*y,2,0,"EE")]
    else:
        return None,0
    nodes=0
    while stack:
        x,e,q,w=stack.pop()
        nodes+=1
        if x<n:
            return (x,e,q,w),nodes
        if x%3:
            if e<cap:
                stack.append((2*x,e+1,q,w+"E"))
            if x%3==2:
                stack.append(((2*x-1)//3,e,q+1,w+"O"))
    return None,nodes


def inspect(n,cap):
    y,prev,p=n,None,0
    history=[]
    hit=None
    early=None
    a=0
    nodes=0
    while y>=n and a<=300:
        if early is None:
            w,nn=fresh(n,y,prev,1)
            nodes+=nn
            if w is not None:
                early=(a,w)
                break
        if hit is None:
            w,nn=fresh(n,y,prev,2)
            nodes+=nn
            if w is not None:
                hit=(a,y,p,prev,w)
        history.append(y)
        prev=y
        y=T(y)
        p+=prev%2
        a+=1
    if early is None and hit is not None and y<n:
        j,z,c,pre,w=hit
        if j>0 and 3*n<=2*z and 16*z<27*n and 3**c>=2**j:
            return dict(n=n,first=hit,descent=[a,y,p],nodes=nodes,history=history)
    return None


def main():
    limit=int(sys.argv[1]) if len(sys.argv)>1 else 100000
    result={}
    for i in range(limit):
        n=927+4096*i
        if n%9 in (2,4,5,8):
            continue
        v=1488+6561*i
        h=(v&-v).bit_length()-1
        c=3**h*(v>>h)-1
        if c%4!=2:
            continue
        found=inspect(n,2)
        if found is not None:
            key=found["first"][-1][-1]
            if key not in result:
                found.update(index=i,crest_odd_run=h)
                result[key]=found
                if len(result)==3:
                    break
    print(json.dumps(dict(limit=limit,results=result),indent=2))


if __name__=="__main__":
    main()
