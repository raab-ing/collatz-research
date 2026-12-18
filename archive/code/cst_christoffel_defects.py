"""Perturbative Christoffel defect identities for positional correction sums."""

def positional_correction(positions, weight):
    d = weight
    return sum(pow(3, d - 1 - j) * (1 << p) for j, p in enumerate(positions))


def defect_monomial_expansion(sturmian_positions, mechanical_positions, weight):
    """Exact signed monomials caused by unit positional defects.

    If only position j changes from p to p+1, the correction changes by
    +3^(d-1-j) 2^p. A shift p to p-1 gives the negative of the same monomial.
    The total difference is exactly the sum of these independent terms.
    """
    terms = []
    for j, (actual, reference) in enumerate(zip(sturmian_positions, mechanical_positions)):
        delta = actual - reference
        if delta == 0:
            continue
        if abs(delta) != 1:
            raise ValueError("only unit defects are supported")
        base = min(actual, reference)
        sign = 1 if delta == 1 else -1
        terms.append((j, sign, weight - 1 - j, base))
    return tuple(terms)


def evaluate_defect_monomials(terms):
    return sum(sign * pow(3, a) * (1 << b) for _, sign, a, b in terms)
