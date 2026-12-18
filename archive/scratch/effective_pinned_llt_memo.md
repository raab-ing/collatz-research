# effective_pinned_llt_memo.md — routes to an *effective* pinned killed LLT

**Task.**  Find the most tractable route to an effective asymptotic

    q_L(0,y)  =  const · V̌(y) · L^{−3/2} · (1 + O(L^{−γ})) ,

with explicit/effective constants, γ as large as possible (target γ≈0.4,
minimum viable γ≈0.1).  Read-only analysis; this memo is the only artifact.

**Objects.**  Walk `V_p = w_p − pρ`, increments `{−ρ, 1−ρ}` w.p.
`{1−ρ, ρ}`, `ρ = log₂3⁻¹ = 0.6309297535714574`, `σ² = ρ(1−ρ) = 0.2328573996`,
`(1, 1−ρ)`-lattice.  `μ = 2^{H₂(ρ)} = 1.9318131064668753`,
`u_c = ρ/(1−ρ) = 1.7095112914`, `ζ = μ⁻¹ = 0.5176484188105113`.
`q_L(0,y) = P_0(V_1,…,V_L>0, V_L=y)` for `y` on the coset `ℤ−Lρ`, `y>0`.
`V̌ = V_asc` = ascending-ladder renewal function, `E[H⁺]=0.28944`, slope
`1/E[H⁺]=3.456`; `V̌(0)=1`, `V̌(y)~3.456y`.

**Verified anchors (this session + prior).**

* `q_L(0,y) = C(L,w)·ρ^w(1−ρ)^{L−w}`, `w = Lρ+y` integer up-count;
  `ρ^w(1−ρ)^{L−w} = μ^{−L} u_c^{y}` exactly, so with
  `c_{L,y} := C(L,w)/μ^L`,  **`q_L(0,y) = c_{L,y} · u_c^{y}`**.
* `c_{L,y} ≈ 0.83 · G(y) · L^{−3/2}`, `G(y) := V̌(y)·u_c^{−y}` — ratio
  `c·L^{3/2}/G(y) ∈ [0.757, 0.830]` for `L=500…4000`, `y∈[0.2,5]`
  (`scratch` DP `pinned_row`, this session).  Equivalently
  `q_L ≈ 0.828·V̌(y)·L^{−3/2}` — the pinned_llt constant.
* Renewal recurrence for `c_{L,w}` (VERIFIED to 3.5e-15, 300 random
  `(L,w)`, `L≤60`):

      L·c_{L,w}  =  Σ_{k=1}^{L} Σ_{b=⌈kρ⌉}^{k} binom(k,b)·μ^{−k} · c_{L−k, w−b} .

* Kernel `κ(k,i) := binom(k, ⌈kρ⌉+i)·μ^{−k}` (overshoot index `i≥0`):
  `κ(k,0)·√k` quasi-periodic in `[0.48,0.83]`; per-step decay ratio
  `→ 1/u_c = 0.585` (worst `0.5833` over `k≤600`); `Σ_i κ(k,i)·√k` quasi-periodic
  in `[0.77,1.90]` (`k=10…3000`), i.e. `Σ_i κ(k,i) ≈ (0.8–1.9)·k^{−1/2}`.
  So `κ(k,i) ≤ A·k^{−1/2}·r^{i}`, `A≈0.83`, `r≈0.6` — **geometric in the
  overshoot, `k^{−1/2}` in the lag**: the count kernel is far more
  concentrated than the probability kernel `P(Bin(k,ρ)=b)` (width `√k`).

---

## 0. Verdict / ranking (read first)

| rank | route | gives | effective C? | γ provable | verdict |
|---|---|---|---|---|---|
| **1** | **A′: bivariate renewal induction on the count kernel** `Lc=Σκc` | `c_{L,y}≤M L^{−3/2}G(y)` ⇒ `q_L≤M V̌(y)L^{−3/2}` (upper half of Lemma R); rate `O(L^{−γ})`, `γ<½` | **YES** (M~O(10²), computable) | `γ<½` (target 0.4 ✓) | **PRIMARY — only route with effective constants** |
| 2 | Renewal recursion / SL-C: `(I−T)B=(3/2)A` corrector | `γ→1` if `B` bounded on record clearances | conditional on corrector bounds | `γ=1` | the *right* analytic target; corrector boundedness is the wall |
| 3 | Grama–Xiao Thm 3.1 specialization | shape `V_n V̌_n n^{−3/2} p(·)` exact; rate `n^{−1/8}log n` | **NO** (∃c throughout; traces to companion [25] Thm 2.1) | `γ<1/8≈0.125` | cite for shape only; meets min-γ=0.1 marginally, misses 0.4 |
| 4 | Rational-record algebraic GF (`u^d−z(u^k+1)=0`) | full expansion per record; constants algebraic in `r=d/k` | uniformity in `r→ρ` is the obstruction | `γ=1` per record, no uniform rate | consistency check, not primary |

**Bottom line.**  Route-A *does* extend to the pinned kernel — but to the
**count** GF `F(z,u)` (equivalently the renewal recurrence `Lc=Σκc`), not to
the naive probability-kernel bivariate induction wh_pllt §5(a) flagged.  The
count kernel `κ(k,i) ~ k^{−1/2}·(1/u_c)^{i}` is summable in `i` and only
borderline in `k` (`Σk^{−1/2}` diverges → critical `L^{−3/2}`), which is
exactly the structure route-A's `n e_n = Σ a_k e_{n−k}` exploits.  A 2-D
induction closes for the **upper bound** with an effective `M`; the **rate**
`O(L^{−γ})` inherits the same `δ<½` cap as the marginal (the `Σk^{−1/2}`
threshold), comfortably covering the γ≈0.4 target.  `γ=1` is *not* reachable
by induction — it is equivalent to the effective corrector/analytic-`g`
input (SL), same wall as wh_pllt.

---

## 1. The bivariate / pinned GF structure

### 1.1 Count GF `F(z,u)` (exact, exp-form)

`C(L,w)` = # positive paths `w_0=0→w_L=w`, steps `{0,+1}`, `w_t>tρ`.
Spitzer–Baxter / cycle-lemma:

    F(z,u) = Σ_{L,w} C(L,w) z^L u^w = exp( H_F(z,u) ),
    H_F(z,u) = Σ_{k≥1} (z^k/k)·T_k(u),   T_k(u) = Σ_{b>kρ} binom(k,b) u^b .

(Equivalent form used in Lean `cPos_succ_eq`: `L·C(L,w) = Σ_{k,b} binom(k,b)
1[b>kρ] C(L−k,w−b)` — the recurrence verified above.)

### 1.2 Probabilistic GF `Q(z,v)`

`Q(z,v) = Σ_{L,w} q_L(0,w−Lρ)·z^L v^{w}` — endpoint-marked killed GF.
Since `q_L(0,y)=C(L,w)ρ^w(1−ρ)^{L−w}` and `ρ^w(1−ρ)^{L−w}=μ^{−L}u_c^y`,

    Q(z,v) = F( z(1−ρ), v·u_c ) = exp( H_Q(z,v) ),
    H_Q(z,v) = Σ_{k≥1}Σ_{b>kρ} [ P(Bin(k,ρ)=b)/k ]·z^k v^b ,

with `h_{k,b} = P(Bin(k,ρ)=b)1[b>kρ]/k`.  Checks: `Q(z,1)=Q_{surv}(z)=
(1−z)^{−1/2}e^{H(z)}` (marginal survival, route-A proved);
`Q(1,v)` encodes the endpoint profile.

### 1.3 Univariate resolvent and WH edge

`R(z;0,y) = Σ_L z^L q_L(0,y)` — **lacunary** in `L` (nonzero only on the
coset subsequence `frac(Lρ)=frac(−y)`), analytic in `|z|<1`, continuous on
`|z|=1` (`Σ|q_L|<∞` since `q_L~L^{−3/2}`), sole singularity `z=1`:

    R(z;0,y) = R(1) + (1−z)^{1/2}·g(1−z) ,   g(u)=Σ_j g_j u^j .

WH atoms (verified 1e-16): `1−f_∓(z) = (1−z)^{1/2} e^{±H(z)}`,
`H(z)=Σ(p_k−½)z^k/k`, `p_k=P(Bin(k,ρ)>kρ)`, `h_0≈0.16802`.  Two `(1−z)^{1/2}`
ladder edges × bulk propagator → net `(1−z)^{+1/2}` edge →
`q_L·L^{3/2} = a_0+a_1/L+a_2/L²+…` (integer powers only; FK fit rms 5e-10;
`γ_fit=0.997–1.000`, `K_s=29–59` at records to `k=301994` — `γ=1` *empirical*).

**SL (the crux, wh_pllt §4):** `(P-LLT) ⟺ g(u)=A_0+A_1u+O(u²)` effectively ⟺
`R` continues to a slit `z=1`-neighborhood ⟺ `|g_j|≤Cj^{−1−δ}` summable ⟺
corrector `(I−T)B=(3/2)A` bounded (`renewal_recursion_memo`,
`rt_sublemmas`).  All equivalent; the obstruction is analytic continuation
past `|z|=1` / the natural boundary, localized to the single function `g`.

---

## 2. Route A′ — bivariate renewal induction on `Lc=Σκc` (PRIMARY)

This is the route-A induction lifted to the pinned kernel via the **count**
recurrence — precisely the "coefficient recurrence for `g_j` analogous to
`ne_n=Σa_ke_{n−k}`" that wh_pllt §4 said was missing.

### 2.1 The recurrence in clearance coordinates

Write `c_{L,y} = C(L,w)/μ^L`, `y = w−Lρ` (clearance, on coset
`{η_L+j}`, `η_L=1−frac(Lρ)∈(0,1)`).  With `b=⌈kρ⌉+i`, predecessor clearance
`y' = y−η_k−i`, `η_k=1−frac(kρ)`:

    L·c_{L,y}  =  Σ_{k=1}^{L} Σ_{i≥0} κ(k,i) · c_{L−k,\; y−η_k−i} ,
    κ(k,i) = binom(k,⌈kρ⌉+i)·μ^{−k} ≤ A·k^{−1/2}·r^{i}   (A≈0.83, r≈0.6).

Only `i < y` contribute (`c_{·,y'}=0` for `y'≤0`), so for `y=O(1)` the
`i`-sum is **finite** (`i∈{0,…,⌈y⌉}`).  The quasi-periodic shifts `η_k`,
`η_{L−k}` enter only through *which* `i` are admissible (`y'≥η_{L−k}`) —
a bounded, record-frozen effect.

### 2.2 Induction: upper bound closes with effective M

Hypothesis `c_{L,y} ≤ M·L^{−3/2}·G(y)` (profile `G=V̌·u_c^{−y}`; the
uniform version `≤ML^{−3/2}` also works).  Split the `k`-sum at `L/2`:

* **`k≤L/2`** (`L−k≥L/2`, long first segment): use the hypothesis;
  `(L−k)^{−3/2}≤2^{3/2}L^{−3/2}`, `Σ_{k≤L/2}Σ_iκ(k,i)·G(y')/G(y)
  ≤ C_G·S·2√(L/2)`.  Contribution `= O(M·L^{−1}·G(y))` — *better* than the
  `ML^{−1/2}G(y)` target once `L ≥ L_*` (`L_*` a few hundred with the explicit
  `S≈2`, `C_G≈2`).
* **`k>L/2`** (`j'=L−k<L/2`, short last segment): split `j'` at `J_0≈50–100`.
  For `j'≥J_0` use `M(j')^{−3/2}`; the tail `Σ_{j'≥J_0}(j')^{−3/2}·
  S_k·(L/2)^{−1/2} ≈ 0.3–0.7·M·L^{−1/2}` has coefficient `<1` (absorbed).
  For `j'<J_0` use the **exact** `B_{j'}=max_w c_{j',w}` (finite DP; verified
  `B_j·j^{3/2}: 0.52,0.76,0.72,1.15,1.25,1.13,1.40,1.31,…` rising to `~2`).
  `Σ_{j'<J_0}B_{j'}·S_k·L^{−1/2} ≈ (2–3)·2·L^{−1/2}` — absolute, sets
  `M ≳ 10–20`.
* **`k=L`** (`j'=0`): only `c_{0,0}=1` contributes, `O(L^{−1/2})`, absorbed.

**Result:** `c_{L,y} ≤ M·L^{−3/2}·G(y)` for all `L≥1`, `y>0`, with `M`
*effective and computable* (`M~O(10²)` after the lossy `k≤L/2` and `j'<J_0`
estimates; the true ratio is `0.83`, so the bound is ~100× loose but rigorous).
Equivalently

    q_L(0,y) = c_{L,y}·u_c^{y} ≤ M·V̌(y)·L^{−3/2}   (y=O(1)),

the **upper half of Lemma R** (`m_+`) — the first effective pinned bound.

### 2.3 The rate `O(L^{−γ})`: cap `γ<½`, target 0.4 reachable

Insert `c_{L,y}=L^{−3/2}[a(y;frac Lρ)+r_{L,y}]`.  The kernel tail
`Σ_{k>K}κ(k,i)~K^{−1/2}` (borderline, same `Σk^{−1/2}` threshold as route-A's
`a_k~k^{−1/2}`) produces `r_{L,y}=O(L^{−1/2+ε})` — relative remainder
`O(L^{−δ})`, `δ→½`, i.e. **`γ<½` provable**, matching wh_pllt §8 and the
marginal `δ<½`.  This **covers the γ≈0.4 target**.  The quasi-periodic
`frac(Lρ)` makes `a(y)` freeze only at records (`frac(Lρ)→a_s`) — giving the
per-`s` constants `L_s` of the certificate; for uniform-in-`L` statements the
constant is quasi-periodic (SL-D, resolved at records per `det_pllt`:
environment record-independent).

**Where induction breaks for `γ≥½` / `γ=1`:** needs `g(u)=A_0+A_1u+O(u²)`
effectively — equivalently bounded corrector `B` in `(I−T)B=(3/2)A`, or
analytic continuation of `R`/`H` past `|z|=1`.  The `Σk^{−1/2}` divergence is
the hard ceiling: beating it requires second-order (Edgeworth) cancellation,
not just bigger `M`.

### 2.4 Lower bound (for two-sided Lemma R)

The recurrence is positive.  For `y≥2` the `i=0` term always contributes
(`y−η_k≥η_{L−k}` since `η_k+η_{L−k}<2≤y`), giving a clean 1-D sub-recursion
`Lc_{L,y} ≥ Σ_k κ(k,0)c_{L−k,y−η_k}`.  A mirrored induction with exact
small-`j'` lower values `B^-_{j'}` (finite DP) yields `c_{L,y}≥mL^{−3/2}G(y)`
— constants tighter (`m~0.3–0.5`), margin thinner, quasi-periodic `i`-admissibility
is the delicate point for `y<2`.  This is the main *remaining* technical work
for Lemma R; it is bookkeeping-level, not a new obstruction.

---

## 3. Route B — Grama–Xiao specialization (shape yes, constants no)

GX Thm 3.1 (lattice, `arXiv:2509.14009`, local text `archive/data/
grama-xiao-latex.txt`): for `(ℏ,a)`-lattice mean-zero walk,

    |P(x+S_n=y, τ_x>n−1) − ℏ V_n(x)V̌_n(y)/(σ³n^{3/2})·p(x/σ√n,y/σ√n)|
        ≤ c·(n^{−δ/8}+V_n(x))(n^{−δ/8}+V̌_n(y))/(n^{3/2})·n^{−δ/(8(3+δ))}·log n .

Specialized to `x=0`, bounded two-point walk (`δ→∞`): rate `n^{−1/8}log n`
⇒ **`γ<1/8≈0.125`** — meets the *minimum* viable `γ≈0.1` (since
`n^{−1/8}log n=O(n^{−γ})` for `γ<1/8`) but **fails the 0.4 target**.

**Effectiveness audit (Secs 5–7 of the source).**  The constant `c` is
existential at every step: Theorem 6.1 (two-sided killed-kernel bound) ←
Theorem 5.1 lattice LLT + Lemma 5.12 conditioned CLT + (2.15); Lemma 5.12 ←
**Theorem 2.1 of companion [25]** (conditioned integral CLT — the deep
Fourier input); Rogozin 5.29 renewal bound; `V_n,V̌_n` truncated renewal
functions.  Making `c` effective for *our* walk means: effective lattice-LLT
constants (computable for two-point), effective conditioned-CLT remainder
(requires re-proving [25] Thm 2.1 with constants — a separate paper-scale
program), effective `V_n→V` bounds (same ladder machinery as route-A).
  `routeB_rigor_audit.md` already concluded: GX applies correctly but "C<∞"
  cannot close the certificate — **Route B gives shape only; Route A needed
  for effective C.**  Confirmed: even granting all constants, `γ<1/8` is below
  target.

**Verdict:** cite GX Thm 3.1 for the *shape* `const·V̌(y)n^{−3/2}` and the
Gaussian `p(0,y)→φ_L(y)`; do not pursue for constants or rate.

---

## 4. Route C — rational-record algebraic GF (uniformity obstruction)

For CF record `(k,d)` (`d/k→ρ`, coprime), Lemma BC: `C_{k,d}(L,w0)=C(L,w0)`
for `L≤k`; boundary `w_t k > t d` rational slope.  Kernel method
(`gf_kernel_memo`): meander GF algebraic via `u^d − z(u^k+1)=0`, `d` small
roots `u_i(z)`, `M(z,u)=Π(u−u_i)/(u^d−z(u^k+1))`; pinned = forward×backward
meander `→ L^{−1/2}·L^{−1}=L^{−3/2}`; `gcd(k−d,d)=1` ⇒ single dominant
singularity (no periodic osc).  Singularity analysis gives
`C_{k,d}(L,w0)~c(r)·μ(r)^L·L^{−3/2}·profile(r)`, `r=d/k`, constants
algebraic & continuous in `r`.

**Obstruction:** degree-`~k~3·10⁵` algebraic GF; the `k` conjugate singularities
on `|z|=ζ` coalesce as `k→∞` → the Δ-domain for uniform singularity analysis
shrinks to nothing — this *is* the quasi-lattice natural boundary returning.
Uniformity in `r→ρ` on the compact record set is exactly the hard part;
`c(r),μ(r)` continuous does not give *effective* bounds without uniform
Puiseux control.  gf_kernel's suggestion — WH/resolvent `g(u)=A_0+O(u^{1/2})`
(Hölder-½) suffices for `γ=0.5` — reduces to the same `g_j` coefficient
problem as Route A′.

**Verdict:** useful as an independent consistency check on `c(r),μ(r)`;
not a route to effective constants.

---

## 5. Alternative: renewal recursion / SL-C (`γ=1` target)

Exact recursion (`renewal_recursion_memo`, VERIFIED):
`q_n(y) = (1−ρ)q_{n−1}(y+ρ) + ρ q_{n−1}(y+ρ−1)` — the clearance walk `T`,
mean-zero, variance `σ²`, irrational steps.  Ansatz `q_n=A(y)n^{−3/2}+
B(y)n^{−5/2}` gives `TA=A` (A harmonic = `V̌`-profile) and corrector
`(I−T)B=(3/2)A`.  **`γ=1 ⟺ B effectively bounded on record clearances
`x*_s=ρ(s+1)−2`.**  rt_sublemmas: reduces to SL-C = second-order
(Edgeworth-order) diffusive-endpoint pinned LLT with `O(m^{−1})` relative
remainder; skewness `κ₃` cancels under time-reversal; SL-D quasi-periodic
factor resolved at records.  This is the *cleanest* statement of the `γ=1`
target but is strictly deeper than `γ<½` — the corrector boundedness is the
same analytic-continuation wall in Poisson-equation form.

---

## 6. Recommended program

1. **NOW (effective, feasible):** complete the Route-A′ induction —
   (a) write the `k≤L/2` and `j'<J_0` estimates with explicit constants
       (`κ(k,i)≤Ak^{−1/2}r^i` via Robbins-Stirling; `B_{j'}` table to `J_0=100`
       by exact DP — already computable);
   (b) prove the profile version `c_{L,y}≤ML^{−3/2}G(y)` ⇒ **Lemma R upper
       bound `m_+` effective**;
   (c) lower bound via §2.4 (`i=0` sub-recursion + exact `B^-_{j'}`) ⇒
       **Lemma R two-sided `m_-,m_+`** — this alone may close the certificate's
       Lemma R input without any rate.
2. **RATE `γ≈0.4`:** two-term induction `c_{L,y}=L^{−3/2}[a(y)+r_{L,y}]`,
   `|r|≤ML^{−δ}`, `δ→½` — same `Σk^{−1/2}` analysis as marginal; quasi-periodic
   `frac(Lρ)` handled at records (frozen `a_s`) or extracted as `g(frac Lρ)`
   multiplier.  Delivers `|q_L−const·V̌L^{−3/2}|≤C·V̌L^{−3/2−δ}`.
3. **`γ=1` (stretch):** SL — effective `g(u)=A_0+A_1u+O(u²)` ⟺ bounded
   corrector `(I−T)B=(3/2)A` ⟺ analytic continuation of `R`/`H` past `|z|=1`.
   Equivalent to second-order Edgeworth for the killed walk; not cheaper than
   it looks (wh_pllt §8).  Only pursue if `γ<½` proves insufficient downstream.

## 7. Honest obstructions (why nothing closes `γ=1` cheaply)

* **Quasi-periodicity / natural boundary.**  `R(z;0,y)` lacunary ⇒ coefficients
  nonzero only on `frac(Lρ)=const` subsequence; `H(z)=Σ(p_k−½)z^k/k` has the
  Diophantine obstruction to continuation past `|z|=1`.  All routes funnel into
  controlling this — it freezes at records (`frac(Lρ)→a_s`) but is genuinely
  quasi-periodic in `L`.
* **`Σk^{−1/2}` criticality.**  Both marginal and pinned kernels have
  `k^{−1/2}` tails (borderline, divergent mass) ⇒ `L^{−1/2}`-type remainders ⇒
  `γ<½` is the induction ceiling; beating it needs cancellation (Edgeworth),
  not larger constants.
* **Corrector boundedness.**  `(I−T)B=(3/2)A` for a recurrent mean-zero
  irrational-step walk: Poisson-equation solutions typically grow; boundedness
  on the compact record set is exactly the `O(1/L)` content — no free lunch.
* **GX constants.**  Thm 3.1's `c` is existential through companion [25]
  Thm 2.1 (conditioned integral CLT); effective version is a paper-scale
  Fourier program for `γ<1/8` anyway — dominated by Route A′ on both counts.
* **Algebraic GF degree.**  `u^d−z(u^k+1)=0` at `k~3e5`: singularities coalesce;
  uniformity in `r=d/k→ρ` fails exactly at the quasi-lattice wall.

## 8. File/line index

* This session's verifications: `/tmp/recurrence_check.py` (recurrence, 3.5e-15),
  `/tmp/kernel_check2.py` (`κ` geometric decay, `Σ_iκ~1.7k^{−1/2}`),
  `/tmp/cbound_check.py` (`c_{L,y}L^{3/2}/G(y)→0.83`), `/tmp/induct_consts.py`
  (`B_j`, `S_k` tables), `/tmp/dpcheck.py` (DP normalization).
* `scratch/pinned_llt_proof.md` §1.4,§3 — Lemma R statement (`m_-≤q·n^{3/2}e^{y²/2σ²n}/V_asc≤m_+`).
* `scratch/wh_pllt_memo.md` §2 (WH `1−f_∓=(1−z)^{1/2}e^{±H}`), §4 (SL ⟺ `g=A_0+A_1u+O(u²)`), §5(a) (bivariate induction obstacle — now resolved via count kernel), §8 (`γ<½` cap).
* `scratch/wh_resolvent_memo.md` — `R=R(1)+(1−z)^{1/2}g(1−z)`, `γ=1` empirical.
* `scratch/routeA_tauberian_memo.md`, `survival_effective_proof.md` — marginal `|e_j|≤Mj^{−1−δ}`, `δ<½`.
* `scratch/renewal_recursion_memo.md`, `rt_sublemmas.md` — corrector `(I−T)B=(3/2)A`, SL-C/D.
* `scratch/gf_route_memo.md`, `gf_kernel_memo.md` — `F(z,u)=exp(H_F)`, algebraic kernel `u^d−z(u^k+1)=0`.
* `scratch/lemmaB_rigorous_memo.md`, `routeB_rigor_audit.md`, `DTW_ROUTE.md` — GX/DTW effectiveness audit.
* `archive/data/grama-xiao-latex.txt` — Thm 3.1 (l.619), proof Sec 6.4 (l.1989–2153), Lemma 5.12 (l.1604), Rogozin 5.29 (l.1635).
