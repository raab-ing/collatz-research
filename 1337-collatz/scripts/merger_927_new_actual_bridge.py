#!/usr/bin/env python3
"""Find a new actual one-halving 927 lift with a mixed bridge visitor."""
import json
from merger_927_bridge_split import scan, T


def main():
    selected=0
    children={12,16,24,26,28,32,42,44,48,56,58}
    old={233478,269199,308565,420102,520704}
    for i in range(10000):
        if i in (112,432) or (729*i)%64 not in children:
            continue
        n=927+4096*729*i
        if n%3**12 in old or n%3**11==13320:
            continue
        x=n
        for _ in range(12):
            x=T(x)
        h=((x+1)&-(x+1)).bit_length()-1
        c=(x+1)*3**h//2**h-1
        if h<6 or c%4!=2:
            continue
        restart=T(T(c))
        bad=False
        seeds=[]
        for k in range(1,h//2+1):
            w=((c+1)//3**(2*k-1)-1)//4
            seeds.append((x+1)//2**(2*k-1)-1)
            y=restart
            delta=0
            for _ in range(16):
                delta+=w%2-y%2
                w,y=T(w),T(y)
                if delta==2*k and w==y:
                    bad=True
        if bad:
            continue
        y=n
        for D in range(1,601):
            z=y
            while z%3==2 and z>=n:
                z=(2*z-1)//3
            if z<n:
                bad=True
                break
            y=T(y)
            if y<n:
                break
        else:
            continue
        if bad:
            continue
        selected+=1
        out=scan(n,D)
        if out["first"] and out["first"][2] not in seeds:
            print(json.dumps({"i":i,"eligible":selected,"H":h,"crest":c,
                              "canonical_seeds":seeds,"scan":out},indent=2))
            return
    print(json.dumps({"eligible":selected,"first":None},indent=2))

if __name__=="__main__":
    main()
