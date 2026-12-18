"""Exact frequency aliases caused by fixed low inverse-residue classes."""

import json
import time

from cst_positive_fourier import positive_residue_fourier


def validate_alias(lengths=range(4, 13), frequencies=(1, 2, 3, 5, 7)):
    rows = []
    max_defect = 0.0
    for L in lengths:
        mod = 1 << L
        for a in frequencies:
            s = positive_residue_fourier(L, a)
            neg = positive_residue_fourier(L, (1 << (L - 1)) - a)
            edge = positive_residue_fourier(L, (1 << (L - 2)) + a)
            defect_neg = abs(neg + s.conjugate())
            defect_edge = abs(edge + 1j * s)  # edge = exp(3pi i/2) S = -i S
            max_defect = max(max_defect, defect_neg, defect_edge)
            rows.append({
                "length": L,
                "frequency": a,
                "negative_alias_frequency": (1 << (L - 1)) - a,
                "edge_alias_frequency": (1 << (L - 2)) + a,
                "negative_alias_abs_defect": defect_neg,
                "edge_alias_abs_defect": defect_edge,
            })
    return rows, max_defect


def main():
    start = time.time()
    rows, max_defect = validate_alias()
    out = {
        "schema": "cst-positive-fourier-alias/v1",
        "laws": [
            "x odd implies S_L(2^(L-1)-a) = -conj(S_L(a))",
            "x == 3 mod 4 implies S_L(2^(L-2)+a) = exp(3pi i/2) S_L(a) = -i S_L(a)",
        ],
        "rows": rows,
        "max_abs_defect": max_defect,
        "seconds": time.time() - start,
    }
    path = "data/cst-positive-fourier-alias.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"max_abs_defect": max_defect, "rows": len(rows), "seconds": out["seconds"]}, indent=2), path)


if __name__ == "__main__":
    main()
