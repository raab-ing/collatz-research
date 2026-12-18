"""Independently verify gzip-compressed Collatz descent certificates.

The verifier intentionally reimplements the small amount of arithmetic it
needs rather than reusing the sieve implementation.  It checks that every
certificate has the coefficients forced by its residue class, that the finite
small-member exceptions are exactly accounted for and reach the trivial cycle,
and that no certified congruence class contains another certified class.  The
last property makes the sum of the displayed class densities meaningful.
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
from fractions import Fraction
from pathlib import Path


def step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def coefficients_for_residue(residue: int, depth: int) -> tuple[int, int]:
    """Return (alpha,beta) for T^depth(n)=(alpha*n+beta)/2^depth."""
    x = residue
    alpha = 1
    beta = 0
    for i in range(depth):
        bit = x & 1
        if bit:
            alpha *= 3
            beta = 3 * beta + (1 << i)
        x = step(x)
    return alpha, beta


def reaches_trivial_cycle(n: int, step_limit: int) -> bool:
    x = n
    for _ in range(step_limit + 1):
        if x in (1, 2):
            return True
        x = step(x)
    return False


def fail(message: str) -> None:
    raise ValueError(message)


def verify(path: Path, step_limit: int) -> tuple[int, Fraction, int]:
    certificates: list[dict[str, object]] = []
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            try:
                cert = json.loads(line)
            except json.JSONDecodeError as exc:
                fail(f"line {line_number}: invalid JSON: {exc}")
            certificates.append(cert)

    by_depth: dict[int, set[int]] = {}
    total_measure = Fraction(0, 1)
    exception_total = 0

    for index, cert in enumerate(sorted(certificates, key=lambda c: (int(c["depth"]), int(c["residue"])))):
        depth = int(cert["depth"])
        residue = int(cert["residue"])
        alpha_recorded = int(cert["alpha"])
        beta_recorded = int(cert["beta"])
        threshold_recorded = int(cert["threshold"])
        exceptions_recorded = [int(x) for x in cert["exceptions"]]
        modulus = 1 << depth

        if depth < 1:
            fail(f"certificate {index}: depth must be positive")
        if not 0 <= residue < modulus:
            fail(f"certificate {index}: residue outside range for modulus")

        alpha, beta = coefficients_for_residue(residue, depth)
        if (alpha, beta) != (alpha_recorded, beta_recorded):
            fail(
                f"certificate {index}: coefficient mismatch; "
                f"recomputed ({alpha},{beta}), file has ({alpha_recorded},{beta_recorded})"
            )
        if alpha >= modulus:
            fail(f"certificate {index}: affine coefficient is not contracting")

        gap = modulus - alpha
        threshold = beta // gap + 1
        if threshold != threshold_recorded:
            fail(f"certificate {index}: threshold mismatch")

        first = residue or modulus
        expected_exceptions: list[int] = []
        n = first
        while n < threshold:
            expected_exceptions.append(n)
            n += modulus
        if exceptions_recorded != expected_exceptions:
            fail(f"certificate {index}: exception list mismatch")

        for exception in exceptions_recorded:
            if exception % modulus != residue:
                fail(f"certificate {index}: exception is not in the certified residue class")
            if not reaches_trivial_cycle(exception, step_limit):
                fail(f"certificate {index}: exception {exception} did not reach the trivial cycle")
        exception_total += len(exceptions_recorded)

        # A binary congruence class is disjoint from all previously accepted
        # classes exactly when none of its coarser congruence projections is
        # already certified.
        for ancestor_depth in range(1, depth):
            ancestor_modulus = 1 << ancestor_depth
            if residue % ancestor_modulus in by_depth.get(ancestor_depth, set()):
                fail(f"certificate {index}: overlaps an ancestor certificate")
        depth_residues = by_depth.setdefault(depth, set())
        if residue in depth_residues:
            fail(f"certificate {index}: duplicate certificate")
        depth_residues.add(residue)
        total_measure += Fraction(1, modulus)

    return len(certificates), total_measure, exception_total


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", type=Path, help="certificate .jsonl.gz file")
    parser.add_argument("--step-limit", type=int, default=100_000)
    parser.add_argument("--summary", type=Path, help="optional summary JSON to cross-check")
    args = parser.parse_args(argv)

    try:
        count, measure, exception_total = verify(args.certificates, args.step_limit)
    except Exception as exc:
        print(f"verification failed: {exc}", file=sys.stderr)
        return 1

    print(f"certificates verified: {count}")
    print(f"exact density: {measure.numerator}/{measure.denominator}")
    print(f"decimal density: {float(measure):.15f}")
    print(f"finite exceptions verified: {exception_total}")

    if args.summary:
        summary = json.loads(args.summary.read_text(encoding="utf-8"))
        expected_count = int(summary["certified_nodes"])
        expected_measure = Fraction(
            int(summary["certified_measure"]["numerator"]),
            int(summary["certified_measure"]["denominator"]),
        )
        if count != expected_count or measure != expected_measure:
            print("verification failed: certificate file does not match summary", file=sys.stderr)
            return 1
        print("summary cross-check: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
