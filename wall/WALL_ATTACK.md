# WALL_ATTACK — direct research program on the pointwise wall

Opened 2026-12-19. Goal: get past `min_r(N)` super-polynomial /
`Phi(C_gamma) ∩ Z_{>0} = empty` BY ANY MEANS. This file logs every idea tried,
its verdict, and the evidence. No idea dismissed without a test.

## Attack surface (the wall, restated)
A length-N cone word (odd-counts stay above critical staircase) has a realizer
`r_w = -sum_{t odd} 2^t 3^{-s_{t+1}} mod 2^N`. `min_r(N)` = least positive
realizer. Wall: prove `min_r(N)` super-polynomial (or even just unbounded).

## Ideas ledger (filled as tested)

## CRITICAL REFRAME (2026-12-19, from TAU_CHI_REDUCTION.md) — target is WEAK

The reduction is far sharper than "super-polynomial":

  Collatz  <=  min_r(N) > N^{8.62}   (asymptotic Rhin exponent; N^{14.3} non-asymptotic)

A FIXED POLYNOMIAL lower bound suffices. Empirical min_r ~ 2^{0.067N} (exponential)
exceeds this with vast margin. The obstruction is ONLY proving even a weak
polynomial lower bound on the least cone realizer.

Equivalent reformulations:
  * min_r(N) > N^c  <=>  every m <= N^c coefficient-crosses within N steps
  *              <=>  tau(m) = O(m^{1/c}) = O(m^{0.116})  (sublinear stopping time)

STRUCTURAL CONCENTRATION (key attack surface):
  dangerous realizers obey  r_w <= q/(3*delta_k),  delta_k = {k log_3 2} ln 3
  * ordinary (non-convergent) lengths: dangerous realizer = O(k), linearly small,
    covered by verification (chi=tau verified to 2.8e19, Rozier-Terracol)
  * near-resonant (convergent) lengths of log_2 3: threshold up to O(k^{B+1}) --
    THE ONLY danger zone. The wall concentrates at the sparse convergent lengths
    (spacing 1054 etc.).

  => The entire B2 problem lives at the convergent lengths of log_2 3.
     Non-convergent lengths are provably safe (small seeds + verification).

## Ideas ledger verdicts (2026-12-19)
  * mod-3 champion enrichment: SELECTION ARTIFACT (mod-3 uniform over all realizers)
  * mod-8 enrichment: real but trivially explained (initial odd runs), soft not structural
  * realizer lift fraction: exactly 1/2 -- pure equidistribution, no structural forcing
  * escape-rate window: realizable orbits exceed budget threshold (excess/ln j up to 1.85
    vs 0.91 needed) -- NO quantitative incompatibility; coupling constraints self-consistent
  * odd-run/structural levers: dead (super-criticality compatible with short runs)
  * Baker/Rhin: decays to zero at the open orbit (closed/open asymmetry)
  * x2x3 measure rigidity: provably cannot constrain odd-density; integrality never used
  * NEVER-DESCEND survival decays fast (all seeds <20000 descend; consistent with density-1)

## THE sharpened obstruction
A proof must exploit INTEGRALITY essentially (the one thing every failing route ignores),
and produce a polynomial lower bound on min_r. The danger is concentrated at sparse
convergent lengths. No known mechanism yet bridges equidistribution-randomness to
the required pointwise polynomial floor.

## Computation cannot close it (2026-12-19)
Convergent lengths k=306,665,15601,31867,79335 require verification heights
k^8.62 ~ 10^21, 10^24, 10^36, 10^39, 10^42 -- far beyond reach (current 2.8e19
covers only k<180). The convergent lengths are infinite. So even unlimited
computation cannot close the wall; a THEOREM is forced.

## BOTTOM LINE (honest)
The irreducible core is  min_r(N) -> infinity  (case NC = no-divergence). This is
equivalent to "every positive integer coefficient-crosses" and is the full
randomness/integrality barrier. Reframing to the polynomial target N^8.62 helps
only case B2 (the rate), not NC -- even the WEAKEST growth (min_r -> infinity,
no rate) is already the complete wall. A proof requires a NEW external theorem
that exploits integrality (the actual integer values) essentially; every route
that ignores integrality provably fails. The coupling constraints are the only
integrality-using tool we have, and they are self-consistent (no contradiction
found). This is the precise frontier.

## UPDATE (2026-12-21) — two refinements from round-3 review

1. Salikhov exponent: danger threshold is O(k^{5.125}), not O(k^{8.616})
   (see TAU_CHI_REDUCTION.md update). Verification-height requirements drop
   correspondingly but remain beyond reach at convergent lengths.
2. Scale correction: convergent lengths are forced only for realizers
   n > 2k^2/(3 ln3) (Legendre criterion applies); smaller realizers need no
   resonance. The "everything lives at convergent lengths" picture is correct
   only because verification excludes the small end first -- state in that order.
