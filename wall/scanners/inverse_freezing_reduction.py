"""Exact small-scale validator for the inverse-freezing reduction.

This is not a Collatz proof assistant.  It validates the finite algebra behind
PROOF_DEVELOPMENT_MEMO.md section 3 and computes the logarithmic terminal
weight cutoff E(k,s).  All arithmetic is exact integer arithmetic.
"""
from __future__ import annotations

import json
from pathlib import Path


def step(x: int, bit: int) -> int:
    return (3*x + 1)//2 if bit else x//2


def word_data(bits: list[int]) -> dict:
    """Length, weight, correction, runs, coefficient numerator/denominator."""
    k = len(bits)
    d = sum(bits)
    q = 0
    seen = 0
    for t, b in enumerate(bits):
        if b:
            seen += 1
            q += (1 << t) * pow(3, d - seen)
    runs = 0
    prev = 0
    for b in bits:
        if b and not prev:
            runs += 1
        prev = b
    return {"k": k, "d": d, "q": q, "runs": runs}


def first_crossing(bits: list[int]) -> bool:
    d = 0
    for j, b in enumerate(bits, 1):
        d += b
        if pow(3, d) < (1 << j):
            return j == len(bits)
    return False


def endpoint(x: int, bits: list[int]) -> int:
    for b in bits:
        x = step(x, b)
    return x


def least_realizer(bits: list[int], modulus_power_two: bool = True) -> int | None:
    """Brute-force least positive realizer; intended only for short words."""
    k = len(bits)
    # Every length-k parity word has one class modulo 2^k.  Include 2^k itself
    # because the zero residue class can be the least positive representative
    # for a word not constrained to odd starts.
    for x in range(1, (1 << k) + 1):
        v = x
        ok = True
        for b in bits:
            if (v & 1) != b:
                ok = False
                break
            v = step(v, b)
        if ok:
            return x
    return None


def memory_fraction(bits: list[int]) -> Fraction:
    dat = word_data(bits)
    return Fraction(dat["q"], pow(3, dat["d"]))


def terminal_weight_cutoff(k: int, s: int) -> int:
    """A conservative integer cutoff for ceiling log_3(s k^13.3 + k/2).

    To avoid floating-point or inexact rational powers, certify the sufficient
    inequality 3^e - ceil(k/2) >= s k^(133/10) by raising both sides to the
    tenth power.  The result may be one larger than the real-valued ceiling,
    which is harmless because the reduction uses the inequality only as a
    sufficient exact-regeneration condition.
    """
    e = 0
    rhs = pow(s, 10) * pow(k, 133)
    while True:
        margin = pow(3, e) - (k + 1)//2
        if margin > 0 and pow(margin, 10) >= rhs:
            return e
        e += 1


def validate_universal_alternative(max_len: int = 12) -> dict:
    """Validate the split congruence, nonnegative wrap digit, affine identity,
    and the exact non-exact alternative for all first-crossing words up to
    max_len.  This is finite regression evidence for the algebra, not evidence
    for or against Collatz.
    """
    bad = []
    words = 0
    split_tests = 0
    exact_hits = 0
    wrapped = 0
    for k in range(2, max_len + 1):
        for mask in range(1, 1 << k, 2):
            bits = [(mask >> i) & 1 for i in range(k)]
            if not first_crossing(bits):
                continue
            words += 1
            x = least_realizer(bits)
            if x is None:
                bad.append({"type": "no least realizer", "bits": bits})
                continue
            for cut in range(1, k):
                P, B = bits[:cut], bits[cut:]
                lp, wp, qp = word_data(P)["k"], word_data(P)["d"], word_data(P)["q"]
                m = len(B)
                xb = least_realizer(B)
                v = endpoint(x, P)
                if (v - xb) % (1 << m):
                    bad.append({"type": "congruence", "bits": bits, "cut": cut})
                    continue
                t = (v - xb) // (1 << m)
                cnum, cden = pow(3, wp), 1 << lp
                if v * cden * pow(3, wp) != cnum * (x * pow(3, wp) + qp):
                    bad.append({"type": "affine", "bits": bits, "cut": cut})
                    continue
                if t < 0:
                    bad.append({"type": "negative wrap", "bits": bits, "cut": cut, "t": t})
                    continue
                if t == 0:
                    exact_hits += 1
                else:
                    wrapped += 1
                    # Non-exactness is equivalent here to v >= 2^m+1, the form
                    # used in the memo after dividing by C.
                    if v < (1 << m) + 1:
                        bad.append({"type": "alternative", "bits": bits, "cut": cut, "t": t})
                split_tests += 1
    return {
        "max_len": max_len,
        "first_crossing_words": words,
        "split_tests": split_tests,
        "exact_hits": exact_hits,
        "positive_wraps": wrapped,
        "bad_count": len(bad),
        "bad": bad[:10],
    }


def cutoff_table() -> list[dict]:
    rows = []
    for k in (100, 1000, 10_000, 1_000_000):
        for s in (82, k//4):
            if s < 1:
                continue
            rows.append({"k": k, "s": s, "E": terminal_weight_cutoff(k, s)})
    return rows


def main() -> None:
    result = {
        "universal_alternative": validate_universal_alternative(12),
        "illustrative_cutoffs": cutoff_table(),
        "notes": [
            "The small-word validation tests exact finite algebra only.",
            "E values use the worst-case Rhin roof and are therefore loose at small k.",
            "No output here is evidence for or against the Collatz conjecture itself.",
        ],
    }
    out = Path("data") / "inverse-freezing-validation.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    ua = result["universal_alternative"]
    print("words", ua["first_crossing_words"],
          "split_tests", ua["split_tests"],
          "bad_count", ua["bad_count"],
          "artifact", out)


if __name__ == "__main__":
    main()
