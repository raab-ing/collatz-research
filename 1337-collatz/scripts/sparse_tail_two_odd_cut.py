#!/usr/bin/env python3
"""Canonical one- and two-odd predecessor cuts before a strict descent."""
import argparse
import json
from pathlib import Path


def cut(u, first, cap):
    x,q = u,0
    one=best=None
    for a in range(1,cap+1):
        odd=x&1
        q+=odd
        x=(3*x+1)//2 if odd else x//2
        if x<u:
            c1=max(first,one["a"]) if one else max(first,a)
            c2=max(first,best["a"]) if best else max(first,a)
            if c2<c1:
                return dict(root=u,descent=a,one_cut=one,best_cut=best,
                            extra_slots=c1-c2)
            return None
        r=x%9
        if x%3==2:
            m=(2*x-1)//3
            if 0<m<u:
                if one is None:
                    one=dict(a=a,b=1,q=q,r=1,target=x,seed=m)
                if best is None:
                    best=one
        if best is None and q>=2 and r in (4,8):
            b=2 if r==8 else 3
            m=((x<<b)-5)//9
            if 0<m<u:
                best=dict(a=a,b=b,q=q,r=2,target=x,seed=m)
    raise RuntimeError(f"no descent for {u} at cap {cap}")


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
            not (1<u<1<<args.first and u&1) for u in roots):
        raise RuntimeError("invalid root list")
    rows=[r for u in roots if (r:=cut(u,args.first,args.cap)) is not None]
    print(json.dumps(dict(first=args.first,cap=args.cap,roots=len(roots),
        extra_slots=sum(r["extra_slots"] for r in rows),certificates=rows),
        indent=2,sort_keys=True))


if __name__=="__main__":
    main()
