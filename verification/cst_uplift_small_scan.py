"""Small-seed inverse scan for positive overcritical uplift blocks."""


def is_overcritical_scale(length: int, weight: int) -> bool:
    """Whether 2^length < 3^weight < 2^(length+1)."""
    return (1 << length) < 3 ** weight < (1 << (length + 1))


def scan_positive_uplifts_below(length: int, weight: int, limit: int):
    """Find odd seeds below limit whose first length parity bits form a positive uplift.

    A positive uplift strip has proper inverse coefficients 3^w/2^t>1 and final
    overcritical scale 2^length<3^weight<2^(length+1).  Equivalently, appending
    one zero produces an ordinary coefficient-positive first-crossing word.
    """
    if not is_overcritical_scale(length, weight):
        raise ValueError("not an overcritical uplift scale")
    powers3 = [1]
    for _ in range(weight + 1):
        powers3.append(powers3[-1] * 3)
    hits = []
    for seed in range(1, limit + 1, 2):
        value = seed
        wt = 0
        bits = []
        ok = True
        for t in range(length):
            bit = value & 1
            bits.append(bit)
            wt += bit
            pl = t + 1
            if wt > weight or wt + (length - pl) < weight:
                ok = False
                break
            if pl < length and not powers3[wt] > (1 << pl):
                ok = False
                break
            value = (3 * value + 1) // 2 if bit else value // 2
        if ok and wt == weight:
            hits.append({"seed": seed, "endpoint": value, "bits": "".join(map(str, bits))})
    return hits
