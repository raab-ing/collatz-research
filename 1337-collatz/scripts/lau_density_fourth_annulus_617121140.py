#!/usr/bin/env python3
"""Reprice the pinned indexed census with four disjoint annuli."""
from fractions import Fraction as F
from pathlib import Path
import json


def replay():
    p=Path(__file__).resolve().parents[1]/"results/lau-density-exact-overlap-budget-617121140.json"
    j=json.loads(p.read_text())
    assert (j["h"],j["B"],j["pairs"])==(74174147321603,6809602137603723032396,159119933115)
    ann=sum(F(1,32**i) for i in range(4))
    assert ann/F(1057,1024)==F(33825,33824)
    mul=85*ann*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    rows=[]
    for w, _, sf, old in j["rows"]:
        if sf is None:
            continue
        value=F(sf)*mul*10**9
        b=int(value)
        assert value>b>old and 21*b<2*10**9
        rows.append([w,old,b])
    assert rows[0][0] is None
    u=rows[0][2]*(1+F(2661362,10**9))
    uniform=int(u)
    assert u>uniform>41592066 and 21*uniform<2*10**9
    return dict(annular_ratio=str(ann/F(1057,1024)),rows=rows,uniform=uniform)


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
