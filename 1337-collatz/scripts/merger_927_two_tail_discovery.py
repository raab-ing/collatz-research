#!/usr/bin/env python3
"""Find actual bridge misses repaired by a second separated odd string."""
import json

from merger_927_asynchronous_ladder import T
from merger_927_bridge_split import scan


def small_word(y,n,E):
    stack=[(y,0,0,0,False,"")]
    seen=set()
    while stack:
        x,e,k,run,started,w=stack.pop()
        key=x,e,k,run,started
        if key in seen:
            continue
        seen.add(key)
        if x<n:
            return [x,w,k]
        if e<E and x%3:
            stack.append((2*x,e+1,k,0,True,w+"E"))
        if x%3==2:
            kk=k+(started and run==1)
            if kk<=2:
                stack.append(((2*x-1)//3,e,kk,min(2,run+1),started,w+"O"))
    return None


def run():
    screened=0
    children={12,16,24,26,28,32,42,44,48,56,58}
    for t in range(12000):
        if t%64 not in children:
            continue
        n=927+4096*t
        if n%9 not in (0,1,3,6,7):
            continue
        x=n
        for _ in range(12):
            x=T(x)
        h=((x+1)&-(x+1)).bit_length()-1
        crest=(x+1)*3**h//2**h-1
        if h<6 or crest%4!=2:
            continue
        x=n
        past=[]
        for a in range(600):
            if x<n:
                break
            past.append(x)
            x=T(x)
        else:
            continue
        if len(past)!=a:
            raise ArithmeticError("bad descent index")
        for a0,y in enumerate(past):
            hit=small_word(y,n,8)
            if hit and hit[2]>=2:
                screened+=1
                result=scan(n,a)
                if result["first"] is None:
                    m,w,k=hit
                    z=m
                    for b in w[::-1]:
                        if (z%2==1)!=(b=="O"):
                            raise ArithmeticError("invalid branch")
                        z=T(z)
                    if z!=y:
                        raise ArithmeticError("invalid endpoint")
                    print(json.dumps({"t":t,"H":h,"n":n,"D":a,"at":a0,"y":y,
                                      "witness":hit,"screened":screened,
                                      "bridge_scan":result},indent=2))
                    return
                break
    print(json.dumps({"screened":screened,"first":None}))


if __name__=="__main__":
    run()
