#!/usr/bin/env python3
"""Replay each sparse-tail root independently, keeping verified receipts."""
import argparse
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mask",required=True)
    p.add_argument("--cuts",required=True)
    p.add_argument("--worker",action="append",required=True)
    p.add_argument("--out",required=True)
    p.add_argument("--high",type=int,default=5)
    p.add_argument("--jobs",type=int,default=1)
    a=p.parse_args()
    if len(a.worker)!=2:
        raise ValueError("provide two evaluators")
    D=json.loads(Path(a.mask).read_text())
    cut=json.loads(Path(a.cuts).read_text())
    rows=cut["rows"]
    expected=sorted(u for row in D.values() for u in row["none"] if u.bit_count()==12-a.high)
    if expected != [u for u,*_ in rows] or sorted(set(expected))!=expected:
        raise ValueError("root-mask mismatch")
    out=Path(a.out)
    out.mkdir(parents=True,exist_ok=True)
    source=Path(__file__).with_name("weight_twelve_hybrid_root_replay.py")
    identity=hashlib.sha256()
    for name in (a.mask,a.cuts,*a.worker,source,__file__):
        raw=Path(name).read_bytes()
        identity.update(len(raw).to_bytes(8,"big"))
        identity.update(raw)
    version=identity.hexdigest()

    def run(row):
        u=row[0]
        dest=out/f"{u}.json"
        if dest.is_file():
            previous=json.loads(dest.read_text())
            if previous[0]==version and previous[1]==u and previous[2]["roots"]==1:
                return previous[2]
        with TemporaryDirectory() as directory:
            mask,cuts=[Path(directory)/n for n in ("mask.json","cuts.json")]
            mask.write_text(json.dumps({"shard":{"none":[u]}}))
            cuts.write_text(json.dumps(dict(cut,rows=[row])))
            raw=[check_output(["python3",str(source),"--mask",str(mask),"--cuts",str(cuts),
                               "--worker",w,"--high",str(a.high)]) for w in a.worker]
            if raw[0]!=raw[1]:
                raise ValueError(f"evaluators disagree at root {u}")
        result=json.loads(raw[0])
        tmp=dest.with_suffix(".pending")
        tmp.write_text(json.dumps([version,u,result],sort_keys=True)+"\n")
        tmp.replace(dest)
        return result

    with ThreadPoolExecutor(max_workers=a.jobs) as pool:
        results=list(pool.map(run,rows))
    sums=("roots","original_slots","visited_slots","merger_slots","merger_roots",
          "descendant_prefixes","literal_completions","below_floor")
    totals={key:sum(row[key] for row in results) for key in sums}
    j=max(row["literal_max"] for row in results)
    witness=min((row["literal_witness"] for row in results if row["literal_max"]==j and j),
                default=None)
    print(json.dumps(dict(totals,first=cut["first"],cap=cut["cap"],floor=1<<71,high=a.high,
        descendant_clock_bound=max(row["descendant_clock_bound"] for row in results),
        literal_max=j,literal_witness=witness),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
