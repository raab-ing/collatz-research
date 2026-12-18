#!/usr/bin/env python3
"""Exact floors for requiring slope > 1 of a smaller incoming path."""
import argparse
import json


def row(r, floor):
    A=3**r
    c=3**(r-1)
    d=A.bit_length()
    D=1<<d
    L=1<<r
    K=L>>1
    plain_rhs=D*A-L*(D+A)
    trimmed_rhs=D*c-K*(D+A-c)
    plain=max(2,plain_rhs//(L*(D-A))+1)
    trimmed=max(2,trimmed_rhs//(K*(D-A))+1)
    return dict(odds=r,minimum_contracting_clock=d,plain_floor=plain,
                trimmed_floor=trimmed,plain_at_requested_floor=plain<=floor,
                trimmed_at_requested_floor=trimmed<=floor)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--floor-bit",type=int,default=71)
    p.add_argument("--max-odd",type=int,default=140)
    a=p.parse_args()
    floor=1<<a.floor_bit
    rows=[row(r,floor) for r in range(1,a.max_odd+1)]
    first=lambda key: next((z["odds"] for z in rows if not z[key]),None)
    print(json.dumps(dict(floor=floor,max_odd=a.max_odd,
        first_plain_miss=first("plain_at_requested_floor"),
        first_trimmed_miss=first("trimmed_at_requested_floor"),
        rows=rows),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
