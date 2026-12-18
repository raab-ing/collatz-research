# Never-crossing divergence — the domination reduction and its wall

Date: 2026-12-17.  Direction-1 attack (Weaver-cone exclusion) on the
divergence half of the Collatz problem.  Result: a clean exact reduction of
the never-crossing case to a single extremal sequence `min_r(N)` — already
computed to `N = 546` by the existing positive-prefix scans — plus a precise
statement of why the Weaver machinery does **not** extend and where the wall
sits.

## 1. Setup

For an orbit with parity word `W` (bits `w_t ∈ {0,1}`, `W_t = #ones in first t`),
the coefficient is `ρ_t = 3^{W_t}/2^t`.  **Crossing** at time `t` means
`ρ_t < 1`, i.e. `3^{W_t} < 2^t`, i.e. `W_t < tγ` where `γ = log_3 2`.

**Never-crossing** (`ρ_t ≥ 1` for all `t`) is the cleanest divergence case:
`T^t(n) = ρ_t n + E_t ≥ n` automatically, so the orbit never descends.

## 2. The domination lemma (exact)

Since `γ` is irrational, `tγ ∉ Z`, so

```
ρ_t ≥ 1  ⟺  W_t ≥ tγ  ⟺  W_t ≥ ⌈tγ⌉   for every t.
```

Writing `req[t] = ⌈tγ⌉ = min{w : 3^w ≥ 2^t}` and `w_t^b = ⌊tγ⌋ = req[t]−1`
(the mechanical word `b`'s prefix count), never-crossing is exactly

```
W_t ≥ req[t] = w_t^b + 1    for ALL t   —  strict domination of `b` by ≥1.
```

So the never-crossing words are precisely the count-paths strictly above the
Beatty staircase `⌈tγ⌉` at every step.

## 3. The reduction to `min_r(N)`

For a length-`N` parity word `w`, its least positive realizer is

```
r_w = least positive residue of  −B_w · 3^{−W_N}  (mod 2^N),
B_w = Σ_{j=1}^{W_N} 3^{W_N−j} 2^{α_j},  α_j = position of j-th 1.
```

(`scratch/weaver_cone_test.py` implements this exactly.)

**Lemma.** `min_r(N) := min{ r_w : w ∈ cone_N }` equals the smallest odd
positive integer `m` with `τ(m) ≥ N`, where `τ(m)` = the coefficient
non-crossing time (number of initial steps with `3^{W_t} ≥ 2^t`).

*Proof sketch.* A length-`N` cone word forces first bit `1` (since
`req[1]=1`), so realizers are odd.  If `m` realizes cone word `w` then `m`'s
first `N` parity bits equal `w`, so `m`'s count path stays `≥ req[t]` for
`t ≤ N`, i.e. `τ(m) ≥ N`; and `r_w ≤ m`.  Conversely any `m` with `τ(m) ≥ N`
has its `N`-prefix in the cone, contributing `r_{prefix} ≤ m`. ∎

**Corollary.** No never-crossing divergent orbit exists **iff**
`min_r(N) → ∞`, i.e. iff `τ(n) < ∞` for every `n` — every orbit's odd-density
eventually drops below `γ = log_3 2`.

This is exactly the object of the existing positive-prefix extremal scans:
`min_r(N)` is the "floor" of the inverse-floor transition tables
(`data/cst-positive-inverse-floor-transition-analysis-1e10.json`,
`cst-positive-prefix-sieve.cpp`).

## 4. Computed growth of `min_r(N)` (existing data)

Record floors (smallest seed with `τ ≥ L`), seed bound `~1.2×10^{10}`:

```
L      floor          log2(floor)/L
 59        703          0.160
135     270271          0.134
224    8088063          0.102
308   63728127          0.084
433 2788008987          0.0725
546 12235060455         0.0614   (champion)
```

`log2(floor)` grows roughly like `L^{0.6}` (fit over `L = 59…546`) — a
stretched-exponential floor `~2^{L^{0.6}}`, still `→ ∞` but with a declining
exponent.  This is **evidence** for `min_r → ∞`, not a proof.

## 5. Why Weaver's bound does NOT extend — the cone is populated

The naive hope was that dominating words inherit Weaver's prefix-source bound
`m(w) ≥ 2^{N/2−7}`.  **False.**  Computation (`weaver_cone_test.py`, exact
residues):

- `min_r(N) = 27` for all `7 ≤ N ≤ 16` — the integer **27** realizes a
  dominating prefix.  In fact `τ(27) = 58`: 27's parity word stays above the
  staircase for **58 steps** before crossing, then converges normally.
- The cone contains "exceptional" small realizers (27, 703, 10087, …) whose
  growth `~2^{L^{0.6}}` is far slower than Weaver's `2^{N/2}` Sturmian bound.

Reason: Weaver's proof needs **bounded discrepancy** (`|W_t − tγ| < 1`, the
Sturmian property).  Dominating words have `W_t ≥ w_t^b+1` (one-sided) but
unbounded excess — tall bubbles are allowed — so Lemmas 2–4 (finite collision,
drift bound, balanced cycle) do not apply.  This is the *same* bubble gap as
B2's corridor theorem (§10.5 of `REALIZER_FLOOR_B2_ANALYSIS.md`).

## 6. The wall — precise statement

Direction 1 reduces the never-crossing divergence case to:

> **(NC) Every orbit's coefficient eventually drops below 1:** for every
> `n`, `∃t : 3^{W_t(n)} < 2^t` — equivalently every orbit's odd-step density
> has `liminf < γ = log_3 2`.

Equivalently `min_r(N) → ∞`.  This is a clean extremal statement with existing
computational infrastructure (the positive-prefix sieve computes `τ(n)` for
seeds to `~1.2×10^{10}`, record `τ = 546`), but it is **unproved** and is a
pointwise statement about all orbits — the same wall as B2/B3 in different
coordinates.  No document derives it; the `2^{L^{0.6}}` trend is evidence only.

### What would close (NC)

- A proof that `min_r(N) → ∞` (any rate).  Candidate routes: a second-moment
  bound on survivors below `M` (density `~(λ/2)^N → 0`, `λ ≈ 1.92`), or a
  direct argument that odd-density `≥ γ` forever forces a realizability
  contradiction.
- A **discrepancy-Weaver theorem** for the cone (bounded-above sub-cone
  `W_t ≤ w_t^b + C` first — bounded discrepancy there).

## 7. Relation to the full problem

(NC) handles only never-crossing orbits.  Crossing-but-never-descending orbits
(the B2 floor `r_W ≤ q_W/D_W` failures) are a *separate* open case — (NC)
does not touch them.  Cycles are handled by the 81-run + J* machinery.
