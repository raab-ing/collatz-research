#!/usr/bin/env python3
"""Look for collisions of fresh fixed-budget residues after cheap screens."""
import json
from itertools import combinations
from merger_late_four_even_gate import affine, words


def cutoff(e):
    q=0
    while 243*2**(e+q)>128*3**q:
        q+=1
    return q


def calc(top):
    out=[]
    for e in range(5,top+1):
        Q,P=cutoff(e),cutoff(e-1)
        cheap={}
        for i in range(e):
            for j in range(cutoff(i),P+1):
                for w in words(i,j):
                    a,b,d,r=affine(w)
                    if r%3==2:
                        cheap.setdefault(d,set()).add(r)
        cheap=sorted(cheap.items())
        rows={}
        collisions=[]
        for slots in combinations(range(P+e-1),e):
            # Slots stand for the e E and first P-1 O, before the P-th O.
            w="".join("E" if i in slots else "O" for i in range(Q+e-1))
            a,b,d,r=affine(w)
            if r%3!=2 or any(r%k in rr for k,rr in cheap):
                continue
            tag=(r,w[0])
            if tag in rows:
                collisions.append([r,rows[tag],w])
            else:
                rows[tag]=w
        out.append([e,Q-1,len(rows),len(collisions),collisions[:5]])
    print(json.dumps(out,separators=(",",":")))


if __name__=="__main__":
    import sys
    calc(int(sys.argv[1]))
