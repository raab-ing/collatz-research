# Collatz ⟸ `min_r(N) > N^{C+1}` — a *polynomial* bound suffices

Reduction of the full conjecture to a **fixed polynomial lower bound** on the
coefficient-stopping-time record function `min_r`. This sharpens our earlier
(★) (`STAR_MINR.md`), which demanded *super*-polynomial growth — that was
overkill. The B2 descent threshold is only polynomial, so `min_r` need only
beat a fixed power.

## The two cases (unchanged decomposition)

Accelerated map `T(n)=n/2` (even), `(3n+1)/2` (odd). Coefficient
`ρ_t = 3^{W_t}/2^t` (`W_t` = #odd inputs in first `t` steps). Affine form
`2^t T^t(n) = 3^{W_t} n + Q_t`, `Q_t ≥ 0`.

- `τ(n)` = first `k` with `ρ_k < 1` (coefficient crossing).
- `χ(n)` = first `k` with `T^k(n) < n` (first descent below start).

`τ ≤ χ` always (`T^k(n)<n` forces `ρ_k<1`). Collatz ⟺ **`τ(n)<∞` for all `n`**
(no never-crossing / high-odd-density orbit) **AND `τ(n)=χ(n)`** (descent at the
crossing). The first is our (NC); the second is exactly **Terras' coefficient
stopping time conjecture** — confirmed as our B2 case.

## The descent threshold is polynomial

De Jesús (arXiv:2611.00459v2, Nov 2026) makes the classical Lagarias descent
criterion explicit. With `M_w = C_w/3^d` (normalized correction) and odd-run
decomposition `M_w = Σ_i (1-(2/3)^{ℓ_i})/ρ_{t_i}`:

  `T^k(n) < n  ⟺  n(ρ_k^{-1}-1) > M_w`.

A first-crossing failure (`T^k(n) ≥ n`) therefore needs

  `n ≤ M_w / (e^Λ - 1)`,   `Λ = k ln2 - d ln3 = -ln ρ_k > 0`.

Bounds: `M_w ≤ k/3`, and `e^Λ - 1 > Λ`. Writing the crossing weight
`d = W_k < k·log_3 2`, the Diophantine form is

  `Λ = k ln2 - d ln3 = {k·log_3 2}·ln3`   (`{·}` = distance below integer).

`{k·log_3 2}` is small only near `log_3 2` convergent/semiconvergent lengths.
Two bounds:

- **Rigorous (irrationality measure):** `Λ ≥ k^{-μ}` (Rhin `μ=13.3`) ⟹
  **threshold `≤ (k/3)·k^{μ} = O(k^{μ+1})`** — polynomial, degree ~14.
- **Empirical (actual `{k·log_3 2}`):** `threshold ≈ k/(3·{k·log_3 2}·ln3) =
  O(k²)` — verified `thr/k² ≤ 0.8` for `k ≤ 20000`, worst at convergent
  lengths (multiples of 1054 = `log_2 3` convergent denominator). `O(k²)`
  rigorously requires `log_3 2` badly approximable (bounded partial
  quotients) — itself open; the `O(k^{μ+1})` bound is the safe one.

> **threshold is polynomial either way** — `O(k²)` morally, `O(k^{μ+1})`
> rigorously. `min_r` only needs to beat a *fixed* polynomial.

## The bridge `r(w) ≥ min_r(k-1)`

A length-`k` first-crossing word `w` has `ρ_j ≥ 1` for `j < k`, so its prefix
`w|_{k-1}` is a non-crossing cone word. Every realizer of `w` is a realizer of
`w|_{k-1}`, hence

  `r(w) ≥ min_r(k-1)`   (`min_r(N)` = least seed surviving `N` non-crossing steps).

A class `w` has a counterexample iff its *least* realizer fails descent:
`r(w) ≤ threshold(w)`. Since `threshold(w) ≤ O(k^{μ+1})`,

  **`min_r(k-1) > O(k^{μ+1})` ⟹ every realizer of `w` descends ⟹ no B2
  counterexample at crossing length `k`.**

## The reduction

- **(NC)** `τ<∞ ∀n`: follows from `min_r(N) → ∞` (for any `m`, once
  `min_r(N) > m`, `m` cannot survive `N` steps, so `τ(m) < N < ∞`).
- **(B2)** `τ=χ ∀n`: follows from `min_r(N) > N^{μ+1}` for `N` in the relevant
  range (empirically `μ+1 ≈ 14.3`; small `k` handled by the verified range
  `χ=τ` to `2.8·10^{19}` — Rozier–Terracol).

> **Collatz ⟸ `min_r(N)` grows faster than `N^{μ+1}`** — a *fixed polynomial*
> lower bound, **not** super-polynomial.

## Why this matters

`min_r(N)` is empirically `~ 2^{N/15}` (exponential, `STAR_MINR.md`), so it
exceeds *any* polynomial with enormous margin. The only obstruction is
*proving* a polynomial lower bound — still the pointwise core, but now the
target is explicit and vastly weaker than exponential. `min_r > N^{14}` would
suffice; we observe `min_r ~ 2^{0.067N}`.

The polynomial-vs-exponential distinction matters for technique: a bound like
`min_r > N^{14}` may admit softer arguments (polynomial/meander survival,
finite verification + induction) that cannot reach exponential growth.

## Quantitative sharpening (2026-12-19, external derivation, verified numerically)

A cleaner quantitative form of the descent lemma, plus an exact equivalence,
due to an external review. All numerically verified here (0 violations in
4000 seeds for the descent bound; identity to `1.5e-14`; cone bound `S≤q/3`
in 2000 cases).

**First-crossing descent lemma.** For `k = τ(n) < ∞`, the exact identity
`n_{i+1}/n_i = (3^{w_i}/2)(1+1/(3n_i))^{w_i}` telescopes to
`log(T^k(n)/n) = W_k log3 − k log2 + Σ_{w_i=1} log(1+1/(3n_i))`.
Pre-crossing `n_i ≥ n` (since `n_i = C_i n + E_i`, `C_i≥1`, `E_i≥0`), so the
correction `Σ ≤ k/(3n)`; Rhin gives `k log2 − W_k log3 = δ_k ≥ k^{-B}`
(`B=13.3`, asymptotically `7.616`). Hence

    log(T^k(n)/n) ≤ −k^{−B} + k/(3n),
    and  n ≥ (2/3)·k^{B+1}  ⟹  T^k(n) < n  (strict descent).   [verified]

**Exact equivalence.** With `F(X)=max_{n≤X}τ(n)` and `H_K(n)` the hitting
time of `[1,K]`:

    (M)  min_r(N) = N^{ω(1)}     ⟺     F(X) = X^{o(1)}
                ⟺   (D)  ∃K finite:  max_{n≤X} H_K(n) = X^{o(1)}.

`(M)⟹(D)` by concatenating crossing blocks (each endpoint drops by
`exp(−1/(2F^B))`, so `H_K ≲ 2F^{B+1}log X`); `(D)⟹(M)` since reaching
`[1,K]` forces coefficient crossing (`τ≤H_K`), and under (D) every orbit is
eventually periodic with cumulative coefficient →0, so `τ<∞` on the finite
set too. `(M)` thus rules out **all divergent trajectories** and leaves only
finitely many cycles; ordinary Collatz is *not* recovered (it gives only
`min_r→∞` unquantified), and nontrivial cycles are invisible to the cone
bound (their `3^q<2^p` coefficient drops below 1).

**Sharpened exponent.** Using the asymptotic Rhin exponent, **only
`min_r ≫ N^{8.62}` is needed to exclude every divergent positive
trajectory** (not super-polynomial, and better than the `14.3` of the
non-asymptotic measure). Contrapositive: a divergent trajectory forces
`min_r = O(N^{8.616})` along an unbounded subsequence — i.e. it must produce
arbitrarily large *polynomially small* cone realizers.

**Near-resonant separation.** With `S(w)=Σ 2^{o_j}/3^j` and
`δ_k = k log2 − q log3` (`q = ⌊kγ⌋`), the exact identity
`T^k(n)=e^{−δ_k}(n+S(w))` gives non-descent iff `n ≤ S(w)/(e^{δ_k}−1)`.
Cone gives `S(w) ≤ q/3` (verified), so dangerous realizers obey
`r_w ≲ q/(3δ_k)`.  Splitting by exit resonance:
- **ordinary exits** (`δ_k` bounded below): dangerous realizer `= O(k)` —
  only linearly-small seeds;
- **near-resonant exits** (`δ_k ~ k^{−B}`, i.e. `k` a convergent of
  `log₂3`): threshold up to `O(k^{B+1})` — the polynomial danger zone.

So the *hard* non-descent cases concentrate at the **convergent lengths of
`log₂3`** — exactly the CF/scan-layer structure of the certificate track
(spacing `1054`, the assembly modulus `A(k)`). The pointwise `min_r` wall
and the certificate convergent layers are attacks on the *same* critical
lengths; dangerous realizers elsewhere are only linearly small.


2. **Small-`k` gap**: `min_r(N) > N^{14}` fails for small `N` (min_r is small
   there). Crossings with `k-1 < N_0` leave seeds `n ≤ threshold ≤ N_0^{μ+1}`;
   whether this finite range is covered by verification or needs the per-word
   threshold (usually `≪` worst case) is a bookkeeping question.
3. **Improve `μ`**: a better irrationality measure for `log₂3` lowers the
   required exponent `C`, weakening the `min_r` target further.

## Prior art located

- Terras (1976), Garner (1981): coefficient stopping time `τ`, conjecture
  `τ=χ`, residue-class correspondence.
- Lagarias (1985) survey: descent criterion `n > ε_k^{-1}ρ_k(v)`, Theorem E
  ("only smallest class element can fail", via Baker–Feldman linear forms).
- De Jesús (arXiv:2611.00459v2): explicit run-decomposition threshold,
  `≤81` odd-runs proved, counterexample needs `≥82` runs / `k ≥ 1.04·10^{10}`.
- Rozier–Terracol: `χ=τ` verified to `2.8·10^{19}`; paradoxical sequences
  excluded for `93 ≤ j ≤ 301993`.
- Nikzad–Frinkle–Bagherzadeh: reciprocal-sum bound `ρ_k > 0.944` on shortest
  counterexample.
- Hercher / Simons–de Weger: run-count methods for cycles (`m ≥ 92`).

## UPDATE (2026-12-21) — exponent improvement: Salikhov 5.125 replaces Rhin 8.616

The linear-form input can be strengthened. Salikhov (2007, published,
Dokl. Math. / S1064562407060361) proves `|p + q1 ln2 + q2 ln3| > Q^{-4.125}`
for large Q, improving Rhin's `H^{-7.616}`. Consequently the resonance gap
satisfies `delta_k >= k^{-4.125}` and the dangerous-realizer threshold becomes

    r_w <= q/(3 delta_k) = O(k^{5.125})   (was O(k^{8.616})).

The polynomial target in the reduction tightens accordingly:
`min_r(N) > N^{5.125+eps}`-scale exclusion now suffices where N^{8.616} was
used. The wall SHAPE is unchanged (still polynomial vs exponential empirical
growth, still convergent-length concentration, still beyond computation:
k^5.125 ~ 10^13..10^27 at k=306..79335 vs k^8.616 ~ 10^21..10^42 -- the first
convergent lengths move closer to but not within reach). Also noted in the
round-3 audit: irrationality-measure statements `mu <= mu0` yield only the
epsilon-weakened exponent; use the published linear-form versions.
See ASTRA_ROUND3_BANKED.md §4.
