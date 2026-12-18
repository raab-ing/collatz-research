# Round-3 external review (GPT-6.3 Astra) — verification and integration

2026-12-21. Questions posed in `QUESTION_FOR_REVIEW.md`. Unlike the higher-abc
round (refuted as circular), this round delivered **concrete, checkable
mathematics, most of which verified exactly**. This document records what
verified, what it changes, and what it does not do. Verification scripts:
`archive/scratch/verify_astra_*.py`.

---

## 1. VERIFIED: exact rational-Catalan enumeration at record lengths

At a strict lower fractional-part record `k` of `γ = log_3 2`
(`{kγ} < {jγ}` ∀j<k), with `q = ⌊kγ⌋`:

  (i)   `⌊jq/k⌋ = ⌊jγ⌋` for all `1 ≤ j < k` — verified exactly, k up to 485.
  (ii)  `gcd(q,k) = 1` — verified.
  (iii) the number of first-crossing words at length k is EXACTLY

            |E_k| = (1/k) C(k, q)         (rational Catalan number)

        verified to machine precision at k = 5,8,27,46,65,149 — including the
        33-digit value at k=149 — and FAILS at non-record lengths (the record
        condition is necessary). Note k=46 gives 38,036,848,410, exactly the
        Track-B layer-28 scan count: the scan layers ARE these Catalan counts.

At a strict upper record (`{kγ} > {jγ}` ∀j<k), `q = ⌈kγ⌉`:

  (iv)  the number of cone words of length k pinned at the minimal endpoint
        `W_k = ⌈kγ⌉` is EXACTLY `(1/k) C(k, q)` — verified exactly at
        k = 3,11,19,84,569 with exact integer arithmetic (`3^W ≥ 2^j`
        boundary; zero ceil-identity violations). The certificate record
        lengths split across the two families: 485 lower, 1054 upper.

  (v)   the uniform Stirling expansion

            (1/k)C(k,kp+s) = e^{kH(p)}/sqrt(2πv)/k^{3/2} · ((1-p)/p)^s
                             · [1 + C1(p,s)/k + O_p(k^{-2})]

        with explicit `C1(p,s) = -(s²+(1-2p)s)/(2v) + (1-v^{-1})/12` verified
        numerically (residuals consistent with O(k^{-2}), improving in k).

**Significance.** These are exact enumerations with effective all-orders
asymptotic expansions requiring **no irrationality measure input**. The only
arithmetic input is the finite record condition itself. The displacement
`s = ±{kγ}` enters only through the factor `((1-γ)/γ)^s`, which is `1+O(1/k)`
at convergent lengths. Needs formal writeup to count as a theorem, but the
combinatorial content is the classical rational cycle lemma applied at exactly
the right indices — the proof should be short.

## 2. What this changes for the certificate (scoping, honest)

The certificate gap was: effective pinned LLT with a Diophantine arithmetic
term, reducible to `μ(log2/log3) < 3` STRICT — apparently out of reach
(best published: Salikhov 5.125; Chudnovsky 2026 preprint claims ≤ 3
non-strict, not strict; strictness is open and structural, not a small
optimization).

Astra's key scoping insight, confirmed by (i): **at record lengths the
irrational boundary is EXACTLY a rational boundary** — there is no
boundary-approximation error at the lattice level. The arithmetic term in the
asymptotic expansion is an artifact of interpolating the boundary, not
intrinsic to the record-length objects. The certificate objects (pinned counts
`C(L,w0)` at `L=k-1-s`, `w0=d-2`) are exactly **rational-slope meander
counts** — classical algebraic combinatorics (Bizley, kernel method, rational
cycle lemma), whose per-record generating functions have finite singularity
sets, so per-record singularity analysis is legitimate.

What REMAINS open (do not overclaim):

  (a) **k-uniformity.** Constants/error control must not degenerate as
      `k → ∞` through the record sequence. This is still the crux — but it is
      now a question about explicit algebraic generating functions rather
      than transcendental renewal theory with Diophantine input. Different
      problem, more tractable kind.
  (b) **The twist.** `Z_L` weights paths by `∏ a(V_q)` with `a(v) =
      exp(-i(π/18)3^{-v})` — position-dependent, NOT rotation-invariant, so
      the cycle lemma does not apply. The twisted count has no exact form;
      it needs perturbative control over the exact untwisted ensemble
      (the twist is summable, `|a(v)-1| = O(3^{-v})`, supported near the
      boundary — a plausibly tractable perturbation).
  (c) The certificate uses lengths `L = k-1-s` pinned at fixed `w0 = d-2`,
      not the exact-length Catalan anchor. Whether the exact enumeration
      propagates to these near-record objects (e.g. by controlled suffix
      extension) is untested.

**Net**: the certificate gap is converted in KIND — from "effective
Diophantine LLT" (intractable-seeming) to "uniform asymptotics of explicit
rational-slope meander counts + perturbative twist" (research-level but the
right shape). Still model-only: even a perfect certificate does not touch
actual Collatz (bridge = the wall, unchanged).

## 3. VERIFIED: the gap-modulus displacement object (wall side)

Exact identity (verified on real orbits and 206/206 synthetic words):

    P(w) = Σ_{l=1}^q 2^{t_l} 3^{q-l}   (t_l = 0-indexed position of l-th odd step)

satisfies, for `T^k(n) = n+d`, `Δ_k = 2^k - 3^q > 0`:

    P(w) = Δ_k·n + 2^k·d                                        (exact)

Consequences (verified):

  - mod 2^k: recovers the realizer congruence (since `Δ ≡ -3^q`).
  - mod Δ_k: `d ≡ 2^{-k} P(w) (mod Δ_k)` — the displacement is a modular
    function of the word alone.
  - Cyclic rotation: `D(ρw) ≡ (3^b/2)·D(w) (mod Δ_k)` where `D(w) =
    [2^{-k}P(w)]_{Δ_k}`, `b` = rotated-off bit. VERIFIED 206/206 random words.
    So every cyclic word carries a finite multiplicative orbit of displacement
    residues, closing after k rotations.
  - Non-descent forces `0 ≤ d = O(k)` (the displacement is confined to a
    LINEAR-length interval regardless of seed size — because each realizer
    term `2^{t_l}3^{-l} ≤ 1/2` for cone-interior words since `2^α = 3`
    exactly). Hence danger requires `D(w) ∈ [0, O(k)]` — a short-interval
    condition modulo the coefficient gap `Δ_k`, with the resonance `2^k ≈ 3^q`
    built into the modulus itself.

**Honest significance**: a genuine reformulation with NEW structure (the
rotation orbit; the modulus shrinking exactly at resonant lengths). Not yet
leverage: nothing yet forces the displacement residues away from the small
window, and the same equidistribution wall may reappear in this variable.
But it is the first genuinely new arithmetic object the program has had on
the wall side, and it correctly localizes the difficulty (small `Δ_k` ⟺
resonant lengths ⟺ weak constraint — consistent with everything known).

## 4. Corrections integrated into the reduction

  - **Salikhov exponent**: `|p + q1 ln2 + q2 ln3| > Q^{-4.125}` (published
    2007) improves Rhin's 7.616. Danger threshold becomes `n ≲ k^{5.125}`
    (was `k^{8.616}`). The danger zone SHRINKS — the wall gets slightly
    smaller. NOTE: quantifier care — an irrationality-measure statement
    `μ ≤ μ0` yields the `ε`-weakened form `δ_k ≫_ε k^{-(μ0-1)-ε}`, not the
    clean exponent; the published linear-form bounds are the usable kind.
  - **Convergent-length concentration is scale-dependent** (audit correction):
    danger at length k with realizer n requires resonance `θ_k ≲ k/(3n ln3)`,
    so convergent lengths are forced only when `n > 2k²/(3 ln3)`. Small
    realizers need no resonance — the two exceptional conditions are
    partially substitutable. The program's "everything lives at convergent
    lengths" is correct only AFTER the small-realizer end is excluded by
    verification — which it is, but the logic must be stated in that order.
  - **Cone words ≠ first-crossing words**: Terras's coefficient-stopping-time
    equality conjecture and finiteness of coefficient stopping times are
    DIFFERENT conjectures. A proof that every finite first-crossing word
    descends would not alone exclude infinite cone realizers.

## 5. Negative knowledge banked (important)

  - **Translation-invariance obstruction**: any system of statistics invariant
    under translation of the realizer origin (cardinalities, Fourier magnitudes,
    additive energies, 2-adic tree geometry) CANNOT prove the minimum law — a
    translated countermodel preserves all of them yet has bounded min. Any
    proof must use arithmetic information distinguishing the true origin.
    Made concrete by the genuine exceptional branch `Φ(111…) = -1`: the
    negative side of the origin has a permanent cone branch at distance 1, so
    the conjecture depends essentially on the one-sided asymmetry
    `[1,X]` vs `[2^k-X, 2^k)` — invisible to symmetric statistics.
  - **Parseval obstruction**: uniform Fourier bounds of order `o(M_k^{-1})`
    are impossible (some nonzero frequency has `|F_k(h)| ≳ M_k^{-1/2}`).
    Rules out naive absolute-value discrepancy strategies, not targeted ones.
  - **LSB/MSB incompatibility**: the symbolic dynamics is adapted to least
    significant digits, but the exceptional set `[1, k^a]` is specified by
    most significant digits — the fundamental analytic mismatch.
  - **Hardness certificate**: ANY eventual exclusion in `[1, f(k)]` for even
    one `f(k) → ∞` (even loglogloglog) settles the divergent-trajectory
    problem. The plateau is real.

## 6. min_r growth law refinement (verified)

The cone count is not pure `1.93^N` — it carries the meander factor `N^{-3/2}`,
so the random-extremum prediction is `min_r ~ e^{DN}·N^{3/2}`. Fit against the
record data (24 transitions to N=547): SSE drops 47.0 → 22.1 when the
polynomial factor is included; the exponential slope drops 0.062 → 0.044,
closer to the theoretical `D/ln2 = 0.050`. The growth-shape picture in
`MINR_GROWTH_SHAPE.md` should be updated: the correct model is
`log2 min_r ≈ 0.0435 N + (3/2) log2 N + const` — and remaining discrepancy in
the slope is itself interesting (order-one fluctuations are expected from the
Poisson extremal law + record-plateau censoring, per Astra's Q4 analysis).

## 7. Literature leads (unverified as theorems; pointers)

  - Winkler, "Admissible qx+1 Sequences, Semiconvergents, and Rational Catalan
    Numbers" (arXiv:2609.22303) — directly the enumeration of section 1.
  - Chudnovsky (arXiv:2610.28079) Thm 11.1: `μ(log a/log b) ≤ 3` for
    multiplicatively independent rationals — non-strict, formalized claimed.
  - Three recent preprints on counting long stopping times (Fourier moments,
    Fejér kernels, S-unit separation; best exponent X^0.92976 at stopping
    scale `(3/2)log2 X` — far from the extreme-value regime).
  - Nashida preprint: bilinear estimates, lattice `Λ = {(n,m): m ≡ 3^L n
    (2^N)}` short vectors via Bugeaud's p-adic linear forms — a real example
    of 2-adic Diophantine input entering realizer counting.
  - Salikhov (2007, published): the 4.125 linear-independence exponent.

## 8. Net assessment (honest)

This round was worth it. Deliverables ranked by value:

  1. The exact enumeration at records — verified, bankable, converts the
     certificate gap in kind. The single best outcome.
  2. The gap-modulus object — verified exact algebra, first new wall-side
     arithmetic structure in the program's history. Exploratory value TBD.
  3. The corrections (Salikhov exponent, scale-dependent convergence,
     logical distinctions) — real improvements to the reduction's precision.
  4. The negative knowledge (translation obstruction especially) — sharpens
     what any eventual proof must look like; protects against wasted effort.

Nothing here cracks the wall. The wall status is unchanged: `m_N → ∞` unproven,
equidistribution extreme-value control absent, and now CERTIFIED as hard as
the divergent-trajectory conjecture itself even at loglogloglog scales.
The certificate path is genuinely improved. Track B density is closed at
99.66833%. That is the honest state of the program.
