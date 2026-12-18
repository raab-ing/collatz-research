"""Exact cyclic-uplift race between concatenation lifts and endpoint excess."""

from __future__ import annotations

from dataclasses import dataclass

from cst import power3
from cst_chain import class_id_of_bits, rotated_split_class_id


@dataclass(frozen=True)
class UpliftRow:
    cut: int
    h: int
    ell: int
    uplift_coefficient: int
    forward_iterate: int
    rotated_x: int
    dominates: bool


def uplift_rows(bits: tuple[int, ...] | list[int], x: int) -> tuple[UpliftRow, ...]:
    """Compute the exact h-versus-ell uplift race at every split.

    For a split AB, v is the forward endpoint after A, x_B is the least
    realizer of B, and h is the canonical concatenation lift of the rotated
    word BA.  We have exact integer identities

        v = x_B + ell 2^|B|,
        x_BA = x_B + h 2^|B|,
        x_BA-v = (h-ell)2^|B|.

    Thus h>=ell exactly when the rotated realizer forward-dominates v.
    """
    bits = tuple(bits)
    length = len(bits)
    forward = [x]
    for t in range(length):
        forward.append((3 * forward[-1] + 1) // 2 if bits[t] else forward[-1] // 2)
    rows: list[UpliftRow] = []
    for cut in range(1, length):
        left, right = bits[:cut], bits[cut:]
        if not any(left) or not any(right):
            continue
        xa, ya, _qa = class_id_of_bits(left)
        xb, yb, _qb = class_id_of_bits(right)
        la, lb = len(left), len(right)
        mod_a = 1 << la
        h = (pow(power3(sum(right)), -1, mod_a) * ((xa - yb) % mod_a)) % mod_a
        rotated_x = rotated_split_class_id(xa, ya, xb, yb, la, lb, sum(left), sum(right))
        v = forward[cut]
        if (v - xb) % (1 << lb):
            raise AssertionError("suffix parity congruence failed")
        ell = (v - xb) // (1 << lb)
        coefficient = h - ell
        if rotated_x - v != coefficient * (1 << lb):
            raise AssertionError("uplift identity failed")
        rows.append(
            UpliftRow(
                cut=cut,
                h=h,
                ell=ell,
                uplift_coefficient=coefficient,
                forward_iterate=v,
                rotated_x=rotated_x,
                dominates=coefficient >= 0,
            )
        )
    return tuple(rows)


def uplift_summary(bits: tuple[int, ...] | list[int], x: int) -> dict:
    rows = uplift_rows(bits, x)
    bad = [row for row in rows if row.uplift_coefficient < 0]
    equal = [row for row in rows if row.uplift_coefficient == 0]
    return {
        "split_count": len(rows),
        "dominating_count": sum(row.dominates for row in rows),
        "bad_count": len(bad),
        "equality_cuts": [row.cut for row in equal],
        "worst_deficit": max((-row.uplift_coefficient for row in bad), default=0),
        "forward_dominates_all": not bad,
    }



def inverse_uplift_coefficient(bits: tuple[int, ...] | list[int], x: int, cut: int) -> int:
    """Return the inverse cyclic uplift coefficient at a split.

    If the forward uplift is u=h-ell for AB -> BA, the inverse uplift u' is
    the corresponding coefficient for rotating BA back to AB.  Equivalently,
    write x=x_A+H2^|A| and let w be the endpoint of the rotated realizer
    after the suffix B.  Then w=x_A+ell'2^|A| and u'=H-ell'.
    """
    bits = tuple(bits)
    left, right = bits[:cut], bits[cut:]
    xa, _ya, _qa = class_id_of_bits(left)
    la = len(left)
    if (x - xa) % (1 << la):
        raise AssertionError("seed does not realize the prefix")
    big_h = (x - xa) // (1 << la)
    # Row lookup is by cut because zero-weight splits are omitted.
    rows = {row.cut: row for row in uplift_rows(bits, x)}
    value = rows[cut].rotated_x
    for bit in right:
        value = (3 * value + 1) // 2 if bit else value // 2
    if (value - xa) % (1 << la):
        raise AssertionError("rotated endpoint does not realize the prefix")
    ell_prime = (value - xa) // (1 << la)
    return big_h - ell_prime
