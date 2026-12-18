#!/usr/bin/env python3
"""Replay the unfiltered reserve trade on the exact-price 617121041 row."""
import json
from fractions import Fraction as F
from pathlib import Path

root=Path(__file__).resolve().parents[1]/"results"
row=json.loads((root/"lau-density-exact-pair-price-617121041.json").read_text())
k,H0,B=(row[j] for j in ("k","H","B"))
assert (k,H0,B)==(159287782976,4120757257056001802853198585982693,
                  7515526312005329209473844226688683854347)
r0=F(3**67,4900000000*2**74)
delta=F(75502694538608716809,2**80)
assert 1<r0<F(100164,100000)
assert delta*F(11,10)<F(7,100000)
assert F(100164,99993)<F(580,579)
charge=(F(1,2**30)+F(1,2**62))*2**48/580
assert charge<452
H=H0+(H0//2**31)
assert H<2**128
F0=F(6805907,5000)
beta0=F(36350271,10**9)
assert 60*F(3,2)*F(17666,10000)>158+F(1,2**14)
assert 158*beta0/F0>F(1,256) and 256*beta0<16
g=F(2*(H-H0)*B,2**232)
assert (g-F(1,250000))*2**240>4*(k-5)+4
assert row["width"]==617120977>240
print(json.dumps(dict(H=H,reserve=60,seed_factor=158,annular_beta="1/256",
                      log2_gain_over_M_gt="1/250000"),indent=2))
