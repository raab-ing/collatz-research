#!/usr/bin/env python
"""Numerical spot checks for the identities in SL-E.md.

These are regression/sanity checks, not a substitute for the proof.  They
compare the finite return-matrix formulas with direct dynamic-programming
recursions for the killed two-point walk.
"""

from cmath import exp
from math import acos, pi, sqrt

import numpy as np


def killed_kernel_dp(a, b, y, n, weights=None):
    """Directly compute the weighted killed kernel by dynamic programming."""
    if weights is None:
        weights = {}
    p = b / (a + b)
    q = 1.0 - p
    size = n * a + 2
    cur = np.zeros(size, dtype=complex)
    cur[0] = 1.0
    for _ in range(n):
        nxt = np.zeros_like(cur)
        nxt[a:] += p * cur[:-a]
        nxt[:-b] += q * cur[b:]
        # A transition to zero or below kills the path, so state zero does not carry mass forward.
        nxt[0] = 0.0
        for height, mark in weights.items():
            if height < size:
                nxt[height] *= mark
        cur = nxt
    return cur[y]


def complete_homogeneous(roots, degree_max):
    """Complete homogeneous polynomials in the given roots, degrees 0..degree_max."""
    out = np.zeros(degree_max + 1, dtype=complex)
    out[0] = 1.0
    for root in roots:
        for k in range(1, degree_max + 1):
            out[k] += root * out[k - 1]
    return out


def return_matrix_data(a, b, L):
    """Return (F, C), where F is F(1) and C is the positive square-root amplitude matrix."""
    p = b / (a + b)
    q = 1.0 - p
    h = a + b

    # K(u) = u^b - p u^h - q at z=1, stored in descending powers.
    coeff = np.zeros(h + 1)
    coeff[0] = -p
    coeff[a] = 1.0
    coeff[-1] = -q

    # Remove the double root at u=1.  The remaining small and large roots are simple.
    reduced, rem = np.polydiv(coeff, np.array([1.0, -2.0, 1.0]))
    assert np.max(np.abs(rem)) < 1e-10
    roots = np.roots(reduced)
    small = [1.0] + [r for r in roots if abs(r) < 1.0]
    reciprocal_large = [1.0] + [1.0 / r for r in roots if abs(r) > 1.0]
    assert len(small) == b
    assert len(reciprocal_large) == a

    minus = complete_homogeneous(np.array(small, dtype=complex), L)
    plus = complete_homogeneous(np.array(reciprocal_large, dtype=complex), L)
    excursion_factor = ((-1) ** (a + 1)) * np.prod(reciprocal_large) / p

    F = np.zeros((L, L), dtype=complex)
    C = np.zeros((L, L), dtype=complex)
    for i in range(1, L + 1):
        for j in range(1, L + 1):
            direct = (p if i + a == j else 0.0) + (q if i - b == j else 0.0)
            F[i - 1, j - 1] = direct
            x = i + a - L
            z = j + b - L
            if min(x, z) > 0:
                interior = sum(minus[x - t] * plus[z - t] for t in range(1, min(x, z) + 1))
                F[i - 1, j - 1] += p * q * excursion_factor * interior
                C[i - 1, j - 1] = (
                    p
                    * q
                    * excursion_factor
                    * sum(minus[:x])
                    * sum(plus[:z])
                    * h
                    / sqrt(2.0 * pi * a * b)
                )
    return F, C


def leading_amplitude(a, b, y, L, marks):
    """Positive leading amplitude A_D in the notation of SL-E.md."""
    F, C = return_matrix_data(a, b, L)
    d = np.asarray(marks, dtype=complex)
    assert len(d) == L
    p = b / (a + b)
    U = np.linalg.inv(np.eye(L) - F * d)
    return p * d[a - 1] * (U @ (C * d) @ U)[a - 1, y - 1]


def ratios_by_dp(a, b, y, weights, ns):
    return [killed_kernel_dp(a, b, y, n, weights) / killed_kernel_dp(a, b, y, n) for n in ns]


def check_ssrw_two_sided_limit():
    ns = [101, 501, 1001, 2001]
    vals = ratios_by_dp(1, 1, 1, {1: -1.0}, ns)
    print("SSRW, theta=pi, bridge ratios:", [round(float(v.real), 9) for v in vals])
    print("  target 1/9; scaled errors:", [round(float(n * (v.real - 1.0 / 9.0)), 6) for n, v in zip(ns, vals)])
    assert abs(vals[-1] - 1.0 / 9.0) < 5e-4
    assert abs(vals[-1] - 1.0 / 9.0) < abs(vals[0] - 1.0 / 9.0)


def check_complex_amplitude_cancellation():
    # Steps +4/-1, p=1/5.  The phases make 4+(12/5)d3+(224/125)d2d3 zero.
    r = 4.0 / 5.0
    x = 3.0 * r
    z = 2.0 * r * r + r**3
    u = exp(1j * acos((z * z - 16.0 - x * x) / (8.0 * x)))
    v = (-4.0 - x * u) / (z * u)
    assert abs(abs(u) - 1.0) < 1e-12
    assert abs(abs(v) - 1.0) < 1e-12
    assert abs(4.0 + x * u + z * u * v) < 1e-11

    a, b, y, L = 4, 1, 5, 5
    marks = np.ones(L, dtype=complex)
    marks[2] = u  # height 3
    marks[1] = v  # height 2
    a_marked = leading_amplitude(a, b, y, L, marks)
    a_unmarked = leading_amplitude(a, b, y, L, np.ones(L))
    print("+4/-1 leading amplitudes: marked", a_marked, "unmarked", a_unmarked)
    assert abs(a_marked) < 1e-10 * abs(a_unmarked)

    ns = [100, 400, 800, 1600]
    vals = ratios_by_dp(a, b, y, {2: v, 3: u}, ns)
    print("  direct bridge ratio magnitudes:", [round(float(abs(x0)), 9) for x0 in vals])
    print("  n times magnitudes:", [round(float(n * abs(x0)), 6) for n, x0 in zip(ns, vals)])
    assert abs(vals[-1]) < 0.25 * abs(vals[0])


def check_asymmetric_leading_constant():
    a, b, y, L = 2, 3, 4, 5
    phases = np.exp(1j * np.array([0.8, -0.1, 0.5, 0.35, -0.61]))
    weights = {j + 1: phases[j] for j in range(L)}
    ns = [102, 502, 1002, 2002]

    a0 = leading_amplitude(a, b, y, L, np.ones(L))
    ad = leading_amplitude(a, b, y, L, phases)
    g = ad / a0
    print("+2/-3 predicted amplitude", a0, "and ratio", g)

    n = ns[-1]
    q0 = killed_kernel_dp(a, b, y, n)
    qd = killed_kernel_dp(a, b, y, n, weights)
    scaled = n**1.5 * q0
    ratio = qd / q0
    print("  at n=", n, "scaled unweighted kernel", scaled, "ratio", ratio, "n*error", n * abs(ratio - g))
    assert abs(scaled / a0 - 1.0) < 0.005
    assert abs(ratio - g) < 0.003


if __name__ == "__main__":
    check_ssrw_two_sided_limit()
    check_complex_amplitude_cancellation()
    check_asymmetric_leading_constant()
    print("All numerical spot checks passed.")
