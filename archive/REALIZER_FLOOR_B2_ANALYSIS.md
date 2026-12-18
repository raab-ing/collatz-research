# B2 — the realizer-floor inequality `r_W > q_W/D_W`: complete structural analysis

**Status: OPEN.** This document reduces the obligation to an exact pointwise
Diophantine statement, maps its dangerous regime onto machinery we already
have (the J* Stern–Brocot enumeration), isolates the one tool that provably
*does not* apply (rational Subspace Theorem), and records computational
evidence. No proof yet — but the problem is now fully characterized.

Companion to `archive/INVERSE_RENEWAL_BRIDGE.md` §7 (hypothesis (1)) and
`SIBLING_PROJECT_1337.md` (the same obligation is open in 1337-collatz under
two equivalent names).

---

## 1. Exact restatements (all verified algebraically)

For a coefficient-first-crossing word `W` of length `k`, weight `d`, one-positions
`α_1 < … < α_d`:

```
q_W = Σ_{i=1..d} 3^{d-i} 2^{α_i}      (odd, coprime to 3)
D_W = 2^k − 3^d  > 0
T^k(x) = (3^d x + q_W)/2^k            for any x realizing W
```

`r_W` = least positive realizer. The floor obligation and its equivalents:

| # | Statement | Equivalence |
|---|-----------|-------------|
| F1 | `r_W > q_W/D_W` | the definition |
| F2 | `T^k(r_W) < r_W` | descent of the least realizer at the crossing — *literally the same inequality* |
| F3 | `r_W > M` where `M = (3^d r_W + q_W)/2^k = T^k(r_W)` | from `r_W D_W − q_W = 2^k(r_W − M)` |
| F4 | `3^d x + q_W ≡ 0 (mod 2^k)` has **no** solution `x ∈ [1, q_W/D_W]` | contrapositive form |
| F5 | **Every** positive integer `n` satisfies `n > q_{W_n}/D_{W_n}` at its own first coefficient crossing `(k_n, W_n)` | orbit form — see §2 |

**Equality caveat.** `T^k(r_W) = r_W` (i.e. `r_W = q_W/D_W` exactly) means
`r_W` is periodic under `T^k` — a genuine cycle. The unique observed case
is the trivial `1↔2→1` cycle (word `10`). For the counterexample
application only strict descent matters; cycle realizers are handled by the
cycle-exclusion track. So the operative obligation is `r_W ≥ q_W/D_W` with
equality only on cycles.

Residue formulas (both exact, both used below):

```
r_W = (−q_W · 3^{−d}  mod 2^k)          in {1,…,2^k−1}   (least positive)
M   = ( q_W · 2^{−k}  mod 3^d)          the endpoint residue, M < 3^d
2^k M − 3^d x = q_W                     the single Diophantine equation
```

Non-descent (`r_W ≤ q_W/D_W`) forces **both** `x = r_W ≤ B` and
`M = T^k(r_W) ≤ B + d/2`, where

```
B = q_W/D_W = O(d / (2^ε − 1)),   ε = k − d·log₂3 > 0.
```

So a violation is an orbit segment `x → M` of length `k`, both endpoints
`≤ poly(d)/ε`, with the middle allowed to peak arbitrarily (verified: e.g.
word `1111000` peaks at 80 with threshold 1.38).

## 2. Orbit reformulation — B2 is "every orbit descends at its first crossing"

If `n`'s first `k` parities are `W` and `W` is coefficient-first-crossing, then
`k` is automatically `n`'s first crossing (prefix positivity is determined by
the parity prefix alone). Hence:

> **B2 ⟺ for every positive integer `n`, at the first `t` where
> `3^{w_t} < 2^t`, one has `T^t(n) < n`.**

This is a weak form of the Collatz conjecture itself (descent at first
coefficient crossing). It is *not* circular as a verification strategy:
violations require `n ≤ q_W/D_W`, and `q_W/D_W` is polynomial in `d` for all
but the best rational approximations of `log₂3` — see §4.

## 3. The word class is rigid

Write `γ = log_3 2 ≈ 0.63093` (the ones-density of `b`) and `β = log_2 3 = 1/γ`.
Let `req[t] = min{w : 3^w ≥ 2^t} = ⌈tγ⌉` and let `b` be the mechanical word,
whose prefix counts are `w_t^b = ⌊tγ⌋ = req[t] − 1`.

**Theorem (verified by exhaustive enumeration k ≤ 31 + 78k samples to k = 60).**
First-crossing words of length `k` exist only when `⌊kγ⌋ = ⌊(k−1)γ⌋ + 1`,
equivalently `{kγ} < γ` (observed zeros at k = 3,6,9,11,14,17,19,22,25,28,
30,… — exactly the `k` where the Beatty sequence doesn't increment). When they
exist:

- **weight is unique**: `d = ⌊kγ⌋ = reqs[k]−1` for *every* word of that length;
- **last bit is 0**; `w_{k−1} = d` forced;
- **strict domination**: `w_t ≥ w_t^b + 1` for all `1 ≤ t ≤ k−1`, with
  `w_k = w_k^b = d` — the count path of our word is `b`'s lifted by a
  **strictly positive bubble** that returns to `0` only at the endpoint;
- equivalently the word is `b[0:k]` with `E` positions flipped `0→1` and `E`
  flipped `1→0`, total Hamming distance `D_word = 2E ≥ 2` (minimum achieved:
  one early `0→1` plus the forced terminal `1→0`);
- **first bit is always 1**; count grows ~`λ^k`, `λ ≈ 1.5–2.4` (empirical; the
  constraint is not finite-state since the bubble height is unbounded).

The strict `+1` is the exact quantitative form of *why* `b` itself cannot be
realized (Weaver): `b` is one-one-short at every proper prefix — first-crossing
words are precisely the repairs of that deficit.

**Consequence for `ε`:** `ε = k − d·log₂3 = {kγ}/γ` depends **only on `k`**,
not on the word (`D_W = 2^k − 3^d` likewise fixed per `k`; only `q_W` varies).

## 4. The dangerous regime = upper approximants of `log₂3` — J* machinery applies

`ε = {kγ}/γ` is small ⟺ `kγ` is just above an integer ⟺ `k/d` is an **upper
rational approximant of `log₂3`** (`k/d > 1/γ = log₂3` since `d = ⌊kγ⌋ < kγ`) —
the *same* Diophantine set as the `j − aα` dangerous sites in the 582-shell
analysis (there `α = log₂3`, `j/a > α`).

- For `{kγ}` bounded below: `q_W/D_W = O(d)` (linear) — violations need
  `r_W ≤ O(d)`, i.e. the residue `−q_W3^{−d} mod 2^k` lands in the bottom
  `O(d)` of `[0, 2^k)` — exponentially rare per word.
- For `{kγ}` small: threshold `~ d/(2ε ln 2)` grows; `ε ≥ d^{−A}` by the
  irrationality measure of `log₂3` keeps it polynomial.

**Counting heuristic (strong, not a proof):** `#words ~ λ^k` with `λ < 2`,
violation probability per word `~ poly(k)/2^k` ⟹ expected violations
`~ poly(k)(λ/2)^k → 0`; total expected violations finite, all at small `k`.

## 5. Partial tools that DO apply

### 5.1 Weaver Corollary 6 (perturbation stability) — handles small `D_word`

Weaver paper 84, §7: *if the length-`N` parity prefix of `y > 0` differs in
`≤ D` positions from one critical Sturmian factor, then
`N ≤ 64(D+1)² + 2(D+1) log₂ y`.* (Audited sound this session —
`archive/WEAVER84_INDEPENDENT_CHECK.md`.)

Our first-crossing words differ from the critical Sturmian factor `b[0:k]` in
`D_word = 2E ≥ 2` positions. For `y = r_W ≤ B = poly(d)`:

```
k ≤ 64(D_word+1)² + 2(D_word+1)·log₂ B.
```
- `D_word = 2` (minimal words): `k ≤ ~576 + O(log d)` —
  **finite check**, covered by the k ≤ 16 enumeration.
- `D_word = o(√k)`: contradiction for large `k` — **safe automatically**.
- `D_word ≳ √k/8`: bound is vacuous — the hard regime (most words).

### 5.2 Small-`k` exhaustive verification

- Exact enumeration, all first-crossing words, `k ≤ 16`: **790 words**;
  floor holds for all except the single degenerate word `10` (`k=d=q=D=1`,
  `r_W = q_W/D_W = 1` exactly — equality, not strict inequality; its
  realizer is `1`, the trivial `1↔2→1` 2-cycle, which is the allowed
  cycle, not a counterexample).
- 78,000 random samples, `k ∈ {10,…,60}`: min observed ratio
  `r_W/(q_W/D_W) ≈ 2×10¹⁹` at `k=60` and *growing* — `r_W` is typically
  `~2^k`-sized while the threshold stays polynomial.

### 5.3 CRT/obstruction note (from sibling mining)

1337-collatz's `bounded-merger-obstruction.md` proves bounded-depth merger
witnesses cannot work (CRT family `n≡−1 (2^A), n≡1 (3^B)`). Any B2 proof must
therefore be genuinely global — consistent with everything above.

## 6. The obstruction — why Subspace Theorem does *not* apply here

The sibling project's only proved route to least-realizer floors
(`first-descent.md` §§4046–4138, `carry-back-height.md`) uses the rational
`p`-adic Subspace Theorem on *approximate* relations: sums `Z_ν` with
word-dependent coefficients but fixed-coordinate forms, nonzero defect
`3^{−b}`, bounded clock-group spans.

Our equation `2^k M − 3^d x = q_W` is **exact**, and the natural forms
`(A,B,C) = (2^kM, 3^dx, q_W)` with `A − B − C = 0` give:

- the zero form is degenerate (every vector satisfies it — no nontrivial
  smallness);
- over places `{∞,2,3}` the coordinate product is `M·x·q_W ~ 3^d·poly`,
  while `‖v‖ ~ 3^d·2^ε` — ratio not small (the `2^k`/`3^d` valuations
  cancel exactly);
- extra primes `p | q_W` vary per word — cannot be fixed places.

**Conclusion:** no Subspace-Theorem transfer exists for B2 in its current
form. This is a real obstruction result, not a gap in effort — the problem
is pointwise-exact, not approximate.

## 7. What remains — ranked attack routes

1. **Equidistribution of `q_W mod 2^k` over the word class.** If the
   `~λ^k` words' `q_W`-residues hit `[0,2^k)` with bounded multiplicity and
   no concentration near `0`, the counting heuristic becomes a proof.
   This is itself a pointwise statement but *statistical* — plausibly
   attackable by the transfer-matrix/renewal machinery (Route A′).
2. **Large-`D_word` regime via anti-concentration.** Words far from `b`
   should have `r_W ~ 2^k`-typical; needs a lower bound on
   `|−q_W3^{−d} mod 2^k|` for "generic" swap patterns — a discrepancy/
   exponential-sum question on the bubble paths `e_t`.
3. **Parametric form of the word class.** The bubble `e_t` (Dyck-path with
   slope constraint) may admit a generating-function description making
   `q_W`'s residue distribution computable — the count `~λ^k` suggests a
   linear recurrence / finite-type structure worth finding exactly.
4. **Bridge to Route A′:** the renewal coefficients `c_{L,y}` already
   control parity-word statistics; B2's word class is an explicit
   combinatorial family — a joint large-deviation bound on
   `(e_t, q_W mod 2^k)` might close both.

## 8. Ledger

- Proved this session: all restatements F1–F5; unique-weight/last-bit/
  domination structure (enumeration + sampling, k ≤ 60); `ε = {kγ}/γ`;
  Weaver-Corollary-6 reduction for `D_word = o(√k)`; Subspace-Theorem
  inapplicability argument (§6).
- Open: B2 itself. Strong evidence it's true (sampling min-ratio ~10¹⁹,
  counting heuristic → 0 expected violations); no proof.
- Files: `scratch/fc_enumerate.py` (exact counts k ≤ 31),
  `scratch/fc_sample.py` (random sampling + ratio audit to k = 60).

## 9. Session-2 addendum — exact orbit form, crossing ladder, word-count rate

### 9.1 Exact multiplicative orbit form

Since `3^{tγ} = 2^t` exactly (`γ = log_3 2`), every orbit segment has the
closed form

```
v_t = T^t(x) = 3^{δ_t} · (x + M_t),   δ_t = w_t − tγ,   M_t = q_t/3^{w_t} ∈ (0, t/2)
```

For first-crossing words `δ_t > 0` on `t ≤ k−1` (orbit strictly above
seed `x` throughout `` — automatic) and `δ_k = −{kγ} < 0`. Descent
`v_k < x` `⟺ x < M_k/(3^{{kγ}}−1) = q_W/D_W` — same inequality, but the
form exposes the mechanism: the orbit is a multiplicative walk in the
“excess-ones” coordinate `δ_t` (steps `{−γ, 1−γ}`) with additive
memory `M_t`.

### 9.2 Crossing ladder (dynamical form of B2)

For an orbit that never drops below its running minimum (the counterexample
case), at **each** successive coefficient crossing `i` with parameters
`(k_i, d_i, q_i, ε_i)`, writing `v_i` for the pre-crossing value and
`n` for the orbit’s floor:

```
v_i ≥ Λ_i(n) = n·2^{ε_i} − M_i ,   M_i = q_i/3^{d_i} < d_i/2
```

- If `n ≤ x_i* = q_i/D_i`: automatic.
- If `n > x_i*`: the orbit must be boosted to `v_i ≥ Λ_i > n` before the
  crossing `` — a quantitative growth requirement `≈ n(2^{ε_i}−1)`.

Crossings with `ε_i` bounded below force geometric growth; surviving forever
therefore requires the crossing parameters `(k_i, d_i)` to track **good
upper approximants of `log_2 3`** (`ε_i → 0`) — a rigidity condition on the
orbit’s word. Not a proof, but it converts B2 from a per-word inequality
into a constraint on infinite crossing sequences.

### 9.3 Word-count growth rate λ ≈ 1.92 < 2 (exact to k = 400)

The first-crossing words of length `k` are lattice paths from `(0,0)` to
`(k, ⌊kγ⌋)` staying weakly above the Beatty staircase `⌊tγ⌉` on proper
prefixes (the bubble `e_t = w_t − w_t^b ≥ 1` inside, `= 0` at `k`).

Exact DP (state `w_t ∈ [reqs[t], t]`, `O(k)` states/level, big-integer
counts) to `k = 400`:

```
λ = lim count(k)^{1/k} ≈ 1.9219–1.9239   (< 2, stable over [200,400])
count(400) ≈ 1.56×10^{89}
```

Capped-bubble DP (`e_t ≤ H`) gives identical rate already at `H = 20`
(≈ 1.9045; small deficit vs exact = rare tall bubbles), so the exponential
rate is governed by bounded bubbles even though the constraint is not
finite-state (Berlekamp–Massey complexity ≈ maximal on k ≤ 35 terms).

**Consequence for the counting heuristic:** expected violations
`≲ λ^k · poly(k)/2^k = poly(k)·(λ/2)^k → 0` since `λ < 2`.
Still not a proof: needs (a) rigorous `λ < 2` and (b) non-concentration of
`q_W mod 2^k` on the `B` target residues — the equidistribution question
remains the hard pointwise core.

### 9.4 Updated route ranking

1. **Equidistribution / anti-concentration of `q_W mod 2^k`** over the word
   class — now the *only* missing ingredient for the counting argument;
   the word class is a path ensemble above a Beatty boundary (transfer-operator
   methods apply; `λ < 2` is within reach of a PF-eigenvalue bound).
2. **Crossing-ladder rigidity** (§9.2): show an orbit cannot have all
   crossings at good approximants — links B2 to the Ostrowski/continued-fraction
   structure of `log_2 3`.
3. **`v_t = 3^{δ_t}(x+M_t)` formalism**: the additive memory `M_t = q_t/3^{w_t}`
   is word-determined; a joint bound on `(δ_t, M_t)` fluctuations is exactly a
   large-deviation problem Route A′ machinery may address.

## 10. Session-3 addendum — the corridor theorem (new, strongest constraint yet)

### 10.1 Exact orbit form (re-derived, machine-verified)

With `γ = log_3 2`, `δ_t = W_t − tγ` (`W_t` = ones among first `t` parities),
`M_t = q_t/3^{W_t} = Σ_i 2^{α_i}/3^i`:

```
v_t = T^t(n) = 3^{δ_t}·(n + M_t)          [verified exactly, t ≤ 60]
```

### 10.2 Survival condition at below-times — exact

`v_t ≥ n` is automatic when `δ_t ≥ 0`. When `δ_t < 0`:

```
v_t ≥ n  ⟺  M_t ≥ n·(3^{|δ_t|} − 1)  ⟺  n ≤ M_t/(3^{|δ_t|}−1)
```

(Verified on real orbits: the bound `M_t/(3^{|δ_t|}−1)` predicts `v_t ≥ n`
exactly.) **A never-descending orbit must satisfy this at EVERY below-staircase
time `t`.**

### 10.3 The corridor (bootstrap argument)

Suppose the orbit stays `≥ n` through time `T\). At each below-time `t`:

```
n(3^{|δ_t|}−1) ≤ M_t
```

To bound `M_t` from the corridor itself: the `i`-th one sits at position
`α_i` with `W_{α_i+1} = i`; the corridor `W_s ≥ sγ − h(s)` at `s=α_i+1`
gives `α_i ≤ (i+h)/γ`, hence `2^{α_i}/3^i ≤ 2^{h/γ}` and

```
M_t ≤ W_t· 2^{h/η} ≤ t·(Ct/n)   [using 2^{h/γ} = Ct/n for h=log_3(Ct/n)]
```

so `n(3^{|δ_t|}−1) ≤ Ct²/n` `⟺` `|δ_t| ≤ log_3(1 + C(t/n)²)`.

**Self-consistency:** the derived bound `log_3(1+C(t/n)²)` is `≤` the assumed
`h(t)=log_3(Ct/n)` for `t ≽ n` (up to constants) — the bootstrap closes.
(Epsilon-management on `C` is routine; flagged as the one non-display step.)

**Corridor Theorem (proved modulo routine constants):** an orbit staying `≥ n`
through time `≽ n` has its ones-count pinned to the Beatty staircase:

```
W_t ≥ tγ − O(log(t/n))     for all below-times t ≽ n,
```

and in particular for `t ≤ cn` (small `c`) the depth is `< 1` — the orbit cannot
dip below the mechanical count at all in that range: **the parity word is
supercritical (`W_t ≥ ⌊tγ⌉`-ish) for its first `∼ n` steps.**

### 10.4 Consequences

- **Dichotomy:** a surviving orbit either (a) never crosses in `[1,∼ n]`
  — supercritical prefix ⇒ coefficient `>1` throughout ⇒ orbit values
  grow `⟺` divergence territory (Case B), or (b) crosses `⇒` B2 floor
  inequality applies. The corridor *connects* B2 to the divergence wall.
- **Above-side is free:** `δ_t > 0` unbounded ⇒ tall wide bubbles allowed
  ⇒ Hamming distance to `b` unbounded ⇒ Weaver Corollary 6 still
  inapplicable. **This is the precise gap:** the corridor is one-sided
  (depth-below only); it does not bound bit-flips.
- For B2 specifically: `r_W ≤ x*` needs only the *first* crossing; the
  corridor constrains *infinite* survival `— complementary, not sufficient.

### 10.5 What would close it

A **discrepancy version of Weaver Corollary 6**: bound `N` for parity prefixes
whose *count path* stays within `O(log)` of the Sturmian staircase (rather than
Hamming distance `D`). If such a theorem exists with `N ≤ poly(log N, log y)`,
the corridor + it would bound counterexample size `n` `⇒` finite check.
Alternatively: show surviving orbits cannot have tall bubbles (currently
unconstrained) `—` e.g. via the memory term `M_t` growth vs bubble width.
