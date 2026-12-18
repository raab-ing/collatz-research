#!/usr/bin/env python3
"""Dual exact replay of sparse-tail roots selected by their literal descent clocks."""
import argparse
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import check_output

from weight_eleven_sparse_tail import stopping_time


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mask",required=True)
    p.add_argument("--first-high",type=int,default=50)
    p.add_argument("--high",type=int,default=6)
    p.add_argument("--clock",type=int,nargs="+",required=True)
    p.add_argument("--root",type=int,nargs="+",help="restrict to these explicitly named roots")
    p.add_argument("--cap",type=int,default=2000)
    p.add_argument("--worker",action="append",required=True)
    p.add_argument("--cache",required=True)
    p.add_argument("--jobs",type=int,default=1)
    a=p.parse_args()
    if len(a.worker)!=2:
        p.error("give two exact evaluators")
    mask=Path(a.mask).read_bytes()
    rows=json.loads(mask)
    roots=sorted(u for row in rows.values() for u in row["none"] if u.bit_count()==12-a.high)
    if not roots or len(roots)!=len(set(roots)) or any(
        u<=1 or u>=1<<a.first_high or not u&1 for u in roots
    ):
        raise ValueError("invalid or empty root set")
    clocks=set(a.clock)
    selected=[(u,j) for u in roots if (j:=stopping_time(u,a.cap)) in clocks]
    if a.root is not None:
        subset=set(a.root)
        selected=[(u,j) for u,j in selected if u in subset]
        if len(subset)!=len(a.root) or {u for u,_ in selected}!=subset:
            p.error("duplicate root or root outside the requested mask/clock cohort")
    cache=Path(a.cache)
    cache.mkdir(parents=True,exist_ok=True)
    key=hashlib.sha256()
    for chunk in (mask,json.dumps([a.first_high,a.high,a.cap]).encode(),*(Path(w).read_bytes() for w in a.worker)):
        key.update(len(chunk).to_bytes(8,"big"))
        key.update(chunk)
    identity=key.hexdigest()

    def replay(root):
        u,j=root
        f=cache/f"{u}.json"
        if f.is_file():
            prior=json.loads(f.read_text())
            if prior[0]==identity and prior[1]==[u,j]:
                return prior[2]
        outputs=[check_output([w,str(u),str(a.high),str(a.cap),str(a.first_high),"3"]) for w in a.worker]
        if outputs[0]!=outputs[1]:
            raise ValueError((u,outputs))
        v,p,l,s,b,m,w,c=map(int,outputs[0].split())
        if v!=u:
            raise ValueError((u,v))
        cert=[u,j,p,l,s,b,m,w,c]
        tmp=f.with_suffix(".pending")
        tmp.write_text(json.dumps([identity,[u,j],cert])+"\n")
        tmp.replace(f)
        return cert

    with ThreadPoolExecutor(max_workers=a.jobs) as pool:
        accepted=list(pool.map(replay,selected))
    print(json.dumps(dict(first_high=a.first_high,high=a.high,cap=a.cap,clocks=sorted(clocks),
                          mask_sha256=hashlib.sha256(mask).hexdigest(),roots=accepted),
                     separators=(",",":"),sort_keys=True))


if __name__=="__main__":
    main()
