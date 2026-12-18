#!/usr/bin/env python3
"""Exact residue and floor guards for the protected short-sibling splice."""
import json
from fractions import Fraction as F


def certificate():
    rows={}
    for r in (1,2,4,5,7,8):
        eligible=[e for e in range(3,15) if pow(2,e,9)*r%9 in (4,7)]
        assert len(eligible)==4
        keep=sum(F(9,4**e) for e in eligible[1:])
        full=sum(F(9,4**e) for e in eligible)
        rows[str(r)]=dict(exponents=eligible,after_possible_deletion=str(keep),
                          all_nonperiodic=str(full))
    g=min(F(row["after_possible_deletion"]) for row in rows.values())
    assert g==F(37017,2**28)
    total_bound=9*F(8,7)**2*F(1,4**3)*F(4,3)
    assert total_bound<1
    assert F(2**(14+5),9)<2**16
    assert F(7,3)>F(4,3) and F(7,3)**3>F(4,3)**4
    assert 5*F(7,3)>3
    ell=sum(((-1)**(i+1)*F(1,3)**i/i for i in range(1,5)),F(0))
    assert ell==F(31,108) and F(34881,10000)*ell>1 and F(1046,100)*ell>3
    base=F(515138,10**7)
    uniform=F(515209,10**7)
    assert base<uniform<(1+g)*base
    assert 4*200929600000+4>14
    return dict(rows=rows,uniform_sibling_gain=str(g),base_annular_coefficient=str(base),
                uniform_augmented_coefficient=str(uniform),clock_log_lower=str(ell),
                short_witness_height_lt_multiple_of_t=2**16)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
