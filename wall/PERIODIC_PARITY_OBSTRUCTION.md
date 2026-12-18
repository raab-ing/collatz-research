# Theorem — no divergent orbit has eventually periodic parity (2026-12-19)

**Status: rigorous proof, self-contained, numerically corroborated.**
First obstruction in HORN 2 of the higher-abc reduction (REDUCTION_STRUCTURE.md):
structured/compressible exponent configurations cannot sustain divergence.
Handles the PERIODIC subclass exactly; method is extensible.

## Statement

Let the accelerated Collatz map act on odd x by x -> (3x+1)/2 and even x by x -> x/2.
Suppose a positive integer x0 has an orbit whose parity sequence is eventually
periodic. Then the orbit is bounded — it cannot diverge.

In particular: **no positive integer divergent orbit has eventually periodic parity.**

## Setup and exact affine identity

Over any block of N accelerated steps with w odd positions at indices
0 = o1 < o2 < ... < ow <= N-1, the exact affine identity (standard; same as our
x_n 2^{A_n} - 3^n x0 = S_n) is

    T^N(x0) = (3^w x0 + Q) / 2^N,   Q = sum_{j=1}^w 2^{o_j} 3^{w-j}.

If the parity sequence is exactly periodic with period p having w odd positions per
period, then over each period the SAME affine map applies:

    T(x) = (3^w x + Q) / 2^p.

So the orbit values at period boundaries are exact iterates x_m = T^m(x0).

## Proof

T is affine with fixed point x* solving x* = (3^w x* + Q)/2^p, i.e.

    x* = Q / (2^p - 3^w)  =: Q / D,    D = 2^p - 3^w.

Exact algebra (verified):  T(x) - x* = (3^w/2^p)(x - x*).  Hence

    x_m - x* = (3^w/2^p)^m (x0 - x*)   for all m.   ... (*)

Each x_m is a positive integer (it is an orbit value), and x* is a fixed rational.
So x_m - x* is a rational whose denominator (in lowest terms) is bounded independently
of m — it divides denom(x*).

Now suppose x0 != x*. Then x0 - x* is a fixed nonzero rational. Take 2-adic valuations
in (*): since 3^w is odd, v2(3^{wm}) = 0, so

    v2(x_m - x*) = v2(x0 - x*) - m p  ->  -infinity  as m -> infinity.

Thus the power of 2 in the denominator of x_m - x* grows without bound — contradicting
that it is bounded by denom(x*). Therefore x0 = x*.

So the ONLY integer consistent with the periodic parity pattern is the fixed point
itself, and the orbit is constant (= a cycle) rather than divergent. Two cases:

  - Growth, 3^w > 2^p (needed for divergence, since otherwise values contract):
    D = 2^p - 3^w < 0 while Q > 0, so x* = Q/D < 0 — NOT a positive integer.
    Hence no positive integer survives the pattern at all. Divergence impossible.
  - Contraction, 3^w < 2^p: orbit contracts to the fixed point / a cycle. No divergence.

(Equality 3^w = 2^p has no solution in positive integers since 3^w is odd, 2^p even.)

The same argument applied to the first term of the periodic tail rules out the
eventually-periodic case (the tail start is a positive integer forced to equal x*).

QED.

## Numerical corroboration

Survivors of the integrality chain converge 2-adically to x*:
  p=5,w=4:  x* = -65/49 < 0; longest survivor x0=29423 has v2(x0 D - Q) = 17.
  p=11,w=7: x* = -2059/139 < 0; longest survivor x0=383 has v2(x0 D - Q) = 11.
Run-length distributions decay exponentially (survival prob ~ 2^{-p} per period),
so no positive integer survives indefinitely. Consistent with the theorem.

## Scope and the real target (honest)

This is a clean rigorous obstruction, but PERIODIC parity is only the simplest
compressible class. The genuine horn-2 danger is APERIODIC compressible configurations
with density ~ gamma = log2/log3 — chiefly STURMIAN / Beatty-type words (positions
floor(n alpha)), which are quasi-periodic and low-complexity but not periodic. These do
not collapse to a single affine map but to a FINITE set of affine maps (finitely many
factors), suggesting an extension via substitutive arithmetic dynamics. That extension
is the next target. Periodic case proves the affine-collapse + 2-adic-integrality
method works; it does not yet close horn 2.

## Significance for the reduction
- Method validates: integrality bites hard against structured configurations.
- The obstruction is exact and uses integrality essentially (2-adic valuation) —
  precisely the kind of tool the wall analysis said was required.
- Combined with HORN 1 (pseudorandom, handled conditionally by higher-abc), a complete
  horn-2 exclusion would mean divergence requires neither pseudorandom nor structured
  parity — i.e. is impossible. The periodic case is the first rigorous brick in horn 2.
