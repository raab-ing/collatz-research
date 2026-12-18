"""Interval certificate for nonvanishing of the limiting terminal-edge factor.

This is conditional on the same lattice conditioned local limit theorem used
for the endpoint-gap ratio convergence.  The harmonic undershoot inequalities
and all finite arithmetic here are certified by outward-rounded intervals.
"""

import json
import time
from pathlib import Path

import mpmath as mp


def interval_pair(value):
    return [mp.nstr(mp.mpf(value.a), 30), mp.nstr(mp.mpf(value.b), 30)]


def complex_pair(z):
    return {
        "real": interval_pair(z.real),
        "imag": interval_pair(z.imag),
        "abs": interval_pair(abs(z)),
    }


def inverse_phase(base, length, iv):
    modulus = 2 ** length
    inverse = pow(base, -1, modulus)
    x = iv.mpf(inverse) / iv.mpf(modulus)
    angle = 2 * iv.pi * x
    return iv.mpc(iv.cos(angle), -iv.sin(angle))


def psi_interval(s, iv):
    inner = iv.mpc(0, 0)
    for m in range(2, s + 1):
        inner += inverse_phase(9, m, iv)
    outer = inverse_phase(3, s + 1, iv)
    return -outer * inner / iv.mpf(s - 1)


def psi_original_numeric(s):
    import cmath
    import math
    modulus = 2 ** (s + 1)
    inv27 = pow(27, -1, modulus)
    total = 0j
    for g2 in range(1, s):
        numerator = 2 ** s + 3 * 2 ** g2 + 9
        residue = (numerator * inv27) % modulus
        total += cmath.exp(-2j * math.pi * residue / modulus)
    return total / (s - 1)


def harmonic_bounds(iv):
    alpha = iv.mpf(("1.58", "1.59"))
    rho = 1 / alpha
    q = 1 - rho

    def lower(s):
        return rho**2 * q ** (s - 2) * (s + 1 - 2 * alpha) / alpha

    def upper(s):
        return rho**2 * q ** (s - 2) * (s - alpha)

    return alpha, rho, q, lower, upper


def geometric_tail_after_40(iv, alpha, rho, q):
    # For s>=41, use |Psi(s)|<=1.  Thus the termwise bound is
    # (s-1)U(s)=rho^2 q^(s-2)(s-1)(s-alpha).  With n=s-2,
    # (s-1)(s-alpha)=n^2+(3-alpha)n+(2-alpha), and n starts at 39.
    N = 39
    one_minus = 1 - q
    f0 = q**N / one_minus
    f1 = q**N * (N - (N - 1) * q) / one_minus**2
    f2 = (
        q**N
        * (N * N * one_minus**2 + 2 * q * N * one_minus + q * (1 + q))
        / one_minus**3
    )
    return rho**2 * (f2 + (3 - alpha) * f1 + (2 - alpha) * f0)


def certificate():
    mp.iv.dps = 100
    iv = mp.iv

    lower_witness = 3**50 - 2**79
    upper_witness = 2**159 - 3**100
    if lower_witness <= 0 or upper_witness <= 0:
        raise AssertionError("alpha enclosure witnesses failed")

    alpha, rho, q, lower, upper = harmonic_bounds(iv)
    psi3 = psi_interval(3, iv)
    psi4 = psi_interval(4, iv)

    # Derivative monotonicity certificate for the two-channel quadratic form.
    p3 = abs(psi3)
    p4 = abs(psi4)
    dot = (psi3 * iv.mpc(psi4.real, -psi4.imag)).real
    c = dot / (p3 * p4)
    x_lower = 2 * lower(3) * p3
    x_upper = 2 * upper(3) * p3
    y_lower = 3 * lower(4) * p4
    y_upper = 3 * upper(4) * p4

    dx_min = 2 * x_lower + 2 * c.a * y_upper
    dy_min = 2 * y_lower + 2 * c.a * x_upper
    monotone_positive = float(dx_min.a) > 0 and float(dy_min.a) > 0 and float(c.b) < 0

    dominant = 2 * lower(3) * psi3 + 3 * lower(4) * psi4
    dominant_abs = abs(dominant)

    finite_tail = iv.mpf(0)
    finite_rows = []
    for s in range(5, 41):
        ps = psi_interval(s, iv)
        magnitude = abs(ps)
        weight_upper = upper(s)
        contribution = (s - 1) * weight_upper * magnitude
        finite_tail += contribution
        finite_rows.append({
            "s": s,
            "psi": complex_pair(ps),
            "upper_weight_interval": interval_pair(weight_upper),
            "magnitude_contribution_upper_interval": interval_pair(contribution),
        })

    infinite_tail = geometric_tail_after_40(iv, alpha, rho, q)
    tail = finite_tail + infinite_tail
    margin = dominant_abs - tail

    closed_form_validation_failures = []
    for s in range(3, 31):
        interval_value = psi_interval(s, iv)
        reference = psi_original_numeric(s)
        midpoint = complex(
            (float(mp.mpf(interval_value.real.a)) + float(mp.mpf(interval_value.real.b))) / 2,
            (float(mp.mpf(interval_value.imag.a)) + float(mp.mpf(interval_value.imag.b))) / 2,
        )
        width = max(
            float(mp.mpf(interval_value.real.b)) - float(mp.mpf(interval_value.real.a)),
            float(mp.mpf(interval_value.imag.b)) - float(mp.mpf(interval_value.imag.a)),
        )
        if abs(midpoint - reference) > width + 2e-10:
            closed_form_validation_failures.append({"s": s, "reference": str(reference)})

    return {
        "alpha_enclosure": interval_pair(alpha),
        "alpha_enclosure_integer_witnesses_positive": [
            lower_witness > 0,
            upper_witness > 0,
        ],
        "psi3": complex_pair(psi3),
        "psi4": complex_pair(psi4),
        "phase_cosine_interval": interval_pair(c),
        "dominant_x_amplitude_interval": interval_pair(iv.mpf((x_lower.a, x_upper.b))),
        "dominant_y_amplitude_interval": interval_pair(iv.mpf((y_lower.a, y_upper.b))),
        "dominant_monotonicity": {
            "dx_min_interval": interval_pair(dx_min),
            "dy_min_interval": interval_pair(dy_min),
            "certified_positive": monotone_positive,
        },
        "dominant_lower_vector": complex_pair(dominant),
        "finite_tail_upper_interval": interval_pair(finite_tail),
        "infinite_tail_after40_upper_interval": interval_pair(infinite_tail),
        "tail_upper_interval": interval_pair(tail),
        "margin_interval": interval_pair(margin),
        "margin_certified_positive": float(margin.a) > 0,
        "finite_tail_rows": finite_rows,
        "closed_form_validation_failures": closed_form_validation_failures,
    }


def main():
    start = time.time()
    cert = certificate()
    failures = []
    if not cert["alpha_enclosure_integer_witnesses_positive"] == [True, True]:
        failures.append({"error": "alpha enclosure witness failure"})
    if not cert["dominant_monotonicity"]["certified_positive"]:
        failures.append({"error": "dominant monotonicity not certified"})
    if not cert["margin_certified_positive"]:
        failures.append({"error": "terminal-edge margin is not positive"})
    if cert["closed_form_validation_failures"]:
        failures.append({"error": "closed psi validation failures", "rows": cert["closed_form_validation_failures"]})
    out = {
        "schema": "cst-terminal-edge-certificate/v1",
        "statement": "the limiting terminal-edge factor sum_{s>=3}(s-1)R(s)Psi(s) is nonzero, conditional on the lattice conditioned local limit theorem used for R(s)",
        "certificate": cert,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-terminal-edge-certificate.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "failures": len(failures),
        "margin_interval": cert["margin_interval"],
        "margin_certified_positive": cert["margin_certified_positive"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
