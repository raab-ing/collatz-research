#!/usr/bin/env python3
"""Construct the large-target gate catalog without extending dominated prefixes."""
import argparse
import hashlib
import json
from pathlib import Path
from sparse_tail_bounded_odd_cuts import clock_row, cut


def catalog(R,F):
    p3=[3**r for r in range(R+1)]
    tables=[{} for _ in p3]
    inv={(r,b):pow(1<<b,-1,p3[r]) for r in range(1,R+1)
         for b in range(r,p3[r].bit_length())}
    layer=[(1,1)]
    b=1
    examined=pruned=0
    while layer:
        D=1<<b
        following=[]
        for r,C in layer:
            A=p3[r];res=C*inv[r,b]%A
            y=F+(res-F)%A
            examined+=1
            for k in range(1,r+1):
                B=p3[k]
                others=tables[k].get(res%B)
                if others is None:
                    continue
                c,E,G=others[0]
                source=E*y-G
                if c<b and E*A<=D*B and source>0 and source*A<=(D*y-C)*B:
                    pruned+=1
                    break
            else:
                old=tables[r].get(res)
                if old is None or (b,-C)<(old[0][0],-old[0][2]):
                    tables[r][res]=[(b,D,C)]
                if 2*D<A:following.append((r,C))
                if r<R:following.append((r+1,3*C+D))
        b+=1
        layer=following
    return list(zip(p3,tables)),examined,pruned


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",required=True)
    p.add_argument("--max-odd",type=int,default=16)
    p.add_argument("--reference",required=True)
    p.add_argument("--first",type=int,default=54)
    p.add_argument("--exclude-parent")
    p.add_argument("--parent-depth",type=int,default=54)
    a=p.parse_args()
    R=a.max_odd
    common=max(max(clock_row(r,0)["trimmed_floor"] for r in range(1,R+1)),
               2*(3**R-2**R)//2**R+1)
    floor=((common+1)*3**R-1)//2**R
    inputs=json.loads(Path(a.input).read_text())
    roots=sorted(u for row in inputs.values() for u in row["none"] if u.bit_count()==7)
    if not roots or min(roots)<floor:
        raise ValueError("target below the proven floor")
    gates,e,p=catalog(R,common)
    rows=[cut(u,a.first,2000,gates,R) for u in roots]
    reference=Path(a.reference).read_bytes()
    prior=json.loads(reference)
    r0=prior["max_odd"]
    if not 1<=r0<=R:
        raise ValueError("reference must have no larger odd budget")
    normalized=json.loads(json.dumps(rows))
    prefix=[[u,j,p[:r0+1],[w for w in ws if w[2]<=r0]] for u,j,p,ws in normalized]
    if prefix!=prior["rows"]:
        raise ValueError("cutoffs or witnesses differ at the reference budget")
    result=dict(roots=len(rows),gates=sum(len(d) for _,d in gates[1:]),
        examined=e,pruned=p,prefix_target_floor=common,final_target_floor=floor,
        reference_sha256=hashlib.sha256(reference).hexdigest())
    if r0<R:
        extra=[]
        excluded=set()
        if a.exclude_parent:
            parents=json.loads(Path(a.exclude_parent).read_text())
            excluded={row[0] for row in parents["roots"]}
        for u,j,pos,ws in normalized:
            if pos[-1]<pos[r0] and u%(1<<a.parent_depth) not in excluded:
                a0,b,r,q,m,x=ws[-1]
                def leg(n,t):
                    count=0
                    for _ in range(t):
                        odd=n&1
                        count+=odd
                        n=(3*n+1)//2 if odd else n//2
                    return n,count
                if not (0<m<u and r<=q and pos[-1]==max(a.first,a0)
                        and 2**b*3**(q-r)<=2**a0
                        and leg(u,a0)==(x,q) and leg(m,b)==(x,r)):
                    raise RuntimeError("invalid additional witness")
                extra.append([u,j,pos[r0:],ws[-1]])
        result.update(max_odd=R,additional=extra,
                      extra_slots=sum(pos[0]-pos[-1] for _,_,pos,_ in extra))
    print(json.dumps(result,sort_keys=True))



if __name__=="__main__":
    main()
