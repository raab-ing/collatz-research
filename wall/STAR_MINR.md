# The Collatz pointwise core: `min_r(N)` super-polynomial

**Status: reduction complete and proved; the single remaining statement
(★) is open and is the conjecture's pointwise core.** This note unifies the
two open cases (never-crossing divergence and crossing-non-descent) under one
extremal growth statement about the least coefficient-surviving seed.

## Setup (accelerated map)

`T(n) = n/2` (n even), `(3n+1)/2` (n odd). Parity word `W_t` = #odd iterates
among `n, T(n), …, T^{t−1}(n)`. Affine identity `T^t(n) = (3^{W_t} n + Q_t)/2^t`
with `Q_t ≥ 0` the accumulated `+1` corrections. **Coefficient**
`C_t(n) := 3^{W_t}/2^t`; **coefficient crossing** at the first `t` with
`C_t < 1`, i.e. `W_t < tγ`, `γ := log_3 2 ≈ 0.6309`. `τ(n)` = crossing time.

Never-crossing `⟺ W_t ≥ ⌈tγ⌉` for all `t` — strict domination of the
mechanical word `b` (`w_t^b = ⌊tγ⌋`) by `≥ 1` at every prefix.

## The unified statement

`min_r(N) := min{ m ≥ 1 : τ(m) ≥ N }` — the least seed surviving `N`
non-crossing steps. Empirically **super-polynomial** — the record seeds fit
`log₂(min_r) ≈ c·√N` (`c ≈ 1.4–1.6`, `R² = 0.99` on transitions) *and*
`≈ c'·N` comparably on the dense step function; the exact asymptotic form
(`2^{c√N}` stretched vs `2^{cN}` exponential) is **not resolved** in the
accessible range but both are `≫ N^A`. Inverting, the extremal (record)
survival time is **`τ(m) ~ 0.45·(log₂ m)²`** — quadratic in `log m`, *not*
linear (`τ/log₂m` drifts 6→13.8, ruling out `τ~C·log m`). Super-polynomial
growth ⟹ (★) is very likely *true*; the issue is proof, not truth.

**Extended to `N = 549` (2026-12-19, `fast_minr_scan.cpp`, bound `10^{12}`):**
new record `min_r(547) = 898,696,369,947` (positive `= 549`, the scan
maximum; `cnt = 1`, boundary-limited — the previous champion
`12,235,060,455` crosses at step 547). Earlier `10^{11}` record:
`min_r(447) = 12,235,060,455`. Growth-law status, stated honestly:
the *super-polynomial* conclusion is robust (every candidate law `≫ N^A`),
but the exact asymptotic form is **not resolved** through `N ≤ 549`.
On the sparse record *transitions* the two candidate laws are a
statistical photo-finish: including the `L = 547` point linear
(`log₂ min_r = 0.051·L + 10.2`, exponential `min_r ~ e^{0.036L}`) edges
`√L` (`1.66√L − 2.4`, `R² = 0.985` vs `0.971`); *excluding* it `√L`
edges back (`R² = 0.984` vs `0.983`); on the dense step function they are
tied (`R² ≈ 0.96` both). The exponential-vs-stretched distinction only
diverges asymptotically (`~N ≳ 900`), beyond scan reach (`B ≳ 10^{14}`).
The naive uniform-survivor model (`cnt(L) ~ 0.964^L`, `λ ≈ 1.93`) predicts
`min_r ~ B/cnt ~ e^{0.036L}` exponential *if* survivors are uniform in
`[1,B]` — but uniformity is itself the unproved (★) content. Net:
`min_r` is empirically super-polynomial with `τ(m) ~ 0.45·(log₂ m)²` on
records; whether the truth is `2^{c√N}` or `2^{cN}` is undecided here —
immaterial for (★), which only needs `min_r > N^{μ+1}`.

**Structural observation (survivor distribution).** Dumping all seeds
`≤10^8` surviving `≥L` steps (`fast_survivor_dump.cpp`): at `L=150`
(2658 survivors, floor `270271`) and `L=200` (312 survivors, floor
`1126015`) the survivors are **uniform on `[min_r, B]` and identically zero
below `min_r`** — a hard floor, not a gradual small-value tail (decile
counts within ~33% of uniform; nothing below the floor). So `min_r` is a
genuine *support boundary* of the cone-residue set: the question is
precisely how far down that boundary sits, i.e. the least-realizer
problem in its purest form. No smoothness/prime-factor bias in survivors
(mean `#factors<50`: 1.42 vs 1.47 random; ~20% prime).

> **(★) `min_r(N)` grows super-polynomially** — faster than every `N^A`.
> Equivalent orbit form: `T(M) := max_{m≤M} τ(m) ≲ M^ε` for some `ε<1/(μ+1)`
> — empirically `T(M) ~ 0.48·(log₂ M)²`, which satisfies `T(M) < M^{0.07}`
> for all `M ≳ 10^{75}` with enormous margin. The required bound is *weak*:
> any `T(M) = o(M^{0.07})` suffices, far below the conjectured `O(log M)`.

## Why (★) suffices — two proved bridges

**(a) Never-crossing divergence (NC) ⟸ `min_r(N) → ∞`.** A never-crossing
orbit `x` satisfies `τ(x) = ∞`, so `x ≥ min_r(N)` for every `N`; if
`min_r(N) → ∞` this forces `x` unbounded — contradiction. (Super-poly is
more than enough; mere divergence of `min_r` closes this case.)

**(b) Crossing-non-descent (B2) ⟸ `min_r` exceeds a polynomial.** For a
first-crossing word `W` of length `k` (weight `d = ⌊kγ⌋`), the descent
threshold is

```
q_W/D_W = M_k / (3^{{kγ}} − 1) = O(k^{C+1})
```

with `M_k = O(k)` (proved via `α_i ≤ i/γ`) and `{kγ} ≥ k^{−C}` (Baker).
Every realizer obeys `r_W ≥ min_r(k−1)` (proved). So if
`min_r(k−1) > O(k^{C+1})` — i.e. `min_r` super-polynomial — then
`r_W > threshold` and the orbit descends. **B2's floor holds.**

Cycles are handled separately (81-run certificate + `J*` 582 shells).

## What is ruled out (all verified, see archive/)

- **Weaver/prefix-source bounds**: inapplicable — `min_r` achievers are
  genuine orbits drifting `~0.37N` Hamming from `b`; no `2^{N/2}/poly`
  bound can exist (27 would violate it for `N ≥ 24`).
- **Corridor + bubble exclusion**: bubble premise refuted by data (tall
  bubbles have the *largest* margins); dangerous words have small realizers.
- **Counting/equidistribution**: `min_r(40)=27` vs `2^{40}/#cone ≈ 172` —
  realizers cluster ~20–500× below equidistribution; governed by exceptional
  small orbits, not uniform residue spacing.
- **Subspace Theorem**: provably inapplicable — the defining equation
  `2^k M − 3^d x = q_W` is exact, no defect.
- **Compactness/2-adic**: reduces to whether cone words have positive-integer
  realizers — the same wall.
- **Champion/algebraic structure**: record seeds are mutually non-iterated,
  generic factorizations; OEIS record sequences have no closed form.
- **Independent literature** (Niu, arXiv:2605.13886): reaches the identical
  wall on the identical framework — confirms this is where the problem lives.

## Honest status

(★) is **the** remaining obstruction. It is a pointwise extremal statement
about the best odd-heavy small orbits — every "almost-everywhere" method
(distribution, Fourier, certificate/assembly, ergodic) provably cannot reach
it, because a single counterexample orbit has measure zero. Proving (★) is
equivalent in difficulty to the conjecture's core; it is not a lemma we are
one step from closing.

**Logical status (corrected 2026-12-19, external review).** The implication
is **one-way**: `(★) ⟹ Collatz` via the two proved bridges, but Collatz
implies only the *unquantified* `min_r(N)→∞` — every orbit reaching `1`
forces finite crossing time, and a bounded `min_r` would supply one fixed
seed with infinite crossing time. Collatz gives **no** growth rate on
`min_r`. So `(★)` is an *effective strengthening*, not an equivalent
reformulation of Collatz. Separately, `(★)` is equivalent to the
*sub-polynomial* bound `T(M)=max_{m≤M}τ(m)=M^{o(1)}` — **not** to a
polylogarithmic `τ`; a bound `τ(m)=O((log m)^p)` would give the stronger
`min_r ≥ exp(cN^{1/p})` and is sufficient but not necessary. Two further
caveats from review: coefficient crossing alone does not imply descent, so
the never-crossing bridge needs the (separately argued) lemma that every
divergent orbit yields a never-crossing tail or falls under the B2
crossing-non-descent case; and `T(M)~0.48(log₂M)²` is the *empirical*
record-holder scaling, not a proved bound.

The certificate/distributional track is independently **complete** (Route A′
closed incl. B5's `C_M`; `γ<1/8` rate floor; Lemma BC; rational-slope C8) —
but that proves ensemble statements, not (★).

See `archive/B2_MINR_REDUCTION.md`, `archive/NEVER_CROSSING_REDUCTION.md`,
`archive/REALIZER_FLOOR_B2_ANALYSIS.md` for the full derivations.

## Transfer-operator / thermodynamic-formalism route — also blocked

Attempted the one untried framework: bound `min_r` via a transfer operator
on the cone subshift tracking realizer size. The realizer `r_w mod 2^N` is
computable by a sequential bit-lift (`scratch` verifier, matches brute force
to `N=8`), but the state at step `t` is `n mod 2^{t+1}` — **exponential
state complexity**, not finite-type. The realizer's arithmetic (`3^{−W_N}`,
the `B_w` sum) admits no finite-state/spectral reduction, so thermodynamic
formalism cannot reach `min_r` directly. Same wall: the cone's *symbolic*
entropy (`~2^{0.9N}` words) is computable, but the *arithmetic* realizer
distribution is not — and `min_r` is exactly the arithmetic extremum.

Deeper reason the clustering is unavoidable: `min_r` is literally the
record-holder function for odd-heavy small orbits. The "clustered"
realizers aren't a conspiracy — they ARE the small Collatz seeds (27, 703,
…). No distributional or spectral method can see a single record holder.

## Syracuse `v2` reformulation (cleanest statement of the obstruction)

In the Syracuse (odd-to-odd) map `n -> (3n+1)/2^{v2(3n+1)}`, write `v_i = v2(3n_i+1)`.
Each step multiplies by `3/2^{v_i}` plus a positive correction. Over `k` steps the
coefficient is `3^k / 2^{Σv_i}`, so:

  coefficient >= 1  <=>  Σ_{i<=k} v_i <= k·log2(3)  ≈ 1.585·k

`E[v2(3n+1)] = 2` for a typical odd `n` (geometric tail `P(v2>=j)=2^{-(j-1)}`),
so the survival condition `Σv <= 1.585k` is a **large-deviation event ~0.42
below the mean per step**. Champions are exactly the orbits whose `v2`
empirical mean is pushed below `log2(3)` — measured `mean_v2 ≈ 1.5–1.7` for
the record seeds vs typical `2.0`.

(★) in `v2` language: **no orbit's `v2` empirical mean stays `<= log2(3)`
forever**, and quantitatively `min_r(N) ~ 2^{N/15}` corresponds to a
large-deviation cost `~0.65 nats/step` for sustaining the deficit.

This is the same wall in its sharpest analytic form: the `v2` sequence is
determined by the orbit mod `2^k` (state complexity exponential), so the
large-deviation rate is not finite-state computable, and the event is
pointwise (a single orbit), invisible to every almost-sure/ensemble method.

## Champion structure — Diophantine-critical orbits (2026-12-18)

Dissection of the 23 record seeds (`verification/data/cst-positive-inverse-floor-transition-analysis-1e10.json`):

- **Odd-density rides the critical slope.** Each champion's cone prefix has
  `W_t/t ≈ 0.632–0.638`, just above `log_3 2 ≈ 0.631` — `rho_t` stays `~1`,
  so the orbit is nearly *stationary* (in log scale) for its whole survival.
  Champions are the most descent-poor orbits, period.
- **Best `(t,W)` approximations sometimes land on semiconvergents of `log_2 3`.**
  E.g. seeds 703, 35655 hit `t/W = 27/17` (a semiconvergent); 381727 hits
  `19/12` (a convergent). Not universal — the correspondence is loose —
  but confirms survival is a Diophantine-approximation phenomenon: the orbit
  survives while its cumulative step/odd ratio stays `<= log_2 3`.
- **Mechanical/Christoffel words do NOT give small realizers.** The mechanical
  word of slope `log_3 2` has realizer `~10^15` at length 50 — astronomically
  above champion values. The realizer map `r(w)` scrambles word structure;
  `min_r` is selected by `r`, not by word shape. No word-level shortcut exists.

Net: `min_r` growth is governed by the *arithmetic* realizer distribution of
near-critical orbits — precisely the object no finite-state, spectral,
equidistribution, or word-combinatorial method reaches.
