"""Prefix-residue trees for first-crossing Collatz parity words.

The tree simultaneously carries
  t: prefix length,
  w: prefix weight,
  r: least positive residue modulo 2^t realizing the prefix,
  q: exact affine correction of the prefix.

It is slower than the position enumerator for full low-layer censuses, but it
exposes the bit-by-bit realizer lifting process and supports geometric pruning
by the maximum possible correction of a completion.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator, Optional


@dataclass(frozen=True)
class PrefixState:
    length: int
    weight: int
    residue: int
    correction: int

    @property
    def endpoint(self) -> int:
        return (pow(3, self.weight) * self.residue + self.correction) // (1 << self.length)


def maximal_corrections(max_weight: int) -> tuple[list[int], list[int], list[int]]:
    """Return (Q, P, b): maximum corrections, powers of three, and positions.

    Q[w] is the correction of the position-wise maximal weight-w prefix
    alpha_i=kappa(i-1). If b_w=floor((w-1)log_2 3)+1, then
    Q[w]=3Q[w-1]+2^(b_w-1).
    """
    q = 0
    power = 1
    qs = [0]
    powers = [1]
    bounds = [1]
    for _ in range(max_weight):
        bound = power.bit_length()
        q = 3 * q + (1 << (bound - 1))
        power *= 3
        qs.append(q)
        powers.append(power)
        bounds.append(bound)
    return qs, powers, bounds


def initial_state() -> PrefixState:
    # Modulo 2^0=1 the least positive representative may be taken as 1. The
    # exceptional seed 1 is filtered later when necessary.
    return PrefixState(0, 0, 1, 0)


def extend_state(state: PrefixState, bit: int) -> PrefixState:
    """Append an input parity bit and lift the realizing residue uniquely."""
    if bit not in (0, 1):
        raise ValueError("bit must be 0 or 1")
    endpoint = state.endpoint
    correction_bit = bit ^ (endpoint & 1)
    residue = state.residue + (correction_bit << state.length)
    correction = 3 * state.correction + (1 << state.length) if bit else state.correction
    return PrefixState(
        state.length + 1,
        state.weight + bit,
        residue,
        correction,
    )


def iter_first_crossing_states(
    length: int,
    weight: int,
    include_one: bool = False,
) -> Iterator[PrefixState]:
    """Yield terminal states of first-crossing words with given length/weight."""
    powers = [1]
    for _ in range(weight + 1):
        powers.append(powers[-1] * 3)
    stack = [initial_state()]
    while stack:
        state = stack.pop()
        t, w = state.length, state.weight
        if w > weight or w + length - t < weight:
            continue
        crossed = t >= powers[w].bit_length()
        if t < length:
            if crossed:
                continue
        elif t == length:
            if w == weight and crossed and (include_one or state.residue != 1):
                yield state
            continue
        endpoint = state.endpoint
        # Append in reverse order only for deterministic depth-first ordering.
        for bit in (1, 0):
            correction_bit = bit ^ (endpoint & 1)
            residue = state.residue + (correction_bit << t)
            correction = 3 * state.correction + (1 << t) if bit else state.correction
            stack.append(PrefixState(t + 1, w + bit, residue, correction))


def lift_trace(bits) -> tuple[list[tuple[int, int, int, int, int]], PrefixState]:
    """Trace the bit-by-bit construction of the least realizer.

    Each row is (t, desired_bit, affine_endpoint_parity, lift_bit, residue)
    immediately before appending position t. The lift bits are exactly the
    binary digits added to the residue: residue_{t+1}=residue_t+lift_bit 2^t.
    """
    state = initial_state()
    rows: list[tuple[int, int, int, int, int]] = []
    for bit in bits:
        parity = state.endpoint & 1
        lift = bit ^ parity
        rows.append((state.length, bit, parity, lift, state.residue))
        state = extend_state(state, bit)
    return rows, state


def terminal_delta(length: int, weight: int) -> int:
    return (1 << length) - pow(3, weight)


def descent_margin(state: PrefixState, length: int, weight: int) -> int:
    """Return integer delta=(Delta*r-q)/2^k; positive exactly on descent."""
    numerator = terminal_delta(length, weight) * state.residue - state.correction
    denominator = 1 << length
    if numerator % denominator:
        raise ValueError("state does not satisfy the terminal congruence")
    return numerator // denominator


def maximum_completion_correction(
    total_weight: int,
    state: PrefixState,
    maxima: list[int],
    powers: list[int],
) -> int:
    """Universal upper bound for the final correction of any completion.

    If the final weight is d, early correction contributions are multiplied by
    3^(d-w). Writing the future contribution as R,

        q_final = 3^(d-w) q_prefix + R.

    The largest possible future contribution is bounded by the corresponding
    decomposition of the position-wise maximal weight-d word, giving

        q_final <= Q_d - 3^(d-w)(Q_w-q_prefix).
    """
    d = total_weight
    w = state.weight
    if w > d:
        raise ValueError("state weight exceeds total weight")
    return maxima[d] - powers[d - w] * (maxima[w] - state.correction)


def iter_pruned_candidates(
    length: int,
    weight: int,
    residue_cutoff: int,
    include_nondescending: bool = False,
    use_completion_pruning: bool = True,
) -> tuple[list[tuple[int, int, int]], int, int]:
    """Enumerate low-residue terminal candidates with correction pruning.

    Returns (leaves, visited_nodes, pruning_cuts), where a leaf is
    (residue, descent_margin, correction). With include_nondescending false,
    only margin<=0 leaves are returned; otherwise all surviving leaves are
    returned. This is primarily an experimentation/pruning baseline, not a
    replacement for certified verification code.
    """
    maxima, powers, _ = maximal_corrections(weight)
    stack = [initial_state()]
    leaves: list[tuple[int, int, int]] = []
    visited = 0
    cuts = 0
    while stack:
        state = stack.pop()
        visited += 1
        t, w = state.length, state.weight
        if w > weight or w + length - t < weight:
            continue
        crossed = t >= powers[w].bit_length()
        if t < length and crossed:
            continue
        if t == length:
            if w != weight or not crossed or state.residue == 1:
                continue
            margin = descent_margin(state, length, weight)
            if state.residue <= residue_cutoff and (include_nondescending or margin <= 0):
                leaves.append((state.residue, margin, state.correction))
            continue
        low = state.residue if state.residue >= 2 else state.residue + (1 << t)
        if low > residue_cutoff:
            cuts += 1
            continue
        if use_completion_pruning and terminal_delta(length, weight) * low > maximum_completion_correction(
            weight, state, maxima, powers
        ):
            cuts += 1
            continue
        endpoint = state.endpoint
        for bit in (1, 0):
            correction_bit = bit ^ (endpoint & 1)
            residue = state.residue + (correction_bit << t)
            correction = 3 * state.correction + (1 << t) if bit else state.correction
            stack.append(PrefixState(t + 1, w + bit, residue, correction))
    return sorted(leaves), visited, cuts
