#!/usr/bin/env python3
"""Emit the depth-58 retained mask from a separate exact GMP evaluator."""
import argparse,json
from collections import defaultdict
from pathlib import Path
from subprocess import check_output
from concurrent.futures import ThreadPoolExecutor


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--worker",required=True)
    p.add_argument("--jobs",type=int,default=1)
    a=p.parse_args()
    D=json.loads(Path("results/weight-twelve-depth54.json").read_text())
    path="results/weight-twelve-depth50-six-clock"
    closed={r[0] for tag in ("51","53-56","58-59","61-64","65-69")
            for r in json.loads(Path(path+tag+".json").read_text())["roots"]}
    items=[(int(k),u+(j<<54)) for k,row in sorted(D.items(),key=lambda p:int(p[0]))
           for u in row["none"] if u.bit_count()<=6 and u%(1<<50) not in closed
           for j in range(16)]
    rows={int(k):dict(descent=0,merger=0,none=[],depth=defaultdict(int),weight_exclusions=[]) for k in D}
    def run_chunk(chunk):
        data="".join(f"{u}\n" for _,u in chunk)
        out=check_output([a.worker,"58"],input=data,text=True).splitlines()
        if len(out)!=len(chunk):
            raise ValueError("wrong number of classifier rows")
        return list(zip(chunk,out))
    with ThreadPoolExecutor(max_workers=a.jobs) as pool:
        chunks=(items[i:i+12] for i in range(0,len(items),12))
        for group in pool.map(run_chunk,chunks):
            for (k,u),line in group:
                status,clock=line.split()
                row=rows[k]
                if status=="none":
                    row["none"].append(u)
                    if u.bit_count()>=11:row["weight_exclusions"].append(u)
                else:
                    row[status]+=1
                    row["depth"][int(clock)]+=1
    print(json.dumps(rows,sort_keys=True))


if __name__=="__main__":
    main()
