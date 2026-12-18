"""Exact symbolic dynamics of accelerated-Collatz parity vectors."""

from __future__ import annotations

from cst_stopping import accelerated


def parity_vector(x: int, length: int) -> tuple[int, ...]:
    """First length accelerated-orbit parity bits, least-significant state first."""
    if length < 0:
        raise ValueError("length must be nonnegative")
    value = int(x)
    out = []
    for _ in range(length):
        out.append(value & 1)
        value = accelerated(value)
    return tuple(out)


def inverse_parity_word(bits) -> tuple[int, int]:
    """Return (least residue, modulus 2^n) generating a prescribed parity word.

    The lifting argument uses the affine coefficient 3^w/2^m.  At each
    extension the two lifts differ by the odd integer 3^w in the next parity
    state, so exactly one lift realizes either requested next bit.
    """
    bits = tuple(int(b) for b in bits)
    if not bits:
        return (0, 1)
    residue = bits[0]
    modulus = 2
    for length in range(1, len(bits)):
        prefix = bits[: length + 1]
        matches = [candidate for candidate in (residue, residue + modulus)
                   if parity_vector(candidate, length + 1) == prefix]
        if len(matches) != 1:
            raise AssertionError("parity lifting theorem failed")
        residue = matches[0]
        modulus *= 2
    return residue, modulus


def parity_vector_permutation_rows(length: int) -> list[tuple[int, tuple[int, ...]]]:
    """Rows of the finite parity-vector permutation on Z/2^n."""
    modulus = 1 << length
    rows = [(x, parity_vector(x, length)) for x in range(modulus)]
    words = [word for _x, word in rows]
    if len(set(words)) != modulus:
        raise AssertionError("not a permutation")
    return rows


def inverse_parity_lift_trace(bits) -> dict:
    """Exact inverse-lift trace for a prescribed finite parity word.

    At extension position m, the low lift already generates the first m bits.
    Its m-th forward parity is base_parity.  Because lifting by 2^m changes
    that parity by the odd integer 3^w, exactly one lift bit in {0,1} matches
    the requested next bit.  The trace therefore exposes the binary inverse
    lift digits one position at a time.
    """
    bits = tuple(int(b) for b in bits)
    if not bits:
        raise ValueError("empty parity word")
    residue = bits[0]
    rows = [{"position": 0, "target": bits[0], "base_parity": bits[0], "lift": bits[0], "residue": residue}]
    for position in range(1, len(bits)):
        value = residue
        for _ in range(position):
            value = accelerated(value)
        base = value & 1
        target = bits[position]
        lift = 0 if target == base else 1
        residue += lift << position
        rows.append({
            "position": position,
            "target": target,
            "base_parity": base,
            "lift": lift,
            "residue": residue,
        })
    return {"bits": bits, "residue": residue, "modulus": 1 << len(bits), "rows": rows}
