#!/usr/bin/env python3
"""Check same-odd-count incoming gate dominance on all positive targets."""
import argparse
import json

from sparse_tail_bounded_odd_cuts import word_gates


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--max-odd",type=int,default=14)
    a=p.parse_args()
    gates,total=word_gates(a.max_odd)
    rows=[]
    for r,(A,d) in enumerate(gates[1:],1):
        words=colliding=0
        for residue,vs in d.items():
            words+=len(vs)
            if len(vs)==1:
                continue
            colliding+=1
            x=residue or A
            b0,D0,C0=min(vs,key=lambda v:(v[0],-v[2]))
            m0=(D0*x-C0)//A
            if m0<=0:
                raise RuntimeError((r,x,b0,C0,m0,"nonpositive source"))
            for b,D,C in vs:
                m=(D*x-C)//A
                if m<m0:
                    raise RuntimeError((r,x,b0,C0,m0,b,C,m))
        rows.append(dict(odds=r,words=words,residues=len(d),colliding_residues=colliding))
    print(json.dumps(dict(max_odd=a.max_odd,total_words=total,
        representatives=sum(row["residues"] for row in rows),rows=rows),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
