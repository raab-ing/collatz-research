# T3 scoping — the record-locking coupling, quantitative structure (2026-12-21)

Numerical scoping of the boundary-sensitivity problem (certificate/boundary_sensitivity.py,
DP cross-validated against brute force). The object: pinned counts below the
irrational staircase, exact integer arithmetic.

## Findings

1. Sensitivity to O(1) uniform boundary shifts is LARGE but bounded: amplitude
   varies by multiplicative factors 1.7-2.9x per half-unit shift — consistent
   with the arithmetic-factor amplitude (±35%) from the control experiment.
2. Sensitivity to small shifts is bounded and asymmetric: per-unit-shift
   relative amplitude change is O(1) (measured 1.4-2.3 per unit), in both
   directions.
3. STRUCTURAL KEY: the response concentrates at lattice-hit times — times t
   where frac(t rho) is near an integer (12 such times in [1,240] within
   0.05). The pinned count is piecewise constant in boundary position,
   changing only at lattice hits. Any perturbation analysis must go through
   the lattice-hit structure, not naive continuity — consistent with the
   arithmetic factor living in lattice positions.

## Refined understanding of what T3 actually is

NO rational-vs-irrational approximation exists at all: at records the boundary
is exactly the irrational staircase (Lemma BC). T3 is the asymptotic analysis
of the irrational-staircase pinned count itself — a time-inhomogeneous killed
walk whose boundary sawtooth configuration CONVERGES along the record
sequence (record-locking). The flat-boundary Tarasov expansion must be
extended to the convergent sawtooth — with the correct limiting amplitude.

## Two structural shortcuts identified (scoping candidates)

  S1. Because the ratio ET = Z/C is what's consumed, amplitudes cancel — the
      real object is the convergence rate of the pinned-meander twist
      expectation, i.e. the MIXING RATE of the boundary layer of the pinned
      ensemble. This unifies T3 and T4: both are statements about the
      boundary layer of the meander ensemble, and the mixing-rate framing
      may need less amplitude precision than the direct kernel expansion.
  S2. The certificate lengths differ from the exact-enumeration anchor k by
      only s+1 <= 16 steps. The exact Catalan anchor count constrains the
      off-anchor counts through finite-window convolutions (a linear
      algebra / inversion problem over the bounded completion window) — a
      possible exactness backbone for T3 avoiding full time-inhomogeneous
      analysis. Unexplored but structurally promising: it would make the
      certificate rest on the EXACT enumeration + finite correction rather
      than asymptotics at all.

## Status of the four layers after this scoping
  T1: foundation exact, extraction pending (critical path, import-or-direct)
  T2: bounded verification
  T3: scoped — mechanism understood, two candidate shortcuts identified,
      proof not yet written
  T4: structure verified numerically; unification with T3 via S1 plausible
