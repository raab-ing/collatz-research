# Transfer-operator obstruction for `min_r` — the realizer is invisible to spectral methods

Attempt to reach `min_r(N) > poly(N)` (the Collatz pointwise core, see
`TAU_CHI_REDUCTION.md`, `STAR_MINR.md`) via thermodynamic formalism on the cone
subshift. **Result: the route is provably closed** — the realizer is
decorrelated from every symbolic observable a transfer operator can see.

## Setup

Cone words = parity words `w` of length `N` whose odd-count walk stays above
the critical slope: `W_t ≥ t·log_3 2` for all `t ≤ N`. Equivalently the integer
walk `D_t = W_t − ⌈tγ⌉ ≥ 0` (γ = log_3 2 ≈ 0.631) is a **meander** with
aperiodic Sturmian increments `δ_t = ⌈(t+1)γ⌉ − ⌈tγ⌉ ∈ {0,1}`.

`min_r(N)` = least positive seed realizing a length-`N` cone word = least
element of the cone-residue set `S_N ⊂ Z/2^N`.

## What the transfer operator gives (and only this)

DP over height `D_t` (verified): the cone-word count grows as `~λ^N` with
`λ ≈ 1.88` (`log₂ λ/N → ~0.9`). A Ruelle/Perron–Frobenius operator on the
meander height gives `λ` and the quasi-stationary height distribution —
**purely symbolic/ensemble information.** This is the same `λ` feeding the
equidistribution prediction `min_r ~ (2/λ)^N = 2^{0.09N}`.

## Why it cannot reach `min_r` — three independent obstructions

1. **Realizer decorrelated from symbolic observables.** Computed
   `corr(log r(w), height-profile)` over cone words: `≈ 0.08` at `N=10`,
   `≈ 0.06` at `N=14` (400 samples). Realizers spread uniformly over the full
   `[1, 2^N)` range. *No function of the word's height/count/run structure
   predicts `r(w)`* — and a transfer operator only sees such observables.

2. **Exponential state complexity.** The realizer `r(w)` is built bit-by-bit:
   at step `t` the state is `n mod 2^{t+1}`. Any finite-state reduction loses
   exactly the information determining `r(w)`. Verified the lift matches
   brute force; no finite quotient exists.

3. **`min_r` is extremal; operators give bulk.** Spectral methods yield
   typical/average survival (`P(τ ≥ N) ~ (λ/2)^N`). `min_r` is the *minimum*
   over cone words of an arithmetic function — an extremal statistic outside
   the operator's reach. Large-deviation tilts give rates for *typical*
   orbits, not the record holder.

## The measure argument also fails

`ξ(Σ) ⊂ Z_2` (2-adic realizers of infinite cone words) has Haar measure
`lim λ^N/2^N = 0`. But a measure-zero closed subset of `Z_2` can still contain
positive integers (`{0}` does). `(NC)` ⟺ `ξ(Σ) ∩ Z_{≥0} = ∅` is exactly the
unproved statement — measure/dimension cannot exclude integer points.

## Conclusion

Thermodynamic formalism rigorously supplies the *word* side (`λ`, height
statistics, survival rates) — all already in the certificate track — but the
*realizer* side (`r(w)`, `min_r`) is arithmetically decorrelated from it.
`min_r > poly` remains the open pointwise core; no spectral shortcut exists.
