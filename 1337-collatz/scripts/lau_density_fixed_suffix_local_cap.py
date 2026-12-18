#!/usr/bin/env python3
"""Exact overlap debit with the monotone top cap from the pinned §237 seed."""
from fractions import Fraction as F
import json


def certificate():
    k, ell = 450265448846, 1235025936
    m = k-5
    unit = 2**80
    last = 3521891623023781281059871
    assert 0 < last < 3*unit
    # U/M < 9/2^31 and (U+1)/M <= 9/2^31.
    old_shift, new_shift = F(3,2**39), F(9,2**31)
    assert old_shift<new_shift<F(1,16)
    debit = (1+3**6)*m*new_shift**2/2
    assert debit<F(289,100000)
    assert F(309,100000)-F(289,100000)==F(1,5000)
    # Use M > 2^145 without materializing M=2*3^ell.
    assert ell>145
    gap = 2301*m-1884*2**39
    assert gap>0 and gap*2**145>2*m*2**39
    assert F(49,50000)<F(1,2)
    assert (1-F(49,50000))*2**145>7
    assert 322*32768<2**24
    return dict(k=k,ell=ell,pairs=m,top_cap=f"{last}/{unit}",
                cap_gap=3*unit-last,new_shift_fraction=str(new_shift),
                union_debit_upper=str(debit),union_debit_threshold="289/100000",
                retained_relative="1/5000",height_shift_gap=gap,
                effective_exponent_saving_in_units_M=3767)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
