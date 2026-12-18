"""Cyclic-necklace realizers and forward-iterate congruences."""

from __future__ import annotations

from dataclasses import dataclass

from cst import power3
from cst_rotation import correction_from_positions, rotate_correction_step


@dataclass(frozen=True)
class RotationRealizer:
    rotation: int
    x: int
    y: int
    q: int
    forward_iterate: int
    lift_residue: int
    lift_modulus: int
    exact_forward: bool


def bits_from_positions(positions: tuple[int, ...] | list[int], length: int) -> tuple[int, ...]:
    pos = set(positions)
    return tuple(int(i in pos) for i in range(length))


def necklace_realizers(bits: tuple[int, ...] | list[int]) -> tuple[RotationRealizer, ...]:
    """Return canonical realizer data for every left cyclic rotation.

    If v_t is the ordinary forward iterate of the initial realizer after t
    bits, the first k-t bits of v_t and of the t-fold rotation realizer agree;
    consequently

        x_rot(t) = v_t (mod 2^(k-t)).

    The stored lift_residue is the least residue e modulo 2^t in
    x_rot(t)-v_t=e2^(k-t) (mod 2^k).
    """
    bits = tuple(bits)
    length = len(bits)
    weight = sum(bits)
    modulus = 1 << length
    inverse = pow(power3(weight) % modulus, -1, modulus)

    initial_positions = tuple(i for i, bit in enumerate(bits) if bit)
    q0 = correction_from_positions(initial_positions, weight)
    x0 = (-inverse * q0) % modulus or modulus

    rows: list[RotationRealizer] = []
    qrot = q0
    forward = x0
    for t in range(length):
        xrot = (-inverse * qrot) % modulus or modulus
        yrot = (power3(weight) * xrot + qrot) // modulus
        remaining = length - t
        lift_modulus = 1 << t
        if remaining:
            lift_residue = ((xrot - forward) // (1 << remaining)) % lift_modulus
        else:
            lift_residue = 0
        rows.append(
            RotationRealizer(
                rotation=t,
                x=xrot,
                y=yrot,
                q=qrot,
                forward_iterate=forward,
                lift_residue=lift_residue,
                lift_modulus=lift_modulus,
                exact_forward=(xrot == forward),
            )
        )
        if t + 1 < length:
            bit = bits[t]
            qrot = rotate_correction_step(qrot, bit, length, weight)
            forward = forward // 2 if bit == 0 else (3 * forward + 1) // 2
    return tuple(rows)


def necklace_minimum_summary(bits: tuple[int, ...] | list[int]) -> dict:
    rows = necklace_realizers(bits)
    xmin = min(row.x for row in rows)
    winners = [row.rotation for row in rows if row.x == xmin]
    ordered = sorted(row.x for row in rows)
    return {
        "minimum_x": xmin,
        "minimum_rotations": winners,
        "unique_minimum": len(winners) == 1,
        "second_minimum": ordered[1] if len(ordered) > 1 else None,
        "second_over_minimum": (ordered[1] / xmin) if len(ordered) > 1 else None,
        "exact_forward_rotations": [row.rotation for row in rows if row.exact_forward],
    }
