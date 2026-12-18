#!/usr/bin/env python3
"""Exact seven-band B3 certificate with a paid base interval in the top band."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import lau_density_b3_ladder as b

BANDS = [
    (26, 2047667, None, "6344633/1250000000", 646054, 11),
    (26, 2045291, 2047667, "10151199/2000000000", 645984, 11),
    (26, 2026238, 2045291, "50772121/10000000000", 645388, 11),
    (26, 1875231, 2026238, "25450953/5000000000", 640609, 11),
    (25, 917332, 1875231, "6495079/1250000000", 602728, 11),
    (19, 8701, 917332, "14906521/2500000000", 362280, 11),
    (0, 0, 8701, "12188251/2500000000", 133591, 12),
]


def certificate(path):
    table, sha, _ = b.load_tables(path)
    assert sha == "4024a9b7618746a949374bfce95cec9479042013990f2a9fabf324fd44e04e2f"
    LB = F(1307409, 10)
    base = b.ROWS[0]
    spec = dict(base, m_1=130740, r_hi=LB/(base["D_star"]-1),
                C=42, bands=[v[:5] for v in BANDS])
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
    final, margin = b.lemma145(base["A"], J)
    assert D == F(1307449, 5) and J == 130745 and final
    assert result["bands"][0]["base_range"] == [645966, 646053]
    return dict(table_sha256=sha, L_B=str(LB), D_F_eff=str(D), D_F=261490, J_min=J,
                m_1=spec["m_1"], exception_bits=list(budget.values()),
                bands=result["bands"], final_lemma_14_5_margin=b.sci(margin))


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else b.TABLES
    print(json.dumps(certificate(path), indent=2))
