# A-lite survival memo — effective bounds on `P_x(τ>n)`

**Status: research findings, no proof docs touched.** All numbers below are
measured/computed; scripts in `scratch/` (`ladder_dp.py`, `build_V.py`,
`spitzer_gf.py`, `survival_deep.py`, `survival_dense.py`).

---

## 0. Headline

1. **The renewal function in the proof docs is the WRONG ladder direction.**
   `P_x(τ>n) ~ V_desc(x)·c·n^{-1/2}` where `V_desc` = renewal function of the
   **descending** ladder heights of `S_t = j_t − tρ` (= ascending ladder heights
   of `−S`). The tabulated `scratch/V_renewal_grid.npy` (built from
   `Hplus_first.npy`, heights ≤ `1−ρ`, `E[H]=0.2886`, slope ≈ 3.45) is the
   **ascending** function — with it `P√n/V(x)` is *not* constant (0.47–0.71).
   With `V_desc` (`E[H]=0.4038`, slope ≈ 2.477) the ratio is constant to ±0.05%.
   See §1.

2. **The survival constant is explicitly computable and matches the Spitzer GF
   to 0.015%:** `c = e^{h_0}/√π = 0.66742`, `h_0 = Σ_k (P(S_k>0)−½)/k = 0.16802`.
   Measured `P_x√n/V_desc(x) = 0.66752 ± 0.0004` (x ∈ [0.1,3], n=30000) and
   `q_n√n → 0.66744` for the x=0 boundary walk. See §3.

3. **Relative error is O(n^{-1})** (possibly `O(n^{-1} log n)` — fits cannot
   distinguish). This is the rate the γ=1 argument needs. See §2.

4. **Spitzer identity verified exactly:** `Q(z) = Σ_n P_0(τ>n) z^n =
   exp(Σ_k z^k p_k/k)`, `p_k = P(Bin(k,ρ) > kρ)`, to 8e-17 at n≤3000. No extra
   factors. See §3.

5. **Effective two-sided bounds: the GF gives the constant rigorously but the
   finite-n explicit bound is genuinely obstructed** — `H(z)` has radius exactly
   1 with quasi-periodic coefficients (`{kρ}` equidistribution) → `|z|=1` is
   very likely a natural boundary except `z=1` → standard singularity analysis
   does not apply; Diophantine input on `{kρ}` (ρ = ln2/ln3) is unavailable.
   Assessment in §4.

---

## 1. Task 1 — the constant, and the V-direction correction

Fine grid `x = 0.1,…,3.0` at `n = 30000` (`scratch/surv_x_fine/`, 30 runs of
`survival_one_x.py`, ~7 s each, parallel). Tabulated ratio
`R(x) = lim_n P_x(τ>n)·√n / V(x)`:

* with **V_tab = ascending** renewal function (slope 3.45):
  `R ∈ [0.472, 0.714]` — strongly `x`-dependent, NOT a constant. (The earlier
  "~10% variation" was an artifact of coarse x-sampling; the true spread is
  ~50% for x<1.2.) Fully converged in n (stable to 4 decimals n=7000→30000),
  so it is genuine `x`-structure, not drift.

* with **V_desc = descending** renewal function (slope 2.477):
  `R ∈ [0.66705, 0.66771]`, mean **0.66752** — constant to ±0.05% over the
  whole grid. Extends to x=16 with only the expected slow-convergence drift
  (R(16)=0.6633 at n=30000, still approaching ~0.667; needs `n >> x²`).

Selected `V_desc` values (`scratch/V_desc_grid.npz`, grid dx=2e-4, x≤20):
`V_desc(0.1)=1.0844, (0.5)=1.7370, (1.0)=3.1326, (2.0)=5.5934, (3.0)=8.0684,
(10)=25.40, (16)=40.26, (20)=50.17`; `V_desc(0+)=1`, asymptotic slope
`1/E[H_desc] = 2.477` (`E[H_desc]=0.4038`).

**How V_desc was computed (deterministic, no MC noise):**
`scratch/ladder_dp.py` runs the pre-ladder DP for the dual walk. For `S_t=j_t−tρ`:
* ascending heights of `S`: `j`-walk, up w.p. `ρ`, boundary `⌊tρ⌋`; ladder flux
  `ρ·dist[⌊tρ⌋]` when `⌊(t+1)ρ⌋=⌊tρ⌋`; height `= j_T − Tρ ∈ (0,1−ρ]`.
  Reproduces `Hplus_first.npy` statistics (mean 0.2886 vs MC 0.2888).
* descending heights of `S` = ascending of `−S`: `j″=t−j` walk, up w.p.
  `1−ρ`, boundary `⌊t(1−ρ)⌋`; height `= j″_T − T(1−ρ) ∈ (0,ρ]`, mean 0.4038.
  Run to `T=400000` (`scratch/ladder_desc.npz`, absorbed mass 0.9989 —
  tail `P(T⁺>t)~t^{-1/2}` leaves ~0.1% missing, heights of missing epochs
  equidistribute so `renorm` bias ≲0.1%).
`scratch/build_V.py` builds `U(x)=Σ_k F^{*k}(x)` by the discretized renewal
equation `U[i]=(1+dx·Σ_{j≥1}U[i−j]f[j])/(1−dx·f[0])` — cross-validated
against direct convolution (U(0.3)=1.502 vs manual 1+F+F₂+…≈1.505).

**Correction needed in proof docs:** wherever `(*)`-type statements use
`V(x)` = ascending renewal function, replace by `V_desc`. Note the pinned
formulas in the doc (`V(T_start)·V̂(T_end-side)/L`, both renewal functions)
already use both directions — the *global* survival `P_x(τ>n)` specifically
needs the **descending** one.

---

## 2. Task 2 — error rate

`P_x(τ>n)·√n/V_desc(x)` at dense checkpoints (`scratch/surv_dense_*.txt`,
every 50 steps to n=30000) plus deep runs to n=80000
(`scratch/surv_deep/x1_0.txt`, `x0_5.txt`):

* x=1.0: ratio 0.66756 at n=30000; x=0.5: 0.66768. Converged to ~1e-4 by
  n≈5000; residual wiggles ~2–3e-5 are quasi-periodic (irrational boundary
  `⌊tρ−x⌋` jumps).
* Fits `r(n)=c+a·n^{-d}` on n∈[500,30000]: best `d≈0.9–1.1` for both x.
  `n^{-1/2}` and `n^{-3/2}` fits are clearly worse. Models `1/n`,
  `1/n+1/n²`, `log(n)/n`, `log(n)/n+1/n` are statistically indistinguishable
  (rms ~3e-5, set by wiggles). **Conclusion: relative error `O(n^{-1})`,
  possibly `O(n^{-1} log n)` — report as `O(n^{-1+ε})` to be safe.**

This is exactly the `(1+O(n^{-1}))` needed for the γ=1 mechanism in
`RATE_LEMMA_PROOF.md` §1.4c (the `((L−t)/L)^{-1/2}(1+O(1/L))` expansion).

---

## 3. Task 3 — Spitzer GF

### 3a. Identity — VERIFIED to machine precision

For `x=0` boundary start, `q_n = P_0(τ>n) = P(S_1>0,…,S_n>0)`, `S_t=j_t−tρ`:

```
Q(z) = Σ_{n≥0} q_n z^n = exp( Σ_{k≥1} z^k p_k / k ),     p_k = P(S_k>0) = P(Bin(k,ρ) > kρ)
```

`scratch/spitzer_gf.py verify`: killed-DP coefficients vs series recurrence —
max |diff| = 8.3e-17 for n≤3000 (`scratch/spitzer_verify.npz`). Note
`P(S_k>0)=P(S_k≥0)` since `S_k=j_k−kρ≠0` always (`kρ` irrational), so the
strict/non-strict ambiguity is vacuous. Equivalently
`Q(z) = (1−z)^{-1/2} · exp(H(z))`, `H(z)=Σ_k a_k z^k/k`, `a_k=p_k−½`.

### 3b. The exponent series near z=1

`p_k` computed **exactly** for k≤100000 by the free binomial DP
(`scratch/pk_data.npz`, 139 s). Structure of `a_k = p_k − ½`:

```
a_k = k^{-1/2} [ ({kρ}−½)/(σ√(2π)) + γ₁ ] + o(k^{-1}),
σ²=ρ(1−ρ)=0.23303, σ=0.48255,
γ₁ = −φ(0)·E[X³]/(6σ³) = +0.036081   (Edgeworth skewness term)
```

* The `{kρ}−½` part is **quasi-periodic, zero-mean** (equidistribution of
  `{kρ}`); correlation of `a_k√k` with it is 0.999+.
* `γ₁` fitted = **0.03608**, matching `−φ(0)E[X³]/(6σ³)` to 5 digits
  (`E[X³]=ρ(1−ρ)³−(1−ρ)ρ³=−0.0610`, `κ₃/σ³=−0.5427`).
* `|a_k| ≤ C k^{-1/2}`: Berry–Esseen gives `C ≈ 0.62` (`C_BE≈0.56`,
  `β₃=E|X|³/σ³=1.107`); the structural form gives the same order with an
  explicit quasi-periodic leading coefficient.

Hence `Σ_k |a_k|/k ≤ C·ζ(3/2)`-type bound → `H(z)` converges **uniformly on
the closed disk** `|z|≤1`, `H(1)=h_0` finite:

```
h_0 = Σ_{k≥1} (p_k − ½)/k = 0.16802
   = Σ_{k≤10^5} a_k/k  (exact, =0.1678366)
   + model tail k>10^5 using a_k≈(A_k+γ₁)/√k  (=0.0001866, error ~1e-5)
```

`H(z)−h_0 = O(|1−z|^{1/2})` uniformly on `|z|≤1` (proof: `|z^k−1|≤min(2,k|1−z|)`,
split at `k~1/|1−z|` → `≤6C|1−z|^{1/2}`).

### 3c. The constant

`Q(e^{-s}) = e^{h_0} s^{-1/2}(1+O(s^{1/2}))` as `s→0+` → Karamata Tauberian
(`q_n` monotone) gives

```
q_n ~ e^{h_0}/Γ(1/2) · n^{-1/2} = e^{h_0}/√π · n^{-1/2} = 0.66742·n^{-1/2}
```

Checks: `q_n√n = 0.66744` at n=30000 (still drifting ~2e-5/1000 steps);
`P_x√n/V_desc(x)` mean `0.66752` over x∈[0.1,3]. Agreement ~0.015%.

### 3d. Singular structure (why the error is O(n^{-1}))

`H(z) = γ₁·Li_{3/2}(z) + Φ(z) + smoother`, where `Li_{3/2}` is explicit and
`Φ(z)=Σ({kρ}−½)k^{-3/2}z^k/(σ√(2π))` is the fluctuation part. Near `z=1`,
`Li_{3/2}(1−ε)=ζ(3/2)−2√π·ε^{1/2}+O(ε)` → `H−h_0` has an `ε^{1/2}` term whose
coefficient is `−2√π·γ₁` **plus** whatever `Φ` contributes. **Crucially, any
pure `(1−z)^{1/2}` term in `e^{H−h_0}` produces a `(1−z)^0` term in `Q`, whose
`[z^n]` vanishes for n≥1** — so the leading coefficient `e^{h_0}/√π` is
insensitive to the `ε^{1/2}` coefficient entirely. The first nonzero
corrections come from `ε`, `ε^{3/2}`, `ε log ε` terms → `[z^n]` of order
`n^{-3/2}` (or `n^{-3/2}log n`) → **relative error `O(n^{-1})` or
`O(n^{-1}log n)`** — matching §2. A smooth `O(k^{-1})` part of `a_k` (the
`B_k` residual, mean≈0, quasi-periodic, `|B_k|≲2e-4` at k~1e5) generates
`Li_2`-type `ε log ε` → the likely `log` factor.

---

## 4. Can we get EFFECTIVE two-sided bounds? Honest assessment

**What is rigorous already (standard citations):**
* `Q(z)=(1−z)^{-1/2}e^{H(z)}` exactly; `H` bounded/continuous on `|z|≤1` with
  `|H(z)−h_0|≤C|1−z|^{1/2}`, `C` explicit from Berry–Esseen.
* `q_n ~ e^{h_0}/√π·n^{-1/2}` — the asymptotic constant is rigorous via
  Karamata's Tauberian theorem (monotone `q_n`, real-axis GF asymptotics).
  This proves `(*)`-shape with `c=0.6674` but gives **no finite-n constant**.

**The obstruction to effective bounds via singularity analysis:**
`H(z)=Σ a_k z^k/k` has radius of convergence exactly 1 (`a_k/k=O(k^{-3/2})`,
coefficients do not decay faster). The quasi-periodic part `Φ` has coefficients
`({kρ}−½)k^{-3/2}` — almost-periodic, mean-zero. Such series very plausibly have
`|z|=1` as a **natural boundary** except at `z=1` (generic for
almost-periodic-coefficient power series), so `H`, hence `e^H`, does **not**
continue into a Flajolet–Odlyzko Δ-domain. Even where continuation is
formally possible, controlling `H`'s singular expansion near `z=1` requires
bounds on partial sums of `{kρ}` — i.e., the discrepancy of `{kρ}` for
`ρ=ln2/ln3`, whose continued fraction is not known → **Diophantine input we do
not have**. (The `{kρ}` equidistribution is used only qualitatively; no rate
is available.)

**Consequence for the circle method:** on `|z|=r=1−1/n`, `|e^H−e^{h_0}|≤C'|1−z|^{1/2}`
gives an arc (`|θ|>θ_0`) contribution bounded below `O(n^{-3/8})` after repeated
integration by parts — larger than the `n^{-1/2}` main term. The bound is
lossy but reflects the real obstruction: `H`'s derivatives genuinely grow like
`n^{m−1/2}` near `θ~1/n`, and away from `θ=0` only a `O(|1−z|^{1/2})` modulus
of continuity is provable without Diophantine input.

**What would close the gap (ranked by feasibility):**

1. **Quantitative Tauberian with remainder** (most viable): `q_n` is monotone
   and `Q(e^{-s})=e^{h_0}s^{-1/2}(1+O(s^{1/2}))`. Effective Karamata/Post-Widder
   or Riesz-mean theorems with explicit constants give
   `q_n = e^{h_0}/√π·n^{-1/2}(1+O(n^{-δ}))` for some explicit `δ>0` — likely
   `δ≈1/4–1/2`, constants large but finite. This already yields a positive
   `γ` for the rate lemma (better than the Route-B floor `γ<1/8`), though not
   `γ=1`. Needs a careful citation + constant tracking (~3–6 pages).
   *Caveat:* for `x>0` one additionally needs the renewal factorization
   `P_x~V_desc(x)u(n)` — see (3).

2. **Direct probabilistic two-sided bounds** on `P_x(τ>n)=F_{B_n}(x)`
   (`B_n=−min_{t≤n}S_t`): the descending-ladder epochs form a renewal process
   (inter-arrival tail `~t^{-1/2}`, itself a Spitzer-type GF) and `B_n` is the
   cumulative overshoot. Survival = renewal-reward staying below `x`. An
   effective key-renewal-theorem treatment could give explicit bounds, but the
   inter-arrival tail needs the same GF analysis one level down — probably
   comparable difficulty, possibly cleaner because overshoots are bounded.

3. **The `ε^{1/2}`-coefficient trick (partial salvage):** as shown in §3d, the
   leading `(1−z)^{1/2}` singularity of `e^H` is *harmless* (zero coefficient
   contribution). If one could prove `H(z)−h_0 = c_{1/2}(1−z)^{1/2} +
   O(|1−z|^{1/2+δ})` for explicit `c_{1/2},δ` — the `c_{1/2}` needn't even be
   known exactly — then `Q(z)=e^{h_0}(1−z)^{-1/2}+R(z)` with `R` having only
   `O(n^{-3/2})` coefficients → `q_n=e^{h_0}/√π·n^{-1/2}(1+O(n^{-1}))`. The
   `O(|1−z|^{1/2+δ})` remainder for the fluctuation part `Φ` is exactly where
   Diophantine input on `{kρ}` is needed → **likely blocked** unless one settles
   for `δ=0` (borderline, fails by `n^{-3/8}` as computed).

4. **Skip-free structure of the `w`-walk (most promising unexplored route):**
   in `j`-coordinates the walk is `{0,+1}` (up w.p. `ρ`) killed above the
   mechanical boundary `b_t=⌊tρ−x⌋+1`. The shifted process
   `y_t = j_t − b_t` lives on `{0,1,2,…}`, is killed exactly at `y=−1`, and is
   **skip-free downward** (decrements are only `0` or `−1`): a queue-type /
   birth–death chain in a *deterministic* environment. Its increments are
   `{+1 w.p. ρ, 0 w.p. 1−ρ}` on `δ_t=0` steps and `{0 w.p. ρ, −1 w.p. 1−ρ}` on
   `δ_t=1` steps, where `δ_t=b_{t+1}−b_t∈{0,1}` is the mechanical/Sturmian
   word of slope `ρ`. Two favorable facts: (i) `E[Δy]=ρ−δ_t` averages to exactly
   `0` (null drift, matching the centered walk); (ii) the environment is
   *perfectly regular* — `#{s≤t:δ_s=1}=⌊tρ−x⌋−⌊−x⌋`, i.e. discrepancy from
   `ρt` bounded by an `x`-dependent constant (`≤2` for `x∈[0,1]`), far stronger
   than generic equidistribution. Survival
   GF for such chains is a continued fraction (QBD/`M/G/1`-type); perturbative
   homogenization around the averaged chain, or direct comparison bounds using
   the bounded discrepancy, could yield *explicit* two-sided constants —
   possibly the clean route to `δ=1`. Unexplored; recommend as the main
   follow-up.

5. **Brute-force certified numerics:** the needed `C<650` at `γ=1` has ~95×
   headroom over `C_emp≈7`. If a clean lemma won't close, interval-arithmetic
   verification of `|A(k)−A_inf|≤C/k` on the finitely many relevant layers plus
   a soft tail bound is a fallback (not a proof of the rate, but closes C8
   conditionally). Mention only.

**Bottom line:** the *constant* `c=0.6674` and the *shape*
`P_x~V_desc(x)c n^{-1/2}(1+O(n^{-1}))` are now nailed to ~0.02% and the error
exponent is measured `≈1`. The remaining gap is **effective finite-n
constants**: the GF route proves the asymptotic but hits a natural-boundary /
Diophantine wall for explicit remainders. Route (1) — a quantitative Tauberian
theorem — is the most realistic path to *some* explicit `δ>0`; route (4)
(skip-free J-fraction) is the most promising path to the sharp `δ=1`. Estimate:
route (1) ≈ a focused 3–6 page lemma with heavy citation; route (4) ≈ a real
research sub-problem (days), uncertain payoff.

---

## Appendix — artifacts

| file | content |
|---|---|
| `scratch/pk_data.npz` | `p_k=P(Bin(k,ρ)>kρ)` exact, k≤100000 |
| `scratch/spitzer_verify.npz` | killed-DP `q_n` vs GF series, n≤3000 |
| `scratch/ladder_desc.npz` / `ladder_asc.npz` | first-ladder-height histograms, T=400000, dx=2e-4 |
| `scratch/V_desc_grid.npz` | `V_desc(x)` on x≤20 grid (descending renewal fn) |
| `scratch/V_renewal_grid.npy` | OLD ascending renewal fn (=V_tab, wrong direction for `P_x`) |
| `scratch/surv_x_fine/x*.txt` | `P_x(τ>n)` checkpoints, x=0.1–3.0, n≤30000 |
| `scratch/surv_dense_x*.txt` | `P_x(τ>n)` every 50 steps, x∈{0.5,1.0}, n≤30000 |
| `scratch/surv_deep/x*.txt` | `P_x(τ>n)` checkpoints to n=80000, x∈{0.5,1.0} |
| `scratch/ladder_dp.py`, `build_V.py`, `spitzer_gf.py`, `survival_deep.py`, `survival_dense.py` | generators |

**Key formulas:**
`P_x(τ>n) ~ V_desc(x)·c·n^{-1/2}`, `c = e^{h_0}/√π = 0.66742`,
`h_0 = Σ_k (P(Bin(k,ρ)>kρ) − ½)/k = 0.16802`,
`Q(z) = (1−z)^{-1/2} exp(Σ_k (p_k−½) z^k/k)`.
`a_k = p_k−½ = k^{-1/2}[({kρ}−½)/(σ√(2π)) + γ₁] + o(k^{-1})`,
`γ₁ = −φ(0)E[X³]/(6σ³) = 0.036081`, `σ²=ρ(1−ρ)=0.23303`.

## Independent reproduction (main agent, 2026-12-15)
Re-ran `survival_dense.py` at fresh points not in the original sweep:
- x=1.5, n=25000: `P*sqrt(n)/V_desc = 0.66762` (still +2e-5/1000 steps drift)
- x=2.5, n=20000: `P*sqrt(n)/V_desc = 0.66745`
- Independent `h0` sum (K=4000, truncated) gave `c=0.66668` — consistent
  within tail truncation. **Asymptotic `~V_desc(x)*c*n^{-1/2}`, c~0.6675,
  confirmed to ~0.03%.** `c` cancels in the bridge survival ratios Route A
  needs, so its exact value is immaterial to the certificate.
