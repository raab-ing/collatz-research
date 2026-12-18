#!/usr/bin/env python3
"""Resume five-high sparse-tail replays at first-bit granularity."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
from subprocess import check_output

from weight_twelve_hybrid_root_replay import orbit, stopping_time


def digest(paths):
    identity = hashlib.sha256()
    for path in paths:
        raw = Path(path).read_bytes()
        identity.update(len(raw).to_bytes(8, "big"))
        identity.update(raw)
    return identity.hexdigest()


def write(path, value):
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(value, sort_keys=True) + "\n")
    temporary.replace(path)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("mask", "cuts", "out", "children"):
        p.add_argument("--" + name, required=True)
    p.add_argument("--worker", action="append", required=True)
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--root", type=int, action="append")
    p.add_argument("--max-root-clock", type=int)
    p.add_argument("--summary", action="store_true")
    a = p.parse_args()
    if len(a.worker) != 2:
        p.error("provide two exact evaluators")
    sources = Path(__file__).parent
    existing_version = digest((a.mask, a.cuts, *a.worker, sources/"weight_twelve_hybrid_root_replay.py",
                               sources/"weight_twelve_hybrid_shards.py"))
    child_version = digest((a.mask, a.cuts, *a.worker, sources/"weight_twelve_hybrid_root_replay.py", __file__))
    mask = json.loads(Path(a.mask).read_text())
    cut = json.loads(Path(a.cuts).read_text())
    first, cap = cut["first"], cut["cap"]
    rows = cut["rows"]
    roots = sorted(u for row in mask.values() for u in row["none"] if u.bit_count() == 7)
    if roots != [r[0] for r in rows] or len(roots) != len(set(roots)):
        raise ValueError("root-mask mismatch")
    if a.root and (set(a.root) - set(roots)):
        raise ValueError("requested root is not in this cohort")
    dest, children = map(Path, (a.out, a.children))
    dest.mkdir(parents=True, exist_ok=True)
    children.mkdir(parents=True, exist_ok=True)

    def run(t):
        u, bit = t
        child = u + (1 << bit)
        f = children / f"{u}-{bit}.json"
        if f.exists():
            ver, uu, bb, values = json.loads(f.read_text())
            if (ver, uu, bb) == (child_version, u, bit):
                return values
        vals = [check_output([w, str(child), "4", str(cap), str(bit+1)]) for w in a.worker]
        if vals[0] != vals[1]:
            raise ValueError(("evaluators disagree", t, vals))
        v, *values = map(int, vals[0].split())
        if v != child:
            raise ValueError(("worker echoed a different start", t))
        write(f, [child_version, u, bit, values])
        return values

    accepted = []
    with ThreadPoolExecutor(max_workers=a.jobs) as pool:
        for u, j, cutoffs, ws in rows:
            if (a.root and u not in a.root) or (a.max_root_clock is not None and j>a.max_root_clock):
                continue
            f = dest / f"{u}.json"
            if f.exists():
                ver, key, value = json.loads(f.read_text())
                if (ver, key, value.get("roots")) == (existing_version, u, 1):
                    accepted.append((u, value))
                    continue
            if not (1 < u < 1 << first and u & 1 and j == stopping_time(u, cap)):
                raise ValueError(("incorrect root clock", u))
            stop = cutoffs[-1]
            original = max(first, j) - first
            removed = max(first, j) - stop
            if not 0 <= removed <= original:
                raise ValueError(("invalid cutoff", u))
            if removed:
                a0, b, r, q, m, x = ws[-1]
                if not (0<m<u and 0<a0<=stop and 0<b and 0<r<=q
                        and (1<<b)*3**(q-r)<=1<<a0
                        and orbit(u,a0)==(x,q) and orbit(m,b)==(x,r)):
                    raise ValueError(("invalid transported merger", u))
            counts = [0, 0, 0]
            bound = literal = 0
            witness = None
            for nodes, leaves, skips, cb, cl, cw in pool.map(run, ((u,k) for k in range(first,stop))):
                for i, x in enumerate((nodes, leaves, skips)):
                    counts[i] += x
                bound = max(bound, cb)
                if cl and (cl>literal or (cl==literal and cw<witness)):
                    literal, witness = cl, cw
            value = dict(roots=1, cap=cap, floor=1<<71, high=5, first=first,
                         original_slots=original, merger_slots=removed, merger_roots=int(removed>0),
                         visited_slots=stop-first, descendant_prefixes=counts[0],
                         literal_completions=counts[1], below_floor=counts[2],
                         descendant_clock_bound=bound, literal_max=literal, literal_witness=witness)
            write(f, [existing_version, u, value])
            accepted.append((u, value))
            if not a.summary:
                print(u, flush=True)
    if a.summary:
        if not accepted:
            raise ValueError("empty cohort")
        metrics = ("roots", "original_slots", "visited_slots", "merger_slots", "merger_roots",
                   "descendant_prefixes", "literal_completions", "below_floor")
        sums = {field: sum(v[field] for _, v in accepted) for field in metrics}
        bmax = max(v["descendant_clock_bound"] for _, v in accepted)
        jmax = max(v["literal_max"] for _, v in accepted)
        w = min((v["literal_witness"] for _, v in accepted if jmax and v["literal_max"]==jmax),
                default=None)
        print(json.dumps(dict(sums, cap=cap, first=first, high=5, floor=1<<71,
                              max_root_clock=a.max_root_clock,
                              proofs=[u for u, _ in accepted], descendant_clock_bound=bmax,
                              literal_max=jmax, literal_witness=w), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
