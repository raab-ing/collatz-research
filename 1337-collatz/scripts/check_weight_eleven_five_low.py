#!/usr/bin/env python3
"""Check and summarize the exact weight-eleven, five-low-bit shard receipt."""
import argparse
import json

def sigma(n):
    x=n
    for j in range(1,12001):
        x=(3*x+1)//2 if x&1 else x//2
        if x<n:return j
    raise RuntimeError(("No descent",n))

keys=[(r,p) for r in range(3,4096,2) if r.bit_count()==5
      for p in range(12,sigma(r))]
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument("receipt",nargs="?")
ap.add_argument("--keys",action="store_true")
args=ap.parse_args()
if args.keys:
    for r,p in keys:print(r,p)
    raise SystemExit
with open(args.receipt) as f:
    rows=[list(map(int,row)) for row in json.load(f)]
if [tuple(row[:2]) for row in rows]!=keys:
    raise RuntimeError("Incorrect shard coverage")
for r,p,parents,terminals,zero,mp,mt,ties,n in rows:
    if terminals:
        if not (n.bit_count()==11 and n%(1<<p)==r and (n>>p)&1 and sigma(n)==mt):
            raise RuntimeError(("Bad attaining start",r,p,n))
    elif mt or ties or n:
        raise RuntimeError(("Unexpected empty-shard maximum",r,p))
max_t=max(row[6] for row in rows)
wins=[row for row in rows if row[6]==max_t]
n=min(row[-1] for row in wins)
print(json.dumps(dict(shards=len(rows), prefixes=len({r for r,p in keys})+sum(row[2] for row in rows),
    terminals=sum(row[3] for row in rows), max_terminal=max_t,
    max_prefix=max(max(row[5] for row in rows),max(sigma(r) for r,p in keys)),
    ties=sum(row[7] for row in wins), attaining_bits=[i for i in range(n.bit_length()) if n>>i&1]),
    sort_keys=True))
