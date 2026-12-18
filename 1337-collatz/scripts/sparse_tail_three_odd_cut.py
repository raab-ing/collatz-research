#!/usr/bin/env python3
"""Root-level gains from three-odd incoming paths with no descent."""
import argparse
import json
from pathlib import Path

# (modulus, residue, incoming clock, odds, affine numerator constant)
GATES = ((3,2,1,1,1),(9,8,2,2,5),(9,4,3,2,5),
         (27,26,3,3,19),(27,20,4,3,23),(27,13,4,3,19))


def cut(u,first,cap):
    x,q=u,0
    old=best=None
    for a in range(1,cap+1):
        odd=x&1
        q+=odd
        x=(3*x+1)//2 if odd else x//2
        if x<u:
            c2=max(first,old["a"]) if old else max(first,a)
            c3=max(first,best["a"]) if best else max(first,a)
            if c3<c2:
                return dict(root=u,descent=a,old_cut=old,best_cut=best,
                            extra_slots=c2-c3)
            return None
        for mod,res,b,r,c in GATES:
            if q<r or x%mod!=res:
                continue
            m=((x<<b)-c)//mod
            if not 0<m<u:
                continue
            w=dict(a=a,b=b,q=q,r=r,target=x,seed=m)
            if old is None and r<=2:
                old=w
            if best is None:
                best=w
    raise RuntimeError(f"no descent by cap for {u}")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",default="results/weight-twelve-depth34.json")
    p.add_argument("--first",type=int,default=34)
    p.add_argument("--retained-weight",type=int,default=7)
    p.add_argument("--cap",type=int,default=2000)
    args=p.parse_args()
    roots=sorted(u for row in json.loads(Path(args.input).read_text()).values()
                 for u in row["none"] if u.bit_count()==args.retained_weight)
    if not roots or len(set(roots))!=len(roots) or any(
            not (10<=u<1<<args.first and u&1) for u in roots):
        raise RuntimeError("invalid root list")
    rows=[r for u in roots if (r:=cut(u,args.first,args.cap)) is not None]
    print(json.dumps(dict(first=args.first,cap=args.cap,roots=len(roots),
        extra_slots=sum(r["extra_slots"] for r in rows),certificates=rows),
        indent=2,sort_keys=True))


if __name__=="__main__":
    main()
