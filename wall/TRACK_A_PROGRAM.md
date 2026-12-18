# Track A — Crack-Attack Research Program on the Divergence Wall

Goal: prove no positive integer coefficient-diverges, i.e. the 2-adic divergent set D
satisfies D ∩ Z_+ = ∅.  Equivalently min_r(N) → ∞ (any rate); the reduction target for
full Collatz is merely min_r(N) > N^8.62 asymptotically (barely super-polynomial).

This file is the consolidated state of the attack. Read EXPLOIT_LEDGER.md (dead ends),
PINHOLE_HUNT.md (empirical micro-structure), VALUATION_RUN_THEOREM.md (theorems) first.

## Assets banked this session (genuine, verified)

T1 valuation-run law: initial fast-run length = v2(x0+1) - 1 exactly (x0 ≡ 3 mod 4).
T2 exact fast-step affine law: x+1 -> 3(x+1)/2.
T3 post-run drop = 1 + v2(u 3^s - 1), LTE-controlled (v2(3^s-1) = 1 if s odd, 2+v2(s) even).
T4 run+drop renormalization: x0 -> oddpart(u 3^s - 1) where x0+1 = 2^s u. 999/999 verified.
Divergence re-expressed: iteration of T4 sustaining net-positive cycles forever, where
net-positive needs post-run valuation a < 0.585 s.

## The obstruction, precisely (why no crack yet)

CIRCULARITY META-THEOREM: every necessary condition derived from the orbit is satisfied
by a divergent orbit by construction, so it cannot self-certify a contradiction. Escape
requires an EXTERNAL theorem, independent of the divergence assumption, that uses integer
magnitude essentially. Baker/Roth/Ridout/equidistribution all fail this (documented).

SELF-SIMILARITY BARRIER: the renormalized macro-step T4 has the same oddpart(3x±1) form
as the micro-step. Complexity does not reduce under renormalization — it is the same
problem at each scale. Hence no renormalization-group simplification.

RANDOMNESS barrier: the drift trajectory (e.g. champion 27 climbs to +4.66 then a cluster
of big drops crosses it) is a random-walk-like object. Divergence = drift positive forever.
No integrality constraint found that forbids this; valuations show no forced decay
(run lengths stay small and fluctuate pseudorandomly for champions).

## Open attack directions (ranked, none exhausted)

A. GLOBAL PROPAGATION (the crack target): show the valuation sequence s_1,s_2,... across
   run+drop cycles cannot sustain net-positive growth for any integer. Needs a theorem
   propagating local valuation constraints into global impossibility. THE key open object.
B. Exploit self-similarity via critical exponents / scaling laws (speculative).
C. Conway undecidability is adjacent — generalized Collatz is undecidable; whether the
   specific 3x+1 admits no independent proof is unknown but the wall is consistent with
   genuine difficulty.
D. Use T4 to prove rigorous NECESSARY conditions on divergent orbits (narrowing the
   possibility space) even short of full contradiction — genuine partial results.

## Honest status
Real integrality machinery built; crack not achieved; crack is research-scale. The
problem is now cleanly formulated as a propagation question about the arithmetic
iteration T4. This is forward motion but not a breakthrough.
