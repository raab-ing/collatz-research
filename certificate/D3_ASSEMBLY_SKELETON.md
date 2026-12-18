# D3 — convolution assembly, proof skeleton (2026-12-21)

The one analytic crux, dissected. Written while round-5 Q1a is outstanding;
update when the answer arrives. Everything here rests on the verified exact
foundation (ASTRA_ROUND4_BANKED.md).

## The GF-level reformulation (the correct arena)

By the exact unmarked decomposition, the resolvent FACTORIZES as a finite sum
of products of renewal generating functions:

  R(x,y;s) = sum_n s^n K_n(x,y) = sum_{a=0}^{x} U-(a;s) U+(y-x+a;s)

(a bounded finite sum — endpoints O(1)). The entire asymptotic question is
therefore the singular expansion of the two renewal GFs at s -> 1. No
convolution integrals, no time-splitting — the GF product structure absorbs
all of it.

## Why integer powers are automatic (the finite-support mechanism, understood)

Expand each renewal GF in half-powers of (1-s) — the general form forced by
the n^{-3/2} ladder-time tails:

  U±(h;s) = sum_{i>=0} u±_i(h) (1-s)^{(i-1)/2}    [with u±_0 the leading]

The product expands in integer powers (1-s)^{j/2}. NOW: the coefficient
extraction [s^n](1-s)^{j/2} is a POLYNOMIAL in s for even j — finite support,
contributes nothing at large n. Only odd j (half-integer powers) contribute,
and (1-s)^{m+1/2} extracts to the n^{-m-3/2} series. Hence the time-domain
expansion is exactly U_1 n^{-3/2} + U_2 n^{-5/2} + ... — RELATIVE integer
powers 1/n. The mystery Q1a dissolves at the GF level: no cancellation is
needed in convolutions because the even terms are exactly finite polynomials.
This is Tarasov's mechanism and it is forced by the algebra itself.
(Consistent with everything: numerics show integer powers, half-powers absent.)

## What remains for effectiveness — the three expansion inputs

  E1. Descending renewal GF expansion: EXACT input available. First descent
      hitting-time distribution is exact Dwass (1/n)P(S_n=-1) — its GF is
      the classical Lagrange-inversion function (explicit algebraic function
      for lattice walks!). Depths trivially 1. So U-(a;s) is effectively a
      power of an explicit algebraic GF — the expansion is COMPUTABLE
      algebra, constants exact not just effective.
  E2. Ascending renewal GF expansion: finite-state overshoot chain (ladder
      increments in {1,2} verified). The first-passage structure is a finite
      Markov additive system — bivariate GF rational in matrix functions,
      expansions via Perron roots — effective in principle.
  E3. Coefficient extraction with effective remainder: [s^n] of the singular
      expansion — the binomial/Gamma expansions are explicit (the beta
      constants in Tarasov are exactly these); remainder transfer is the one
      place needing care — transfer theorem with EFFECTIVE error for the
      specific algebraic singularities. For algebraic GFs the extraction is
      exact asymptotic series — effectiveness is clean.

## The honest remaining risk assessment

  - E1 is essentially closed-form.
  - E2 is mechanical but real work (the chain writeout).
  - E3 transfer effectiveness: for pure algebraic singularities this is the
    cleanest possible case — the remainder in the binomial expansion itself
    is explicit, no Tauberian gaps.
  - The parity/lattice oscillation: handled by restriction to accessible
    classes — the certificate already does this (record lengths).
  - The assembly is then finite arithmetic on the expansion coefficients.

CONCLUSION: D3 is no longer a crux in principle — the GF factorization +
finite-support mechanism + exact algebraic descending input reduce it to
effective singular analysis of explicit algebraic generating functions. The
round-5 answer should confirm or correct this shape; either way the writeout
is now defined work.

## E1 verified exact (same day): the descending hitting-time GF is algebraic

phi(s) = s(q + p phi(s)^3) verified against exact enumeration at every
accessible time (n=1,4,7,10,13 exact rational match). At s=1: phi(1) = 1
consistent with recurrence. The square-root singularity expansion at s=1 is
implicit-differentiation algebra on a cubic — fully effective, indeed exact.
Descending ladder epochs are iid in time with this exact law, so U-(a;s)
is a power structure of an explicit algebraic function. E1 CLOSED in form.
