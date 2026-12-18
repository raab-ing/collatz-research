"""Reproducible inverse-floor/candidate-bound layer certificate scan."""


def scan_q0_crossing(radius: int = 10**11, weight_stop: int = 190537) -> dict:
    """Incrementally evaluate exact q0/D until it first reaches radius.

    The recurrence is Q(d)=3Q(d-1)+2^floor((d-1)log_2 3).  After the
    power-of-three update, bit_length(3^d)=floor(d log_2 3)+1 is the exact
    coefficient-crossing length.  Only integer arithmetic is used.
    """
    q = 0
    p3 = 1
    for weight in range(1, weight_stop + 1):
        q = 3 * q + (1 << (p3.bit_length() - 1))
        p3 *= 3
        length = p3.bit_length()
        denominator = (1 << length) - p3
        if q >= radius * denominator:
            return {
                "n": weight - 1,
                "weight": weight,
                "length": length,
                "q0_over_D_floor": q // denominator,
                "radius": radius,
            }
    return {"first_below_or_equal_stop": weight_stop, "radius": radius}
