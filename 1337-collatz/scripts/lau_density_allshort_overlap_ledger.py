#!/usr/bin/env python3
"""Read the directed top-factor ledger without changing the seed search."""
import json
import sys

import lau_density_fixed_suffix_exact_ridge569985 as ridge

source = ridge.source
point = "        k,J,p,low_excess,raw=chosen\n"
assert source.count(point)==1
ledger = """
        from bisect import bisect_left
        xl,xh=d+5,d+k
        source_cuts={xl,xh}
        for xs,_ in envs:
            for z in xs:
                if xl<z<xh: source_cuts.add(z)
                if xl<z+1<xh: source_cuts.add(z+1)
        for D in grid:
            z=d+k-J+D+1
            if xl<z<xh: source_cuts.add(z)
            if xl<z+1<xh: source_cuts.add(z+1)

        def assigned(x):
            ix=bisect_left(grid,J-d-k+x)
            assert 0<=ix<len(grid)
            _,at=envs[ix]
            return at(x+1)-at(x)

        bands=[]
        scale=2**96
        lo,hi,ns=0,0,0
        edges=sorted(source_cuts)
        for u,v in zip(edges,edges[1:]):
            c=assigned(u)+assigned(u-1)
            assert c==assigned(v-1)+assigned(v-2)
            a0,b0=divmod(c,unit)
            cap=unit+3**a0*(unit+2*b0)
            inv=(scale*unit)//cap
            lo+=(v-u)*inv
            hi+=(v-u)*(inv+1)
            ns+=v-u
            bands.append((u,v,cap))
        assert ns==k-5
        import hashlib
        witness.update(relative_ledger=dict(pairs=ns,bands=len(bands),dyadic_bits=96,
                                           reciprocal_sum_lo=str(lo),reciprocal_sum_hi=str(hi),
                                           ledger_sha256=hashlib.sha256(repr(bands).encode()).hexdigest()))
"""
source=source.replace(point,point+ledger)

scope = dict(ridge.scope)
exec(compile(source, "<all-short directed overlap ledger>", "exec"), scope)

if __name__ == "__main__":
    print(json.dumps(scope["certificate"](int(sys.argv[1]), True, True, 2**36, 9), indent=2))
