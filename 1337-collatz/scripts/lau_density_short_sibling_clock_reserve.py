#!/usr/bin/env python3
"""Exact sibling residue, time-budget and coefficient arithmetic."""
import json
from fractions import Fraction as F
from pathlib import Path

RECEIPT="lau-density-fclosing-adaptive-halfsteps-617121300.json"


def certificate():
    here=Path(__file__).resolve().parent
    receipt=here.parent / "results" / RECEIPT
    if not receipt.is_file():
        receipt=here / RECEIPT
    old=json.loads(receipt.read_text())
    raw=old["propagation"]
    assert int(raw["D0"])==200929600000 and int(raw["delta_1"])==24778638272
    assert int(raw["d0"])==225708238272
    raw_acc,raw_ord=map(F,(raw["fix_4_5_C_acc_ub"],raw["fix_4_5_C_ord_ub"]))
    assert raw_acc<F(16981,100) and raw_ord<F(43895,100)
    eps=F(1,10**12)
    assert F(raw["prop_7_1_linear_excess_ub"])<eps
    ell0=F(31,108)
    assert ell0>F(1,4)
    u0=2**28
    assert 2**145-2**71>2**29+17
    assert 4*int(raw["D0"])+4>14
    gaps=[]
    for s,raw_coeff,new_coeff,lin,steps in (
        (1,F(16981,100),170,F(34881,10000),1),
        (3,F(43895,100),439,F(1046,100),15),
    ):
        slack=(new_coeff-raw_coeff)*2**14-(4*s+raw_coeff+steps)
        linear=(lin-s/ell0-eps)*u0-(4*s+eps+steps)
        assert slack>0 and linear>0
        gaps.append(dict(linear_excess_lower=str(linear),sublinear_excess_lower=str(slack)))

    assert F(85,2)>F(4,3)**2 and F(85,2)**3>F(4,3)**25
    assert F(2**23,9)<2**20 and 1+F(16,3)<7<8
    rows={}
    for r in (1,2,4,5,7,8):
        eligible=[e for e in range(1,15) if pow(2,e,9)*r%9 in (4,7)]
        keep=sum(F(9,4**e) for e in eligible[1:])
        rows[str(r)]=dict(exponents=eligible,after_possible_deletion=str(keep))
    g=min(F(row["after_possible_deletion"]) for row in rows.values())
    assert g==F(37017,2**24)
    base=F(168540,10**7)
    uniform=F(168911,10**7)
    assert F(168352,10**7)<uniform<(1+g)*base
    return dict(rows=rows,minimum_log_source_ratio=u0,clock_slack=gaps,
                uniform_sibling_gain=str(g),base_annular_coefficient=str(base),
                uniform_augmented_coefficient=str(uniform),
                short_witness_height_lt_multiple_of_t=2**20)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
