"""Exact renewal/renormalization laws for positive-lift concatenation."""

from __future__ import annotations

from fractions import Fraction


def positive_lift_data(prefix) -> dict:
    """Coefficient and normalized memory of an overcritical positive lift."""
    prefix = tuple(prefix)
    weight = sum(prefix)
    length = len(prefix)
    positions = tuple(i for i, bit in enumerate(prefix) if bit)
    q = sum(3 ** (weight - i) * (1 << p) for i, p in enumerate(positions, 1))
    coefficient = Fraction(3 ** weight, 1 << length)
    memory = Fraction(q, 3 ** weight)
    return {"coefficient": coefficient, "memory": memory, "correction": q}


def renewal_transform(coefficient, prefix_memory, memory, gap) -> dict:
    """Exact memory/gap transformation under prepending a positive lift.

    If C=3^w/2^l>1 is the lift coefficient and the suffix has normalized
    memory M and normalized gap delta=(2^m/3^e)-1, then

        M' = M_P+M/C,
        delta' = (delta-(C-1))/C.
    """
    coefficient = Fraction(coefficient)
    prefix_memory = Fraction(prefix_memory)
    memory = Fraction(memory)
    gap = Fraction(gap)
    new_memory = prefix_memory + memory / coefficient
    new_gap = (gap - (coefficient - 1)) / coefficient
    return {"memory": new_memory, "gap": new_gap}


def exact_renewal_decrement(prefix, target_realizer: int) -> dict:
    """Positive integer realizer/margin decrement for exact renewal.

    Exact regeneration through P into target x satisfies

        (3^w-2^l)x+q_P = 3^w A,

    and the inverse seed is simply x-A.  Thus A is simultaneously the modular
    wrap quotient, the realizer decrement, and (because endpoints are fixed)
    the margin decrement.  If the divisibility or positivity condition fails,
    exact renewal is impossible.
    """
    prefix = tuple(prefix)
    weight = sum(prefix)
    length = len(prefix)
    data = positive_lift_data(prefix)
    height = 3 ** weight - (1 << length)
    modulus = 3 ** weight
    numerator = height * target_realizer + data["correction"]
    divisible = numerator % modulus == 0
    quotient = numerator // modulus if divisible else None
    inverse_seed = target_realizer - quotient if divisible else None
    return {
        "height": height,
        "modulus": modulus,
        "numerator": numerator,
        "divisible": divisible,
        "decrement": quotient,
        "inverse_seed": inverse_seed,
        "positive": bool(divisible and inverse_seed and inverse_seed > 0),
    }


def correction_from_positions(positions) -> int:
    """Positional correction sum for ordered one-positions alpha_i."""
    positions = tuple(positions)
    weight = len(positions)
    return sum(3 ** (weight - i) * (1 << p) for i, p in enumerate(positions, 1))


def decode_correction_positions(weight: int, correction: int) -> tuple:
    """Invert the positional correction sum using exact 2-adic valuations.

    The key point is that the bracketed remaining coefficient is always odd:
    after removing previously decoded terms, the next term has exact binary
    valuation alpha_i because all later terms contain strictly larger powers
    of two.  Hence positional corrections are injective.
    """
    if weight <= 0 or correction <= 0:
        raise ValueError("weight and correction must be positive")
    remaining = correction
    positions = []
    for i in range(1, weight + 1):
        coefficient = 3 ** (weight - i)
        if remaining <= 0:
            raise ValueError("invalid positional correction")
        alpha = (remaining & -remaining).bit_length() - 1
        if positions and alpha <= positions[-1]:
            raise ValueError("positions are not strictly increasing")
        # Coefficient positivity at the step carrying the i-th odd term gives
        # 2^(alpha_i+1)<3^i.  Rejecting violations immediately makes decoding
        # of arbitrary modular candidates almost always constant-time.
        if (1 << (alpha + 1)) >= 3 ** i:
            raise ValueError("position violates coefficient roof")
        positions.append(alpha)
        remaining -= coefficient * (1 << alpha)
        if i < weight and remaining <= 0:
            raise ValueError("correction terminated early")
    if remaining != 0:
        raise ValueError("correction has trailing residue")
    if any(b <= a for a, b in zip(positions, positions[1:])):
        raise ValueError("positions are not strictly increasing")
    return tuple(positions)


def lowbit_filter_coefficients(weight: int, steps: int = 40) -> list:
    """Descending powers 3^(weight-i) modulo 2^64 for the fast filter."""
    modulus = 1 << 64
    steps = min(steps, weight)
    inv3 = pow(3, -1, modulus)
    coefficient = pow(3, weight - 1, modulus)
    out = []
    for _ in range(steps):
        out.append(coefficient)
        coefficient = (coefficient * inv3) & (modulus - 1)
    return out


def passes_lowbit_positional_filter(weight: int, correction: int, steps: int = 40, coefficients=None) -> bool:
    """Necessary low-cost positional filter using arithmetic modulo 2^64.

    For the first 40 positions the coefficient roof forces alpha_i<=62, so
    binary valuations are exactly visible in the low 64 bits.  Every genuinely
    valid positional correction passes; almost all random arithmetic-
    progression candidates are rejected before any large-integer decoding.
    """
    if correction <= 0 or correction % 2 == 0:
        return False
    steps = min(steps, weight)
    modulus = 1 << 64
    remaining = correction & (modulus - 1)
    previous = -1
    for i in range(1, steps + 1):
        if remaining == 0:
            return False
        alpha = (remaining & -remaining).bit_length() - 1
        if alpha <= previous:
            return False
        if alpha >= 64 or (1 << (alpha + 1)) >= 3 ** i:
            return False
        coefficient = coefficients[i - 1] if coefficients is not None else pow(3, weight - i, modulus)
        remaining = (remaining - coefficient * (1 << alpha)) & (modulus - 1)
        previous = alpha
    return True


def positive_uplift_bits_from_positions(length: int, positions) -> tuple | None:
    """Build and validate a coefficient-positive uplift word from positions."""
    positions = tuple(positions)
    if not positions or positions[0] != 0 or positions[-1] >= length:
        return None
    if any(b <= a for a, b in zip(positions, positions[1:])):
        return None
    bits = [0] * length
    for p in positions:
        bits[p] = 1
    bits = tuple(bits)
    weight = 0
    for t, bit in enumerate(bits, 1):
        weight += bit
        if 3 ** weight <= 2 ** t:
            return None
    if 3 ** sum(bits) <= 2 ** length:
        return None
    return bits


def target_uplift_candidates(length: int, weight: int, target_realizer: int) -> list:
    """Exactly enumerate uplift strips hitting a target endpoint residue.

    If Y=q 2^-l mod 3^w equals x, then q lies in the single arithmetic
    progression q=x2^l+t3^w.  The universal memory envelope 0<M<w/2 reduces
    the search to O(w) integers.  Each candidate is decoded by the exact
    2-adic positional decoder and then checked for lattice positivity.
    """
    modulus = 3 ** weight
    residue = (target_realizer * (1 << length)) % modulus
    hits = []
    filter_coefficients = lowbit_filter_coefficients(weight)
    low_modulus = 1 << 64
    low_mask = low_modulus - 1
    low_step = modulus & low_mask
    low_start = residue & low_mask
    # The +2 margin is harmless and makes the strict inequality envelope explicit.
    for wrap in range(weight // 2 + 3):
        # Positivity, parity, and the first forty positional valuations depend
        # only on the low sixty-four bits.  Build the large integer only for
        # the rare candidates passing that necessary filter.
        low_q = (low_start + wrap * low_step) & low_mask
        if not passes_lowbit_positional_filter(weight, low_q, coefficients=filter_coefficients):
            continue
        q = residue + wrap * modulus
        try:
            positions = decode_correction_positions(weight, q)
        except ValueError:
            continue
        bits = positive_uplift_bits_from_positions(length, positions)
        if bits is None or sum(bits) != weight:
            continue
        if correction_from_positions(positions) == q and (endpoint_residue(bits) - target_realizer) % modulus == 0:
            hits.append({
                "bits": bits,
                "positions": positions,
                "correction": q,
                "wrap_quotient": wrap,
                "memory": positive_lift_data(bits)["memory"],
            })
    return hits


def fixed_target_exact_renewal_audit(target_realizer: int, normalized_gap, length_limit: int) -> dict:
    """Audit every coefficient-compatible exact uplift scale through a length.

    Because 0<delta<1 and increasing the weight multiplies the coefficient by
    3, at most one overcritical weight per length can satisfy C-1<delta.  For
    that scale the exact positional decoder reduces all possible target hits
    to O(w) modular wrap candidates.
    """
    from math import floor, log2

    gap = Fraction(normalized_gap)
    rows = []
    hits = []
    compatible_scales = 0
    for length in range(1, length_limit + 1):
        weight = floor(length / log2(3)) + 1
        while 3 ** weight <= 2 ** length:
            weight += 1
        coefficient = Fraction(3 ** weight, 1 << length)
        excess = coefficient - 1
        if excess >= gap:
            continue
        compatible_scales += 1
        candidates = target_uplift_candidates(length, weight, target_realizer)
        scale_hits = []
        for hit in candidates:
            inverse = exact_collision_inverse_seed(target_realizer, coefficient, hit["memory"])
            integral = inverse.denominator == 1
            positive_inverse = integral and inverse > 0
            smaller_inverse = positive_inverse and inverse < target_realizer
            row = {
                "length": length,
                "weight": weight,
                "target": target_realizer,
                "bits": hit["bits"],
                "inverse_seed": inverse,
                "integral_inverse": integral,
                "positive_inverse": positive_inverse,
                "smaller_inverse": smaller_inverse,
                "wrap_quotient": hit["wrap_quotient"],
            }
            scale_hits.append(row)
            hits.append(row)
        rows.append({"length": length, "weight": weight, "hit_count": len(scale_hits)})
    return {
        "target": target_realizer,
        "normalized_gap": gap,
        "length_limit": length_limit,
        "compatible_scales": compatible_scales,
        "hit_count": len(hits),
        "hits": hits,
        "scale_rows": rows,
    }


def renewal_fractional_lattice_data(prefix, target_realizer: int) -> dict:
    """Exact fractional-lattice form of an uplift hit.

    With epsilon=(3^w-2^l)/3^w, exact regeneration into x satisfies

        M_P + epsilon x = A

    for an integer A (the realizer/margin decrement).  Thus the distance from
    this value to the nearest integer is an exact measure of renewal failure.
    """
    data = positive_lift_data(prefix)
    weight = sum(tuple(prefix))
    height = 3 ** weight - (1 << len(tuple(prefix)))
    modulus = 3 ** weight
    epsilon = Fraction(height, modulus)
    value = data["memory"] + epsilon * target_realizer
    floor = value.numerator // value.denominator
    lower = value - floor
    upper = floor + 1 - value
    exact = lower == 0
    return {
        "epsilon": epsilon,
        "value": value,
        "floor": floor,
        "lower_distance": lower,
        "upper_distance": upper,
        "nearest_distance": min(lower, upper),
        "exact": exact,
        "decrement": floor if exact else None,
    }


def exact_margin_transform(coefficient, prefix_memory, endpoint: int, margin: int) -> Fraction:
    """Margin after one exact endpoint-preserving renewal.

    If x=y+G is the suffix realizer and exact regeneration through an uplift
    of coefficient C and normalized memory M_P occurs, then

        G' = (G-(C-1)y-C M_P)/C.

    In particular positive descent inheritance requires the exact cost
    inequality G > (C-1)y+C M_P.
    """
    coefficient = Fraction(coefficient)
    prefix_memory = Fraction(prefix_memory)
    cost = (coefficient - 1) * endpoint + coefficient * prefix_memory
    return (Fraction(margin) - cost) / coefficient


def endpoint_excess_renewal_decrement(coefficient, prefix_memory, memory, gap):
    """Positive decrement of endpoint excess under exact renewal.

    For exact renewal the endpoint y is fixed, while memory and gap transform
    by renewal_transform.  If E=y-M/delta is the continuous endpoint excess
    and c=C-1, then

        E-E' = (c M + C delta M_P)/(delta(delta-c)) > 0

    whenever the concatenation retains positive critical gap delta-c>0.
    """
    coefficient = Fraction(coefficient)
    prefix_memory = Fraction(prefix_memory)
    memory = Fraction(memory)
    gap = Fraction(gap)
    excess = coefficient - 1
    remaining = gap - excess
    if remaining <= 0:
        raise ValueError("uplift does not fit the suffix critical gap")
    decrement = (excess * memory + coefficient * gap * prefix_memory) / (gap * remaining)
    if decrement <= 0:
        raise AssertionError("endpoint excess must strictly decrease")
    return decrement


def exact_collision_inverse_seed(suffix_realizer: int, coefficient, prefix_memory):
    """Exact inverse affine seed in the collision/reset branch."""
    return Fraction(suffix_realizer, Fraction(coefficient)) - Fraction(prefix_memory)


def wrapped_realizer_formula(suffix_realizer: int, wrap_quotient: int, suffix_length: int, coefficient, prefix_memory):
    """Exact concatenated realizer for wrap quotient t.

    If the intermediate state is x_B+t2^m, then

        x = (x_B+t2^m)/C - M_P.
    """
    return Fraction(
        suffix_realizer + wrap_quotient * (1 << suffix_length),
        Fraction(coefficient),
    ) - Fraction(prefix_memory)


def endpoint_residue(prefix) -> int:
    """Least positive residue q 2^-l modulo 3^w for a lift prefix."""
    data = positive_lift_data(prefix)
    prefix = tuple(prefix)
    weight = sum(prefix)
    modulus = 3 ** weight
    residue = (data["correction"] * pow(1 << len(prefix), -1, modulus)) % modulus
    return residue or modulus


def exact_collision_congruence(prefix, suffix_realizer: int) -> dict:
    """Ternary congruence required for exact renewal collision.

    Exact collision requires 2^l x_B = q+3^w x.  Therefore

        x_B = q 2^-l (mod 3^w).

    When x_B<3^w, this modular condition is the exact equality x_B=Y_P.
    """
    residue = endpoint_residue(prefix)
    modulus = 3 ** sum(tuple(prefix))
    return {
        "endpoint_residue": residue,
        "modulus": modulus,
        "congruent": suffix_realizer % modulus == residue,
        "exact_small_hit": suffix_realizer == residue and suffix_realizer < modulus,
    }


def exact_margin_congruence(prefix, endpoint: int, margin: int) -> dict:
    """Ternary congruence for exact renewal expressed about the endpoint.

    If the suffix realizer is x_B=y+G and the uplift endpoint residue is Y_P,
    exact regeneration requires

        y+G = Y_P (mod 3^w).

    In the endpoint-shadow case Y_P=y, this is G=0 (mod 3^w), so every margin
    0<G<3^w is rigidly excluded.
    """
    cong = exact_collision_congruence(prefix, endpoint + margin)
    modulus = cong["modulus"]
    endpoint_shadow = cong["endpoint_residue"] == endpoint % modulus
    return {
        **cong,
        "endpoint": endpoint,
        "margin": margin,
        "endpoint_shadow": endpoint_shadow,
        "shadow_excludes_margin": endpoint_shadow and 0 < margin < modulus,
    }


def split_renewal_data(bits, cut: int) -> dict:
    """Exact universal renewal alternative at one split of a parity word.

    For W=P+B with cut len(P), the intermediate state v satisfies either
    exact regeneration v=x_B or the modular lower bound

        x >= (2^m+1)/C_P-M_P.

    This uses only the affine prefix law and uniqueness of the least suffix
    realizer modulo 2^m.
    """
    from cst_concat import word_realizer

    bits = tuple(bits)
    if not 1 <= cut < len(bits):
        raise ValueError("cut must be interior")
    prefix = bits[:cut]
    suffix = bits[cut:]
    full = word_realizer(bits)
    rsuf = word_realizer(suffix)
    pdata = positive_lift_data(prefix)
    coefficient = pdata["coefficient"]
    memory = pdata["memory"]
    weight = sum(prefix)
    numerator = (3 ** weight) * full.x + pdata["correction"]
    if numerator % (1 << cut):
        raise AssertionError("prefix affine value is not integral")
    state = numerator // (1 << cut)
    difference = state - rsuf.x
    if difference % (1 << len(suffix)):
        raise AssertionError("intermediate state is not a suffix realizer")
    quotient = difference // (1 << len(suffix))
    threshold = Fraction((1 << len(suffix)) + 1, coefficient) - memory
    return {
        "x": full.x,
        "state": state,
        "x_suffix": rsuf.x,
        "wrap_quotient": quotient,
        "coefficient": coefficient,
        "memory": memory,
        "threshold": threshold,
        "exact_regeneration": quotient == 0,
        "alternative_holds": quotient == 0 or Fraction(full.x) >= threshold,
        "realizer_formula": Fraction(rsuf.x + quotient * (1 << len(suffix)), coefficient) - memory,
        "formula_matches": Fraction(rsuf.x + quotient * (1 << len(suffix)), coefficient) - memory == full.x,
    }


def repeated_exact_collision_transform(prefix, suffix_realizer: int, repetitions: int) -> Fraction:
    """Closed form for repeated exact collisions through one fixed uplift.

    If T(x)=x/C-M_P, then with S=M_P/(1-1/C)=q_P/(3^w-2^l),

        T^r(x) = (x+S)/C^r - S.

    Equivalently T^r(x)=(2^{lr}(x+S))/3^{wr}-S as a rational number.
    """
    data = positive_lift_data(prefix)
    coefficient = data["coefficient"]
    memory = data["memory"]
    fixed_shift = memory / (1 - Fraction(1, coefficient))
    return (Fraction(suffix_realizer) + fixed_shift) / (coefficient ** repetitions) - fixed_shift


def exact_110_repetition_depth(suffix_realizer: int) -> int:
    """Number of exact repeated 110 uplifts possible for a realizer.

    One 110 block has C=9/8 and S=5, hence r exact repetitions are exactly
    equivalent to 9^r dividing x+5.
    """
    value = suffix_realizer + 5
    depth = 0
    power = 9
    while value % power == 0:
        depth += 1
        power *= 9
    return depth


def exact_110_repetition_seed(suffix_realizer: int, repetitions: int) -> int:
    """Exact realizer after r repeated 110 uplifts, when integrality holds."""
    if repetitions > exact_110_repetition_depth(suffix_realizer):
        raise ValueError("requested repetitions exceed the exact 9-adic depth")
    return ((8 ** repetitions) * (suffix_realizer + 5)) // (9 ** repetitions) - 5


def repeated_exact_collision_congruence(prefix, repetitions: int) -> dict:
    """Nested ternary residue class for repeated exact uplift collisions.

    Unrolling T(x)=(2^l x-q)/3^w for r repetitions gives

        3^(wr) x_r = 2^(lr) x_0 - q G_r,
        G_r=(3^(wr)-2^(lr))/(3^w-2^l).

    Hence exact r-fold regeneration is possible only in the single residue
    class x_0 = q G_r 2^(-lr) modulo 3^(wr).
    """
    data = positive_lift_data(prefix)
    length = len(tuple(prefix))
    weight = sum(tuple(prefix))
    defect = 3 ** weight - 2 ** length
    power3 = 3 ** (weight * repetitions)
    power2 = 2 ** (length * repetitions)
    geometric = (power3 - power2) // defect
    residue = (data["correction"] * geometric * pow(power2, -1, power3)) % power3
    return {
        "modulus": power3,
        "residue": residue or power3,
        "geometric": geometric,
        "correction_multiple": data["correction"] * geometric,
        "power2": power2,
    }


def uplift_renewal_center(prefix) -> Fraction:
    """Rational/3-adic center of the exact inverse renewal homothety.

    For an overcritical uplift P, define Xi=-q_P/(3^w-2^l).  If C=3^w/2^l,
    the exact inverse collision map is the pure homothety

        x'-Xi=(x-Xi)/C.

    The same center controls margin cost through (C-1)(y-Xi).
    """
    prefix = tuple(prefix)
    denominator = 3 ** sum(prefix) - (1 << len(prefix))
    if denominator <= 0:
        raise ValueError("prefix is not overcritical")
    return Fraction(-positive_lift_data(prefix)["correction"], denominator)


def repeated_exact_collision_adic_residue(prefix, repetitions: int) -> dict:
    """Stable 3-adic residue governing repeated exact renewal.

    For one uplift P, with denominator H=3^w-2^l, the nested repetition
    congruence simplifies modulo 3^(wr) to the r-independent form

        x0 = -q_P/H  (mod 3^(wr)).

    Thus repeated exact regeneration is controlled by one fixed 3-adic integer
    Xi_P=-q_P/H rather than by a congruence that changes shape with r.
    """
    prefix = tuple(prefix)
    length = len(prefix)
    weight = sum(prefix)
    data = positive_lift_data(prefix)
    modulus = 3 ** (weight * repetitions)
    denominator = 3 ** weight - (1 << length)
    if denominator <= 0 or denominator % 3 == 0:
        raise ValueError("uplift denominator is not an overcritical 3-adic unit")
    residue = (-data["correction"] * pow(denominator, -1, modulus)) % modulus
    return {
        "residue": residue or modulus,
        "least_residue_zero_based": residue,
        "modulus": modulus,
        "denominator": denominator,
    }


def repeated_exact_collision_realizer_floor(prefix, repetitions: int) -> Fraction:
    """Elementary exponential positive-seed floor for repeated exact renewal.

    Clearing the denominator in x0=Xi_P (mod 3^(wr)) gives

        H x0 + q_P = 3^(wr) A,   H=3^w-2^l,

    with A a positive integer because both H x0 and q_P are positive.  Hence
    once 3^(wr)>q_P,

        x0 >= (3^(wr)-q_P)/H.

    Divisibility restrictions on A can only raise this real-valued floor.
    """
    prefix = tuple(prefix)
    weight = sum(prefix)
    length = len(prefix)
    modulus = 3 ** (weight * repetitions)
    correction = positive_lift_data(prefix)["correction"]
    denominator = 3 ** weight - (1 << length)
    if modulus <= correction:
        return Fraction(0)
    return Fraction(modulus - correction, denominator)


def repeated_exact_collision_integer_seed(prefix, suffix_realizer: int, repetitions: int) -> int | None:
    """Integer r-fold exact collision seed, or None if the residue class fails."""
    cong = repeated_exact_collision_congruence(prefix, repetitions)
    if suffix_realizer % cong["modulus"] != cong["residue"] % cong["modulus"]:
        return None
    data = positive_lift_data(prefix)
    numerator = cong["power2"] * suffix_realizer - cong["correction_multiple"]
    if numerator % cong["modulus"]:
        raise AssertionError("exact collision congruence failed")
    return numerator // cong["modulus"]


def repeated_110_centered_pair(cofactor: int, repetitions: int) -> tuple[int, int]:
    """Parametric exact repeated-110 collision pair.

    Exact r-fold regeneration requires x0+5=9^r u.  The centered homothety
    then gives x_r+5=8^r u, hence

        x0=9^r u-5,   x_r=8^r u-5.

    Odd realizers force the cofactor u to be even.
    """
    if cofactor <= 0:
        raise ValueError("cofactor must be positive")
    return (9 ** repetitions) * cofactor - 5, (8 ** repetitions) * cofactor - 5


def repeated_110_centered_state(cofactor: int, repetitions: int, blocks: int) -> int:
    """Intermediate exact state after j blocks of the (110)^r chain.

    Starting from the inverse seed 8^r u-5, block j has endpoint

        9^j 8^(r-j) u - 5.

    The parity pattern (110)^r is automatic for positive even u.
    """
    if not 0 <= blocks <= repetitions:
        raise ValueError("block count out of range")
    return (9 ** blocks) * (8 ** (repetitions - blocks)) * cofactor - 5


def repeated_110_gap(delta: Fraction, repetitions: int) -> Fraction:
    """Normalized gap after r exact/renewal prepends of the uplift 110."""
    return Fraction(8, 9) ** repetitions * (delta + 1) - 1


def max_repeated_110_by_gap(delta: Fraction) -> int:
    """Maximum r for which r repetitions of uplift 110 keep positive final gap."""
    count = 0
    while repeated_110_gap(delta, count + 1) > 0:
        count += 1
    return count


def completion_realizer_data(prefix) -> dict:
    """Exact relationship between a positive strip P and its completion P0.

    If x_P is the least realizer of P and v_P its endpoint, then the least
    realizer of the first-crossing completion P0 is

        x_(P0)=x_P+(v_P mod 2) 2^len(P).

    The completed endpoint is (v_P+(v_P mod 2)3^w)/2.
    """
    from cst_concat import word_realizer

    data = positive_lift_data(prefix)
    length = len(tuple(prefix))
    weight = sum(tuple(prefix))
    prefix_realizer = word_realizer(tuple(prefix)).x
    numerator = (3 ** weight) * prefix_realizer + data["correction"]
    if numerator % (1 << length):
        raise AssertionError("prefix endpoint is not integral")
    prefix_endpoint = numerator // (1 << length)
    eps = prefix_endpoint & 1
    completed_endpoint = (prefix_endpoint + eps * (3 ** weight)) // 2
    return {
        "prefix_realizer": prefix_realizer,
        "prefix_endpoint": prefix_endpoint,
        "epsilon": eps,
        "completion_realizer": prefix_realizer + eps * (1 << length),
        "completion_endpoint": completed_endpoint,
    }
