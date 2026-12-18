"""Replay Applegate–Lagarias Tables 1–3 and Caraiani's 5x+1 comparison."""

import json
from fractions import Fraction

from descent import certificate


# Each row gives the residue, depth, coefficient numerator, terminal value
# for the first eligible start, and multipliers keyed by completed T steps.
# Source: https://arxiv.org/pdf/math/0411140v2, pp. 6–7.
ROWS = [
    (0, 1, 1, 1, {}),
    (1, 2, 3, 4, {}),
    (3, 4, 9, 2, {}),
    (11, 5, 27, 10, {}),
    (27, 7, 117, 25, {1: 13}),
    (91, 8, 225, 80, {0: 25}),
    (219, 8, 243, 209, {}),
    (59, 7, 81, 38, {}),
    (123, 8, 189, 91, {0: 7}),
    (251, 8, 207, 203, {0: 23}),
    (7, 6, 45, 5, {0: 5}),
    (39, 7, 105, 32, {0: 35}),
    (103, 9, 351, 71, {2: 13}),
    (359, 9, 315, 221, {0: 35}),
    (231, 8, 135, 122, {0: 5}),
    (23, 5, 27, 20, {}),
    (15, 7, 81, 10, {}),
    (79, 8, 243, 76, {}),
    (207, 8, 225, 182, {0: 5, 1: 5}),
    (47, 7, 117, 43, {0: 13}),
    (111, 7, 99, 86, {0: 11}),
    (31, 6, 33, 16, {0: 11}),
    (63, 7, 99, 49, {0: 11}),
    (127, 8, 129, 64, {0: 43}),
    (255, 9, 387, 193, {0: 43}),
    (511, 10, 783, 391, {1: 29}),
    (1023, 11, 1089, 544, {0: 11, 5: 11}),
    (2047, 12, 3267, 1633, {0: 11, 5: 11}),
]


# Table 3 writes each multiplier as 2^(-k) times a product of
# g(i) = (3*i + 2)/(2*i + 1). Each listed index contributes one factor.
MEMBERSHIP = {
    5: (2, [3, 3, 5, 8, 27, 32, 41]),
    7: (2, [3, 8, 11, 71, 99, 107, 123, 132]),
    11: (2, [3, 3, 8, 11, 71, 99, 107, 123, 132]),
    13: (3, [3, 3, 5, 5, 5, 8, 8, 11, 71, 99, 107, 123, 132]),
    23: (5, [3, 8, 11, 15, 45, 51, 68, 71, 99, 99, 107, 117, 123, 132, 132, 176]),
    29: (5, [3, 3, 3, 3, 5, 5, 8, 8, 9, 12, 27, 27, 32, 32, 41, 41]),
    43: (11, [3, 3, 3, 3, 3, 5, 5, 8, 8, 8, 9, 11, 12, 27, 27, 32, 32,
              41, 41, 71, 99, 101, 107, 114, 123, 132, 152]),
}


def smooth_base_cases():
    """Reconstruct the increasing-prime induction at the end of section 4."""
    # 2 = g(0). The certificates for 5, 7 and 11 are checked in replay().
    established = [2, 5, 7, 11]
    first_indices = {}
    largest_n = longest_orbit = 0
    for prime in range(13, 400, 2):
        if prime % 3 == 0 or any(prime % p == 0 for p in established):
            continue
        residue = -pow(prime, -1, 9) % 9
        # The paper uses verified shortcut orbits for n below 10^5.
        for index, n in enumerate(range(residue, 10**5, 9)):
            u = (2 * n * prime - 1) // 3
            remaining = u
            for p in established:
                while remaining % p == 0:
                    remaining //= p
            if remaining == 1:
                break
        else:
            raise ValueError(f"No smooth witness for {prime}")
        if u % 2 != 1 or (3 * u + 1) // 2 != n * prime:
            raise ValueError(f"Invalid inverse step for {prime}")
        x = n
        for time in range(1001):
            if x == 1:
                break
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        else:
            raise ValueError(f"No verified orbit to 1 for n={n}")
        established.append(prime)
        first_indices[prime] = index
        largest_n = max(largest_n, n)
        longest_orbit = max(longest_orbit, time)
    return {"first_k_by_prime": first_indices, "largest_n": largest_n,
            "longest_shortcut_time_to_1": longest_orbit}


def five_x_plus_one_example():
    # Expand the 1/13 identity in Caraiani's Table 1 by substituting the
    # preceding identities for 1/3, 1/7, and 1/11. Each quotient is T(x)/x.
    value = Fraction(1, 2**12)
    indices = [1, 1, 1, 3, 5, 6]
    for i in indices:
        value *= Fraction(5*i + 3, 2*i + 1)
    orbit = [13]
    for _ in range(7):
        x = orbit[-1]
        orbit.append((5*x + 1) // 2 if x % 2 else x // 2)
    if value != Fraction(1, 13) or orbit[-1] != 13 or 1 in orbit:
        raise ValueError("The certificate or the seven-step 5x+1 orbit disagrees")
    return {
        "source": "https://www.ma.imperial.ac.uk/~acaraian/papers/semigroups.pdf#page=7",
        "theorem": "Theorem 3.1 gives membership of 1/n for every positive n.",
        "generator": "g(i) = (5i+3)/(2i+1)",
        "halvings": 12,
        "generator_indices": indices,
        "product": str(value),
        "actual_shortcut_orbit": orbit,
    }


def replay():
    covered = set()
    without_multipliers = set()
    worst = Fraction(0)
    for residue, depth, numerator, endpoint, multipliers in ROWS:
        modulus = 2**depth
        start = residue if residue >= 2 else residue + modulus
        # Represent every input as start + modulus*h, h >= 0. After each
        # operation its value is constant + slope*h, with integer coefficients.
        constant, slope = start, modulus
        for step in range(depth):
            factor = multipliers.get(step, 1)
            constant *= factor
            slope *= factor
            if slope % 2:
                raise ValueError(f"Nonuniform parity in class {residue} at step {step}")
            if constant % 2:
                constant = 3 * constant + 1
                slope *= 3
            constant //= 2
            slope //= 2
        if (constant, slope) != (endpoint, numerator):
            raise ValueError(f"Endpoint or coefficient mismatch in class {residue} mod {modulus}")
        # An affine quotient on h >= 0 has its supremum at zero or infinity.
        worst = max(worst, Fraction(constant, start), Fraction(slope, modulus))
        lifts = set(range(residue, 4096, modulus))
        if covered & lifts:
            raise ValueError(f"Overlapping rows at residue {residue} mod {modulus}")
        covered.update(lifts)
        if not multipliers:
            without_multipliers.update(lifts)
    survivors = set(certificate(12)["whole_surviving_classes"])
    if without_multipliers & survivors:
        raise ValueError("A purported shortcut-only descent covers a depth-12 survivor")
    printed_symbolic_products = {}
    for multiplier, (halvings, indices) in MEMBERSHIP.items():
        value = Fraction(1, 2**halvings)
        for index in indices:
            value *= Fraction(3 * index + 2, 2 * index + 1)
        printed_symbolic_products[multiplier] = str(value)
        if multiplier == 13:
            # Both displayed products use g(5)^3. Removing two factors gives 13.
            value /= Fraction(17, 11)**2
        if value != multiplier:
            raise ValueError(f"Incorrect membership certificate for {multiplier}: {value}")
    return {
        "source": "https://arxiv.org/pdf/math/0411140v2",
        "table_rows": len(ROWS),
        "depth_12_classes_covered": len(covered),
        "omitted_residues": sorted(set(range(4096)) - covered),
        "worst_endpoint_over_start": str(worst),
        "classes_in_rows_using_no_multipliers": len(without_multipliers),
        "classes_in_rows_using_multipliers": len(covered - without_multipliers),
        "genuine_depth_12_surviving_classes_covered_by_modified_paths": len(covered & survivors),
        "table_3_symbolic_products_as_printed": printed_symbolic_products,
        "verified_multipliers_after_correcting_the_row_for_13": sorted(MEMBERSHIP),
        "table_3_expanded_product_as_printed_for_43": str(43 * Fraction(83, 87)**2),
        "section_4_smooth_base_cases": smooth_base_cases(),
        "caraiani_5x_plus_1_table_1": five_x_plus_one_example(),
    }


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
