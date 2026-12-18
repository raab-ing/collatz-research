#!/usr/bin/env python3
"""Replay the weighted record tail and its fixed-suffix census charge."""
import json
from fractions import Fraction as F


def certificate():
    # (7) at t=1/2 and supremum of v² exp(-v/10).
    mgf = 8 * F(6, 5)
    weighted_tail = 550
    assert mgf * (1 + F(15, 2)**2) < weighted_tail
    eps = F(1, 60)
    r = 1 / (1 + F(1, 20) - eps)
    assert r == F(30, 31) and 1 + 2 / eps == 121
    linear = 1 / (1-r)**2 - 1
    cubic = (1+4*r+r*r) / (1-r)**4 - 1
    shell = 6*121**2*(weighted_tail + (weighted_tail+12)*30
                      + 6*linear/8 + 6*cubic/512)
    assert shell < 2**33 * F(47, 50)**3
    assert (1+F(20, 77))**3 < 2 < F(63, 50)**3
    assert F(33+6-74, 3)+62-F(36, 3)-36 == F(7, 3)
    w = F(26, 25)
    k = F(341, 100)
    assert F(53, 100)*4*F(63, 50)*F(77, 80)*F(47, 50)*w+w**(-3) < k
    mass = F(947473, 10**18)
    assert F(947474, 10**18)-F(4097, 10**29) > mass
    multiplier = 85*F(221, 100)*F(1057, 1024)*2**87*F(9, 28)*mass**2/k**2
    add = 2*36+5+87
    assert multiplier > 744 and F(744,1280)*2**(168-add) == F(93,10)
    return dict(weighted_record_tail="550*exp(-2*K/5)",
                cubic_shell_charge=str(shell), weak_endpoint_K="(341/100)*2^36",
                annular_coefficient=744, log2_addend=add,
                denominator_improvement_vs_354="93/10")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
