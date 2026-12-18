#!/usr/bin/env python3
"""Lift short-tail and hybrid descent receipts to a low-bit population constraint."""
import argparse
import json
from itertools import combinations
from math import comb
from pathlib import Path
from subprocess import check_output


def load(name):
    return json.loads((Path("results")/name).read_text())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--worker",required=True)
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--depth58-short",action="store_true")
    mode.add_argument("--depth58-hybrid",action="store_true")
    mode.add_argument("--depth62-short",action="store_true")
    mode.add_argument("--depth62-through-six-clocks",action="store_true")
    mode.add_argument("--depth62-through-clock78",action="store_true")
    mode.add_argument("--depth66-short",action="store_true")
    mode.add_argument("--depth62-through-five-and-clock78",action="store_true")
    a=p.parse_args()
    first=62 if (a.depth62_short or a.depth62_through_six_clocks or a.depth62_through_clock78 or a.depth62_through_five_and_clock78) else (58 if (a.depth58_short or a.depth58_hybrid) else 50)
    if a.depth66_short:
        first=66
    depth=f"weight-twelve-depth{first}"
    mask=load(depth+".json")
    short=load(depth+"-up-to-four-high.json")
    roots={u:12-u.bit_count() for row in mask.values() for u in row["none"]
           if 2<=12-u.bit_count()<=4}
    short_bound=max(node["bound"] for row in short["parents"].values() for node in row.values())
    clock=short_bound
    if a.depth58_hybrid:
        cuts=load(depth+"-five-high-cuts.json")
        closed={r[0] for r in load("weight-twelve-depth54-six-clock61-65.json")["roots"]}
        five=load(depth+"-five-high-subset.json")
        remaining=[row for row in cuts["rows"] if row[0]%(1<<54) not in closed]
        selected={row[0] for row in remaining}
        if not len(selected)==len(remaining)==five["roots"] or selected.intersection(roots):
            raise ValueError("depth-58 five-high receipt/mask mismatch")
        roots.update((u,5) for u in selected)
        clock=max(clock,five["descendant_clock_bound"],max(row[1] for row in remaining))
    if a.depth62_through_six_clocks or a.depth62_through_clock78 or a.depth62_through_five_and_clock78:
        allowed={u for row in mask.values() for u in row["none"] if u.bit_count()==6}
        tags=("64-65","67-69","70-73")
        if a.depth62_through_clock78 or a.depth62_through_five_and_clock78:
            tags+=("75-78",)
        for tag in tags:
            block=load(f"{depth}-six-clock{tag}.json")
            for u,j,prefixes,literal,skipped,bound,m,w,cuts in block["roots"]:
                if u not in allowed or u in roots:
                    raise ValueError("six-high receipt overlaps or has wrong residue")
                roots[u]=6
                clock=max(clock,j,bound)
    if a.depth62_through_five_and_clock78:
        cuts=load(depth+"-five-high-cuts.json")
        five=load(depth+"-five-high.json")
        selected={row[0] for row in cuts["rows"]}
        expected={u for row in mask.values() for u in row["none"] if u.bit_count()==7}
        if (selected!=expected or len(selected)!=len(cuts["rows"]) or
                len(selected)!=five["roots"] or selected.intersection(roots)):
            raise ValueError("depth-62 five-high receipt/mask mismatch")
        roots.update((u,5) for u in selected)
        clock=max(clock,five["descendant_clock_bound"],max(row[1] for row in cuts["rows"]))
    if first==50:
        cuts=load("weight-twelve-depth50-five-high-cuts.json")
        five=load("weight-twelve-depth50-five-high.json")
        five_bound=max(five["descendant_clock_bound"],max(row[1] for row in cuts["rows"]))
        expected_five={u for row in mask.values() for u in row["none"] if u.bit_count()==7}
        if {row[0] for row in cuts["rows"]}!=expected_five or len(expected_five)!=five["roots"]:
            raise ValueError("five-high receipt/mask mismatch")
        roots.update((u,5) for u in expected_five)
        six_bound=0
        for tag in ("51","53-56","58-59"):
            block=load(f"weight-twelve-depth50-six-clock{tag}.json")
            for u,j,prefixes,literal,skipped,bound,m,w,cuts in block["roots"]:
                if u in roots or u.bit_count()!=6:
                    raise ValueError("six-high receipt overlaps or has wrong weight")
                roots[u]=6
                six_bound=max(six_bound,j,bound)
        clock=max(short_bound,five_bound,six_bound)
    data="".join(f"{u} {k}\n" for u,k in sorted(roots.items()))
    out=check_output([a.worker,str(first),str(clock)],input=data,text=True)
    rs=[list(map(int,line.split())) for line in out.splitlines()]
    if [(j[0],j[1]) for j in rs]!=sorted(roots.items()):
        raise ValueError("below-floor receipt/mask mismatch")
    if a.depth66_short or a.depth62_through_five_and_clock78:
        for u,k,count,best,witness in rs:
            literal=[]
            for bits in combinations(range(first,71),k):
                n=u+sum(1<<b for b in bits)
                x=n
                for j in range(1,clock+1):
                    x=(3*x+1)//2 if x&1 else x//2
                    if x<n:
                        literal.append((j,-n))
                        break
                else:
                    raise ValueError(f"missing below-floor drop: {n}")
            if len(literal)!=count or max(literal)!=(best,-witness):
                raise ValueError(f"independent below-floor replay differs at {u}")
    rows={}
    for k in sorted(set(roots.values())):
        selected=[r for r in rs if r[1]==k]
        if any(count!=comb(71-first,k) for _,_,count,_,_ in selected):
            raise ValueError("wrong below-floor branch count")
        max_j=max(r[3] for r in selected)
        witness=min(r[4] for r in selected if r[3]==max_j)
        rows[k]=dict(roots=len(selected),below_floor_count=sum(r[2] for r in selected),
                     below_floor_clock=max_j,below_floor_witness=witness)
    print(json.dumps(dict(first=first,population_clock=clock,rows=rows),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
