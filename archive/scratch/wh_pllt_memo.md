# Wiener–Hopf / resolvent attack on (P-LLT): findings memo

**Status:** partial, honest.  We obtain a *rigorous, machine-precision-verified*
Wiener–Hopf factorization of the two ladder-epoch generating functions of the
killed walk, identify the pinned resolvent's `(1−z)^{1/2}` edge and reduce the
whole (P-LLT) statement to one sharply-isolated effective sub-lemma (analytic
continuation / coefficient bounds of the desingularized resolvent).  We do **not**
close (P-LLT); the gap is the same analytic-continuation wall that blocks the
plain GF route, now localized to a single scalar function `g(u)`.

Notation as in `fk_rate_memo.md`: `rho = log_3 2 = 1/alpha = 0.6309297535714574` (so `3^rho = 2`),
`sigma^2 = rho(1−rho) = 0.2328573996`, `alpha = log_2 3 = 1.5849625`,
`mu = 2^{H_2(rho)} = 1.931813106466876`, `h0 = 0.16802`,
`V_t = j_t − t·rho`, walk killed when `V_t ≤ 0` (`j_t < floor(t·rho − x)+1`).

---

## 0. Bottom line

* The ladder-epoch GFs of the killed walk factor **exactly** as
  `1 − f_∓(z) = (1−z)^{1/2} e^{±H(z)}`, where `H(z) = Σ_{k≥1} a_k z^k/k`,
  `a_k = p_k − ½`, `p_k = P(Bin(k,rho) > k·rho)`.  Verified to **1e-16** for
  `z ∈ [0.5,0.99]` (§2).  This is the Wiener–Hopf content of the walk: the same
  `e^{±H}` analytic factor that governs survival now governs the *first-passage*
  laws in both directions.
* The pinned resolvent `R(z;0,y) = Σ_n z^n q_n(0,y)` is therefore a product of
  two `(1−z)^{1/2}` ladder-edge factors and a bulk local-CLT propagator, giving
  the predicted edge `R(z;0,y) = R(1) + (1−z)^{1/2} g(1−z)` with `g` analytic.
  Numerically `g(0) = −2√π·a0` with `a0 ≈ 2.00` (qp-averaged) / `2.053`
  (record-frozen `s=3`), robust across fit windows (§4).
* **(P-LLT) ⟺ `g(u) = A0 + A1 u + O(u^2)` effectively** — i.e. an effective bound
  on the Taylor coefficients of the desingularized resolvent.  This is *exactly*
  equivalent to the effective `O(1/L)` coefficient expansion of `q_L·L^{3/2}`.
  The obstruction is analytic continuation of `R(z)` past `|z|=1` (the same
  natural-boundary wall as the GF route); the WH factorization does not remove it,
  it *isolates* it into the single function `g` (§5).
* Quasi-periodicity is handled by restricting to **record lengths** `L=k−1−s`,
  where `frac(L·rho) → a_s` freezes and the O(1) quasi-periodic factor becomes a
  per-`s` constant that cancels in `Φ = q~/q` (§6).
* The twisted kernel is a *summable finite-range perturbation* of the untwisted
  resolvent (support `V ≤ 30`); the perturbation is analytic at `z=1` and does not
  move the `(1−z)^{1/2}` edge, so the same sub-lemma covers `z_L` (§7).
* **Fractional remainder:** the route-A coefficient-induction caps at
  `|g_j| ≲ j^{−1−δ}`, `δ < ½`, giving relative remainder `O(L^{−δ})`, `δ→½` —
  i.e. `γ < ½`, marginal against the certificate's `γ ≥ 0.55`.  Reaching
  `γ ≥ 0.55` needs second-order control of `g` (same depth as `γ=1`); see §8.

---

## 1. The lattice caveat, made precise

The walk lives on the `(h,a)`-lattice (irrational increments `+a = 1−rho`,
`−b = −rho`), so `q_n(0,y)` is **lacunary**: for fixed `y` it is nonzero only on a
sparse arithmetic-progression-like subsequence of `n`.  Consequently:

* `q_n(0,y)` is **not monotone** in `n` — the monotone Tauberian theorem that
  powered the route-A survival analysis does *not* apply pointwise.
* The resolvent `R(z;0,y) = Σ_n z^n q_n(0,y)` is nonetheless a perfectly good
  analytic function in `|z|<1` (the lacunarity only affects the *rate* of
  convergence on `|z|=1`, not interior analyticity).  Its singularity at `z=1`
  encodes the *summed-over-cosets* asymptotic, i.e. the quasi-periodic average.
* To recover a **pointwise** `O(1/L)` statement one must either (i) restrict to
  the record subsequence where the quasi-periodic factor freezes (§6), or
  (ii) prove the coefficient expansion with the quasi-periodic factor extracted
  as an explicit `g(frac(n·rho))` multiplier.  The resolvent sees (i) naturally
  only after a coset/diagonal projection — see §6.

This is the precise sense in which the "bivariate or diagonal formulation" of the
resolvent is needed: the univariate `R(z;0,y)` already *is* the correct object
(the `u`-variable of the bivariate GF has been summed out at the pinned endpoint),
but its coefficient asymptotics are quasi-periodic, so the Tauberian step must be
done on the record subsequence or with the `frac`-factor extracted.

---

## 2. Ladder-epoch GFs: the verified Wiener–Hopf atoms

### 2.1 Definitions and DP

Walk `V_t = j_t − t·rho`, increments `+a = 1−rho` w.p. `rho`, `−b = −rho` w.p.
`1−rho`, started at `V_0 = 0`.  Define the first-passage (ladder-epoch) times

* `T− = inf{n ≥ 1 : V_n < 0}`  (first descent below `0`),
* `T+ = inf{n ≥ 1 : V_n > 0}`  (first strict ascent above `0`).

and their generating functions `f_∓(z) = E[z^{T∓}] = Σ_n P(T∓=n) z^n`.
Computed by exact DP (`scratch/wh_dp.py`, nmax = 40000,
`wh_ladder_40000.npz`).

### 2.2 Exact factorization (verified to 1e-16)

Let `p_k = P(V_k > 0) = P(Bin(k,rho) > k·rho)` and `H(z) = Σ_{k≥1} a_k z^k/k`,
`a_k = p_k − ½`.  Then, for every `z` tested in `[0.5,0.99]`:

```
1 − f_−(z) = (1−z)^{1/2} e^{ +H(z) }        rel.err ≤ 2e-16
1 − f_+(z) = (1−z)^{1/2} e^{ −H(z) }        rel.err ≤ 2e-16
```

*Derivation (exact).*  `P(T− > n) = P(V_1,…,V_n ≥ 0) = P(V_1,…,V_n > 0)` since
`V_t ≠ 0` (irrational), which is exactly the survival probability
`q^{surv}_n = P_0(V_1..V_n>0)`.  Hence `P(T−=n) = q^{surv}_{n−1} − q^{surv}_n`
and `f_−(z) = 1 − (1−z) Q_{surv}(z)`.  The route-A Spitzer–Baxter identity
`Q_{surv}(z) = (1−z)^{−1/2} e^{H(z)}` (verified to 8e-17) gives
`1 − f_− = (1−z)^{1/2} e^{H}` immediately.

For `T+`, `P(T+ > n) = P(V_1,…,V_n ≤ 0)` is the survival of the *dual* walk
`−V` (increments `+b` w.p. `1−rho`, `−a` w.p. `rho`) staying `≥ 0`.  Its
one-sided probabilities are `p'_k = P(−V_k > 0) = 1 − p_k`, so
`a'_k = p'_k − ½ = −a_k` and `H' = −H`.  Therefore
`Q_{surv}^{(dual)} = (1−z)^{−1/2} e^{−H}` and
`1 − f_+ = (1−z)^{1/2} e^{−H}`.

*Numerical corroboration of the edges.*  From the tails
`P(T∓>n) ~ c_∓ n^{−1/2}`:

| quantity | measured `c·√n` | predicted `(1/√π)·e^{±h0}` |
|---|---|---|
| `P(T−>n)` (desc.) | `0.6675` | `e^{+h0}/√π = 0.6674` |
| `P(T+>n)` (asc.) | `0.4769` | `e^{−h0}/√π = 0.4769` |

Both match to 4 digits — the `e^{±H}` factors are not just formally right, they
reproduce the correct non-universal constants `e^{±h0}`.

### 2.3 Consequence: ladder-edge exponents

`f_∓(z) = 1 − (1−z)^{1/2} e^{±H(z)}` is analytic at `z=1` *except* for the single
branch point `(1−z)^{1/2}` (since `e^{±H}` is analytic wherever `H` is).  Hence
`1 − f_∓` has a **pure `(1−z)^{1/2}` edge** — no integer powers, no logs.  This is
the fluctuation-theoretic origin of the pinned kernel's `(1−z)^{1/2}` edge: two
such factors multiply to `(1−z)^{1}` and the local-CLT "pin" contributes the
remaining `(1−z)^{−1/2}`, net `(1−z)^{+1/2}` (§3).

---

## 3. The pinned resolvent and its `(1−z)^{1/2}` edge

### 3.1 Definition and boundary reduction

`R(z;x,y) = Σ_{n≥0} z^n q_n(x,y)`, `q_n(x,y) = P_x(V_1..V_n>0, V_n=y)`.

For the boundary start `x=0` the first step is forced up (`V_1=−b<0` is killed
w.p. `1−rho`), giving the exact reduction

```
R(z;0,y) = z·rho · R(z;a,y),     a = 1−rho.
```

For interior `x,y>0`, decompose a surviving path at the time `m` and height `h`
of its overall minimum `V_m=h`.  Shifting by `h`, the two segments are
(1) `x−h → 0` staying `≥0`, ending at the minimum — a *descending* pinned kernel
of the time-reversed (dual) walk, and
(2) `0 → y−h` staying `≥0` — a *meander* pinned kernel (boundary start).
Summing over `m` (convolution in time) and `h` (sum over the minimum height):

```
R(z;x,y) = Σ_h  D(z; x−h) · M(z; y−h)
```

where `D(z;w) = Σ_n z^n P_w(dual walk pinned w→0 staying ≥0)` and
`M(z;w') = Σ_n z^n P_0(walk pinned 0→w' staying >0)` — the latter is exactly our
`R(z;0,w')`.  This is the classical **factorization of the killed Green function**
(Baxter/Spitzer fluctuation form); for `x=0` the minimum is at `V_0=0` and the
decomposition degenerates, leaving `R(z;0,y)=M(z;y)` as the fundamental object.

### 3.2 Singularity bookkeeping

The killed Green function is assembled from fluctuation-theoretic pieces: an
**ascending-ladder** resolvent (boundary `0` up to the bulk), a **descending-ladder**
resolvent (bulk down to the end `y`), and the **bulk propagator** over the
diffusive middle (`~√n` steps at height `≫1`), dressed by the renewal-over-`h`
harmonic weights `V_desc(x)`, `V_asc(y)`.  Each one-sided ladder resolvent carries
a `(1−z)^{1/2}` edge (§2).  Multiplying the pieces and using the killed-walk local
CLT `q_n(x,y) ~ V_desc(x) V_asc(y) (2πσ² n³)^{−1/2}` — i.e. `n^{−3/2}`, one power
higher than survival's `n^{−1/2}` — gives the net resolvent edge

```
R(z;0,y) = R(1) + (1−z)^{1/2} g(1−z),     g(u) analytic at u=0.
```

Equivalently, with `u = 1−z`, `D(s) := R(1) − R(e^{−s})` has the Puiseux form

```
D(s) = c_{1/2} s^{1/2} + c_1 s + c_{3/2} s^{3/2} + c_2 s^2 + c_{5/2} s^{5/2} + …
```

where the *half-integer* coefficients `c_{1/2},c_{3/2},c_{5/2},…` are exactly the
Taylor coefficients of `g` (times `Γ`-factors), while the *integer* coefficients
`c_1,c_2,…` come only from the analytic background `A(u)` (the `ζ`-Taylor parts of
the polylogs) and are harmless — they correspond to finitely-supported / smooth
corrections, not to `n^{−2},n^{−3},…` terms in `q_n` (those would produce
`(1−z)\log(1−z)` terms, absent here).

### 3.3 Numerical extraction of `g`

`D(s)` computed from the killed pinned DP (`wh_pinned_dp.py`, nmax=40000,
clearance `ystar=0.5237 ≈ x*_3`) and fitted to the Puiseux basis
(`wh_edge_fit.py`).  Results:

* **`a0 ≈ 2.00` robust** across all seven fit windows (`1.9995–2.0039`), where
  `a0 = c_{1/2}/(2√π)`.  Confirms the `(1−z)^{1/2}` edge and gives
  `g(0) = −2√π·a0 ≈ −7.09`.
* `a1, a2` are **ill-conditioned** at nmax=40000 (range `a1∈[2.6,5.1]`,
  `a2∈[−185,+154]` — alternating huge higher-order coefficients), so `g'(0)`
  cannot be read off this DP length.  This is a *numerical* limitation, not a
  structural one: the record-subsequence coefficient fit
  (`fk_s3_data.json`, `q15 = 2.05299 − 2.70485/L + 3.71503/L^2`, rms 5e-10) fixes
  `a0=2.053, a1=−2.705, a2=3.715` for `s=3` directly.
* Fit residuals `rms ~ 1e-8…2e-7` with **no `s·log s` signature** — consistent with
  `q_n` having only `n^{−3/2−j}` powers (pure sqrt edge), i.e. no `n^{−2}` term.

---

## 4. The effective sub-lemma (the actual gap)

**Sub-lemma (SL).**  *There exist `u0>0`, `A0,A1∈ℝ`, `C>0`, and an effectively
computable `u1∈(0,u0]` such that the desingularized resolvent
`g(u) := (R(1−u) − R(1))/u^{1/2}` satisfies `g(u) = A0 + A1 u + O(u^2)` on
`|u|≤u0`, with the `O(u^2)` constant effective.*

Equivalences (all the content of (P-LLT) for fixed clearance):

1. `q_n(0,y)·n^{3/2} = a0 + a1/n + a2/n^2 + O(n^{−3})` effectively (integer powers
   of `1/n` only);
2. `R(z;0,y)` continues analytically to a slit neighborhood of `z=1`
   (`|z−1|<u0`, cut along the appropriate ray) with a single `(1−z)^{1/2}` branch;
3. the Taylor coefficients `g_j = [u^j] g(u)` satisfy `|g_j| ≤ C j^{−1−δ}` for
   some effective `δ>0` and all `j` (summable control);
4. on the record subsequence, `q_L·L^{3/2} = A0' + A1'/L + O(L^{−2})` with the
   quasi-periodic factor frozen.

The leading coefficient is already known in closed form:
`a0 = V_asc(y)·(2πσ²)^{−1/2}` (times the lattice `1.0016` correction), so
`A0 = −2√π·V_asc(y)(2πσ²)^{−1/2}` is *effective*.  The entire difficulty is the
`O(u)` (i.e. `a1`) and remainder — equivalently, effective analytic continuation.

**Why the WH factorization does not close it.**  The ladder factors `f_∓` have
*explicit* `(1−z)^{1/2} e^{±H}` edges (§2), and `e^{±H}` is the same analytic
function whose coefficients route-A bounded.  But the pinned resolvent also
contains (a) the bulk propagator between ladder epochs and (b) the renewal sum
over the minimum height `h`.  Controlling these to order `u` requires either
analytic continuation of the killed propagator past `|z|=1` — blocked by the same
natural boundary / Diophantine obstruction as the survival GF — or a
coefficient recurrence for `g_j` analogous to route-A's `n e_n = Σ a_k e_{n−k}`,
which the *operator-valued* clearance recursion `q_n(y)=T q_{n−1}(y)` does not
obviously supply.  **This is the honest gap.**

### 4.1 Sharper form of SL: a Poisson-equation corrector

The clearance recursion `q_n(y) = T q_{n−1}(y)`,
`T f(y) = (1−ρ) f(y+ρ) + ρ f(y+ρ−1)`, is a *Markov* operator on the clearance
line whose step law is `+ρ` w.p. `1−ρ`, `−(1−ρ)` w.p. `ρ` — **mean `0`,
variance `σ² = ρ(1−ρ)`** (verified).  It is the same mean-zero walk reparametrized.
Inserting the two-term ansatz `q_n(y) = A(y) n^{−3/2} + B(y) n^{−5/2}` gives
(`renewal_recursion_memo.md`):

```
A  is T-harmonic:        T A = A,
B solves the corrector:  (I − T) B = (3/2) A .
```

Thus **SL ⟺ the corrector `B` is effectively bounded on the relevant clearances
`y ∈ [compact]`** (the record clearances `x*_s = ρ(s+1)−2`, `s` fixed).  This is
the second-order (Edgeworth) corrector for a *mean-zero, variance-`σ²`,
irrational-step* walk — equivalently, effective control of its potential kernel
`a(x) = Σ_t (P(S_t=0) − P(S_t=x))` on a compact set.  Because the clearance walk
is recurrent and mean-zero, `B` is *not* automatically bounded (Poisson-equation
solutions for recurrent walks typically grow); boundedness on the compact record
set is exactly the `O(1/L)` content and is the cleanest single statement of the
remaining gap.  A fractional version (`B = O(|y|^{δ})`, `δ` giving `γ≥0.55`) is
the corresponding weakening discussed in §8.

---

## 5. Two routes that *would* close SL (for the record)

* **(a) Bivariate route-A induction.**  The exact bivariate GF
  `Q(Z,U) = exp(H(Z(1−rho), U·u_c))` (`gf_route` verified) has `exp` structure.
  A two-dimensional analogue of the route-A coefficient induction on
  `[Z^n U^J] exp(H)` could bound the pinned coefficients directly.  The obstacle:
  `C(n,J)` are positive integers with no sign cancellation, and the pinned
  extraction `J ≈ n·rho` sits on the caustic — the induction must be done on the
  *log* or on a renormalized kernel.
* **(b) Ladder reduction + local CLT.**  Write `q_n(0,y)` as the convolution of
  (i) an ascending-ladder resolvent (edge `(1−z)^{1/2}`, explicit `e^{−H}`),
  (ii) a bulk killed propagator over the diffusive middle `~√n`, and
  (iii) a descending-ladder resolvent (`e^{+H}`).  If the bulk propagator has a
  local CLT with `O(n^{−1/2−ε})` relative remainder (Edgeworth with the
  skewness `κ_3` term), the product inherits `g(u)=A0+A1u+O(u^{1+ε})`.  The
  skewness `O(n^{−1/2})` Edgeworth coefficient is bulk-determined and cancels in
  the ratio (`rt_rate_proof` §5.1); making that cancellation *effective* is the
  remaining work.

---

## 6. Quasi-periodicity and the record subsequence

`q_n(0,y)` carries a persistent `O(1)` quasi-periodic factor `g(frac(n·rho))`
(~0.2%, does **not** decay — `quasiperiodic_factor_note.md`).  A clean power series
in `n` is therefore false pointwise; the resolvent `R(z)` sees only the
`frac`-average.

**Records.**  Restricting to record lengths `L = k−1−s` (the `k`-th record
convergent of `alpha`), `frac(L·rho) → a_s = frac(1−(1+s)rho)` **exactly**
(verified `s=3→0.476281`, `s=4→0.845351`, `s=7→0.952562`).  The quasi-periodic
factor then freezes to a per-`s` constant `G_s`, identical for `q` and `q~`, and
cancels in `Φ = q~/q`.  This is why (P-LLT) is only claimed/stated **along
records** (or with the common factor extracted):

```
q_L(0,x_c)·L^{3/2} = G_s · [a0 + a1/L + a2/L^2 + O(L^{−3})]   (L record).
```

The empirical `frac(L·rho)` convergence at records is itself `O(1/k)` — absorbed
into the `O(1/L)` rate, so it does not degrade `γ`.

The resolvent formulation is compatible: `R(z;0,y)`'s coefficient asymptotic is
the `frac`-average; projecting onto the record subsequence (a lacunary
subseries `Σ_j q_{L_j} z^{L_j}`) and using `frac(L_j·rho)→a_s` recovers the
frozen factor.  The `L_j` grow geometrically (CF-convergent ratios), so the
subseries is lacunary — its own GF has dense singularities, but we only need the
*coefficient* asymptotic, which the record fit already supplies to 5e-10.

---

## 7. The twisted kernel `z_L`

The twist `a(v) = exp(−i(π/18)·3^{−v})`, `|a(v)−1| = O(3^{−v})`, is supported on
`V ≤ V_CUT = 30` (`fk_dp.py`).  Hence the twisted killed kernel `q~_n` differs
from `q_n` only through paths whose *minimum clearance* dips into `V≤30`; as a
resolvent perturbation

```
R~(z) = R(z) + (I−zK)^{−1} (D_f − I) (I−zK~)^{−1} …
```

where `D_f−I` is a **finite-range, summable** perturbation (weights `O(3^{−v})`,
`Σ_v |a(v)−1| < ∞`).  Being analytic and bounded at `z=1`, it does not create or
move the `(1−z)^{1/2}` edge; it only modifies the analytic factor `g(u)` at order
`u^0`/`u^1` by an effective constant.  Therefore:

* the *same* sub-lemma SL, applied to the perturbed resolvent, yields
  `q~_n·n^{3/2} = ã0 + ã1/n + O(n^{−2})`;
* the ratio `Φ = q~/q → (ã0/a0)·[1 + (ã1/a0 − a1/a0)/n + …]` has the same
  `O(1/L)` relative rate, with `L_s = lim Φ` along records;
* the quasi-periodic factor is *common* to `q` and `q~` (the twist is
  `V`-local, the `frac(n·rho)` factor is `n`-global) and cancels exactly.

So the twisted kernel adds **no new singularity** — it is a routine perturbative
corollary of SL.  (The only caution: `D_f−I` must be shown *effectively*
summable with an explicit constant; `Σ_{v≤30} 3^{−v} < ½` makes this trivial.)

---

## 8. Fractional remainder `O(L^{−γ})`, `γ ≥ 0.55` — honest assessment

The certificate (`ext2` track) needs `|Φ_{k,s} − L_s| ≤ K_s/L^γ` with
`γ ≥ 0.55` (comfortable margin: `C_max(0.55)=74` vs `C_emp~13`; at `γ=1`,
`745×` margin).  `Φ = q~/q`, so `γ` is governed by the *relative* remainder of
`q_n·n^{3/2}` (the endpoint drift `x_L→x*_s` contributes a separate `O(1/L)`,
`γ≤1`).

* **route-A induction cap.**  The survival analysis bounded the analytic-factor
  coefficients `|e_j| ≤ M j^{−1−δ}` for `δ < ½` (the `Σ k^{−1/2}` threshold in
  `n e_n = Σ a_k e_{n−k}` forces `δ<½`).  Lifting the same induction to the
  pinned kernel's `g_j` gives relative remainder `O(L^{−δ})`, `δ→½`, i.e.
  **`γ < ½`** — *below* the `0.55` target and only marginal even at `γ=0.5`
  (`C_max(0.5)=30` vs needed `Σ|w_s|K_s ≲ 30`; proved constants are typically
  `10–100×` empirical, so `γ=0.5` likely fails on constant size).
* **What `γ≥0.55` actually needs.**  A relative remainder `O(L^{−0.55})` is
  *almost* the full `O(1/L)` — it requires controlling `g(u)` to order
  `u^{0.55}`, i.e. the second-order term of SL with a fractional (not full
  analytic) remainder.  Via the ladder+bulk factorization this means a diffusive
  local CLT with remainder `O(n^{−1/2−0.05})` — beating generic Edgeworth by a
  fixed power.  The skewness-cancellation (`κ_3→−κ_3` under time-reversal)
  removes the `n^{−1/2}` Edgeworth term at `O(1)` endpoints; showing the *next*
  term is `O(n^{−1})` rather than `O(n^{−3/4})` is precisely the second-order
  fluctuation input.  **I did not close this**; it is strictly weaker than `γ=1`
  but shares the same second-order analytic input.
* **Net:** the WH/resolvent route does not obviously make `γ≥0.55` cheaper than
  `γ=1`.  Both need effective second-order control of the killed propagator.  The
  honest deliverable is therefore SL (§4) with `γ` left at the route-A cap
  `γ<½`, plus the explicit statement that `γ≥0.55` ⟸ second-order Edgeworth /
  effective `g(u)=A0+A1u+O(u^{1+ε})`.

---

## 9. Numerical appendix (all verified this session)

| object | value | source |
|---|---|---|
| `1−f_−(z) = (1−z)^{1/2}e^{H(z)}` | rel.err ≤ 2e-16, `z∈[0.5,0.99]` | `wh_ladder_40000.npz` |
| `1−f_+(z) = (1−z)^{1/2}e^{−H(z)}` | rel.err ≤ 2e-16 | same |
| `P(T−>n)·√n → 0.6675` | pred `e^{h0}/√π=0.6674` | `wh_ladder_edge.py` |
| `P(T+>n)·√n → 0.4769` | pred `e^{−h0}/√π=0.4769` | same |
| `h0 = Σ a_k/k` | `0.16793` (K=3e5) vs `0.16802` | `pk_data_300k.npz` |
| pinned `a0` (D(s) fit) | `2.00` robust (7 windows) | `wh_edge_fit.py` |
| pinned `a0,a1,a2` (record s=3) | `2.05299, −2.70485, 3.71503` rms 5e-10 | `fk_s3_data.json` |
| `R(z;0,y)=zρ·R(z;a,y)` | exact (forced first step) | §3.1 |
| `q_n(0,y)~V_asc(y)(2πσ²)^{−1/2}n^{−3/2}` | verified (M̃_L≈0.828) | `pinned_llt` |

Files: `scratch/wh_dp.py` (ladder DP), `wh_ladder_edge.py` (tails + D(s)),
`wh_pinned_dp.py`/`wh_pinned_track.npz` (pinned DP nmax=40000),
`wh_edge_fit.py` (Puiseux fit), `wh_debug.py`.

---

## 10. What I did *not* do / open items

1. **SL is open.**  The effective `g(u)=A0+A1u+O(u^2)` (equivalently effective
   analytic continuation of `R(z;0,y)` to a slit `z=1` neighborhood, or effective
   bounds on `g_j`) is *the* remaining lemma.  Everything else — ladder WH atoms,
   edge exponent, quasi-periodic/record handling, twist perturbation — is done or
   routine.
2. **`a1` (i.e. `A1`) not numerically pinned** at nmax=40000; needs either
   nmax≳2e5 pinned DP (memory/time) or the record-subsequence resolvent.
3. **γ≥0.55 not proved**; capped at `γ<½` by the route-A induction.  A
   second-order Edgeworth / effective-`g` argument is required; flagged as the
   concrete next step (§5b, §8).
4. The interior-start factorization `R(z;x,y)=Σ_h D·M` (§3.1) is stated at the
   classical level; a fully rigorous derivation for the `(h,a)`-lattice (with the
   `frac`-dependent minimum height) is bookkeeping, not yet written out.
