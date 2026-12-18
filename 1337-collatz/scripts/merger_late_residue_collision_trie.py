#!/usr/bin/env python3
"""Incremental residue-trie screen for two-tier Collatz inverse collisions."""
import json
import sys


def cutoff(e):
    q=0
    while 243*2**(e+q)>128*3**q:
        q+=1
    return q


def study(top):
    blocked={}
    powers=[3**j for j in range(cutoff(top)+1)]
    report=[]
    for cap in range(top+1):
        qmax=cutoff(cap)
        qlast=cutoff(cap-1) if cap else 0
        lower=max(qmax-1,1)
        own=set()
        words={}
        collisions=[]
        counts=[0,0]
        def dfs(e,q,r,c,A,w,first):
            if q==lower and e==cap:
                counts[0]+=1
                k=2*r+first
                if k in words and len(collisions)<8:
                    collisions.append([r,words[k],w])
                else:
                    words[k]=w
            if q==qmax:
                if e==cap:
                    counts[1]+=1
                    own.add(r)
                return
            if e<cap and q<qlast:
                dfs(e+1,q,r,2*c,2*A,w<<1,first)
            if q+1==qlast and e<cap:
                return
            # A*(-A) = -1 mod3 for A a power of two:
            digit=((2-c)*(A%3))%3
            R=r+powers[q]*digit
            if (not q and R%3!=2) or R in blocked.get(q+1,()):
                return
            dfs(e,q+1,R,(2*(A*digit+c)-1)//3,2*A,(w<<1)|1,
                int(e==q==0) if not e and not q else first)
        dfs(0,0,0,0,1,0,0)
        blocked.setdefault(qmax,set()).update(own)
        L=lower+cap
        def decode(w):
            return format(w,"0%db"%L).replace("0","E").replace("1","O")
        report.append([cap,lower,*counts,len(words),[
                        [r,decode(w),decode(v)] for r,w,v in collisions]])
    print(json.dumps(report,separators=(",",":")))


if __name__=="__main__":
    study(int(sys.argv[1]))
