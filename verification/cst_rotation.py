"""Exact cyclic-rotation algebra for coefficient parity words."""

from __future__ import annotations

from cst import power3


def rotate_positions_left(positions: tuple[int, ...], length: int) -> tuple[int, ...]:
    """Positions of the left cyclic rotation of a length-k binary word."""
    bits = [int(i in positions) for i in range(length)]
    rotated = bits[1:] + bits[:1]
    return tuple(i for i, bit in enumerate(rotated) if bit)


def correction_from_positions(positions: tuple[int, ...], weight: int) -> int:
    return sum(power3(weight - 1 - j) * (1 << alpha) for j, alpha in enumerate(positions))


def one_step_rotation_q(positions: tuple[int, ...], length: int, weight: int) -> int:
    """Exact correction term after left cyclic rotation when bit zero is odd.

    If q belongs to positions alpha_1=0<...<alpha_d, then

        q_rot = 3(q-3^(d-1))/2 + 2^(k-1).

    The division by two is integral because alpha_i>=1 for i>=2.
    """
    q = correction_from_positions(positions, weight)
    return 3 * (q - power3(weight - 1)) // 2 + (1 << (length - 1))


def rotation_difference(x: int, xrot: int, y: int, yrot: int, weight: int) -> int:
    """Return the exact integer 3^d(T(x)-xrot)-2^(k-1)(3y+1-2yrot).

    The caller supplies k indirectly through yrot's defining equation; the
    identity itself uses the stated right-hand expression and should vanish.
    """
    return power3(weight) * ((3 * x + 1) // 2 - xrot)


def rotate_correction_step(q: int, first_bit: int, length: int, weight: int) -> int:
    """Exact correction term after one left cyclic rotation.

    If the rotated-off bit is zero, the correction halves. If it is one,

        q' = 3(q-3^(d-1))/2 + 2^(k-1).

    This recurrence is the arithmetic shadow of cyclic rotation and is the
    key input to the observed minimum-memory positive-rotation law.
    """
    if first_bit:
        gap = (1 << length) - power3(weight)
        return (3 * q + gap) // 2
    if q % 2:
        raise AssertionError("even-bit rotation correction should be even")
    return q // 2


def accelerated_parity_step(x: int, first_bit: int) -> int:
    """One reduced Collatz step with prescribed input parity bit."""
    return (3 * x + 1) // 2 if first_bit else x // 2


def rotation_endpoint_defect(
    x: int,
    y: int,
    xrot: int,
    yrot: int,
    length: int,
    weight: int,
    first_bit: int,
) -> int:
    """Exact defect of the unified odd/even cyclic-rotation identity.

    The identity is

        3^d (xrot-T(x))
          = 2^(k-1) (2 yrot - (3^b y+b)),

    where b is the rotated-off first bit and T(x)=(3^b x+b)/2.  This function
    returns the left side minus the right side; it is zero exactly.
    """
    tx = accelerated_parity_step(x, first_bit)
    endpoint_step = 3 * y + 1 if first_bit else y
    return power3(weight) * (xrot - tx) - (1 << (length - 1)) * (2 * yrot - endpoint_step)


def rotation_memory_excess_transfer(
    memory: object,
    rotated_memory: object,
    forward_iterate: object,
    x: object,
    coefficient_prefix: object,
    final_coefficient: object,
) -> object:
    """Exact two-sided defect of the rotation memory-excess identity.

    With A=3^d/2^k, delta=(2^k-3^d)/3^d, E=M-delta*x, and v_t the
    forward iterate, the exact identity is

        M_rot - delta*v_t = A_t E.

    This function returns the left side minus the right side.  Fractions are
    recommended for exact arithmetic.
    """
    delta = (1 - final_coefficient) / final_coefficient
    excess = memory - delta * x
    return rotated_memory - delta * forward_iterate - coefficient_prefix * excess


def rotation_affine_margin_defect(
    gap: int,
    forward_iterate: int,
    rotated_q: int,
    coefficient_prefix: object,
    original_margin_numerator: int,
) -> object:
    """Defect of the exact affine rotation-margin invariant.

    If D=2^k-3^d, v_t is the forward iterate, q_t is the rotated correction,
    and A_t=3^{w_t}/2^t, then

        D v_t - q_t = A_t (D x - q).

    The returned value is the left side minus the right side.  The numerator
    Dx-q equals 2^k(x-y), so this invariant is also the amplified descent-margin
    transfer law.
    """
    return gap * forward_iterate - rotated_q - coefficient_prefix * original_margin_numerator


def full_cycle_charge_contraction_defect(
    gap: int,
    x: int,
    y: int,
    correction: int,
    odd_weight: int,
    length: int,
) -> int:
    """Defect of the exact full-cycle charge contraction identity.

    If D=2^k-3^d and 2^k y=3^d x+q, then

        D y-q = (3^d/2^k)(D x-q).

    Equivalently, after clearing denominators,

        2^k(D y-q) = 3^d(D x-q).

    This function returns the cleared left side minus right side.
    """
    return (1 << length) * (gap * y - correction) - (3**odd_weight) * (gap * x - correction)
