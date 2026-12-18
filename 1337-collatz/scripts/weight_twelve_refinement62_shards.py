#!/usr/bin/env python3
"""Match Python and GMP classifications, persisting each completed parent."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
from subprocess import check_output

D = Path("results")
def load(tag):
    return json.loads((D / ("weight-twelve-"+tag+".json")).read_text())

# Reuse the Python classifier, not the CLI. The independent executable below
# implements the same integer predicates in GMP without using Python results.
src = Path(__file__).with_name("weight_eleven_refinement.py")
prefix, marker, _ = src.read_text().partition("\nap=argparse.ArgumentParser")
if not marker:
    raise RuntimeError("cannot locate Python classifier")
exec(compile(prefix, str(src), "exec"))

def run(task):
    k,u,depth,worker,cache,version,skip74=task
    path=Path(cache)/f"{u}.json"
    if path.is_file():
        v,key,results=json.loads(path.read_text())
        if v==version and key==u and len(results)==16:
            return k,u,results
    ys=[u+(i<<(depth-4)) for i in range(16)]
    args="".join(f"{y}\n" for y in ys)
    command=[worker,str(depth)]
    if skip74:
        command.append(f"--certified-parent{depth-4}")
    raw=check_output(command,input=args,text=True).splitlines()
    c=[classify(y,depth,depth-4 if skip74 else 0) for y in ys]
    if raw!=[f"{x} {j}" for x,j in c]:
        raise ValueError(f"refinement mismatch at parent {u}")
    tmp=path.with_suffix(".pending")
    tmp.write_text(json.dumps([version,u,c]))
    tmp.replace(path)
    return k,u,c

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--worker",required=True)
    p.add_argument("--cache",required=True)
    p.add_argument("--jobs",type=int,default=3)
    p.add_argument("--depth",type=int,choices=(62,66,70,74,78,82,86,90,94),default=62)
    p.add_argument("--skip-certified-parent",action="store_true")
    p.add_argument("--exclude-parent",action="append",default=[])
    a=p.parse_args()
    if a.skip_certified_parent and a.depth not in (78,82,86,90,94):
        p.error("only depths 78, 82, 86, 90 and 94 have a certified skipped parent in this driver")
    Path(a.cache).mkdir(parents=True,exist_ok=True)
    h=hashlib.sha256(Path(a.worker).read_bytes()+prefix.encode()+Path(__file__).read_bytes())
    if a.depth==62:
        if a.exclude_parent:
            p.error("depth 62 uses the fixed depth-58 parent list")
        files=("depth58","depth50-six-clock70-73","depth54-six-clock56-59","depth54-six-clock61-65")
        mask,old,direct,more=map(load,files)
        c50={r[0] for r in old["roots"]}
        c54={r[0] for d in (direct,more) for r in d["roots"]}
        def keep(u):
            return u%(1<<50) not in c50 and u%(1<<54) not in c54
    elif a.depth==66:
        if not a.exclude_parent:
            p.error("give the pinned depth-62 exclusion receipts")
        files=("depth62",*a.exclude_parent)
        mask=load(files[0])
        closed=set()
        parents={u for row in mask.values() for u in row["none"] if u.bit_count()==6}
        for tag in a.exclude_parent:
            rec=load(tag)
            if rec["first_high"]!=62 or rec["high"]!=6:
                raise ValueError("wrong depth or weight in parent exclusions")
            for row in rec["roots"]:
                u=row[0]
                if u not in parents or u in closed:
                    raise ValueError("overlapping or unknown depth-62 exclusion")
                closed.add(u)
        def keep(u):
            return u not in closed
    else:
        if a.exclude_parent:
            p.error("the seven-high refinement layers use the weight-five parents from their pinned masks")
        files=({70:"depth66",74:"depth70-seven-high",78:"depth74-seven-high",82:"depth78-seven-high",86:"depth82-seven-high",90:"depth86-seven-high",94:"depth90-seven-high"}[a.depth],)
        mask=load(files[0])
        def keep(u):
            return u.bit_count()==5
    for f in files:
        h.update((D / ("weight-twelve-"+f+".json")).read_bytes())
    h.update(bytes([a.skip_certified_parent]))
    version=h.hexdigest()
    rows={int(k):dict(descent=0,merger=0,none=[],depth={},weight_exclusions=[]) for k in mask}
    todo=[(int(k),u,a.depth,a.worker,a.cache,version,a.skip_certified_parent) for k,row in sorted(mask.items(),key=lambda r:int(r[0]))
          for u in (sorted(row["none"]) if a.depth>=90 else row["none"]) if u.bit_count()<=6 and keep(u)]
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        for k,u,group in pool.map(run,todo):
            rec=rows[k]
            for i,(status,j) in enumerate(group):
                if status=="none":
                    y=u+(i<<(a.depth-4))
                    rec["none"].append(y)
                    if y.bit_count()>=11:rec["weight_exclusions"].append(y)
                else:
                    rec[status]+=1
                    rec["depth"][j]=rec["depth"].get(j,0)+1
    print(json.dumps(rows,sort_keys=True))

if __name__=="__main__":
    main()
