"""Inverse-realizer perturbations under positional defects."""

from __future__ import annotations

from cst import kappa, power3, sigma


def zero_defect_positions(weight: int) -> tuple[int, ...]:
    """Zero-defect/Sturmian roof positions alpha_j=kappa(j)."""
    return tuple(kappa(j) for j in range(weight))


def defect_monomials(positions) -> tuple[tuple[int, int, int], ...]:
    """Return (j, alpha_j, delta_j) relative to the zero-defect roof."""
    positions = tuple(positions)
    roof = zero_defect_positions(len(positions))
    out = []
    for j, (actual, reference) in enumerate(zip(positions, roof)):
        if actual > reference:
            raise ValueError("position exceeds zero-defect roof")
        if actual != reference:
            out.append((j, actual, reference - actual))
    return tuple(out)


def inverse_series_residue(positions, modulus: int) -> int:
    """Least nonnegative inverse parity-series residue modulo modulus."""
    total = 0
    for i, alpha in enumerate(positions, start=1):
        total = (total + ((1 << alpha) % modulus) * pow(3, -i, modulus)) % modulus
    return (-total) % modulus


def defect_realizer_congruence(positions) -> dict:
    """Exact modular perturbation of the inverse realizer under defects.

    If roof positions are beta_j=kappa(j), then

        x_actual-x_roof = sum_j 2^alpha_j(2^delta_j-1)/3^(j+1)  (mod 2^k),

    where the sum runs over defected positions.
    """
    positions = tuple(positions)
    weight = len(positions)
    k = sigma(weight - 1)
    modulus = 1 << k
    roof = zero_defect_positions(weight)
    x_actual = inverse_series_residue(positions, modulus)
    x_roof = inverse_series_residue(roof, modulus)
    perturb = 0
    terms = []
    for j, alpha, delta in defect_monomials(positions):
        term = ((1 << alpha) % modulus) * (((1 << delta) - 1) % modulus) % modulus
        term = term * pow(3, -(j + 1), modulus) % modulus
        terms.append({"j": j, "alpha": alpha, "delta": delta, "term": term})
        perturb = (perturb + term) % modulus
    return {
        "modulus": modulus,
        "x_actual": x_actual,
        "x_roof": x_roof,
        "perturbation": perturb,
        "terms": tuple(terms),
        "matches": (x_actual - x_roof - perturb) % modulus == 0,
    }


def carry_frontier_data(positions) -> dict:
    """Cryptographic carry-frontier quantities for one lattice word.

    The inverse cancellation is roofbits-xbits.  A witness requires at least
    roofbits-floorbits cancellation merely to satisfy the necessary bitlength
    condition.  Positive clearance therefore rules out a witness by bitlength;
    zero is inconclusive because bitlength is only a coarse approximation.
    """
    from cst_necklace import bits_from_positions, necklace_realizers

    positions = tuple(positions)
    weight = len(positions)
    k = sigma(weight - 1)
    bits = bits_from_positions(positions, k)
    realizer = necklace_realizers(bits)[0]
    D = (1 << k) - power3(weight)
    floor = max(1, realizer.q // D)
    defect = defect_realizer_congruence(positions)
    roofbits = defect["x_roof"].bit_length()
    xbits = realizer.x.bit_length()
    floorbits = floor.bit_length()
    cancellation = roofbits - xbits
    required = roofbits - floorbits
    return {
        "positions": positions,
        "length": k,
        "x": realizer.x,
        "floor": floor,
        "roofbits": roofbits,
        "xbits": xbits,
        "floorbits": floorbits,
        "cancellation": cancellation,
        "required": required,
        "clearance": required - cancellation,
    }
