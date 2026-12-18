#!/usr/bin/env python3
"""Refine the twelve weight-eleven least-counterexample parents at depth 18."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import repeat

FLOOR = 1 << 71
PARENTS = (27,31,47,71,91,103,167,327,1051,1095,2075,2119)
P3 = [3**q for q in range(95)]

def step(n):
    return (3*n+1)//2 if n&1 else n//2

def inverse(v, n, a, q):
    # Every slope-safe path with r <= q has b <= a.
    todo = [(v,0,0)]
    while todo:
        w,b,r = todo.pop()
        if w<n and (1<<b)*P3[q-r] <= 1<<a:
            return True
        k=min(a-b,q-r)
        # The best possible remaining suffix uses only odd inverses.
        if (1<<(b+k))*P3[q-r-k] > (1<<a) or ((w+1)<<k) > n*P3[k]:
            continue
        # A rejected even-only continuation can never become acceptable.
        if r<q and w%3:
            first_even_count=0 if w%3==2 else 1
            for e in range(first_even_count,a-b,2):
                todo.append((((w<<(e+1))-1)//3,b+e+1,r+1))
    return False

def classify(y, cap, certified_parent=0):
    n = FLOOR + ((y-FLOOR) % (1 << cap))
    x,q = n,0
    for a in range(1,cap+1):
        q += x&1
        x = step(x)
        if a<=certified_parent:
            continue
        if x<n and P3[q] < 1<<a:
            return ("descent",a)
        if inverse(x,n,a,q):
            return ("merger",a)
    return ("none",0)

def refine(children, cap, jobs=1):
    def pack(results):
        res={}
        for r, ys in children.items():
            row=dict(descent=0,merger=0,none=[],depth={},weight_exclusions=[])
            for y in ys:
                k,a=next(results)
                if k=="none":
                    row[k].append(y)
                    if y.bit_count()>=11: row["weight_exclusions"].append(y)
                else:
                    row[k]+=1
                    row["depth"][a]=row["depth"].get(a,0)+1
            res[r]=row
        return res
    items=(y for ys in children.values() for y in ys)
    if jobs==1:
        return pack(classify(y,cap) for y in items)
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        return pack(pool.map(classify,items,repeat(cap),chunksize=3))


ap=argparse.ArgumentParser(description=__doc__)
sel=ap.add_mutually_exclusive_group()
sel.add_argument("--depth22",action="store_true")
sel.add_argument("--weight12-low",action="store_true")
sel.add_argument("--weight12-depth22",action="store_true")
sel.add_argument("--weight12-depth26",action="store_true")
sel.add_argument("--weight12-depth30",action="store_true")
sel.add_argument("--weight12-depth34",action="store_true")
sel.add_argument("--weight12-depth38",action="store_true")
sel.add_argument("--weight12-depth42",action="store_true")
sel.add_argument("--weight12-depth46",action="store_true")
sel.add_argument("--weight12-depth50",action="store_true")
sel.add_argument("--weight12-depth54",action="store_true")
sel.add_argument("--weight12-depth58",action="store_true")
sel.add_argument("--weight12-depth62",action="store_true")
sel.add_argument("--weight11-seven-depth26",action="store_true")
sel.add_argument("--weight11-two-depth30",action="store_true")
sel.add_argument("--weight11-two-depth34",action="store_true")
sel.add_argument("--weight11-two-depth38",action="store_true")
sel.add_argument("--weight11-two-depth42",action="store_true")
sel.add_argument("--weight11-first-high-at42",action="store_true")
ap.add_argument("--depth42-mask",default="results/weight-twelve-depth42.json")
ap.add_argument("--depth46-mask",default="results/weight-twelve-depth46.json")
ap.add_argument("--depth50-mask",default="results/weight-twelve-depth50.json")
ap.add_argument("--depth50-exclude",default="results/weight-twelve-depth50-six-clock51.json")
ap.add_argument("--jobs",type=int,default=1)
ap.add_argument("--depth54-mask",default="results/weight-twelve-depth54.json")
ap.add_argument("--depth58-exclude",action="append")
args=ap.parse_args()
if args.weight12_depth62:
    root = "results/weight-twelve-"
    with open(root+"depth58.json") as f:
        parents={int(r):row for r,row in json.load(f).items()}
    closed={}
    for h,tags in ((50,("70-73",)),(54,("56-59","61-65"))):
        closed[h]=set()
        for tag in tags:
            with open(root+f"depth{h}-six-clock{tag}.json") as f:
                closed[h].update(row[0] for row in json.load(f)["roots"])
    children={r:[y for u in parents[r]["none"]
                 if u.bit_count()<=6 and all(u%(1<<h) not in rs for h,rs in closed.items())
                 for y in range(u,1<<62,1<<58)] for r in sorted(parents)}
    print(json.dumps(refine(children,62,args.jobs),sort_keys=True))
    raise SystemExit
if args.weight12_depth58:
    with open(args.depth54_mask) as f:
        parents={int(r):row for r,row in json.load(f).items()}
    exclude=args.depth58_exclude or [
        f"results/weight-twelve-depth50-six-clock{clock}.json"
        for clock in ("51","53-56","58-59","61-64","65-69")
    ]
    closed=set()
    for name in exclude:
        with open(name) as f:
            closed.update(row[0] for row in json.load(f)["roots"])
    children={r:[y for lower in parents[r]["none"]
                 if lower.bit_count()<=6 and lower%(1<<50) not in closed
                 for y in range(lower,1<<58,1<<54)] for r in sorted(parents)}
    print(json.dumps(refine(children,58,args.jobs),sort_keys=True))
    raise SystemExit
if args.weight12_depth54:
    with open(args.depth50_mask) as f:
        parents={int(r):row for r,row in json.load(f).items()}
    with open(args.depth50_exclude) as f:
        excluded={row[0] for row in json.load(f)["roots"]}
    children={r:[y for lower in parents[r]["none"] if lower.bit_count()<=6 and lower not in excluded
                 for y in range(lower,1<<54,1<<50)] for r in sorted(parents)}
    print(json.dumps(refine(children,54,args.jobs),sort_keys=True))
    raise SystemExit
if args.weight12_depth50:
    with open(args.depth46_mask) as f:
        parents={int(r):row for r,row in json.load(f).items()}
    children={r:[y for lower in parents[r]["none"] if lower.bit_count()<=6
                 for y in range(lower,1<<50,1<<46)] for r in sorted(parents)}
    print(json.dumps(refine(children,50),sort_keys=True))
    raise SystemExit
if args.weight12_depth46:
    with open(args.depth42_mask) as f:
        parents={int(r):row for r,row in json.load(f).items()}
    children={r:[y for lower in parents[r]["none"] if lower.bit_count()<=6
                 for y in range(lower,1<<46,1<<42)] for r in sorted(parents)}
    print(json.dumps(refine(children,46),sort_keys=True))
    raise SystemExit
if args.weight12_low:
    rows={str(w): {"none":[r for r in range(1,4096,2)
                         if r.bit_count()==w and classify(r,12)[0]=="none"]}
          for w in range(1,7)}
    print(json.dumps(rows,sort_keys=True))
    raise SystemExit
if args.weight11_first_high_at42:
    for r,limit in ((27,59),(71,51)):
        for p in range(42,limit):
            mode,clock=classify(r+(1<<p),p+1)
            print(r,p,mode,clock)
    raise SystemExit
if args.weight11_two_depth42:
    print(json.dumps(refine({r:range(r,1<<42,1<<38) for r in (27,71)},42),sort_keys=True))
    raise SystemExit
if args.weight11_two_depth38:
    print(json.dumps(refine({r:range(r,1<<38,1<<34) for r in (27,71)},38),sort_keys=True))
    raise SystemExit
if args.weight11_two_depth34:
    print(json.dumps(refine({r:range(r,1<<34,1<<30) for r in (27,71)},34),sort_keys=True))
    raise SystemExit
if args.weight11_two_depth30:
    print(json.dumps(refine({r:range(r,1<<30,1<<26) for r in (27,71)},30),sort_keys=True))
    raise SystemExit
if args.weight11_seven_depth26:
    print(json.dumps(refine({r:range(r,1<<26,1<<22) for r in (27,71)},26),sort_keys=True))
    raise SystemExit
d18=refine({r:range(r,1<<18,4096) for r in PARENTS},18)
if args.weight12_depth22 or args.weight12_depth26 or args.weight12_depth30 or args.weight12_depth34 or args.weight12_depth38 or args.weight12_depth42:
    limit=(42 if args.weight12_depth42 else
          (38 if args.weight12_depth38 else (34 if args.weight12_depth34 else
          (30 if args.weight12_depth30 else (26 if args.weight12_depth26 else 22)))))
    rows=d18
    for depth in range(22,limit+1,4):
        children={r:[y for lower in rows[r]["none"] if lower.bit_count()<=6
                     for y in range(lower,1<<depth,1<<(depth-4))] for r in PARENTS}
        rows=refine(children,depth)
    print(json.dumps(rows,sort_keys=True))
elif args.depth22:
    children={r:[y for lower in d18[r]["none"]
                 for y in range(lower,1<<22,1<<18)] for r in (27,71)}
    print(json.dumps(refine(children,22),sort_keys=True))
else:
    print(json.dumps(d18,sort_keys=True))
