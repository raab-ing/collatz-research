"""Exact validation of terminal-one endpoint congruences modulo powers of three."""

import json
import time
from collections import Counter
from pathlib import Path

from cst_inverse_rotation_law import correction_weight, inverse_residue


def terminal_words(length):
    words = []

    def rec(bits, weight):
        pos = len(bits)
        if pos == length:
            if bits[-1] == 1 and weight > 0:
                words.append(bits)
            return
        for bit in (0, 1):
            nw = weight + bit
            if 3 ** nw >= 2 ** (pos + 1):
                rec(bits + [bit], nw)

    rec([], 0)
    return words


def validate(max_length=12):
    rows = []
    failures = []
    for length in range(2, max_length + 1):
        modulus = 1 << length
        counts = Counter()
        checked = 0
        for bits in terminal_words(length):
            q, weight = correction_weight(bits)
            x = inverse_residue(bits)
            numerator = 3 ** weight * x + q
            endpoint, rem = divmod(numerator, modulus)
            if rem:
                failures.append({"length": length, "bits": bits, "error": "nonintegral endpoint"})
                continue
            checked += 1
            counts[endpoint % 3] += 1
            if endpoint % 3 != 2:
                failures.append({"length": length, "bits": bits, "endpoint_mod3": endpoint % 3})
        rows.append({
            "length": length,
            "checked_terminal_positive_words": checked,
            "endpoint_mod3_counts": {str(k): v for k, v in sorted(counts.items())},
        })
    return rows, failures


def main():
    start = time.time()
    rows, failures = validate()
    out = {
        "schema": "cst-endpoint-congruence/v1",
        "theorem": "for every coefficient-positive terminal-one word with affine endpoint z, z is congruent to 2 modulo 3",
        "rows": rows,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-endpoint-congruence.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"rows": len(rows), "failures": len(failures), "path": str(path)}, indent=2))


if __name__ == "__main__":
    main()
