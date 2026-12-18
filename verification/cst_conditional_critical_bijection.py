"""Exact conditional critical-terminal-one/first-crossing bijection."""

import json
import math
import time

ALPHA = math.log2(3)


def positive_through(bits):
    w = 0
    for pos, bit in enumerate(bits, 1):
        w += bit
        if 3 ** w < 2 ** pos:
            return False
    return True


def inverse_residue(bits, modulus=None):
    modulus = modulus or (1 << len(bits))
    x = 0
    w = 0
    for pos, bit in enumerate(bits):
        if bit:
            w += 1
            x = (x - (1 << pos) * pow(3, -w, modulus)) % modulus
    return x


def critical_bijection_rows(length):
    """Exact rows for one length, exhaustive at small length.

    A critical parent P has length L-1, is coefficient-positive through L-1,
    and has weight floor(L/log_2 3).  P0 is first-crossing; P1 is the unpaired
    positive terminal-one completion.  Their inverse residues differ by the
    constant final-one term.
    """
    d = int(length / ALPHA)
    if 3 ** d >= 2 ** length:
        raise ValueError("no first-crossing weight at this length")
    modulus = 1 << length
    rows = []
    failures = []
    for mask in range(1 << (length - 1)):
        parent = tuple((mask >> (length - 2 - i)) & 1 for i in range(length - 1))
        if sum(parent) != d or not positive_through(parent):
            continue
        first = parent + (0,)
        critical = parent + (1,)
        if positive_through(first):
            failures.append({"parent": parent, "failure": "P0 unexpectedly positive"})
        if not positive_through(critical):
            failures.append({"parent": parent, "failure": "P1 not positive"})
        shift = (-(1 << (length - 1)) * pow(3, -(d + 1), modulus)) % modulus
        defect = (inverse_residue(critical, modulus) - inverse_residue(first, modulus) - shift) % modulus
        row = {
            "parent": "".join(map(str, parent)),
            "first_crossing": "".join(map(str, first)),
            "critical_terminal_one": "".join(map(str, critical)),
            "constant_shift": shift,
            "residue_defect": defect,
        }
        rows.append(row)
        if defect:
            failures.append(row)
    return {
        "length": length,
        "crossing_weight": d,
        "parent_count": len(rows),
        "rows": rows,
        "failures": failures,
    }


def validate(lengths=range(4, 13)):
    rows = []
    failures = []
    for L in lengths:
        row = critical_bijection_rows(L)
        rows.append({
            "length": L,
            "crossing_weight": row["crossing_weight"],
            "parent_count": row["parent_count"],
            "failures": len(row["failures"]),
        })
        failures.extend(row["failures"])
    return rows, failures


def main():
    start = time.time()
    rows, failures = validate()
    out = {
        "schema": "cst-conditional-critical-bijection/v1",
        "theorem": "critical parents P biject with first-crossing words P0 and unpaired positive terminal-one words P1; x(P1)-x(P0) is the constant final-one inverse contribution",
        "rows": rows,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = "data/cst-conditional-critical-bijection.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"rows": rows, "failures": len(failures), "seconds": out["seconds"]}, indent=2), path)


if __name__ == "__main__":
    main()
