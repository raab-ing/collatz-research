"""Variable-uplift exact-renewal exclusion certificates."""

import math
from fractions import Fraction

from cst_necklace import necklace_realizers
from cst_uplift_small_scan import scan_positive_uplifts_below


def compatible_uplift_scales(delta: Fraction, length_bound: int):
    """Overcritical scales whose uplift excess is below the remaining gap."""
    out = []
    for length in range(1, length_bound + 1):
        weight = math.floor(length / math.log2(3)) + 1
        while 3 ** weight <= (1 << length):
            weight += 1
        while weight > 0 and 3 ** (weight - 1) > (1 << length):
            weight -= 1
        if not ((1 << length) < 3 ** weight < (1 << (length + 1))):
            continue
        coefficient = Fraction(3 ** weight, 1 << length)
        if coefficient < 1 + delta:
            out.append((length, weight))
    return out


def renewal_exclusion_certificate(bits, length_bound=1000):
    """Scan all compatible variable uplift scales for exact regeneration."""
    bits = tuple(map(int, bits)) if not isinstance(bits, tuple) else bits
    realizer = necklace_realizers(bits)[0]
    target = realizer.x
    length = len(bits)
    weight = sum(bits)
    delta = Fraction((1 << length) - 3 ** weight, 3 ** weight)
    rows = []
    for uplift_length, uplift_weight in compatible_uplift_scales(delta, length_bound):
        hits = scan_positive_uplifts_below(uplift_length, uplift_weight, target)
        rows.append({
            "uplift_length": uplift_length,
            "uplift_weight": uplift_weight,
            "hits": hits,
            "exact_hits": [h for h in hits if h["endpoint"] == target],
        })
    small_hits = [
        {"uplift_length": row["uplift_length"], "uplift_weight": row["uplift_weight"], **hit}
        for row in rows for hit in row["hits"]
    ]
    exact_hits = [
        {"uplift_length": row["uplift_length"], "uplift_weight": row["uplift_weight"], **hit}
        for row in rows for hit in row["exact_hits"]
    ]
    return {
        "word": "".join(map(str, bits)),
        "length": length,
        "weight": weight,
        "target_realizer": target,
        "scan_length_bound": length_bound,
        "compatible_scale_count": len(rows),
        "small_uplift_realizer_hits": small_hits,
        "exact_hits": exact_hits,
        "exact_regeneration_possible": bool(exact_hits),
    }


def positive_prefix_until_failure(seed: int, cap: int = 1000):
    """Initial accelerated-Collatz parity prefix until coefficient failure."""
    value = seed
    weight = 0
    bits = []
    states = []
    for t in range(1, cap + 1):
        bit = value & 1
        bits.append(bit)
        weight += bit
        if 3 ** weight < (1 << t):
            return {
                "seed": seed,
                "bits": bits,
                "states": states,
                "failure_length": t,
                "last_positive_length": t - 1,
            }
        value = (3 * value + 1) // 2 if bit else value // 2
        states.append(value)
    raise ValueError("coefficient failure not reached before cap")


def fixed_target_renewal_audit(target: int, max_coefficient=None):
    """Unconditional exact-renewal audit for a fixed target realizer.

    Exact regeneration requires an uplifted seed x'<target.  Each fixed odd
    seed has a finite initial positive-coefficient prefix; once the first
    coefficient failure occurs, no longer initial uplift can use that seed.
    Hence scanning these finitely many initial prefixes is a complete
    variable-uplift audit, with no artificial length cutoff.
    """
    rows = []
    exact = []
    max_positive = 0
    for seed in range(1, target, 2):
        data = positive_prefix_until_failure(seed)
        max_positive = max(max_positive, data["last_positive_length"])
        # Check every overcritical positive prefix of this fixed seed.  The
        # endpoint after length l is states[l-1].
        weight = 0
        for t, bit in enumerate(data["bits"][:-1], 1):  # omit failed prefix
            weight += bit
            if not ((1 << t) < 3 ** weight):
                continue
            endpoint = data["states"][t - 1]
            if max_coefficient is not None and not (3 ** weight) < max_coefficient * (1 << t):
                continue
            row = {
                "seed": seed,
                "uplift_length": t,
                "uplift_weight": weight,
                "endpoint": endpoint,
                "bits": "".join(map(str, data["bits"][:t])),
            }
            rows.append(row)
            if endpoint == target:
                exact.append(row)
    return {
        "target": target,
        "max_coefficient": str(max_coefficient) if max_coefficient is not None else None,
        "max_positive_prefix_length": max_positive,
        "positive_uplift_prefixes": rows,
        "exact_hits": exact,
        "exact_regeneration_possible": bool(exact),
    }

def fixed_target_seed_certificate(target: int, max_coefficient=None):
    """Create an independently checkable finite inverse-seed certificate."""
    seed_rows = []
    compatible = []
    exact = []
    for seed in range(1, target, 2):
        data = positive_prefix_until_failure(seed)
        failure_length = data["failure_length"]
        failure_weight = sum(data["bits"])
        seed_row = {
            "seed": seed,
            "failure_length": failure_length,
            "failure_weight": failure_weight,
            "failure_numerator": 3 ** failure_weight,
            "failure_denominator": 1 << failure_length,
            "last_positive_length": data["last_positive_length"],
            "bits_through_failure": "".join(map(str, data["bits"])),
        }
        seed_rows.append(seed_row)
        weight = 0
        for t, bit in enumerate(data["bits"][:-1], 1):
            weight += bit
            if not ((1 << t) < 3 ** weight):
                continue
            if max_coefficient is not None and not (3 ** weight) < max_coefficient * (1 << t):
                continue
            row = {
                "seed": seed,
                "uplift_length": t,
                "uplift_weight": weight,
                "endpoint": data["states"][t - 1],
                "bits": "".join(map(str, data["bits"][:t])),
            }
            compatible.append(row)
            if row["endpoint"] == target:
                exact.append(row)
    return {
        "target": target,
        "max_coefficient": str(max_coefficient) if max_coefficient is not None else None,
        "seed_rows": seed_rows,
        "compatible_positive_prefixes": compatible,
        "exact_hits": exact,
        "exact_regeneration_possible": bool(exact),
    }


def verify_fixed_target_seed_certificate(certificate) -> bool:
    """Verify seed bits, first coefficient failures, endpoints, and hit list."""
    target = certificate["target"]
    max_coefficient = Fraction(certificate["max_coefficient"]) if certificate["max_coefficient"] else None
    compatible_rebuilt = []
    exact_rebuilt = []
    for row in certificate["seed_rows"]:
        seed = row["seed"]
        bits = tuple(map(int, row["bits_through_failure"]))
        value = seed
        states = []
        weight = 0
        for t, bit in enumerate(bits, 1):
            if bit != (value & 1):
                return False
            weight += bit
            if t < len(bits) and 3 ** weight <= (1 << t):
                return False
            value = (3 * value + 1) // 2 if bit else value // 2
            states.append(value)
        if weight != row["failure_weight"] or len(bits) != row["failure_length"]:
            return False
        if 3 ** weight >= (1 << len(bits)):
            return False
        weight = 0
        for t, bit in enumerate(bits[:-1], 1):
            weight += bit
            if not ((1 << t) < 3 ** weight):
                continue
            if max_coefficient is not None and not (3 ** weight) < max_coefficient * (1 << t):
                continue
            hit = {
                "seed": seed,
                "uplift_length": t,
                "uplift_weight": weight,
                "endpoint": states[t - 1],
                "bits": "".join(map(str, bits[:t])),
            }
            compatible_rebuilt.append(hit)
            if hit["endpoint"] == target:
                exact_rebuilt.append(hit)
    return (
        compatible_rebuilt == certificate["compatible_positive_prefixes"]
        and exact_rebuilt == certificate["exact_hits"]
        and bool(exact_rebuilt) == certificate["exact_regeneration_possible"]
    )

