#!/usr/bin/env python3
"""Replay the assigned projection losses on adjacent interior pairs."""
from bisect import bisect_left
from fractions import Fraction
import json
import lau_density_wide_ridge_569985_f267292 as ridge

PAIR_LEDGER = """
        # The chosen pair i,i+1 has table arguments x,x-1.
        J=log["projection"]
        Hk=d+k
        pair_lo,pair_stop=d+4,Hk
        eligible_breaks={Hk-J+D+1 for D in grid}
        all_breaks=cuts|eligible_breaks
        pair_breaks=sorted({pair_lo,pair_stop}|
                           {x+off for x in all_breaks for off in (0,1)
                            if pair_lo<x+off<pair_stop})
        def assigned(x):
            index=bisect_left(grid,J-Hk+x)
            assert index<len(grid)
            return lookup(*envs[index],x)
        total,pairs,max_loss=0,0,0
        for a,b in zip(pair_breaks,pair_breaks[1:]):
            c=assigned(a)+assigned(a-1)
            assert c==assigned(b-1)+assigned(b-2)
            assert 0<=c<=18*unit
            m,rem=divmod(c,unit)
            total+=(b-a)*(unit+3**m*(unit+2*rem))
            pairs+=b-a
            max_loss=max(max_loss,c)
        assert pairs==k-4
        log.update(pair_count=pairs,pair_debit_denominator=unit,
                   pair_debit_sum_numerator=total,
                   pair_max_assigned_loss_numerator=max_loss)
"""

def run():
    saved=ridge.edit
    def edit(src):
        src=saved(src)
        anchor="        k,credit,base_value,log=min(hits,key=lambda t:(t[0],-t[1]))\n"
        assert src.count(anchor)==1
        src=src.replace(anchor,anchor+PAIR_LEDGER)
        # The outer certificate already imports bisect_right.
        src="from bisect import bisect_left\n"+src
        return src
    # The edited source defines the function after the prepended import.
    ridge.edit=edit
    try:
        return ridge.run(1235024000)
    finally:
        ridge.edit=saved

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
