# Round-4 external review questions — the effective pinned kernel (2026-12-21)

Self-contained briefing. This is a NARROW, technical round: two questions about
effective asymptotics for lattice meanders, plus one optional literature probe.
Round 3 already answered the broad questions (the Collatz wall is certified as
the divergent-trajectories conjecture; do not revisit that here). Everything
below concerns one specific analytic object.

---

## 1. The exact object

Binary lattice paths: steps (1,0) [stay] and (1,+1) [up]; write `w_t` = number
of up-steps in the first t positions. Boundary: strict linear staircase
`w_t ≥ ⌊t·d/k⌋+1` where `d/k` approximates γ = log 2/log 3 = 0.6309297535…
from below at convergent/record indices `(k,d)`, gcd(k,d)=1. Because the
records satisfy a fractional-part record condition, the boundary coincides
EXACTLY with the irrational staircase `w_t ≥ ⌊tγ⌋+1` for ALL t ≤ k (this is a
theorem, verified — not an approximation).

The pinned count: `C(L, w0)` = number of paths of length L starting at height 0
(the boundary forces the first step up), ending at exactly `w0`, never crossing
the boundary. Certificate regime: `L = k−1−s` for small fixed `s ∈ {3,…,15}`,
endpoint `w0 = d−2`, so the endpoint sits at clearance `x_s = γ(s+1)−2 + o(1)`
= O(1) above the moving boundary.

The twist: `Z_L` = same sum weighted by `∏_{q=0}^{L-1} a(V_q)` where
`a(v) = exp(−i(π/18)·3^{−v})`, `V_q` = centered height `w_q − qγ`. The twist is
diagonal and position-local with `|a(v)−1| = O(3^{−v})` — effectively supported
within O(1) of the boundary.

NEEDED (this is the whole problem): effective constants in

    C(L, w0)·L^{3/2}/μ^L  =  a0 + a1/L + O(L^{−2})
    Z_L likewise,                                          (*)

as L → ∞ ALONG the record sequence (k → ∞), with constants uniform in k.
Empirically the expansions hold with rms 5e-10 over L ∈ [1535, 24723], NO
arithmetic/oscillatory term, and the coefficients appear stable across 33
records k = 5..24727. μ = 2^{H_2(γ)} = 1.9318… is the entropy growth rate.

## 2. What we already know (do not re-derive)

1. **Exact enumeration at the anchor.** At exact length k the total count of
   such excursions is EXACTLY the rational Catalan number `(1/k)C(k,q)`
   (rational cycle lemma, verified to machine precision), with effective
   all-orders Stirling expansion. The certificate lengths `L = k−1−s` sit
   slightly off the anchor. No ballot-type single-binomial closed form exists
   for the off-anchor pinned counts (tested, absent).
2. **Record-locking (our recent discovery).** The generic irrational-boundary
   pinned count carries an almost-periodic modulation `A(frac(L·γ))` of
   CONSTANT amplitude (verified ±2%, correlation +0.88 with frac(Lγ) — the
   boundary lattice sawtooth). BUT along the certificate sequence
   `frac(L·γ) = frac(frac(kγ) − (s+1)γ) → frac(−(s+1)γ)` since records have
   `frac(kγ) → 0` (mod 1). The oscillation factor CONVERGES rather than
   oscillates; residual variation is `O(θ_k)` with `θ_k` polynomially small in
   k — absorbed into the a1/L correction. This is why (*) has no oscillation.
3. **The irrational-length generating function is nasty.** `F(z) = Σ B_L z^L`
   (free meanders) has dense singularities on its convergence circle — a
   natural boundary — because `frac(nγ)` is dense. Per-record rational GFs
   have finite singularity sets: the kernel coalescence equation is
   `u^k = d/(k−d)` (constant!), so ALL k singularities of the rational record
   GF lie on ONE circle `|z| = z0` — there is no spectral gap in the naive
   sense, yet empirically the subdominant contributions are negligible.
4. **Classical inputs in hand**: the walk is skip-free/binomial; a fluctuation
   / Wiener–Hopf route exists in parallel and reproduces the same renewal
   factor `V(x)`; the expansion mechanism (square-root edge → `L^{−3/2}`) is
   verified quantitatively (amplitude match 10.76 vs 10.6).
5. Do NOT propose: irrationality-measure bounds for log2/log3 (record-locking
   makes them unnecessary); uniform-over-ALL-lengths statements (unneeded —
   the certificate only samples the record-locked lengths); probabilistic
   heuristics (we have those; the need is EFFECTIVE constants).

## 3. THE QUESTIONS

### Q1 (primary): uniform-in-denominator asymptotics for rational-slope meanders

For paths below the rational line of slope d/k with gcd(k,d)=1, the kernel
method (Banderier–Wallner and related) gives exact generating functions with
finite singularity structure, hence exact asymptotic expansions for FIXED
slope. Our problem requires the constants/error control to remain bounded as
`k → ∞` through the convergent record sequence (slope → γ, with the lengths
sampled at `L = k−1−s`).

  (a) Does ANY literature treat rational-slope lattice-path asymptotics
      UNIFORMLY in the slope denominator — e.g. Bizley's exact formula with
      controlled tails, kernel-method error terms explicit in the degree, or
      saddle-point analyses of the kernel coalescence with controlled
      uniformity? Be specific: authors, theorems, whether constants are
      explicit.
  (b) The structural crux: the k singularities of the record GF all lie on one
      circle (kernel coalescence `u^k = const`). Empirically their combined
      contribution is negligible compared to the real positive singularity.
      Is there ANY known machinery controlling the amplitudes of subdominant
      coalescent singularities in kernel-method problems — e.g. through the
      direction/steepest-descent geometry, or cancellation across roots of
      unity evaluated at fixed residue classes `L ≡ −1−s (mod k)`? Note the
      lengths are locked to ONE residue class mod k, which may collapse the
      oscillation exactly.
  (c) Alternatively: is there a direct effective local limit theorem for
      skip-free lattice walks killed at a straight boundary (Denisov–Wachtel
      type) whose arithmetic/lattice correction is EXPLICIT as a function of
      the boundary lattice positions — so that record-locking can be inserted
      to control it? We need the second-order term `O(n^{-1})` effective,
      pinned at O(1) clearance, at criticality (zero drift, the caustic case).

### Q2: effective perturbation control of the twist

`Z_L/C_L` is the expectation of `∏ a(V_q)` over the uniform pinned ensemble —
a diagonal, position-local, summable perturbation of the killed-walk transfer
operator. We need `|Z_L/C_L − e0| ≤ K/L` effective.

  Is there machinery giving EFFECTIVE control of such Feynman–Kac type
  expectations over killed meander ensembles — perturbation theory of the
  renewal function / ladder-height operator, or convergence rates for
  quasi-stationary distributions with explicit constants? The untwisted
  ensemble is exactly enumerable (above), so even a result conditional on
  precise knowledge of the untwisted kernel is useful.

### Q3 (optional, different topic — wall-side literature probe)

For a binary word of length k with ones at positions `t_1<…<t_q`, define
`P(w) = Σ 2^{t_l} 3^{q−l}` — a sum of pure {2,3}-smooth monomials — and the
gap modulus `Δ = 2^k − 3^q`. We need to understand whether the residues
`2^{−k}P(w) mod Δ` can be constrained away from small windows `[0, O(k)]`
as w ranges over order `~1.93^k` admissible words.

  Is there ANY literature on the distribution of subset sums of S-units /
  smooth numbers in residue classes — exponential sums over 3-smooth numbers,
  or large-sieve type bounds in this setting? (Empirically the residues are
  equidistributed with random-extremum behavior; we are probing whether theory
  sees anything. Low expectations — skip if nothing real exists.)

## 4. What a valuable answer looks like

Specific theorems with hypothesis-checks; honest negative knowledge
("uniformity in denominator is exactly the open problem X"); or a precise
sketch of how the pieces assemble. Do not re-derive the record-locking
mechanism, do not propose irrationality measures, do not give heuristics for
things we already measure.
