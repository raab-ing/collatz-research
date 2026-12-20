# The Tarasov 2026 preprint — the certificate's analytic core exists in the literature (2026-12-21)

Follow-up to ASTRA_ROUND4_BANKED.md. Reading of arXiv:2610.33612 (Tarasov,
"Asymptotic expansions for random walks conditioned to stay positive with
arbitrary endpoints", Oct 2026) plus its predecessor arXiv:2401.09929
(Denisov-Tarasov-Wachtel, arXiv:2401.09929; the Tarasov endpoint-expansion preprint is arXiv:2610.33612).

## What Tarasov Theorem 1 states (the both-endpoints-near-boundary regime)

For integer-valued zero-mean finite-variance increments with maximal span 1,
under finite m-th moment assumptions, the pinned killed kernel

    P(x + S_n = y, tau_x > n),  tau = first entrance into (-inf, 0]

admits an asymptotic expansion (in inverse powers of sqrt(n), coefficients =
discrete polyharmonic functions in x,y) UNIFORMLY in x,y in the boundary
region x,y = o(sqrt n)-ish. The leading coefficient FACTORIZES as product of
the harmonic functions of the killed walk for the forward/reverse walk —
exactly the V^-(x)V^+(y) structure we verified numerically
(certificate/verify_factor.py: rank-1 separability to 5 decimals).

KEY FACTS for the certificate:
  - Bernoulli-type increments have ALL moments -> the expansion exists to
    ARBITRARY order, including the second-order 1/n term the certificate
    consumes.
  - The method is NOT Fourier/kernel-singularity analysis: it converts
    Petrov's unconditional Edgeworth expansions into conditional ones by
    path-splitting at midtime and minimum decompositions. Petrov's expansions
    are effective-in-principle — the entire chain is effective-in-principle.
  - The coefficients are "calculable explicitly via moments" of the increment
    law and harmonic-function sums.
  - The remainders are explicit in form though the authors "do not seek
    optimal remainder estimates" — constant extraction is work, not research.

## What this means — the certificate bottleneck, final sharpening

The bottleneck is NO LONGER the existence or even the derivation of the
expansion. It is now exactly three bounded tasks:

  T1. EFFECTIVE CONSTANTS: trace explicit constants through Tarasov Thm 1
      (or the Denisov-Tarasov-Wachtel expansion chain) for the Bernoulli law —
      Petrov Edgeworth constants are classical-effective ( Robbins-type
      Stirling + explicit characteristic-function tails ).
  T2. UNIFORMITY IN THE LAW: the theorems are fixed-law, but every constant
      enters through moments of the increment distribution; for the centered
      Bernoulli family p in [eps, 1-eps] all moments are uniformly bounded and
      explicit — the uniformity analysis is a bounded verification, not new
      mathematics.
  T3. THE TWIST LAYER: the position-local phase twist on top of the pinned
      kernel — the Duhamel/Khasminskii machinery of round-4 Q2, now applied
      to a kernel whose expansion is fully effective.

Plus the arithmetic layer, already handled: record-locking (verified, incl.
the control experiment) plus lattice-class sampling killing the half-power
oscillations (verified numerically: integer-power fits rms 1e-9).

## Honest caveats

  - The expansion powers: the paper's expansions are in powers of n^{-1/2}
    generically; on accessible lattice classes the odd/half powers vanish or
    oscillate out (consistent with our fits). The certificate only consumes
    the truncated expansion at order 1/n with effective remainder — need to
    confirm the remainder after the 1/n term is o(1/n) uniformly. Tarasov's
    Thm 1 remainder structure (Prop 3.2/3.3 in the paper) is the exact object
    to check.
  - The maximal-span-1 hypothesis: the certificate walk in centered
    coordinates has integer span issues (periodic lattice classes) — but the
    restriction to accessible classes is exactly what the certificate already
    does, and Remark 5 in the paper discusses the lattice-case oscillation.
  - Tarasov works with tau = entrance into (-inf,0] (strict negativity kills)
    vs our weak-positivity convention — boundary-condition translation needed,
    standard.
  - NO irrationality-measure input appears anywhere in this chain. The
    Diophantine dependency of the old route is fully gone.

## Reading/extraction queue (next actions)

  1. Extract Tarasov Thm 1 exact statement incl. remainder order (from cached
     html or PDF); check whether remainder after the 1/n term is uniformly
     o(1/n) in the boundary regime.
  2. Extract the harmonic function normalizations and confirm against our
     measured V^-, V^+ profiles (V^- linear for skip-free — matches).
  3. Estimate the constant-extraction workload for the Bernoulli case.
