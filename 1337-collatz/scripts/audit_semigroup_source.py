"""Audit Tables 1–2 directly from the Applegate–Lagarias arXiv v2 PDF.

Download https://arxiv.org/pdf/math/0411140v2 to paper.pdf. From the repo
root, with Poppler's pdftotext installed, reproduce the stored report with
python3 scripts/audit_semigroup_source.py paper.pdf | cmp - results/semigroup-source-audit.json
"""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess


ROW = re.compile(r"^\s*(\d+) \(mod (\d+)\)\s+(\d+/\d+)\s+(\d+/\d+)∗?\s+(\d+)(.*)$")
BITS = re.compile(r"^\s*([01]+)\s+(\d+\.\d+)\s+(\d+\.\d+)(.*)$")
OPERATION = re.compile(r"∗\s*(\d+)\s*=\s*(\d+)|→\s*(\d+)")


def read_rows(pdf):
    text = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "6", "-l", "7", str(pdf), "-"], encoding="utf-8"
    )
    rows = []
    for line in text.splitlines():
        heading = ROW.match(line)
        if heading:
            r, m, slope, worst, start, operations = heading.groups()
            rows.append({"r": int(r), "m": int(m), "start": int(start),
                         "ratios": [Fraction(slope), Fraction(worst)], "path": operations})
            continue
        digits = BITS.match(line)
        if digits:
            word, slope, worst, operations = digits.groups()
            rows[-1].update(bits=word, decimals=[Fraction(slope), Fraction(worst)])
            rows[-1]["path"] += " " + operations
        elif line.lstrip().startswith("→"):
            rows[-1]["path"] += " " + line
    if len(rows) != 28 or any("bits" not in row for row in rows):
        raise ValueError("Expected 28 two-line rows in the arXiv v2 layout")
    return rows


def audit(pdf):
    issues = []
    shortcuts = products = 0
    rows = read_rows(pdf)
    for row in rows:
        r, m, start = row["r"], row["m"], row["start"]
        depth = m.bit_length() - 1
        if m != 2**depth or start != (r if r > 1 else r + m):
            raise ValueError(f"Unexpected modulus or starting representative for {r} mod {m}")
        if row["bits"] != format(r, f"0{depth}b")[::-1]:
            issues.append({"class": [r, m], "field": "class bits"})
        # Track an arbitrary lift start + m*t and compare each printed value at t=0.
        x, stride = start, m
        steps = 0
        for factor, product, successor in OPERATION.findall(row["path"]):
            previous = x
            if factor:
                x *= int(factor)
                stride *= int(factor)
                printed = int(product)
                products += 1
            else:
                if stride % 2:
                    raise ValueError(f"Parity varies across the class at {r} mod {m}")
                if x % 2:
                    x = 3*x + 1
                    stride *= 3
                x //= 2
                stride //= 2
                printed = int(successor)
                steps += 1
                shortcuts += 1
            if x != printed:
                issues.append({"class": [r, m], "field": "path", "previous": previous,
                               "printed": printed, "computed": x})
        if steps != depth:
            raise ValueError(f"Read {steps} steps for {r} mod {m}, expected {depth}")
        slope = Fraction(stride, m)
        ratios = [slope, max(slope, Fraction(x, start))]
        for field, exact, stated, decimal in zip(
            ("asymptotic", "worst-case"), ratios, row["ratios"], row["decimals"]
        ):
            if stated != exact:
                issues.append({"class": [r, m], "field": field, "printed": str(stated),
                               "computed": str(exact)})
            # All decimal approximations in these tables use four places.
            if abs(decimal - exact) > Fraction(1, 20_000):
                issues.append({"class": [r, m], "field": field + " decimal",
                               "printed": str(decimal), "exact": str(exact)})
    return {
        "source": "https://arxiv.org/pdf/math/0411140v2",
        "pdf_sha256": sha256(pdf.read_bytes()).hexdigest(),
        "rows": len(rows),
        "class_bit_strings": len(rows),
        "exact_ratios": 2 * len(rows),
        "four_place_decimals": 2 * len(rows),
        "shortcut_steps": shortcuts,
        "multiplications": products,
        "discrepancies": issues,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    print(json.dumps(audit(parser.parse_args().pdf), indent=2))
