# β_D = β: the defective-family count exponent is phase/start-independent

## Statement

Let E_t = o_t − ⌊γt⌋ (γ = 1/log₂3 ≈ 0.63093), the integer meander height of a
parity word. PSC survival ⟺ E_t ≥ 1 for all t ≤ m. For a defective family —
start height D ≥ 1 at position B (phase B), increments e_u = ⌊γ(B+u)⌋ −
⌊γ(B+u−1)⌋ ∈ {0,1} (the Sturmian drift), free bits b_u ∈ {0,1}, killed at
E < 1 — let

    A_s(D,B) = #{(b_0..b_{s−1}) : E_u = D + Σ_{i<u}(b_i − e_{B+i}) ≥ 1 ∀u ≤ s}.

Measured (ekill_def2.c, s ≤ 6000, B ≤ 610, D ≤ 12, all phases):
windowed rates λ_{B,D} = 2^{β_D} agree to ~1e-4 and β_D − β ~ +2e-4 decaying
~1/s. CLAIM: lim_{s→∞} (1/s) log₂ A_s(D,B) = β for ALL (D,B) — the exponent
is independent of start height and Sturmian phase; (D,B) enter only the
prefactor C(D,B) = φ_D(H_B)·(phase overlap).

## Why it should be true — the skew-product picture

The environment e_u is NOT random: e_u = 1 iff {uγ + Bγ} lands in a fixed
interval — a coding of the irrational rotation R_γ on 𝕋 = ℝ/ℤ. The pair
(H_u, θ_u) with θ_u = {uγ + Bγ} is a SKWUR (skew) product: base = rotation
(uniquely ergodic, minimal), fiber = killed height walk with increments
b_u − e(θ_u). The count A_s(D,B) is the partition function of this
fibered killed walk.

Transfer operator on observables f(H,θ):
    (L f)(H,θ) = Σ_{b∈{0,1}} [H + b − e(θ) ≥ 1] · f(H + b − e(θ), θ + γ).

A_s(D,B) = ⟨L^s δ_{(D,θ_B)}, 1⟩-type pairing. The exponential rate is the
top eigenvalue λ of L.

## Proof skeleton (three lemmas)

LEMMA 1 (spectral gap). L has a spectral gap on a suitable space — e.g.
f(H,θ) of bounded variation in θ, supported on the effectively-finite height
range (the killed walk's QSD tail is exponential, so H > H* ≈ O(log s)
carries negligible mass; truncate). The fiber maps H ↦ H + b − e(θ) are
finite-range; the base rotation is an isometry; Lasota–Yorke / Ionescu–Tulcea–
Marinescu theory for such fibered operators gives: simple top eigenvalue
λ > |λ_2|, positive eigenfunction φ(H,θ) > 0, eigenmeasure ν.

LEMMA 2 (phase independence = unique ergodicity). λ does not depend on the
base phase θ_B. The rotation R_γ is uniquely ergodic; Birkhoff sums
(1/s)Σ e(θ_u) → ∫e uniformly in phase. The PF eigenvalue is an ergodic
average of the fibered weights; for uniquely ergodic base the quenched and
annealed rates coincide (this is the "random walk in a uniquely ergodic
environment" regime — cf. Bolthausen–Sznitman / Gallesco–Popov type results
for walks in dynamical environments; here the environment is the Sturmian
coding itself). Concretely: two phases B,B' give e-sequences that are shifts
of the same minimal subshift; the survival counts differ by a boundary term
that is o(s) in the exponent because unique ergodicity makes all Birkhoff
averages converge uniformly. Hence λ(B) = λ.

LEMMA 3 (start independence). λ does not depend on D ≥ 1. Once the walk is
conditioned on survival, its height distribution converges to the QSD
(exponential rate by Lemma 1); A_s(D,B) ~ C·λ^s·φ(D,θ_B) with φ the PF
eigenfunction — D and B enter only through the bounded prefactor
φ(D,θ_B) ∈ [φ_min, φ_max]. Since φ is positive and bounded on the truncated
height range, the exponent is unchanged.

Then A_s(D,B) = C(D,B)·λ^s·(1+o(1)) with λ = 2^β — i.e. β_D = β EXACTLY at
exponential order, and the measured +2e-4 is the finite-s eigenfunction
transient (decaying ~1/s, consistent with the windowed-rate data).

## What is NOT proven here

- Lemma 1 (the gap) is the substantive analytic input — same species as the
  wall's spectral gap but EASIER: here the state (H,θ) is effectively finite
  (H truncated) and the operator is positive — standard PF machinery applies.
  The wall's gap is on the pair-difference/infinite-residue space — harder.
- Lemma 2 needs the uniform-convergence argument made quantitative; the
  Sturmian structure (three-distance theorem) likely gives explicit rates.
- The truncation EHI: justify via QSD tail bound (the killed walk's
  stationary excess is geometric — provable from the drift e∈{0,1} density γ
  and the kill at 1).

## Status

Proof skeleton documented; lemmas identified; numerics support to ~1e-4.
This is a REAL theorem within reach of standard techniques — unlike the
main wall (orbit-value non-concentration) which is equivalent to weak
Collatz. Priority: medium — it firms the induction's count half but does
not touch the residue half.
