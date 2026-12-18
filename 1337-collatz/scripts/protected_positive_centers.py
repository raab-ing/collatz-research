#!/usr/bin/env python3
"""Find matched smaller sources for centers 1, 3, 7 on the dyadic frontier."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json

from shallow_nonzero_centers import prefix, scan

def main():
    active = json.loads(Path("results/weight-twelve-shallow-ternary-excess7.json").read_text())["roots"]
    F = 1 << 71
    layers = []
    for a in range(13,22):
        layer = dict(clock=a, direct=0, dyadic=0, centers={})
        live = []
        counters = {c: Counter() for c in (1,3,7)}
        negatives = {c: [] for c in counters}
        upper = Fraction(0)
        for v in active:
            for u in (v, v+(1<<(a-1))):
                q,B,_ = prefix(u,a)
                A,D = 3**q,1<<a
                if A < D:
                    if (D-A)*F <= B:
                        raise ValueError(("no uniform direct bound",u,a))
                    layer["direct"] += 1
                    continue
                zero,neg = scan(0,a,q,B)
                if zero is not None and zero[0] == 0:
                    if Fraction(F,D) <= Fraction(B,A):
                        raise ValueError(("no uniform dyadic bound",u,a))
                    layer["dyadic"] += 1
                    continue
                if neg or zero is not None:
                    raise ValueError(("unexpected zero-center survivor",u,a))
                live.append(u)
                upper = max(upper,Fraction(B,A))
                for c in counters:
                    winner,neg = scan(c,a,q,B)
                    if winner is not None:
                        counters[c][winner[0]] += 1
                    if neg:
                        negatives[c].append(u)
        layer["retained"] = len(live)
        layer["max_offset_ratio"] = str(upper)
        layer["centers"] = {str(c): dict(witness_excess=dict(counters[c]),negative=sorted(negatives[c])) for c in counters}
        layers.append(layer)
        active = live
        # Scan memoization shares work across equal parity words only within this layer.
        scan.cache_clear()
        prefix.cache_clear()
    print(json.dumps(dict(floor=F,layers=layers),sort_keys=True))

if __name__ == "__main__":
    main()
