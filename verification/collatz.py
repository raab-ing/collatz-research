"""Exact-arithmetic tools for studying the accelerated Collatz map.

The accelerated map is

    T(n) = n/2       if n is even,
         = (3n+1)/2  if n is odd.

Its {1, 2} cycle corresponds to the usual 1 -> 4 -> 2 -> 1 cycle of the
standard Collatz map.  Everything here uses Python integers, so there is no
floating-point rounding inside the calculations.
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
import time
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterator, Sequence


def _require_positive(n: int) -> None:
    if n <= 0:
        raise ValueError("Collatz iterations are defined here for positive integers")


def _step_nonnegative(n: int) -> int:
    """One accelerated step, also accepting zero for residue representatives."""
    if n < 0:
        raise ValueError("n must be nonnegative")
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def accelerated_step(n: int) -> int:
    """Return T(n) for a positive integer n."""
    _require_positive(n)
    return _step_nonnegative(n)


def standard_step(n: int) -> int:
    """Return one step of the standard Collatz map."""
    _require_positive(n)
    return n // 2 if n % 2 == 0 else 3 * n + 1


def accelerated_orbit(n: int, steps: int) -> list[int]:
    """Return [n, T(n), ..., T^steps(n)]."""
    _require_positive(n)
    if steps < 0:
        raise ValueError("steps must be nonnegative")
    values = [n]
    for _ in range(steps):
        values.append(_step_nonnegative(values[-1]))
    return values


def steps_to_trivial_cycle(n: int, max_steps: int = 100_000) -> int | None:
    """Number of accelerated steps until entering {1, 2}, or None on timeout.

    For positive inputs, reaching either 1 or 2 means the orbit is in the
    trivial accelerated cycle.  A finite timeout is not evidence of failure;
    it only means this procedure did not settle the input within that many
    steps.
    """
    _require_positive(n)
    x = n
    for steps in range(max_steps + 1):
        if x in (1, 2):
            return steps
        x = _step_nonnegative(x)
    return None


def first_descent_time(n: int, max_steps: int = 100_000) -> int | None:
    """First k with T^k(n) < n, or None if no such k is found in time."""
    _require_positive(n)
    x = n
    for steps in range(1, max_steps + 1):
        x = _step_nonnegative(x)
        if x < n:
            return steps
    return None


def coefficient_stopping_time(n: int, max_steps: int = 100_000) -> int | None:
    """First k for which the coefficient 3^a/2^k is below 1.

    Here `a` is the number of odd iterates among n, T(n), ..., T^(k-1)(n).
    This is Terras's coefficient stopping time.  It is always at most the
    ordinary first descent time; whether the two are equal for every n >= 2
    is an open problem.
    """
    _require_positive(n)
    x = n
    odd_count = 0
    for steps in range(1, max_steps + 1):
        if x & 1:
            odd_count += 1
        x = _step_nonnegative(x)
        if 3**odd_count < (1 << steps):
            return steps
    return None


def compare_stopping_times(limit: int, max_steps: int = 100_000) -> list[tuple[int, int | None, int | None]]:
    """Find n < limit where coefficient and ordinary stopping times differ.

    A timeout is not treated as equality of two infinite stopping times.  If
    either value is undetermined within `max_steps`, the comparison is not a
    completed finite computation, so a RuntimeError is raised instead.
    """
    if limit < 2:
        raise ValueError("limit must be at least 2")
    mismatches: list[tuple[int, int | None, int | None]] = []
    for n in range(2, limit):
        coefficient = coefficient_stopping_time(n, max_steps=max_steps)
        ordinary = first_descent_time(n, max_steps=max_steps)
        if coefficient is None or ordinary is None:
            raise RuntimeError(f"stopping time for {n} not determined within {max_steps} steps")
        if coefficient != ordinary:
            mismatches.append((n, coefficient, ordinary))
    return mismatches


def parity_word(n: int, length: int) -> tuple[int, ...]:
    """The first `length` parities of the accelerated orbit of n.

    A 1 denotes an odd iterate (an up-step of the accelerated map), and a 0
    denotes an even iterate.  Zero is accepted because residue class zero is
    conveniently represented by 0 in the sieve.
    """
    if n < 0:
        raise ValueError("n must be nonnegative")
    if length < 0:
        raise ValueError("length must be nonnegative")
    x = n
    bits: list[int] = []
    for _ in range(length):
        bits.append(x & 1)
        x = _step_nonnegative(x)
    return tuple(bits)


@dataclass(frozen=True)
class AffineSegment:
    """The affine form (alpha*n + beta) / 2^denominator_power."""

    alpha: int
    beta: int
    denominator_power: int

    @property
    def denominator(self) -> int:
        return 1 << self.denominator_power

    @property
    def contracts(self) -> bool:
        """Whether alpha < 2^denominator_power."""
        return self.alpha < self.denominator

    @property
    def descent_threshold(self) -> int | None:
        """Least integer t for which n >= t implies value(n) < n.

        If alpha < 2^m, then

            (alpha*n + beta)/2^m < n
            iff beta < (2^m-alpha)n
            iff n > beta/(2^m-alpha).

        Hence the least integer threshold is floor(beta/(2^m-alpha)) + 1.
        """
        if not self.contracts:
            return None
        return self.beta // (self.denominator - self.alpha) + 1

    def evaluate_exact(self, n: int) -> int:
        """Evaluate the affine map at an input for which the result is integral."""
        numerator = self.alpha * n + self.beta
        denominator = self.denominator
        if numerator % denominator:
            raise ValueError("input does not follow the parity word of this segment")
        return numerator // denominator


def affine_for_word(word: Sequence[int]) -> AffineSegment:
    """Affine coefficients after following an accelerated parity word.

    If x_i = (alpha*n + beta)/2^i, then an even next bit gives
    x_{i+1} = x_i/2, while an odd next bit gives
    x_{i+1} = (3*x_i + 1)/2.  Consequently beta is unchanged by an even bit
    and is replaced by 3*beta + 2^i by an odd bit.
    """
    alpha = 1
    beta = 0
    for i, bit in enumerate(word):
        if bit not in (0, 1):
            raise ValueError("parity words contain only 0 and 1")
        if bit:
            alpha *= 3
            beta = 3 * beta + (1 << i)
    return AffineSegment(alpha=alpha, beta=beta, denominator_power=len(word))


@dataclass(frozen=True)
class ResidueClassAnalysis:
    """Descent analysis for n congruent to residue modulo 2^depth."""

    residue: int
    depth: int
    word: tuple[int, ...]
    segment: AffineSegment

    @property
    def modulus(self) -> int:
        return 1 << self.depth

    @property
    def first_positive_member(self) -> int:
        # Residue zero is represented by 0, but positive members of that class
        # are modulus, 2*modulus, ... .
        return self.residue or self.modulus

    @property
    def contracts(self) -> bool:
        return self.segment.contracts

    @property
    def descent_threshold(self) -> int | None:
        return self.segment.descent_threshold

    def exception_members(self) -> Iterator[int]:
        """Positive members below the linear descent threshold.

        Members at or above the threshold are handled by the affine inequality.
        These finitely many smaller members need a separate finite check.
        """
        threshold = self.descent_threshold
        if threshold is None:
            return
        n = self.first_positive_member
        while n < threshold:
            yield n
            n += self.modulus


def analyze_residue_class(residue: int, depth: int) -> ResidueClassAnalysis:
    """Analyze the residue class `residue` modulo 2^depth."""
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    modulus = 1 << depth
    if not 0 <= residue < modulus:
        raise ValueError("residue must satisfy 0 <= residue < 2^depth")
    word = parity_word(residue, depth)
    return ResidueClassAnalysis(
        residue=residue,
        depth=depth,
        word=word,
        segment=affine_for_word(word),
    )


@dataclass(frozen=True)
class CertifiedNode:
    """A node of the dyadic parity tree certified by the sieve."""

    depth: int
    residue: int
    alpha: int
    beta: int
    threshold: int
    exceptions: tuple[int, ...]

    @property
    def measure(self) -> Fraction:
        return Fraction(1, 1 << self.depth)


@dataclass(frozen=True)
class _SieveState:
    depth: int
    residue: int
    alpha: int
    beta: int
    state_after_depth: int


def _sieve_children(state: _SieveState) -> tuple[_SieveState, _SieveState]:
    """Split one dyadic parity node into its two children.

    If T^d(n) = (alpha*n + beta)/2^d on a node, then replacing the residue
    representative r by r + 2^d changes the state after d steps by alpha.
    This identity lets the tree be generated without resimulating every node
    from scratch.
    """
    children: list[_SieveState] = []
    for add in (0, 1):
        child_residue = state.residue + (add << state.depth)
        child_state = state.state_after_depth + (state.alpha if add else 0)
        bit = child_state & 1
        child_alpha = state.alpha * 3 if bit else state.alpha
        child_beta = 3 * state.beta + (1 << state.depth) if bit else state.beta
        children.append(
            _SieveState(
                depth=state.depth + 1,
                residue=child_residue,
                alpha=child_alpha,
                beta=child_beta,
                state_after_depth=_step_nonnegative(child_state),
            )
        )
    return children[0], children[1]


@dataclass(frozen=True)
class SieveSummary:
    max_depth: int
    nodes_visited: int
    certified_nodes: int
    frontier_nodes: int
    exception_checks: int
    certified_measure: Fraction
    frontier_measure: Fraction
    max_threshold: int
    certified_by_depth: dict[int, int]
    elapsed_seconds: float

    def as_json_dict(self) -> dict[str, object]:
        return {
            "max_depth": self.max_depth,
            "nodes_visited": self.nodes_visited,
            "certified_nodes": self.certified_nodes,
            "frontier_nodes": self.frontier_nodes,
            "exception_checks": self.exception_checks,
            "certified_measure": {
                "numerator": self.certified_measure.numerator,
                "denominator": self.certified_measure.denominator,
                "decimal": float(self.certified_measure),
            },
            "frontier_measure": {
                "numerator": self.frontier_measure.numerator,
                "denominator": self.frontier_measure.denominator,
                "decimal": float(self.frontier_measure),
            },
            "max_threshold": self.max_threshold,
            "certified_by_depth": {
                str(depth): count for depth, count in sorted(self.certified_by_depth.items())
            },
            "elapsed_seconds": self.elapsed_seconds,
        }


@dataclass(frozen=True)
class CycleFixedPoint:
    """An integer fixed point of one affine parity segment."""

    value: int
    depth: int
    residue: int
    alpha: int
    beta: int


def find_cycle_fixed_points(depth: int) -> tuple[CycleFixedPoint, ...]:
    """Find positive integers fixed by a length-`depth` parity segment.

    Any accelerated Collatz cycle whose period divides `depth` appears here.
    The converse is exact too: if x is positive, lies in the residue class,
    and satisfies the affine fixed-point equation, then following that parity
    segment returns to x.  This exponential search is useful for small depths
    and for validating the algebra, not for competing with the much stronger
    cycle bounds in the literature.
    """
    if depth < 1:
        raise ValueError("depth must be at least 1")
    stack = [
        _SieveState(
            depth=0,
            residue=0,
            alpha=1,
            beta=0,
            state_after_depth=0,
        )
    ]
    found: dict[int, CycleFixedPoint] = {}
    modulus = 1 << depth
    while stack:
        state = stack.pop()
        if state.depth == depth:
            gap = modulus - state.alpha
            if gap > 0 and state.beta % gap == 0:
                value = state.beta // gap
                if value > 0 and value % modulus == state.residue:
                    found.setdefault(
                        value,
                        CycleFixedPoint(
                            value=value,
                            depth=depth,
                            residue=state.residue,
                            alpha=state.alpha,
                            beta=state.beta,
                        ),
                    )
        else:
            stack.extend(_sieve_children(state))
    return tuple(found[value] for value in sorted(found))


def adaptive_descent_sieve(
    max_depth: int,
    exception_step_limit: int = 100_000,
    keep_certificates: bool = False,
) -> tuple[SieveSummary, tuple[CertifiedNode, ...]]:
    """Run the dyadic descent-certificate sieve to `max_depth`.

    A node is certified when its affine coefficient contracts and every
    positive class member below the finite descent threshold is directly
    observed to enter {1, 2}.  Certified nodes are disjoint cylinders in the
    2-adic residue tree, so their measures add.

    The uncertified frontier is not a set of counterexamples.  It is only the
    part of the residue tree for which this finite method has not yet produced
    a certificate.
    """
    if max_depth < 1:
        raise ValueError("max_depth must be at least 1")

    started = time.perf_counter()
    stack = [
        _SieveState(
            depth=0,
            residue=0,
            alpha=1,
            beta=0,
            state_after_depth=0,
        )
    ]
    nodes_visited = 0
    exception_checks = 0
    max_threshold = 0
    certified_by_depth: dict[int, int] = {}
    certified_measure = Fraction(0, 1)
    frontier_nodes = 0
    certificates: list[CertifiedNode] = []

    while stack:
        state = stack.pop()
        nodes_visited += 1
        depth = state.depth
        modulus = 1 << depth
        certified = False
        threshold: int | None = None
        exceptions: tuple[int, ...] = ()

        if depth > 0 and state.alpha < modulus:
            gap = modulus - state.alpha
            threshold = state.beta // gap + 1
            max_threshold = max(max_threshold, threshold)
            first = state.residue or modulus
            exception_list: list[int] = []
            n = first
            while n < threshold:
                exception_list.append(n)
                n += modulus
            exceptions = tuple(exception_list)
            exception_checks += len(exceptions)
            certified = all(
                steps_to_trivial_cycle(n, max_steps=exception_step_limit) is not None
                for n in exceptions
            )

        if certified:
            assert threshold is not None
            certified_nodes_count = certified_by_depth.get(depth, 0) + 1
            certified_by_depth[depth] = certified_nodes_count
            certified_measure += Fraction(1, modulus)
            if keep_certificates:
                certificates.append(
                    CertifiedNode(
                        depth=depth,
                        residue=state.residue,
                        alpha=state.alpha,
                        beta=state.beta,
                        threshold=threshold,
                        exceptions=exceptions,
                    )
                )
        elif depth >= max_depth:
            frontier_nodes += 1
        else:
            stack.extend(_sieve_children(state))

    frontier_measure = Fraction(frontier_nodes, 1 << max_depth)
    elapsed = time.perf_counter() - started
    summary = SieveSummary(
        max_depth=max_depth,
        nodes_visited=nodes_visited,
        certified_nodes=sum(certified_by_depth.values()),
        frontier_nodes=frontier_nodes,
        exception_checks=exception_checks,
        certified_measure=certified_measure,
        frontier_measure=frontier_measure,
        max_threshold=max_threshold,
        certified_by_depth=certified_by_depth,
        elapsed_seconds=elapsed,
    )
    return summary, tuple(certificates)


def _cmd_trajectory(args: argparse.Namespace) -> int:
    values = accelerated_orbit(args.number, args.steps)
    print(" ".join(str(x) for x in values))
    return 0


def _cmd_descent(args: argparse.Namespace) -> int:
    descent = first_descent_time(args.number, max_steps=args.max_steps)
    hitting = steps_to_trivial_cycle(args.number, max_steps=args.max_steps)
    print(f"n={args.number}")
    print(f"first descent time: {descent if descent is not None else 'not found'}")
    print(f"steps to trivial cycle: {hitting if hitting is not None else 'not found'}")
    return 0


def _cmd_cycles(args: argparse.Namespace) -> int:
    candidates = find_cycle_fixed_points(args.depth)
    payload = {
        "depth": args.depth,
        "fixed_points": [
            {
                "value": candidate.value,
                "residue": candidate.residue,
                "alpha": candidate.alpha,
                "beta": candidate.beta,
            }
            for candidate in candidates
        ],
    }
    print(json.dumps(payload, indent=2))
    return 0


def _cmd_compare_stopping_times(args: argparse.Namespace) -> int:
    started = time.perf_counter()
    mismatches = compare_stopping_times(args.limit, max_steps=args.max_steps)
    payload = {
        "range_start": 2,
        "range_end_exclusive": args.limit,
        "mismatch_count": len(mismatches),
        "mismatches": mismatches,
        "elapsed_seconds": time.perf_counter() - started,
    }
    text = json.dumps(payload, indent=2)
    if args.json:
        path = Path(args.json)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
        print(f"wrote {path}")
    else:
        print(text)
    return 0


def _cmd_certify(args: argparse.Namespace) -> int:
    keep_certificates = bool(args.certificates_jsonl_gz)
    summary, certificates = adaptive_descent_sieve(
        args.depth,
        exception_step_limit=args.exception_step_limit,
        keep_certificates=keep_certificates,
    )
    if keep_certificates:
        certificate_path = Path(args.certificates_jsonl_gz)
        certificate_path.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(certificate_path, "wt", encoding="utf-8", newline="\n") as handle:
            for cert in certificates:
                handle.write(
                    json.dumps(
                        {
                            "depth": cert.depth,
                            "residue": cert.residue,
                            "alpha": cert.alpha,
                            "beta": cert.beta,
                            "threshold": cert.threshold,
                            "exceptions": list(cert.exceptions),
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
        print(f"wrote {certificate_path}")
    payload = summary.as_json_dict()
    text = json.dumps(payload, indent=2, sort_keys=True)
    if args.json:
        path = Path(args.json)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
        print(f"wrote {path}")
    else:
        print(text)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    trajectory = subparsers.add_parser("trajectory", help="print an accelerated trajectory")
    trajectory.add_argument("number", type=int)
    trajectory.add_argument("--steps", type=int, default=20)
    trajectory.set_defaults(func=_cmd_trajectory)

    descent = subparsers.add_parser("descent", help="compute descent and hitting times")
    descent.add_argument("number", type=int)
    descent.add_argument("--max-steps", type=int, default=100_000)
    descent.set_defaults(func=_cmd_descent)

    cycles = subparsers.add_parser(
        "cycles",
        help="find fixed points of affine parity segments at one depth",
    )
    cycles.add_argument("depth", type=int)
    cycles.set_defaults(func=_cmd_cycles)

    compare = subparsers.add_parser(
        "compare-stopping-times",
        help="compare coefficient and ordinary stopping times below a limit",
    )
    compare.add_argument("limit", type=int)
    compare.add_argument("--max-steps", type=int, default=100_000)
    compare.add_argument("--json", type=str, help="write comparison JSON to this path")
    compare.set_defaults(func=_cmd_compare_stopping_times)

    certify = subparsers.add_parser("certify", help="run the adaptive residue-class sieve")
    certify.add_argument("depth", type=int)
    certify.add_argument("--exception-step-limit", type=int, default=100_000)
    certify.add_argument("--json", type=str, help="write summary JSON to this path")
    certify.add_argument(
        "--certificates-jsonl-gz",
        type=str,
        help="write one gzip-compressed JSON certificate per certified node",
    )
    certify.set_defaults(func=_cmd_certify)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
