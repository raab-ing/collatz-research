# Pointwise-bridge hunt — outcome: no structural lever exists (time-boxed, honest negative)

Goal (item B3 / `(star)` in SPINE.md): prove `min_r(N)` super-polynomial, the unified
pointwise core. This note records a focused hunt for ANY exploitable structure and
the honest negative result. Empirical basis: length-18 exhaustive cone census
(7495 words) with the verified closed-form realizer
`r_w = -sum_{t odd} 2^t 3^{-s_{t+1}} (mod 2^N)`, `s_{t+1}` = odd count through `t`
(formula re-derived and verified 500/500 random words vs brute force).

## H1 — Does a small realizer force mechanical structure?  NO.

Binning cone realizers by size:

    smallest-realizer decile : mean max-deviation 2.67  (range 1.27..5.17)
    median realizers         : mean max-deviation 2.66
    largest-realizer decile  : mean max-deviation 2.67

The 12 smallest realizers (27,31,47,63,71,91,103,...) ALL have maxdev 1.6..3.2 —
none near-mechanical (mechanical would be maxdev ~ O(1) < 1). Including the
champion 27 (maxdev 2.27).

**Consequence.** Realizer size is statistically INDEPENDENT of the word's
combinatorial structure. Smallness forces no mechanical/near-Sturmian behavior, so
the one external lever that works for structured words — Weaver-type 2-adic
approximation lower bounds (`|Phi(s)-y|_2 >= 2^-14 y^-2`, used productively in A15
for the mechanical word `b`) — CANNOT reach the champions. The dangerous objects
are exactly the unstructured ones. Dead end, confirmed exhaustively at the decile
level with zero exceptions.

## H2 — The expectation heuristic, stated honestly

Expected number of length-N cone realizers below threshold `N^A` is
`(lambda/2)^N N^A` (count `~lambda^N`, equidistributed in `[0,2^N)`).

- For FIXED large N this is exponentially small once `N >> A log N / log(2/lambda)`
  (crossover `log(2/lambda)=0.0347`). So heuristically no small realizers at large N.
- BUT summed over all N the total is finite-yet-large (~8e2 at the linear threshold),
  dominated by SMALL lengths where small realizers legitimately exist and then cross
  (they are not counterexamples). So the raw union bound does NOT give a clean
  "expected < 1" statement — honest correction of the optimistic framing.
- Regardless of the numerics: expectation -> 0 NEVER implies count = 0. That
  conversion is exactly the randomness barrier (WALL_MAP.md). No way around it found.

## H3 — The nesting structure (real, but circular)

Realizers are nested across lengths (mod `2^{N+1}` reduces mod `2^N`), so a small
realizer persisting at all lengths IS a single small positive integer realizing an
infinite cone word — the counterexample itself. This is genuine structure beyond
independence, but exploiting it is circular: it restates rather than resolves the
avoidance problem.

## Verdict

No structural lever, no arithmetic shortcut, no usable independence-breaking. The
bridge is the irreducible randomness barrier. This is consistent with — and now
sharpened by — the master equidistribution finding: the least realizer is a random
extremum with no arithmetic fingerprint. The hunt is closed as a dead end unless a
genuinely new idea appears. The strongest honest position remains: overwhelming
empirical evidence (exponential `min_r`, MINR_GROWTH_SHAPE.md) + the irreducible
avoidance core `Phi(C_gamma) ∩ Z_{>0} = empty`.
