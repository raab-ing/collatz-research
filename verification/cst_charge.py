"""Charge transport across regenerated coefficient-crossing segments."""

from __future__ import annotations

from cst_stopping import accelerated


def crossing_segment(x: int, cap: int = 10000) -> dict:
    """Generate the first coefficient-crossing parity segment of x."""
    x = int(x)
    value = x
    bits = []
    positions = []
    q = 0
    weight = 0
    for t in range(cap):
        bit = value & 1
        bits.append(bit)
        if bit:
            positions.append(t)
            q = 3 * q + (1 << t)
            weight += 1
        value = accelerated(value)
        length = t + 1
        if 3**weight < (1 << length):
            D = (1 << length) - 3**weight
            initial_charge = D * x - q
            endpoint_charge = D * value - q
            return {
                "x": x,
                "endpoint": value,
                "bits": tuple(bits),
                "positions": tuple(positions),
                "length": length,
                "weight": weight,
                "q": q,
                "D": D,
                "initial_charge": initial_charge,
                "endpoint_charge": endpoint_charge,
                "initial_margin": x - value,
                "charge_ratio": endpoint_charge / initial_charge if initial_charge else None,
            }
    raise ValueError("coefficient crossing cap exceeded")


def charge_chain(x: int, segments: int) -> list[dict]:
    """Track charge regeneration across successive coefficient-crossing words."""
    rows = []
    value = int(x)
    previous = None
    for _ in range(segments):
        row = crossing_segment(value)
        if previous is not None:
            row["previous_endpoint_charge"] = previous["endpoint_charge"]
            row["regeneration_jump"] = row["initial_charge"] - previous["endpoint_charge"]
            row["regeneration_ratio"] = row["initial_charge"] / previous["endpoint_charge"] if previous["endpoint_charge"] else None
        rows.append(row)
        previous = row
        value = row["endpoint"]
    return rows


def compact_charge_row(row: dict) -> dict:
    return {
        "x": row["x"],
        "endpoint": row["endpoint"],
        "length": row["length"],
        "weight": row["weight"],
        "D": row["D"],
        "q": row["q"],
        "initial_charge": row["initial_charge"],
        "endpoint_charge": row["endpoint_charge"],
        "charge_ratio": row["charge_ratio"],
        "regeneration_jump": row.get("regeneration_jump"),
        "regeneration_ratio": row.get("regeneration_ratio"),
    }


def renewal_features(row: dict) -> dict:
    """Scale-free renewal features at one coefficient-crossing regeneration."""
    from cst_cellular import alternating_suffix_length, trailing_ones, valuation2
    from cst_lattice import terminal_zero_run

    x = row["endpoint"]
    bits = row["bits"]
    margin = row["x"] - row["endpoint"]
    out = {
        "x": row["x"],
        "endpoint": x,
        "length": row["length"],
        "weight": row["weight"],
        "zero_count": row["length"] - row["weight"],
        "terminal_zero_run": terminal_zero_run(bits),
        "margin": margin,
        "margin_over_x": margin / row["x"],
        "margin_over_D": margin / row["D"],
        "rho_log_defect": row["weight"] * 1.584962500721156 - row["length"],
        "endpoint_parity": x & 1,
        "endpoint_v2": valuation2(x),
        "endpoint_trailingones": trailing_ones(x) if x & 1 else 0,
        "endpoint_altsuffix": alternating_suffix_length(x) if x & 1 else 0,
    }
    return out


def renewal_chain(x: int, segments: int) -> list[dict]:
    """Normalized features of successive coefficient-crossing regenerations."""
    return [renewal_features(row) for row in charge_chain(x, segments)]
