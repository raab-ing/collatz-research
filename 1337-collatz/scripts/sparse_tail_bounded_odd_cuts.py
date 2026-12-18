#!/usr/bin/env python3
"""Earliest transportable bounded-odd smaller visits on sparse-tail roots."""
import argparse
import itertools
import json
from pathlib import Path

from incoming_clock_floor import row as clock_row


def word_gates(max_odd,dominant=False):
    by_odd=[None]
    count=0
    for r in range(1,max_odd+1):
        A=3**r
        by_residue={}
        for b in range(r,A.bit_length()):
            D=1<<b
            inv=pow(D,-1,A)
            for tail in itertools.combinations(range(1,b),r-1):
                C=1
                for i in tail:
                    C=3*C+(1<<i)
                bucket=by_residue.setdefault(C*inv%A,[])
                if not dominant or not bucket:
                    bucket.append((b,D,C))
                elif b==bucket[0][0] and C>bucket[0][2]:
                    bucket[0]=(b,D,C)
                count+=1
        by_odd.append((A,by_residue))
    return by_odd,count


def ballot_gates(max_odd):
    p3=[3**r for r in range(max_odd+1)]
    buckets=[{} for _ in p3]
    inverses={(r,b):pow(1<<b,-1,p3[r]) for r in range(1,max_odd+1)
              for b in range(r,p3[r].bit_length())}
    todo=[(1,1,1)]  # odd count, shortcut length, affine numerator offset
    count=0
    while todo:
        r,b,C=todo.pop()
        D=1<<b
        A=p3[r]
        residue=C*inverses[r,b]%A
        existing=buckets[r].get(residue)
        if existing is None or (b,-C)<(existing[0][0],-existing[0][2]):
            buckets[r][residue]=[(b,D,C)]
        count+=1
        if 2*D<A:
            todo.append((r,b+1,C))
        if r<max_odd:
            todo.append((r+1,b+1,3*C+D))
    return list(zip(p3,buckets)),count


def cross_dominant(gates,floor):
    # The smaller-odd source must remain positive and no larger at every lift.
    accepted=[None]
    for r,(A,buckets) in enumerate(gates[1:],1):
        kept={}
        for residue,vs in buckets.items():
            _,D,C=vs[0]
            x=floor+(residue-floor)%A
            rhs=D*x-C
            for B,shorter in accepted[1:]:
                alternate=shorter.get(residue%B)
                if alternate is None:
                    continue
                _,E,F=alternate[0]
                lhs=E*x-F
                if E*A<=D*B and lhs>0 and lhs*A<=rhs*B:
                    break
            else:
                kept[residue]=vs
        accepted.append((A,kept))
    return accepted


def cut(u,first,cap,gates,max_odd):
    x,q=u,0
    firsts={}
    for a in range(1,cap+1):
        odd=x&1
        q+=odd
        x=(3*x+1)//2 if odd else x//2
        if x<u:
            positions=[max(first,a)]
            witnesses=[]
            for r in range(1,max_odd+1):
                w=firsts.get(r)
                if w is None or w[0]>=positions[-1]:
                    positions.append(positions[-1])
                else:
                    positions.append(max(first,w[0]))
                    witnesses.append(w)
            return (u,a,positions,witnesses)
        for r in range(1,min(q,max_odd)+1):
            if r in firsts:
                continue
            A,by_residue=gates[r]
            for b,D,C in by_residue.get(x%A,()):
                m=(D*x-C)//A
                if 0<m<u and D*3**(q-r)<=1<<a:
                    firsts[r]=(a,b,r,q,m,x)
                    break
    raise RuntimeError(f"no descent by cap for {u}")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",default="results/weight-twelve-depth38.json")
    p.add_argument("--first",type=int,default=38)
    p.add_argument("--retained-weight",type=int,default=7)
    p.add_argument("--max-odd",type=int,default=6)
    p.add_argument("--cap",type=int,default=2000)
    p.add_argument("--dominant",action="store_true")
    p.add_argument("--cross-dominant",action="store_true")
    p.add_argument("--ballot",action="store_true")
    args=p.parse_args()
    if args.cross_dominant or args.ballot:
        args.dominant=True
    roots=sorted(u for row in json.loads(Path(args.input).read_text()).values()
                 for u in row["none"] if u.bit_count()==args.retained_weight)
    floor=max(clock_row(r,0)["trimmed_floor"] for r in range(1,args.max_odd+1))
    r=args.max_odd
    if args.ballot:
        floor=max(floor,((floor+1)*3**r-1)//2**r)
    if args.dominant:
        floor=max(floor,2*(3**r-2**r)//2**r+1)
    if not roots or len(set(roots))!=len(roots) or any(
            not (floor<=u<1<<args.first and u&1) for u in roots):
        raise RuntimeError("input below the proved incoming slope floor")
    gates,count=(ballot_gates(r) if args.ballot else word_gates(r,args.dominant))
    enumerated=count
    if args.cross_dominant:
        gates=cross_dominant(gates,floor)
    if args.dominant:
        count=sum(len(d) for A,d in gates[1:])
    rows=[cut(u,args.first,args.cap,gates,args.max_odd) for u in roots]
    savings=[sum(row[2][r-1]-row[2][r] for row in rows)
             for r in range(1,args.max_odd+1)]
    gains=[sum(row[2][r-1]>row[2][r] for row in rows)
           for r in range(1,args.max_odd+1)]
    result=dict(cap=args.cap,first=args.first,roots=len(roots),
          min_root=min(roots),floor=floor,gates=count,max_odd=args.max_odd,
          extra_slots=savings,improved=gains,rows=rows)
    if args.ballot:
        result["enumerated"]=enumerated
    print(json.dumps(result,separators=(",",":")))


if __name__=="__main__":
    main()
