# Prior art — structured/automatic parity sequences and horn 2 (2026-12-19)

A literature sweep after proving PERIODIC_PARITY_OBSTRUCTION.md revealed the horn-2
(structured-parity) attack surface is an ACTIVE research area with real machinery.
This file situates our results honestly. CREDIBILITY note: arXiv items are credible;
rstation.ai items are forum/AI-posted proofs of UNVERIFIED correctness — treat as leads.

## Key structural fact: divergence is critically dense

Lopez & Stoll, "The 3x+1 Periodicity Conjecture in R" (arXiv:2101.12747, 2021):
working on the 2-adic integers, a rational 2-adic integer with a non-cyclic (hence
divergent-type) trajectory necessarily has odd-digit density with

    liminf (h/l) = ln2/ln3 = gamma ~ 0.6309  (EXACTLY critical).

Interpretation: divergence requires hovering exactly at the neutral scaling threshold
3^w/2^N ~ 1 forever — geometrically neutral, no drift either way. Verified against real
orbits: 27/703/6171/63728127 have first-half density ABOVE gamma then second-half BELOW
(descent). They cross because density drops below gamma. A divergent orbit can never
let density dip below gamma yet must have liminf exactly gamma — a knife edge.

This is the sharpest structural reason Collatz is hard: the divergent regime is exactly
critical/marginal, so no geometric mechanism forces convergence, and only integrality
can tip the balance. Consistent with the wall analysis (integrality is the only weapon).

## Existing machinery (relevant tools, mostly rational/2-adic not positive integers)

1. Cobham rigidity (rstation.ai/r/collatz post 53, UNVERIFIED): uses the SAME affine
   identity T^k(p + 2^k s) = T^k(p) + 3^o s that underlies our work. Claims saturated
   automatic sets are trivial; hence the divergent-start set and nontrivial-cycle basins
   are NOT 2- or 3-automatic. CAVEAT (theirs): for 3x+1 this is a reformulation —
   non-automaticity of the divergent set does NOT imply emptiness. Same gap as everywhere:
   structural rigidity does not yield exclusion.

2. Substitution/automatic parity of rational orbits (rstation.ai problems/collatz/16,
   UNVERIFIED): nonerasing prolongable substitutions with spectral/coded-frequency
   hypotheses force eventually periodic positive RATIONAL orbits, using algebraic coded
   frequency + Gelfond-Schneider. Handles some Sturmian-type cases for rationals.

3. Lopez-Stoll (credible): study orbits taking Sturmian words as parity vectors; the
   critical compressible case is exactly Sturmian of slope gamma.

## How our results sit

- PERIODIC_PARITY_OBSTRUCTION.md (no divergent orbit has eventually-periodic parity,
  positive integers, rigorous) is a small rigorous brick consistent with — and much
  narrower than — this landscape. Exact periodicity is the easiest compressible class.
- The genuine horn-2 crux is APERIODIC compressible at critical density, i.e.
  Sturmian-gamma and substitution words. Our realizer probe suggests these behave
  pseudorandomly (no affine collapse), consistent with them being the hard open case.
- HORN 1 (pseudorandom, high-complexity) still requires the nonexistent
  complexity-sensitive higher-abc. HORN 2 beyond periodicity connects to deep
  transcendence tools (Gelfond-Schneider, Baker, Cobham) — the SAME wall as everywhere.

## Honest conclusion

Horn 2 is real but crowded and hard. Structural rigidity results exist but do not close
the problem because they constrain form, not existence. The positive-integer /
least-realizer framing remains our program's distinctive angle. No new crack; the
critical-density fact and the transcendence connection are the correct sharpened picture.
