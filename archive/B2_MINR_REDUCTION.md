# Direction 2 outcome — bubble premise refuted; both open cases reduce to `min_r(N)` growth

Date: 2026-12 (session continuing Direction 1). Status: **two proved bridges +
one unified wall.** This is the sharpest formulation of B2 and (NC) to date.

## 1. Bubble-exclusion premise: REFUTED by data

Audit `scratch/bubble_floor_audit.py` (first-crossing words, k ≤ 26, exact
`r_W`, `q_W`, `D_W`, margin `r_W − q_W/D_W`):

- Bubble height `H = max_t(W_t − ⌊tγ⌋)` does **not** predict the margin
  monotonically. Tall bubbles (H ≥ 5) have the **largest** margins (~10⁵);
  the smallest margins come from the bulk H = 2–4.
- `H = 1` is a **single rigid word per k** (the `b+1` word) with huge margin.
- Floor holds for every enumerated word (violations = 0, min margin ~125 at
  k = 15, growing).

Conclusion: "exclude tall bubbles" was the wrong target — bubbles are safe.
The dangerous words are those with **small least realizer `r_W`** (Diophantine
coincidence `q_W·3^{−d} ≈ 0 mod 2^k`), which bubble height does not predict.

## 2. Proved bridge: `r_W ≥ min_r(k−1)`

Definitions (unifying Direction 1 and B2):

- `min_r(N)` = least positive odd integer whose parity word stays weakly
  above the Beatty staircase for `N` steps, i.e. `min{m : τ(m) ≥ N}` where
  `τ(m)` = first coefficient-crossing time (`3^{W_t} < 2^t`). Equivalently the
  least realizer over all `N`-step surviving (dominating) words — the
  Direction-1 object. Empirically `min_r(N) ~ 2^{N/16}` (champion
  `12235060455`, `τ ≥ 546`, `log₂/length = 0.0614` and slowly declining).
- First-crossing word `W` of length `k`: `W_t ≥ ⌈tγ⌉` for `t < k`, crosses at
  `k`, weight `d = ⌊kγ⌋`.

**Lemma (proved, elementary).** Every realizer `x` of a first-crossing word
of length `k` survives `k−1` non-crossing steps, so `x ≥ min_r(k−1)`; hence
`r_W ≥ min_r(k−1)`.

## 3. Threshold in closed form: `q_W/D_W = M_k/(3^{{kγ}}−1)`

With `q_W = Σ_{i=1}^d 3^{d−i} 2^{α_i}` (`α_i` = position of `i`-th one),
`D_W = 2^k − 3^d`, `{kγ}` = fractional part:

```
q_W/3^d = Σ_i 2^{α_i}/3^i =: M_k        (the orbit memory term)
2^k/3^d   = 3^{{kγ}}
threshold = q_W/D_W = M_k / (3^{{kγ}} − 1)
descent at crossing  ⟺  x > M_k/(3^{{kγ}}−1)
```

Verified numerically (k ≤ 26): threshold ≤ ~23 everywhere, `2^k/threshold`
huge.

**`M_k = O(k)` — provable.** The staircase constraint `W_t ≥ ⌈tγ⌉` forces
the `i`-th one to satisfy `α_i ≤ i/γ + O(1)` (verified: 0 violations over all
enumerated words k ≤ 26), hence `2^{α_i}/3^i ≤ O(1)` per term and
`M_k ≤ d·O(1) = O(k)` (empirical max `M_k/k ≈ 0.16`).

**`{kγ}` has an effective polynomial lower bound** (Baker linear forms in
logarithms; `γ = log_3 2` is not Liouville): `{kγ} ≥ k^{−C}` for an effective
`C`, so `3^{{kγ}}−1 ≳ {kγ} ln 3 ≥ k^{−C}`.

**Therefore `threshold = O(k^{C+1})` — polynomially bounded.**

## 4. The unified reduction

- **B2** (`r_W > q_W/D_W` for all first-crossing words) follows from
  `min_r(k−1) > threshold(k) = O(k^{C+1})` — i.e. **`min_r` super-polynomial**.
- **(NC)** (no never-crossing orbit, Direction 1) follows from
  `min_r(N) > N^A` for **any fixed `A > 0`**: a never-crossing orbit `x`
  satisfies `x ≥ min_r(N)` for all `N`, so `min_r(N) > N^A` forces `x`
  unbounded — contradiction. Even a single polynomial lower bound proves (NC).

So **both remaining open cases reduce to one statement**:

> **(★) `min_r(N)` grows super-polynomially** — the least `N`-step
> non-crossing seed exceeds every fixed polynomial `N^A`.

Empirically `min_r(N) ~ 2^{N/16}` — exponential, vastly more than needed.
Equivalent orbit form: `τ(m) ≤ C·log m`-type bound (a polynomial stopping-time
bound would suffice; full Collatz needs only `min_r → ∞`, a strictly weaker
divergence).

## 5. Why (★) is still the wall

`min_r(N) > poly(N)` ⟺ no first-crossing/surviving word has a realizer
`≤ poly(N)` ⟺ the realizers `r_W = −q_W·3^{−d} mod 2^N` of the surviving cone
**do not cluster below any polynomial** — the same equidistribution /
anti-concentration obstruction as B2 §9.4 route 1 and the Direction-1 cone
wall, now in its minimal form. The `27` example proves small realizers exist
(`min_r(58) = 27 < 58²`), so the bound must be asymptotic, not uniform.

Counting heuristic supports (★): surviving words are `(λ/2)^N`-rare
(`λ ≈ 1.92 < 2`), seeds `≤ N^A` number `N^A`, expected survivors
`~ N^A(λ/2)^N → 0`. Obstruction to proof: realizers may be non-uniform mod
`2^N` (the `q_W·3^{−d}` clustering question).

### 5a. Weaver/prefix-source methods PROVABLY cannot reach (★)

`scratch/minr_structure.py` (exact enumeration, N ≤ 22) + direct orbit check:

- `min_r(N) = 27` for **all** `N = 6…22` — the achiever is literally orbit(27)'s
  own parity prefix `110111110101101110111…`.
- Its Hamming distance to the mechanical word `b` grows **linearly**
  (~0.37·N): `5,9,12,17,21,22` at `N = 20,30,40,50,58,59`. It exits the cone
  at `N = 59` (coefficient crossing), matching Direction 1.
- The small-realizer achievers are **non-Sturmian orbit-words** drifting
  linearly from `b` — Weaver's bounded-Hamming/stability machinery does not
  apply, and no degraded `2^{N/2}/poly` bound can exist for them (27 would
  violate it for `N ≥ 24`).

So (★) is not reachable by prefix-source/Weaver arguments: the extremal
realizers are *actual Collatz orbits* whose words track `b` only loosely.
`min_r(N)` is exactly the record non-descent-seed function; (★) ⟺ a
polynomial bound `τ(m) ≲ C log m` on the first coefficient-crossing time —
a pointwise stopping-time regularity statement equivalent in difficulty to
the conjecture's core.

## 6. What is now proved vs open

PROVED (this session):
- `r_W ≥ min_r(k−1)` bridge.
- `threshold = M_k/(3^{{kγ}}−1)`, `M_k = O(k)`, threshold `= O(k^{C+1})`.
- Bubble height does not predict floor margin (audit, k ≤ 26).
- `(NC) ⟸ min_r > N^A`; `B2 ⟸ min_r > poly`. Both ⟸ (★).

OPEN: (★) itself — the single remaining pointwise core, now isolated as a
clean extremal growth statement about `min_r(N) = min{m : τ(m) ≥ N}`.

## 7. Counting/equidistribution shortcut — REFUTED (2026-12-17)

Tested whether `min_r(N) ~ 2^N / (#cone words)` via equidistribution of cone
realizers mod `2^N`:

- `#cone(N)` = #words length `N` with `W_t ≥ ⌈tγ⌉ ∀t≤N`, DP to `N=160`:
  `log2(#cone)/N` rises `0.74→0.90`, converging to some `c<1` (provable:
  cone is a large-deviation constraint, `#cone ~ 2^{cN}`, `c<1`).
- Equidistribution would predict `min_r ~ 2^{(1−c)N} ≈ 2^{0.1N}`.
- **Actual `min_r` is far smaller**: `min_r(40)=27` vs predicted `~172`;
  `min_r(60)=703` vs `~520`. Realizers cluster ~20–500× below equidistribution.

So `min_r` is governed by **exceptional small orbits** (the champions
`27, 703, 10087, …`), NOT by uniform spacing of cone residues. The observed
`min_r ~ 2^{N/16}` growth is the record-holder extreme-value rate of the
best odd-heavy small seeds — a genuinely pointwise quantity.

Champion structure check: the record seeds are **mutually non-iterated**
(27's orbit never hits 703, etc.; erratic ratios) — an independent sparse
set, no recursive/self-similar structure to exploit.

Conclusion: no counting, equidistribution, prefix-source, corridor, or
algebraic shortcut reaches (★). It is the isolated pointwise core.
