# D2 — the free-kernel expansion is explicit Stirling (derivation memo, 2026-12-21)

The direct route's only external input collapsed: for two-point increment laws
the free kernel is exactly binomial, and the expansion is explicit Stirling
algebra with Robbins effective remainders. This memo fixes the precise
statement to be proved and the constant-tracking structure. NOT yet a finished
proof — a derivation skeleton with every constant source identified.

## Setup

Two-point law: increment +u w.p. p, -d w.p. 1-p, mean zero: pu=(1-p)d.
For {+2,-1}: p=1/3. Then S_n = (u+d)A - dn with A ~ Bin(n,p), and
P(S_n = v) = C(n, a(v)) p^{a} (1-p)^{n-a}, a(v) = (v+dn)/(u+d), nonzero only
on the accessible lattice coset (spacing u+d = the lattice span).

Centered bulk regime: v = O(1), so a = np + O(1). The expansion target:

  P(S_n = v) = (span) / sqrt(2 pi sigma^2 n) * [1 + c1(v)/n + c2(v)/n^2 + ... ]

with each c_j(v) an explicit polynomial in v and all constants effective.
(The span factor converts lattice mass to density; sigma^2 = p(1-p)(u+d)^2
for the two-point law — check: for {+2,-1}, sigma^2 = E[X^2] = 4/3+2/3 = 2.)

## Step 1 — exact log expansion

Robbins: n! = sqrt(2 pi n) (n/e)^n exp(rho_n), 1/(12n+1) < rho_n < 1/(12n).
Write a = np + delta (delta = O(1) on accessible coset), b = n-a = n(1-p) - delta.

  log C(n,a) = log n! - log a! - log b!

expand each factorial by Robbins + expand log(np+delta), (np+delta)^{np+delta}
etc. in powers of delta/(np) — every term explicit, remainders bounded by
geometric series since delta/(np) <= 1/2 eventually. Result:

  log P = -1/2 log(2 pi n p(1-p)) - delta^2/(2np(1-p))
          + A3(delta)/n + A4(delta)/n^2 + ... + O_robbins(1/n)

with A_j explicit polynomials in delta of degree <= 2j (parity-restricted:
the expansion of the entropy term is even/odd structured — KEY POINT for
integer-power structure downstream). The Robbins error rho_n - rho_a - rho_b
is at most 1/(12n)+... = O(1/n) with constant <= 1/12+small — explicit.

## Step 2 — exponentiate

exp(A3/n + A4/n^2 + ...) = 1 + A3/n + (A4 + A3^2/2)/n^2 + ...
The binomial mass in the exponent is negative-definite quadratic, so for
delta = O(1) no tail issue arises at all — the expansion is exact algebra
of a bounded exponent. Constants explicit throughout.

## Step 3 — lattice parity

The coefficients c_j(v) depend on the residue class of v through delta's
fractional structure — the same lattice-class oscillation as everywhere else.
On a FIXED accessible class the expansion is exactly integer-power in 1/n.
(Consistent with the kernel numerics — archive/scratch/verify_pinned38b.py.)

## Constant budget (crude but explicit)

  Robbins: |rho_n - rho_a - rho_b| <= 1/(12n) + 1/(6np) + ... < 1/(2n) for np>2
  entropy expansion tail: geometric ratio <= 2|delta|/(np) + ... bounded by
  the next term times an explicit factor.
  everything effective with worst-case constants of order a few units.

## Status

This is a complete derivation skeleton — the remaining work is careful
writing, not research. Estimated: one focused session to produce the rigorous
version with the explicit worst-case constants the certificate needs (they
can be crude — tail margin 188x).


## D2 coefficients � DERIVED AND NUMERICALLY VERIFIED (sympy + exact binomial)

For the {+2,-1} walk (p=1/3), eps = 1/n, delta = v/3:

  log P(S_n = v) = log(3/(2 sqrt(pi n))) + eps c1(delta) + eps^2 c2(delta) + O(eps^3)

  c1(d) = -9d^2/4 - 3d/4 - 7/24
  c2(d) = 9d^3/8 + 45d^2/16 + 9d/16

Structural facts (matter downstream):
  - leading term matches span-corrected Gaussian exactly: 3/(2 sqrt(pi n))
    = span/sqrt(2 pi sigma^2 n) with span 3, sigma^2 = 2.
  - c1 has NO cubic term; degrees grow one order per level (c_j max degree j+1).
  - c2(0) = 0 � constant terms alternate in ways tied to lattice parity.
  - the Stirling 1/(12m) corrections supply exactly the -7/24 constant of c1:
    1/12 - 1/4 - 1/8 over 12n -> -7/(24n). Fully explicit source.

Verification (exact lgamma arithmetic vs expansion):
  remainder after 1/n term, scaled by n^2: converges (v=3: 4.470 -> 4.496
  over n = 300..2400) � exactly O(1/n^2).
  remainder after 1/n^2 term, scaled by n^3: converges (v=0: ~0.08) � exactly
  O(1/n^3).
  The expansion is correct at every order tested and the Robbins remainder
  chain is explicit � D2 is now a writeup, not a derivation.

NOTE for assembly: v = y-x+a-b takes bounded O(1) values in the certificate
regime, so delta = O(1) throughout � no tail analysis needed for our use;
the Gaussian factor is absorbed in the expansion itself as designed.
