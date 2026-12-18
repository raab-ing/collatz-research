"""Exact mixed-adic relation between terminal memory tails and endpoint residues."""

import json
import math
import time
from fractions import Fraction
from pathlib import Path


def endpoint_z(g1, g2):
    return (
        pow(2, -1, 27)
        + 3 * pow(2, -(g1 + 1), 27)
        + 9 * pow(2, -(g1 + g2 + 1), 27)
    ) % 27


def terminal_tail_data(g1, g2):
    s = g1 + g2
    numerator = 2 ** s + 3 * 2 ** g2 + 9
    denominator = 2 ** (s + 1)
    tail = Fraction(numerator, denominator)
    z = endpoint_z(g1, g2)
    carry_numerator = numerator - denominator * z
    return {
        "g1": g1,
        "g2": g2,
        "s": s,
        "z": z,
        "tail_numerator": numerator,
        "tail_denominator": denominator,
        "carry_27_numerator": carry_numerator,
        "carry_m": carry_numerator // 27 if carry_numerator % 27 == 0 else None,
    }


def positive_terminal_words(length, target_weight):
    def rec(bits, weight):
        pos = len(bits)
        if pos == length:
            if weight == target_weight and bits[-1] == 1:
                yield bits
            return
        for bit in (0, 1):
            new_weight = weight + bit
            if 3 ** new_weight >= 2 ** (pos + 1):
                yield from rec(bits + [bit], new_weight)

    yield from rec([], 0)


def scaled_memory(bits):
    length = len(bits)
    parent_weight = sum(bits) - 1
    epsilon = length - parent_weight * math.log2(3.0)
    scale = 2.0 ** (-epsilon)
    memory = 0.0
    weight_before = 0
    for pos, bit in enumerate(bits):
        if bit:
            memory += scale * (2.0 ** pos) / (3.0 ** weight_before)
            weight_before += 1
    return memory


def brute_tail_validation(length, crossing_weight):
    failures = []
    checked = 0
    for bits in positive_terminal_words(length, crossing_weight + 1):
        ones = [pos for pos, bit in enumerate(bits) if bit]
        p1, p2, p3 = ones[-1], ones[-2], ones[-3]
        g1 = p1 - p2
        g2 = p2 - p3
        data = terminal_tail_data(g1, g2)
        tail = float(Fraction(data["tail_numerator"], data["tail_denominator"]))
        epsilon = length - crossing_weight * math.log2(3.0)
        scale = 2.0 ** (-epsilon)
        pre = 0.0
        weight_before = 0
        for pos in range(p3):
            if bits[pos]:
                pre += scale * (2.0 ** pos) / (3.0 ** weight_before)
                weight_before += 1
        error = abs(scaled_memory(bits) - pre - tail)
        if error > 2e-12:
            failures.append({"length": length, "bits": "".join(map(str, bits)), "error": error})
        checked += 1
    return {"length": length, "checked": checked, "failures": failures}


def main():
    start = time.time()
    modular_failures = []
    rows = []
    for s in range(3, 41):
        for g1 in range(1, s):
            row = terminal_tail_data(g1, s - g1)
            rows.append(row)
            z = row["z"]
            numerator = row["tail_numerator"]
            denominator = row["tail_denominator"]
            tail = Fraction(numerator, denominator)
            if (numerator - denominator * z) % 27 != 0:
                modular_failures.append({"g1": g1, "g2": s - g1, "error": "nonintegral carry"})
                continue
            m = (numerator - denominator * z) // 27
            if Fraction(z) - tail != Fraction(-27 * m, denominator):
                modular_failures.append({"g1": g1, "g2": s - g1, "error": "dyadic identity failure"})

    brute = [brute_tail_validation(5, 3), brute_tail_validation(8, 5)]
    brute_failures = [failure for row in brute for failure in row["failures"]]
    failures = modular_failures + brute_failures
    out = {
        "schema": "cst-terminal-mixed-adic/v1",
        "theorem": "for backward gaps g1,g2 with s=g1+g2, the terminal three-one memory tail is U=(2^s+3*2^g2+9)/2^(s+1), while 2^(s+1)z is congruent to the same numerator modulo 27; hence (z-U)/27=-m/2^(s+1) for an integer m",
        "gap_rows_checked": len(rows),
        "sample_rows": rows[:12],
        "brute_terminal_memory_validation": brute,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-terminal-mixed-adic.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "gap_rows_checked": len(rows),
        "brute_checked": sum(row["checked"] for row in brute),
        "failures": len(failures),
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
