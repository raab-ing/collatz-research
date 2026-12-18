#!/usr/bin/env python3
"""One-odd-predecessor tail cuts for roots of a sparse-bit census."""
import argparse
import json
from pathlib import Path


def report(u, first, cap):
    x,q = u,0
    witness=None
    for j in range(1,cap+1):
        odd=x&1
        q+=odd
        x=(3*x+1)//2 if odd else x//2
        if x<u:
            if witness is None:
                return None
            return dict(root=u,descent=j,pruned_slots=max(0,j-max(first,witness["a"])),
                        **witness)
        if witness is None and x%3==2 and 2*3**(q-1)<=1<<j:
            m=(2*x-1)//3
            if 0<m<u:
                witness=dict(a=j,q=q,target=x,seed=m)
    raise RuntimeError(f"no descent by cap for root {u}")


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
    rows=[z for u in roots if (z:=report(u,args.first,args.cap)) is not None]
    print(json.dumps(dict(cap=args.cap,first=args.first,
        retained_weight=args.retained_weight,roots=len(roots),
        pruned_slots=sum(row["pruned_slots"] for row in rows),certificates=rows),
        indent=2,sort_keys=True))


if __name__=="__main__":
    main()
