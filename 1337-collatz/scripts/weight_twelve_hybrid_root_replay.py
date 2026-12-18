#!/usr/bin/env python3
"""Sparse-tail exhaustion with verified transportable mergers at its roots."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import check_output

from weight_eleven_sparse_tail import stopping_time


def orbit(n,t):
    odd_count=0
    for _ in range(t):
        odd=n&1
        odd_count+=odd
        n=(3*n+1)//2 if odd else n//2
    return n,odd_count


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mask",required=True)
    p.add_argument("--cuts",required=True)
    p.add_argument("--worker",required=True)
    p.add_argument("--jobs",type=int,default=1)
    p.add_argument("--high",type=int,default=5)
    args=p.parse_args()
    D=json.loads(Path(args.mask).read_text())
    cut=json.loads(Path(args.cuts).read_text())
    first,cap=cut["first"],cut["cap"]
    if args.high<2:
        raise RuntimeError("need at least two bits left at the root")
    roots=sorted(u for row in D.values() for u in row["none"]
                 if u.bit_count()==12-args.high)
    keys=[u for u,j,positions,ws in cut["rows"]]
    if roots!=keys or roots!=sorted(set(roots)):
        raise RuntimeError("root-mask mismatch")

    tasks=[]
    original_slots=merger_slots=merger_roots=0
    for u,j,positions,ws in cut["rows"]:
        if not (1<u<1<<first and u&1) or j!=stopping_time(u,cap):
            raise RuntimeError("incorrect literal root or clock")
        p=positions[-1]
        if p<first or p>max(first,j):
            raise RuntimeError("invalid next-bit cutoff")
        original_slots+=max(0,j-first)
        if p<max(first,j):
            a,b,r,q,m,x=ws[-1]
            if not (0<m<u and 0<a<=p and 0<b and 0<r<=q
                    and (1<<b)*3**(q-r)<=1<<a
                    and orbit(u,a)==(x,q) and orbit(m,b)==(x,r)):
                raise RuntimeError("invalid transported merger")
            merger_slots+=max(first,j)-p
            merger_roots+=1
        for bit in range(first,p):
            child=u+(1<<bit)
            score=stopping_time(child,cap)-(bit+1)
            tasks.append((score,child,bit+1))
    tasks.sort(reverse=True)

    def run(task):
        _,u,lo=task
        v,nodes,leaves,skips,bound,literal,seed=map(int,check_output(
            [args.worker,str(u),str(args.high-1),str(cap),str(lo)]).split())
        if v!=u:
            raise RuntimeError("worker echoed a different seed")
        return nodes,leaves,skips,bound,literal,seed

    n=l=s=bound=literal=0
    witness=None
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for nn,ll,ss,b,j,u in pool.map(run,tasks):
            n+=nn
            l+=ll
            s+=ss
            bound=max(bound,b)
            if j and (j>literal or (j==literal and u<witness)):
                literal,witness=j,u
    print(json.dumps(dict(cap=cap,floor=1<<71,first=first,high=args.high,roots=len(roots),
        original_slots=original_slots,visited_slots=len(tasks),merger_slots=merger_slots,
        merger_roots=merger_roots,descendant_prefixes=n,literal_completions=l,below_floor=s,
        descendant_clock_bound=bound,literal_max=literal,literal_witness=witness),
        indent=2,sort_keys=True))


if __name__=="__main__":
    main()
