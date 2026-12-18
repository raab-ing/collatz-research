"""Coupled Bezout carry coefficients along position-tree edges.

For a parent layer n of weight d=n+1 and length k=sigma(n), an edge appending
position j has realizer jump b2^j, tailwidth t=k-j, length increment delta,
and an integer endpoint carry c satisfying

    c 2^t - b 3^(d+1) = 1
    2^delta y' = 3y + c.

Thus every position-tree edge is literally a small signed Bezout pair linking
powers of 2 and 3.
"""

from __future__ import annotations

from dataclasses import dataclass

from cst import power3, sigma
from cst_inheritance import block_jump


@dataclass(frozen=True)
class BezoutEdge:
    parent_layer: int
    appended_position: int
    tailwidth: int
    length_increment: int
    realizer_coefficient: int
    endpoint_carry: int

    def validates_bezout(self) -> bool:
        return (
            self.endpoint_carry * (1 << self.tailwidth)
            - self.realizer_coefficient * power3(self.parent_layer + 2)
            == 1
        )


def bezout_edge(n: int, x: int, y: int, child_y: int, appended_position: int) -> BezoutEdge:
    jump = block_jump(n, x, y, appended_position)
    t = sigma(n) - appended_position
    if t <= 0:
        raise ValueError("position-tree edge is not internal")
    numerator = power3(n + 2) * jump.block_coefficient + 1
    if numerator % (1 << t):
        raise AssertionError("Bezout numerator is not divisible by tail power")
    carry = numerator // (1 << t)
    delta = sigma(n + 1) - sigma(n)
    if (1 << delta) * child_y != 3 * y + carry:
        raise AssertionError("endpoint carry recurrence failed")
    edge = BezoutEdge(
        parent_layer=n,
        appended_position=appended_position,
        tailwidth=t,
        length_increment=delta,
        realizer_coefficient=jump.block_coefficient,
        endpoint_carry=carry,
    )
    if not edge.validates_bezout():
        raise AssertionError("Bezout identity failed")
    return edge
