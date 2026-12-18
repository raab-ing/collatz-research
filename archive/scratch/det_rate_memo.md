# Determinant route for the pinned-count RATE — third independent attack

**Status: investigation complete.** Verdict up front: the exact determinant is
verified and structurally clean (lower-Hessenberg, LGV sources/sinks identified),
and the target rate `C = mu^L L^{-3/2} G(x_L)(1 + O(L^{-1}))` is confirmed
numerically to be **essentially exact** (per-record fits `M/N = K_s + c_s/L`
hold to rms ~1e-5, gamma = 1). **But the determinant does NOT give the O(1/L)
remainder more cleanly than the killed-walk LLT — it hits the SAME
quasi-periodic wall, manifesting as extreme sensitivity of the determinant to
O(1) perturbations of the Sturmian deadlines.** No product formula exists.
Details and the one viable (research-level) determinant-native route below.

Companion files (all `scratch/det_*`, mine): `det_probe1.py` (independent
verification), `det_killed_dp.py` (O(L^{3/2}) windowed killed-pinned DP engine),
`det_rate2.py`/`det_rate2_rows.json` (dense `(L,m)` rate data, L to 1.2e5),
`det_record_check.py`/`det_record_rows.json` (record-point `(k,s)` data),
`det_records_kd.json` (37 verified `(k,d)` record pairs — note `round(k*rho)`
alone can pick the WRONG `d`; must check `ceil(d*alpha)==k`).

---

## 0. Bottom line for the certificate

* **Achievable gamma for `C`: 1** — and it is *numerically essentially exact*.
  Not `~0.5`, not `O(L^{-1} log L)`: a two-parameter fit `M/N = K_s + c_s/L`
  over the deep records (`k >= 22619`) leaves rms ~1e-5 (§4). The
  quasi-periodic `frac(L rho)` contributes **nothing detectable at O(1/L)**
  (`corr(L·dev, frac(L rho)) = 0.000` on 522 dense points).
* **Does the determinant give O(1/L) cleanly? NO.** Three independent
  obstructions, all verified numerically (§5): (i) no product/closed form;
  (ii) the determinant is *hypersensitive* — O(1) deadline perturbations move
  `C` by O(1) factors (up to 2.5×, even to `C=0`), so the quasi-periodic
  Sturmian flags cannot be linearized/smoothed perturbatively; (iii) every
  determinant-native asymptotic route (flagged Schur / OP kernel /
  Andreief–Coulomb gas) injects the quasi-periodic flags into a
  symbol/weight, recreating the natural-boundary obstruction of the GF route.
* **Sharpest partial result:** the determinant makes the exponent structure
  *manifest* — `L^{-3/2} = L^{-1/2}` (single-walk local CLT) `× L^{-1}`
  (nonintersection repulsion, Karlin–McGregor/vicious-walker) — and identifies
  `C` as the partition function of `m ~ rho L` nonintersecting NE paths from a
  Sturmian staircase of sources to a diagonal of sinks (§2). That is the
  *correct* framework for a research-level attack, but it does not cheapen the
  effective `O(1/L)` bound.

---

## 1. The object and its exact formula  [VERIFIED independently]

`C(L,m) = ballotPosWeight(L,m)` counts `{0,+1}` paths `t=1..L`, `w_0=0`,
`w_t > t rho`, `w_L = m` (`rho = log_3 2`). For records `(k,d)` with
`L = k-1-s <= k`, `m = d-2`, Lemma BC makes the rational boundary `d/k`
coincide with `rho`, so `C` is a single function of `(L,m)` — **dense
sampling in `(L,m)` is legitimate** (not just sparse record points).

Deadline form (cfe agents, re-verified here on all 8 small records s in
{3,4,5,8} + 400 random deadline sequences, 0 failures):

    C = #{u_1 < ... < u_m subset [L] : u_j <= E_j},
    E_j = min( max(1, ceil(k(j-1)/d)), L ),   j = 1..m = d-2,

    C = det[ binom(E_j - j + 1, i - j + 1) ]_{i,j=1..m}.        (DET)

**Matrix structure [VERIFIED]:** `M[i,j] = binom(a_j, i-j+1)`,
`a_j = E_j - j + 1 ~ (alpha-1)(j-1) + O(1) ~ 0.585(j-1)`. `M` is
**lower-Hessenberg**: `M[i,j] = 0` for `i < j-1` (0 entries above the first
superdiagonal, checked). In the `n x n` leading minor the last column has only
two nonzeros — `M[n-1,n] = binom(a_n,0) = 1` (superdiagonal, all 1s) and
`M[n,n] = binom(a_n,1) = a_n` — giving the continuant-type expansion
`D_n = a_n D_{n-1} - F_{n-1}` (second minor family `F`). **No finite-order
recurrence closes**: leading-minor ratios `D_n/D_{n-1}` oscillate 1–3.2
quasi-periodically (§5.iii).

**LGV sources/sinks [derived]:** `binom(a_j, i-j+1) = #NE paths A_j -> B_i`
with `A_j = (j-1, -E_j)` (Sturmian staircase, slope `~-1.585`) and
`B_i = (i, -i)` (diagonal `y=-x`). So `C` = partition function of `m` mutually
nonintersecting NE lattice paths from a steep staircase to a shallow diagonal
— a dense (`m/L -> rho`) vicious-walker / watermelon ensemble.

---

## 2. Why the exponent is manifest (and what it does/doesn't buy)

`L^{-3/2} = L^{-1/2} x L^{-1}`: the `L^{-1/2}` is the single-walk pinned local
CLT; the extra `L^{-1}` is the **nonintersection repulsion** of the `m`
 walkers (Karlin–McGregor exponent for vicious walkers). In the determinant
this is the Vandermonde/`Delta` factor of the LGV kernel. This decomposition
is *conceptually* clean — but see §5: the quasi-periodic boundary puts the
same obstruction into every analytic handle on the determinant.

---

## 3. Product-formula hunt — NEGATIVE (route 3 of the task)

* **LU/leading-minor ratios** `r_n = det(M_n)/det(M_{n-1})` are non-integral,
  quasi-periodic (~1–3.2), no pattern → `det != prod (linear factors)`.
* **`C` has large prime factors** (e.g. `(27,17,s=5): C=15759=3^2·17·103`;
  `(46,29,s=5): C=1924081230`) — inconsistent with a small linear-factor
  product.
* **Cycle lemma / Raney fails:** `C ?= (T_end/L)·binom(L,m)` gives ratios
  0.05–0.17, not 1 (`T_end = (s+1)d - 2k`). No rational-Catalan/Fuss match
  (`cat(k,d)` is ~1e11 vs `C=1.6e4`).
* **No finite-order linear recurrence** in `m` or `L` (leading-minor ratios
  quasi-periodic, §1).
* Not a standard (skew/flagged) Schur function: matching
  `det[h_{lambda_i-i+j}(1^{b_j})]` would require `lambda_i - mu_j = 2i-2j+1`,
  impossible for a partition shape — it is a genuinely *flagged* determinant
  with column-dependent alphabet size `a_j`.

**Conclusion: no closed product; Stirling-ratio route is dead.**

---

## 4. The rate — numerically essentially exact  [VERIFIED to L ~ 1.2e5]

Setup: `M_L(x_L) = C·L^{3/2}/(mu^L · Pi(x_L))`, `Pi(x) = u_c^{-x} V_asc(x)`,
`x_L = m - L rho`. Conjectured `C = mu^L L^{-3/2} · K·Pi(x_L) · (1 + g(x_L)/L
+ ...)`.

* **Dense `(L,m)` scan** (`det_rate2_rows.json`, 522 pts, `L = 800..120000`,
  `x_L in (0,12.5]`): `M/NORM -> K ≈ 1.0027–1.003` (`NORM = (2 pi sig^2)^{-1/2}
  = 0.82673`; the ~1.003 is the lattice correction noted in
  `pinned_llt_proof.md`). `max |L·(M/N - K)| <= ~340`, **stable across all L
  bins** (bounded ⇒ gamma = 1). `corr(L·dev, x_L) = -0.956` (smooth `x_L`
  dependence), `corr(L·dev, frac(L rho)) = 0.000` (**no quasi-periodic
  `frac(L rho)` component at O(1/L)**).
* **Record points** (`det_record_rows.json`, 16 records x s=3..15, `k` to
  125743): per-`s` fit `M/N = K_s + c_s/L` over `k >= 22619` leaves **rms
  2e-5…6e-5** — the `1/L` law is essentially exact. `K_s = 1.0026–1.0036`;
  `c_s = -1.23 (s=3) … -142.29 (s=15)`, smooth ~quadratic in `x_s^*`.
  Adding a `1/L^2` term does not materially improve the fit.
* Effective form for the certificate:
  `C = mu^L L^{-3/2} · [0.829·u_c^{-x_L} V_asc(x_L)] · (1 + c_s/L + O(L^{-2}))`,
  `|c_s| <= ~145` for `s <= 15` (`x_L <= 8.1`).

**This is exactly the `O(1/L)` relative remainder the certificate needs —
and it is cleaner than expected: no detectable quasi-periodic noise at
O(1/L) at the record points (because `x_L -> x_s^*` and `frac(x_L)` is locked
to `-frac(L rho) mod 1`, so the quasi-periodic variable *converges* at record
points rather than oscillating).**

---

## 5. The obstruction — why the determinant hits the same wall

**(i) Hypersensitivity to O(1) deadline changes [VERIFIED].** Perturbing
~30–50 of the `E_j` by `±1` changes `C` by up to `±100%`, sometimes to `0`
(`(149,94,s=5)`, 8 random trials: `C2/C0` in `{0, 0.53…1.06}`). Shifting the
*rounding phase* `phi` of `E_j = floor((k/d)(j-1)+phi)+1` by `0→0.99` moves
`C` by up to `2.5x` (`9.27e37 → 2.30e38`). The determinant is a **massively
cancelled signed sum** (entries `binom(a_j,i-j+1)` are exponentially large;
`m!`-term cancellation), so it is analytically *fragile*: `C =
ballotPosWeight` is a smooth function of `(L,m)`, but its determinant
representation amplifies `O(1)` deadline changes into `O(1)` count changes.

**(ii) Consequence for perturbative methods.** Any determinant-asymptotic
strategy that *approximates* the Sturmian `E_j` by a smoother sequence
(exactly-linear, periodic, or phase-shifted deadlines) and corrects
perturbatively **cannot work**: the correction is `O(1)`, not `O(1/L)`. The
quasi-periodic flags are dense (every `j`, zero-mean bounded `b_j` in
`a_j = 0.585(j-1)+b_j`) — **not** boundary-localized, so they cannot be
absorbed into an edge/boundary-layer term either.

**(iii) Every native route re-injects the quasi-periodicity.**
* *Flagged Schur / OP asymptotics:* the column alphabet sizes `a_j` are
  quasi-periodic → the associated weight/symbol is quasi-periodic → the
  Riemann–Hilbert/OP asymptotics (Plancherel–Rotach, strong Szegő) require a
  regular symbol; a quasi-periodic symbol recreates the GF natural-boundary
  obstruction.
* *LGV → determinantal point process → correlation kernel:* correct
  framework, but the kernel inherits the Sturmian staircase boundary; bulk
  asymptotics for a quasi-periodic boundary are not classical.
* *Andreief / Coulomb gas:* `det = ∮…∮ Vandermonde(z)·prod_j z_j^{j+1}
  (1+z_j)^{a_j} dz_j/z_j` — an `m`-fold integral whose potential
  `(1+z)^{a_j}` is quasi-periodic in `j`; the free energy is a
  quasi-periodic-symbol partition function — same wall, now in `m` dimensions.

**This is the same obstruction as the killed-walk Edgeworth/`q_n` route and
the GF route — the quasi-periodic Sturmian flags — seen through a different
exact formula.** The determinant does not dissolve it; it *concentrates* it
into entry-level sensitivity.

---

## 6. Assessment of the three suggested routes

| Route | Status | Why |
|---|---|---|
| 1. Flagged Schur / determinantal asymptotics | **Blocked** | Not a standard flagged Schur; quasi-periodic flag `a_j` → non-classical symbol → same natural-boundary wall. |
| 2. Nonintersecting-path / vicious-walker kernel | **Viable but research-level** | LGV sources/sinks identified (§1); dense `m~rho L` ensemble → determinantal process; kernel/OP asymptotics could give `L^{-3/2}` and `1/L` corrections, but quasi-periodic boundary likely blocks effective constants — same wall, harder machinery. |
| 3. Exact product formula | **Ruled out** | §3: no product, no recurrence, cycle lemma fails, large prime factors. |

**Net:** the determinant is an *exact but fragile* repackaging of `C`. It
confirms `gamma = 1` is the right target and makes the exponent structure
manifest, but offers **no effective shortcut** to the `O(1/L)` remainder.
The rate content is the killed-walk pinned LLT (Lemma R / renewal equation
`(I-T)B = (3/2)A` of `renewal_recursion_memo.md`) — that remains the correct
and only tractable route to an *effective* bound.

---

## 7. What would change the verdict

A determinant-native proof of `O(1/L)` would require ONE of:
* an **exact product/closed form** for `C` at the record slope — ruled out
  numerically here, but a proof of *non*-existence is itself open;
* a **determinantal-kernel asymptotic** (route 2) that handles a
  quasi-periodic/Sturmian symbol — the genuine research problem; the
  Andreief form (§5.iii) is the entry point;
* a **stable (positive-term) determinant identity** — e.g. a
  Karlin–McGregor/LGV expansion whose terms are manifestly positive, turning
  `C` back into a sum the probabilistic methods can bound. The current `det`
  is signed/cancelled; finding its positive expansion *is* the walk route.

Until one of these lands, **prove the rate via the killed-walk LLT /
renewal equation, not the determinant.**

---

## Appendix — scripts and data

| file | content |
|---|---|
| `scratch/det_probe1.py` | independent verification of (DET) vs ballot DP + random deadlines; Hessenberg check; sigma-DP equivalence |
| `scratch/det_killed_dp.py` | `ballot_dp_window`/`ballot_dp_full`: killed-pinned DP, `O(L^{3/2})`, verified = exact `C` to machine precision |
| `scratch/det_rate2.py`, `det_rate2_rows.json` | dense `(L,m)` scan `L=800..120000`, `x_L in (0,12.5]`; `M_L`, `M/NORM` |
| `scratch/det_record_check.py`, `det_record_rows.json` | checkpointed DP at record `(k,s)` points, `k` to 125743 |
| `scratch/det_records_kd.json` | 37 verified `(k,d)` record pairs (`ceil(d*alpha)==k` checked) |

Key numbers: `rho=0.6309297536`, `mu=1.9318131065`, `u_c=1.7095112914`,
`NORM=(2 pi sig^2)^{-1/2}=0.82673`, `M_L -> K ≈ 1.0027–1.003` (lattice
correction ~1.003 over `NORM`), `c_s = -1.23 … -142.29` for `s=3…15`,
`max|L·dev| <= ~340` dense / `<= ~160` at record points.
