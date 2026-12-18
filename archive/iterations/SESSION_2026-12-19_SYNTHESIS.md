# Session synthesis 2026-12-19 — wall measurement + four-direction campaign

Strategic consolidation of this session's work. Read this first for continuity.
Canonical details in the linked documents. All committed to the repo.

## The big picture (unchanged, now sharper)

Full Collatz is blocked at the **pointwise wall**: `min_r(N)` super-polynomial,
equivalently `Phi(C_gamma) ∩ Z_{>0} = empty` (no positive integer realizes an
infinite cone word). Every distributional/density/certificate track terminates
here. This session measured the wall precisely and tested every bypass.

## What this session established (5 results, all banked)

1. **WALL_MAP.md — the wall measured.** Leading edge is exponential
   (`min_r ~ e^{0.035N}`), sharp (zero survivors below `min_r`, equidistributed
   above), razor-thin (champions survive by margins down to 0.018 log-units set
   by the resonance gap `|N ln2 - q ln3|`), and its leading edge is confirmed
   UNSTRUCTURED by direct measurement (champions have only soft statistical bias,
   mean initial odd-run 4.55 but the best champion starts with run 2). The wall
   is self-defending: Rhin's LOWER bound on the resonance gap is what keeps the
   survival needle open — the same Diophantine machinery that caps the danger
   manufactures the survivors.

2. **MINR_GROWTH_SHAPE.md — growth shape RESOLVED: exponential, not stretched.**
   The conflicting fits (`2^{N/16}` vs `2^{1.45 sqrt N}` vs `e^{0.035N}`) are
   reconciled: the cone-count growth rate `lambda(N)` converges UP to the bounded
   limit `lambda* = 2e^{-D} = 1.9318` (D = KL(gamma||1/2)), so the rate
   `1 - log2 lambda` is bounded BELOW by 0.0500 bits/step. The declining `log2/N`
   ratio is finite-size convergence, NOT sub-exponential growth. `min_r ~
   e^{0.0347N}` — strongly super-polynomial. Removes the growth-rate ambiguity.

3. **BRIDGE_HUNT.md — no structural lever (honest negative).** Small realizers
   are structurally IDENTICAL to the bulk (mean max-deviation 2.67 across all
   size deciles, none near-mechanical). Realizer size is statistically independent
   of word structure, so Weaver-type 2-adic leverage cannot reach the champions.
   The pointwise bridge is the irreducible randomness barrier. Dead end, confirmed.

4. **CERTIFICATE_HONEST_STATUS.md — certificate passes but is conditional +
   model-only.** Reproduces PASS (margin 17.5x). Empirical constants `K_s ~ 36-62`
   (vs conservative 2000). The residual gap is the effective pinned local limit
   theorem — genuine research-level analytic probability, NOT bookkeeping (contra
   the program's optimistic framing). Scope caveat: even perfect, it is a theorem
   about the stochastic model, not actual Collatz (the bridge is the wall).

5. **DENSITY_EXTENSION.md — certified density extended to layer 26 = 99.5259%.**
   Independent C++ implementation reproduces documented counts exactly (layers
   21-23, divisibility baddiv=0) and extends verification to layers 24,25,26
   (820M/1.9B/5.7B classes, all descent, zero ascents). Exact accounting
   `density = 0.75 + sum count_n/2^{sigma_n}` confirmed. New exact density
   4377196161075/4398046511104 = 0.99525918, up from 0.99343065. This is the one
   direction that is rigorous AND about actual Collatz — but it is finite-layer,
   diminishing-returns (cost triples/layer for ~0.05% gain), and fundamentally
   capped for full Collatz.

## Strategic conclusions

- **THROUGH the wall: dead** (structural attacks + bridge hunt exhausted).
- **AROUND: no complete bypass** (coupling machinery terminates at the same wall).
- **UNDER: real but capped progress** — certified density (this session's win)
  and numerical evidence are the only directions that yield rigorous results
  about actual Collatz. They can never reach the proof but are genuine mathematics.

## Open threads, honestly ranked by tractability x value

1. **Extend certified density / min_r scan** — cheap-ish compute, rigorous,
   incremental. Density now 99.53%; min_r scan censored at 1e12 (extend past it).
2. **Effective pinned LLT constant** — would make the certificate unconditional.
   Research-level analytic probability; model-only payoff. Named precisely in
   CERTIFICATE_HONEST_STATUS.md.
3. **The pointwise wall** — `min_r` super-polynomial. Genuinely as hard as
   Collatz. No known leverage. The honest core.

## For the next session (context-proofing)

- Verified realizer formula: `r_w = -sum_{t odd} 2^t 3^{-s_{t+1}} mod 2^N`
  (`s_{t+1}` = odd count through position t). 500/500 verified. Use it, not brute force.
- Density verifier: `cst_layer_verify2.exe [nmax] [nmin]` (u128-safe, divisibility
  checked). Layer 27 running at time of writing.
- min_r transition data: `data/cst-positive-inverse-floor-transitions-1e12.json`.
- Everything cross-referenced from SPINE.md (authoritative inventory).


---

## Continuation (same day, later): the OpenAI higher-abc tangent + layers 27-29

The user brought an external memo proposing to crack the least-realizer wall using
OpenAI's sharp higher-abc machinery. Evaluated in depth (genuinely new thread):

- **COMPRESSIBILITY_TEST.md** — Collatz exponent configs are HIGH-complexity
  (L/n~0.5, like random; compressible controls L=1-2). Removes the strongest
  objection to the abc attack. [positive]
- **REDUCTION_STRUCTURE.md** — circularity dissolved into structure-vs-randomness
  dichotomy; horn-2 (structured divergence) identified as abc-independent surface.
- **PERIODIC_PARITY_OBSTRUCTION.md** — rigorous theorem: no positive-integer
  divergent orbit has eventually-periodic parity (affine collapse -> negative fixed
  point). NOTE: largely redundant with A15/Weaver (Sturmian irrational-density).
- **ABC_LINEAR_LOSS_OBSTRUCTION.md** — the crux. Real Collatz affine tuples force
  LINEAR additive abc loss (measured (H-R)/n ~ 1.0, asymptotic -> log3). Sublinear
  abc impossible (memo knew). The sharper self-reference: the abc-quality landscape
  of Collatz tuples IS the min_r landscape, so the abc approach is circular, not
  independent. VERDICT: the abc tangent is a beautiful reduction but self-referentially
  entangled — it does not provide independent purchase on the wall.
- **CHAMPION_STRUCTURE_TEST.md** — re-derived BRIDGE_HUNT's conclusion (redundant):
  champion small-realizer words are random-like, no structure synthesis.

Density track: layers 27, 28, 29 verified+banked (all descent, zero ascents).
Certified density now 99.64627%. Layer 30 running. Diminishing returns confirmed
(~0.03%/layer, cost ~2hr/layer) — rigorous but capped (A14).

## Honest net assessment of the abc tangent

The higher-abc crack is NOT viable as an independent attack: real Collatz champions
already saturate the abc bound (linear quality loss), and whether the required theorem
can forbid more is exactly the min_r question itself. It is a precise reformulation,
not leverage. Consistent with the prior conclusion that the pointwise wall has no
known structural or analytic bypass. The genuinely productive threads remain:
(1) incremental rigorous density/min_r computation, (2) the effective pinned-LLT
constant for an unconditional certificate, (3) the pointwise wall itself (hard).
