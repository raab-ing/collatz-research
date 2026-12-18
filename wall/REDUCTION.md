# REDUCTION.md — the descent-threshold reduction of Collatz to a meander problem

Status: working document, mathSUB3. Everything marked [V] is verified
(exhaustive computation or exact algebra); [P] is a proof sketch with a
cited effective input; [C] is the remaining conjecture.

## 1. Setup

Parity word of `n`: `w_i(n) = n_i mod 2` where `n_0 = n`,
`n_{i+1} = T(n_i)`, `T(m) = m/2` (even) or `(3m+1)/2` (odd).

For a word prefix of length `i` with `s_i` odd terms, induction gives the
affine form

    T^i(n) = (3^{s_i} · n + K_i) / 2^i,        K_i ∈ Z_{≥0},

where `K_i = Σ_{p ≤ i, w_p = 1} 3^{s_i − s_p} · 2^{p−1}`  [V, exact].

Call prefix `i` **contracting** if `3^{s_i} < 2^i`, i.e.
`s_i/i < log₂/log₃ = 0.6309297535714574`, and **expanding** otherwise.

## 2. Lemma 1 (exact descent criterion) [V]

For a contracting prefix,

    T^i(n) < n   ⟺   n > τ_i := K_i / (2^i − 3^{s_i}).

τ_i depends only on the word prefix. Hence for a fixed word, descent at
prefix `i` is monotone in the realizer `n`: the least realizer is the
hardest case, and if it clears τ_i every realizer does.

Exhaustive check j ≤ 18 (6,758,249 contracting prefixes over all 2^j
words, least realizers computed exactly): **zero failures** — every word
with a contracting prefix has least realizer `r_w > τ_i` at its first
contracting prefix; observed max τ = 572.5 (j=16, word
`0000001111111111`, r=65472, τ=572.47, margin 114×).

## 3. Lemma 2 (threshold is quasi-polynomially bounded) [P]

Write `K_i = 3^{s_i} · S_i` with

    S_i = Σ_{p ≤ i, w_p=1} 2^{p−1} / 3^{s_p}.

If all proper prefixes of `i` are expanding (`s_p/p > log₂/log₃`), each
summand is `≤ 2^{p(1 − 1.585·s_p/p) − 1}` with `1.585·s_p/p > 1`, so the
sum converges geometrically: `S_i ≤ C(ρ_min)` where `ρ_min` is the
minimum prefix density. Near-critical prefixes degrade `C` like
`1/(1.585ρ − 1)` — large but explicit.

For the denominator, `g_i = 2^i − 3^{s_i} = 2^i·|1 − e^{−Λ_i}|` with
`Λ_i = i ln 2 − s_i ln 3`, a linear form in two logarithms. Baker–Wüstholz
gives `|Λ_i| > exp(−C₀ log² i)` (effective), hence

    g_i > c · 2^i · exp(−C₀ log² i),
    τ_i = K_i/g_i < C(ρ_min) · exp(C₀ log² i) · (3^{s_i}/2^i)
        ≤ exp(O(log² i))        (using 3^{s_i} < 2^i).

**τ_i ≤ P(i) := exp(C₁ log² i)** — quasi-polynomial, uniform in the word.

## 4. Corollary (the reduction) [P, modulo Lemma 2 constants]

Let `n > 1` and suppose its orbit never satisfies `T^i(n) < n`. Then for
every contracting prefix `i` of its parity word, `n ≤ τ_i ≤ P(i)`, so `i`
must satisfy `P(i) ≥ n`, i.e. `i ≥ L(n) := P^{−1}(n) ≈ exp(c√log n)`.

Therefore:

> **Every orbit of `n` either has a contracting parity prefix at some
> position `i < L(n)` — forcing `T^i(n) < n` — or its first `L(n)` parity
> bits are ALL expanding.**

During `L` expanding steps the value grows by
`3^{s_L}/2^L = 2^{L(1.585ρ−1)}` with `ρ > 0.631`, so
`T^{L}(n) ≥ n · 2^{c·L}` — super-polynomial growth in `n` since
`L = exp(c√log n) → ∞` faster than any `log n` power.

## 5. The residual conjecture [C]

Define the **expanding meander**: infinite parity sequences with
`s_i > i·log₂/log₃` for every `i`. Equivalently the walk
`X_i = s_i − ρi` (`ρ = log₂/log₃`, steps `+(1−ρ)` on odd, `−ρ` on even)
stays positive forever — a killed/biased meander with negative drift
`E[step] = ½ − ρ = −0.131` for fair bits.

Residual statement:

> **[C] No orbit of a positive integer realizes an expanding meander for
> `exp(c√log n)` consecutive steps.** (If true for all large `n`, plus
> finite check for small `n`, Collatz follows by strong induction:
> `T^i(n) < n` gives descent to a smaller positive integer.)

## 6. Why this is the right formulation

- The expanding-word count is a meander-survival count. Exact DP
  (verified): # everywhere-expanding words of length `j` ≈ `1.82^j`
  (fraction `≈ 0.91^j` of all words), with period-doubling at odd `j` —
  the signature of CF convergents of `log₂3`. Survival per step `λ ≈ 0.91`.
- This is the SAME killed-meander object the certificate track
  (Route A′, P-LLT, `C/√q` survival bounds) is built to bound. The two
  tracks now share one analytic target.
- Remaining gap (honest): survival bounds count words; excluding actual
  orbit realizations needs the orbit's parity process to be
  meander-like — the 2-adic conjugacy (`parity sequence ↔ Z_2`) is the
  candidate tool. Infinite expanding sequences exist (tree boundary has
  dimension ~log₂1.82 ≈ 0.86); the question is whether any positive
  orbit realizes one — this IS the divergence wall in meander language.

## 7. What is proved vs open — summary

| Statement | Status |
|---|---|
| T^i(n) < n ⟺ n > τ_i (contracting prefix) | proved, exact [V] |
| Every word w/ contracting prefix: r_w > τ_i, j ≤ 18 | exhaustive [V] |
| τ_i ≤ exp(O(log² i)) uniformly | [P] — needs Baker constants written out |
| Non-descenders need expanding meander of length ~exp(c√log n) | [P] corollary |
| No orbit realizes such a meander | [C] — the whole remaining problem |
| Orbit parity process admits survival bound λ^L | open — the bridge to certificate machinery |

## 8. Next attacks, in order

1. Write out Lemma 2 with explicit Baker–Wüstholz constants → makes the
   reduction fully effective (L(n) explicit).
2. Check whether orbit parity bits satisfy a finite-type/Markov property
   that would let survival bounds apply rigorously (2-adic conjugacy).
3. Compare the expanding-meander survival exponent λ≈0.91 with the
   certificate track's P-LLT constant — if the models match, import the
   bound; if not, the discrepancy is itself informative.
4. The period-doubling at odd j suggests the meander's renewal structure
   is governed by CF convergents of log₂3 — the same Diophantine object
   as the realizer-floor γ_{q,X}. One obstruction, two costumes.
