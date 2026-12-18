#!/usr/bin/env python3
"""Exact low-exponent, six-band B3 certificate with H at most 24."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

BANDS = [
    (24, 492176, None, "95166477/10000000000", 155737, 10),
    (24, 479837, 492176, "4756479/500000000", 155357, 10),
    (24, 390996, 479837, "95788459/10000000000", 152253, 10),
    (22, 97669, 390996, "12610331/1250000000", 129894, 10),
    (10, 720, 97669, "115795509/10000000000", 55887, 11),
    (0, 0, 720, "169066087/10000000000", 31543, 10),
]


def certificate(path):
    table, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB = F(308059, 10)
    A=F(789,500)
    base = b.ROWS[0]
    spec = dict(base, A=A, m_1=30805, r_hi=LB/(base["D_star"]-1),
                C=400, bands=[v[:5] for v in BANDS])
    initials = b.contraction, b.G_GOOD, b.LN_4E6_HI
    budget = {r: bits for _, _, r, _, _, bits in BANDS}

    def contraction(A, mc, hi, Delta, q, eta):
        bits = budget[hi]
        b.G_GOOD = 1-F(1, 2**bits)
        b.LN_4E6_HI = b.ln_hi(2**(bits+2))
        return initials[0](A, mc, hi, Delta, q, eta)

    b.contraction = contraction
    try:
        ok, result = b.check_row(spec, table, True, explicit_top=True)
    finally:
        b.contraction, b.G_GOOD, b.LN_4E6_HI = initials
    assert ok and result["L"] == LB
    D = 2*LB+8
    J = (int(D)+1)//2
    final, margin = b.lemma145(A, J)
    assert D == F(308099, 5) and J == 30810 and final
    assert result["bands"][0]["base_range"] == [153*492176//485+1, 155736]
    assert 2**(36*76)*61620**789*10**500 < 261490**865*7**500
    assert 2**(39*76)*61620**789 < 261490**865
    assert 2**(40*76)*61620**789 > 261490**865
    return dict(table_sha256=sha, L_B=str(LB), D_F_eff=str(D), A_b=str(A), D_F=61620, J_min=J,
                m_1=spec["m_1"], exception_bits=list(budget.values()),
                bands=result["bands"], final_lemma_14_5_margin=b.sci(margin))


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else b.TABLES
    print(json.dumps(certificate(path), indent=2))
