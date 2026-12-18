#!/usr/bin/env python3
"""Replay the strict suffix with a directed histogram of its pair debits."""
from inspect import getsource
import json
import sys

import lau_density_fclosing_centered_fixed_suffix as legacy
import lau_density_fclosing_centered_positive_suffix as strict


HISTOGRAM = '''        # Projected saving for each still-random internal factor.
        intervals=[]
        edges={2,k-3}
        for gi,D in enumerate(grid):
            lo=max(1,J-D+1)
            hi=J-grid[gi-1] if gi else k-1
            if lo>hi: continue
            xs,at=envs[gi]
            intervals.append((lo,hi,at))
            jumps=[lo,hi+1]+[d+k+2-x for x in xs]
            edges.update(u for z in jumps for u in (z,z-1) if 2<u<k-3)
        def loss(i):
            t=d+k+1-i
            for lo,hi,at in intervals:
                if lo<=i<=hi:
                    return at(t+1)-at(t)
            return 0
        from collections import Counter
        bins=Counter()
        es=sorted(edges)
        assigned=0
        for i,j in zip(es,es[1:]):
            z=loss(i)+loss(i+1)
            assert 0<=z<=2*last_top_debit and z==loss(j-1)+loss(j)
            bins[(64*z+unit-1)//unit]+=j-i
            assigned+=(j-i)*z
        assert sum(bins.values())==k-5 and assigned<=2*p
        assert assigned == 2*(p-loss(1)-loss(k-2)-loss(k-1))-loss(2)-loss(k-3)
        witness.update(pair_debit_bins=sorted(bins.items()),pair_debit_total=str(Fraction(assigned,unit)))
        return k,G_corrected,S'''


def run(width):
    # Preserve the strict witness selection; only add output after selecting it.
    source = getsource(strict.run)
    entry = '    name = "<positive centered suffix>"'
    assert source.count(entry) == 1
    source = source.replace(entry, '''    marker = '    ("return k,G,S", "return k,G_corrected,S"),'
    assert src.count(marker) == 1
    replacement = '    ("        return k,G,S", ' + repr(HISTOGRAM) + '),'
    src = src.replace(marker, replacement)
''' + entry)
    scope = dict(vars(strict), HISTOGRAM=HISTOGRAM)
    exec(compile(source, "<pair debit replay>", "exec"), scope)
    return scope["run"](width)


if __name__ == "__main__":
    print(json.dumps(run(int(sys.argv[1])),indent=2))
