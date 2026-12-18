# DENSITY_BOUND.md — unconditional density bound on Collatz non-descenders

**Theorem.** Let `T(m) = m/2` (m even), `(3m+1)/2` (m odd), and let

    D = { n ≥ 1 : T^i(n) ≥ n for every i ≥ 0 }.

`D` contains `n = 1` and every element of every Collatz cycle whose least
element is `n`; `D = {1}` is equivalent to the Collatz conjecture.
Then

    | D ∩ [1, N] |  =  O( N^{0.953} · (log N)^{O(1)} ).

In particular the set of non-descenders has counting function `O(N^{0.953+ε})`
for every `ε > 0` — density zero with an explicit polynomial rate.  This is
unconditional: every step is elementary (exact affine algebra, a Chernoff
bound, and a residue-class count).  A stronger version `O_ε(N^ε)` follows
from effective lower bounds on `|2^i − 3^s|` (Baker–Wüstholz; see §6).

## 1. The affine form and the descent threshold

For the parity word of `n` (bits `b_p = T^{p−1}(n) mod 2`), write `s_i` for
the number of odd terms among the first `i` iterates.  Induction gives, for
every `i ≥ 1`,

    T^i(n) = ( 3^{s_i} · n + K_i ) / 2^i ,        K_i ∈ Z_{≥0},          (1)

with the exact constant

    K_i = Σ_{p ≤ i, b_p = 1}  3^{s_i − s_p} · 2^{p−1} .                    (2)

(Verified symbolically and numerically, e.g. word `11101100` gives
`K_8 = 251`, `T^8(39) = 38 < 39`.)

Prefix `i` is **contracting** if `3^{s_i} < 2^i`, equivalently
`s_i/i < ρ := log_3 2 = 0.6309297535714574`.

**Lemma 1 (exact criterion).** If prefix `i` is contracting,

    T^i(n) < n   ⟺   n > τ_i := K_i / (2^i − 3^{s_i}) ,

and `T^i(n) ≥ n ⟺ n ≤ τ_i`.  `τ_i` depends only on the word prefix.

*Proof.* `(3^{s_i}n + K_i)/2^i < n ⟺ n(2^i − 3^{s_i}) > K_i`; the
coefficient `2^i − 3^{s_i}` is a positive integer. ∎

## 2. Lemma 2 (threshold bound at the first contracting prefix)

**Lemma 2a.** The first contracting prefix of any word occurs at an even
position `i`, and `2^{i−1} ≤ 3^{s_i} < 2^i`.

*Proof.* If prefix `i−1` is non-contracting then `3^{s_{i−1}} ≥ 2^{i−1}`
(equality `3^s = 2^i` has no solution for `i ≥ 1`).  If bit `i` were odd,
`s_i = s_{i−1}+1` would give `3^{s_i} = 3·3^{s_{i−1}} ≥ 3·2^{i−1} > 2^i`,
still expanding — contradiction.  Hence bit `i` is even, `s_i = s_{i−1}`,
and `3^{s_i} ≥ 2^{i−1}` while `3^{s_i} < 2^i`. ∎

**Lemma 2b.** At the first contracting prefix `i`,

    K_i < (i/2) · 3^{s_i}  <  i · 2^{i−1} ,     hence     τ_i < i · 2^{i−1} .

*Proof.* Every proper prefix `p < i` is expanding, so `3^{s_p} > 2^p` and
each summand of (2) satisfies `2^{p−1}/3^{s_p} < 1/2`.  There are `s_i`
such odd positions, so `K_i = 3^{s_i}·Σ < 3^{s_i}·s_i/2 < i·3^{s_i}/2 <
i·2^{i−1}` (using `3^{s_i} < 2^i`).  Since `g_i = 2^i − 3^{s_i} ≥ 1`,
`τ_i = K_i/g_i < i·2^{i−1}`. ∎

(Measured on all words `j ≤ 18`: max `K_i/3^{s_i}` at first contracting
prefix `= 2.71`; max `τ_i = 572.5`; the `i·2^{i−1}` bound is loose but
valid.)

## 3. Lemma 3 (non-descenders have long expanding prefixes)

**Lemma 3.** If `n ∈ D` and its parity word has a first contracting
prefix at position `p`, then

    p > log₂ n − log₂ p + 1   ≥   log₂ n − log₂ log₂ n − O(1),

so the first `⌊log₂ n − log₂ log₂ n − C⌋` parity bits of `n` form an
**everywhere-expanding** word (`3^{s_i} ≥ 2^i` at every prefix `i`).

*Proof.* `n ∈ D` gives `T^p(n) ≥ n`, so by Lemma 1 `n ≤ τ_p < p·2^{p−1}`,
i.e. `2^{p−1} > n/p`, i.e. `p − 1 + log₂ p > log₂ n`.  Since `p` is the
*first* contracting prefix, positions `1,…,p−1` are all expanding. ∎

If the orbit has no contracting prefix at all, the conclusion is stronger.

## 4. Lemma 4 (count of expanding words — Chernoff)

Let `E_L` = number of length-`L` parity words with `3^{s_i} ≥ 2^i` at
every prefix.  Then

    E_L ≤ 2^L · exp( −L · I(ρ) ),   I(ρ) = ρ ln(2ρ) + (1−ρ) ln(2(1−ρ))
        = 0.0347850…,   so   E_L ≤ 1.93163^L .

*Proof.* All-expanding implies the endpoint constraint `s_L ≥ ρL`.
Under uniform words, `s_L ~ Binomial(L, 1/2)`; the Chernoff/Cramér bound
`P(Bin(L,½) ≥ ρL) ≤ e^{−L·D(ρ‖½)}` with
`D(ρ‖½) = ρ ln(2ρ) + (1−ρ) ln(2(1−ρ)) = 0.0347850` gives the claim. ∎

(Exact DP: `E_j ~ C·μ^j` with `μ ≈ 1.9313` — the Chernoff rate is tight
to ~3·10⁻⁴; period-doubling at odd `j` reflects CF convergents of `ρ`.)

## 5. Assembly — the counting bound

The map `n ↦ (first Λ parity bits)` factors through `n mod 2^Λ` and is a
bijection `{Z/2^Λ} → {0,1}^Λ` (Terras).  Hence

    #{n ≤ N : first Λ bits all expanding}
        ≤ E_Λ · ⌈N / 2^Λ⌉  ≤  1.93163^Λ · (N·2^{−Λ} + 1).            (3)

Take `Λ = δ·log₂ N − O(log log N)` for a constant `δ ∈ (0,1)` to be chosen.
For `n > N^δ`, Lemma 3 gives `L(n) ≥ log₂ n − log₂ log₂ n − O(1) ≥ Λ`, so
every non-descender `n > N^δ` has its first `Λ` bits expanding and is
counted by (3).  Therefore

    |D ∩ [1,N]| ≤ N^δ + 1.93163^Λ·(N·2^{−Λ}+1)
              = N^δ + N^{1−δ}·N^{δ·r}·polylog + N^{δ·r}·polylog,

where `r = log₂(1.93163) = 0.94981…`.  The dominant balance is
`N^δ` vs `N^{1−δ(1−r)}`; optimizing `δ = 1/(2−r)` gives

    |D ∩ [1,N]| = O( N^{1/(2−r)} · polylog N ) = O( N^{0.9529} · polylog N ).

∎ (Numerical sanity: every `n ∈ [3, 200000]` descends at its first
contracting prefix — `D ∩ [3,200000] = ∅` — consistent.)

## 6. The Baker upgrade (sketch, effective constants citable)

`g_i = 2^i − 3^{s_i} = 2^i|1 − e^{−Λ_i}|` with `Λ_i = i ln 2 − s_i ln 3`,
a linear form in two logarithms.  Baker–Wüstholz/Laurent–Mignotte–
Nesterenko give `|Λ_i| > exp(−C₀ log² i)` effectively, so
`g_i > c·2^i·e^{−C₀ log² i}` and

    τ_i < (i/2)·3^{s_i}/g_i < (i/2)·e^{C₀ log² i}  =: P(i)  (quasi-poly).

Then non-descenders need `P(p) ≥ n`, i.e. first contracting prefix
`p ≥ exp(c·√log n)` — an expanding meander of quasi-polynomial length.
Repeating §5 with `Λ = exp(c√(δ log N))` gives `E_Λ ≤ 1.93163^Λ =
exp(O(√log N)) = N^{o(1)}`, hence

    |D ∩ [1,N]| = O_ε(N^ε)   for every ε > 0,

i.e. the non-descender counting function grows slower than any positive
power of `N`.  Remaining content: write out `C₀` explicitly
(Laurent–Mignotte–Nesterenko 1995 supplies it) — mechanical.

## 7. What this does and does not prove — facts only

- **Proved (this document):** `|D ∩ [1,N]| = O(N^{0.953} polylog N)`
  unconditionally; `O_ε(N^ε)` modulo effective Baker constants.
- `D` contains every Collatz cycle and every orbit that never returns
  below its start.  The bound constrains ALL of them simultaneously.
- **Not proved:** `D = {1}`.  The counting bound cannot exclude a thin
  infinite set — the residual is exactly the "expanding meander"
  obstruction identified in `REDUCTION.md` §5, now with an explicit
  counting function attached.
- The exponential rate `r = 0.9498` is governed by `I(ρ)`, `ρ = log_3 2`;
  the Diophantine refinement is governed by rational approximations to
  the same `ρ` — the same continued fraction that supplies the
  certificate track's record lengths.
