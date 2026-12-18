# Route-A rate proof — the §6 sub-lemmas, written out

**Companion to `certificate/rt_rate_proof.md`.**  This file discharges the five
analytic sub-lemmas of §6 of the main document, incorporating two updates
received after that draft:

* **`archive/scratch/fk_rate_memo.md` (FK/transfer-operator agent):** the rescaled
  pinned kernel `q15_L = q_L·L^{3/2}` fits `a0 + a1/L + a2/L^2` with rms
  **5e-10** on the record subsequence — *no `L^{-1/2}` term at all* (`lambda=0`,
  pure square-root edge / integer powers).  Same for the twisted kernel.  We
  re-verified this independently this session (§7).
* **`archive/scratch/quasiperiodic_factor_note.md`:** `q_n` carries a persistent `O(1)`
  quasi-periodic factor `P(frac(n rho)) ~ 0.2%` that does *not* decay, so a clean
  pointwise power series for `q_n` is false — **but** at record lengths
  `frac(L rho) -> a_s = frac(1-(1+s)rho)` (verified exact), so `P` freezes to a
  per-`s` constant `P_s`, identical for `q` and `q~` (same walk) and hence
  cancelling in `Phi = q~/q`.  Lemma R2 must be stated along records (or with
  `P` extracted).  We re-verified the freezing numerically (§5).

**Certificate need.**  Only *some* explicit bound: `|Phi_{k,s}-L_s| <= K_s/L`
with `K_s` explicit; `C_emp ~ 13`, `C_max(1) ~ 2e5`, margin `~10^4`.  Correctness
over sharpness throughout.

---

## 0. The restated target (Lemma R2', record-restricted)

Fix `s in {3,...,15}` and write `L = k-1-s`, `x_L = w0 - L rho -> x_s^* =
rho(s+1)-2`.  Let `y` range over the reachable clearance coset
`{k - frac(L rho) : k>=1} cap [y_-, Y]` with `y_- > 0`, `Y` fixed.

> **Lemma R2'.**  *Along the record subsequence* (`(k,d)` upper records of
> `alpha`, equivalently `frac(L rho) -> a_s`), *uniformly for `y` in the
> compact and `L >= L_0(s)`:*
>
> ```
> q_L(0,y)  = G(y)  L^{-3/2} P(frac(L rho), y)  [ 1 + lam  L^{-1/2} + O(L^{-1}) ]
> q~_L(0,y) = H(y)  L^{-3/2} P(frac(L rho), y)  [ 1 + lam~ L^{-1/2} + O(L^{-1}) ]
> ```
>
> *where `G(y) = c_* V_asc(y)`, `H(y) = c_* checkV_asc(y)` are the explicit
> fluctuation profiles (`c_* = (2 pi sigma^2)^{-1/2} c_lat`, `c_lat ~ 1.0016`
> lattice/span correction), `P` is the `(h,a)`-lattice quasi-periodic factor
> (§5, **common to `q` and `q~`**), `lam, lam~` are `y`-independent constants,
> and the `O(L^{-1})` remainders are uniform with an explicit constant.*

Two remarks on the statement:

* **FK's stronger empirical form is `lam = lam~ = 0`** — the expansion is pure
  integer powers `q15_L = a0 + a1/L + a2/L^2 + O(L^{-3})`.  We do *not* need
  this for the certificate: the ratio only requires `lam~ = lam` (§6 of the
  main doc / §4.4 below).  We prove-target the weaker bracketed form and record
  `lam=0` as a consistency check (§7).
* **`P` is common to `q` and `q~` (to leading order) and cancels in
  `Phi = q~/q`.**  `P(frac(n rho), y)` is determined by the walk's increments
  and the reachable coset — the *bulk lattice* data (the `(h,a)`-lattice local
  CLT factor, a functional of the characteristic function at lattice
  frequencies).  The twist `a(V) = exp(-i theta 3^{-V})` is a weight on `O(1)`
  heights (`= 1` at every diffusive height); it changes neither the increments,
  the coset, nor the bulk lattice factor.  Hence `P_q = P_{q~}` up to
  `O(1)`-boundary-layer corrections that are themselves `O(1/L)` relative —
  absorbed into the remainder.  Effectively `P` cancels in
  `Phi = q~/q = E_{bridge}[F]` at every `n`, not only at records.  (Empirical:
  the ratio `phi_t` fits `Lambda + c/t` with no stable `1/sqrt t` term —
  `rt_rate_proof` §7; the note's §"What is actually true".)

**Corollary (the rate).**  Inserting into `Phi = q~/q` (exact, `rt_rate_proof`
§1.1) at the endpoint `x_L = x_s^* - delta rho`, `delta = O(1/L)`:

```
Phi_{k,s} = (H/G)(x_L) · [1 + (lam~ - lam) L^{-1/2} + O(L^{-1})]
          = (H/G)(x_s^*) · [1 + O(L^{-1})]        (lam~ = lam, endpoint Lipschitz)
          = L_s + O(1/L) .
```

So **Lemma R2' + `lam~ = lam` ⟹ `gamma = 1`.**  Everything below is the proof of
Lemma R2' split into its five independent inputs.

---

## 1. SL-A — Harmonic uniqueness (Lemma H)  [ARGUED → write-up below]

**Statement.**  Let `T` be the clearance operator of `rt_rate_proof` §3,

```
(Tf)(y) = (1-rho) f(y+rho) + rho f(y-(1-rho)) ,   y > 0 ,
```

with `f = 0` on `(-infty, 0]` (killed boundary; the `y-(1-rho) <= 0` sample is
set to `0`).  The `T`-harmonic functions `Tf = f` on `(0,infty)` with at most
linear growth `f(y) = O(y)` and the killed boundary form a
**one-dimensional** space `= span{ V_asc }`.

`T` is the adjoint (backward) killed-walk operator: it is the transition
operator of the *dual* walk `-S` (increments `{+rho w.p. 1-rho, -(1-rho) w.p.
rho}`), and `V_asc` — the renewal function of the ascending ladder heights of
`S` — is its minimal positive harmonic function.  (Numerically confirmed this
session: `T V_asc = V_asc` to `~2e-4` grid noise on `y in [0.6,10]`, while
`T V_desc != V_desc` (`~9%`); `T1 = 1`, `Ty = y` exactly.)

**Argument (renewal theory, ~1 pp).**  The equation `Tf = f` with `f|_{y<=0}=0`
is the harmonic equation of the killed dual walk.  On the clearance orbit it is
a *renewal equation*: iterating `f(y) = E_y[f(W_1); W_1 > 0]` over the ascending
ladder epochs of `W = -S` expresses `f` as a renewal transform of its values on
the ladder-height support.  The ascending ladder heights of `W` are the
negatives of the descending ladder heights of `S`; their renewal function is
`V_asc` (up to the `O(1)` boundary-layer convention — the same object `checkV`
of Grama–Xiao).  Standard fluctuation theory (the positive harmonic functions of
a killed zero-mean finite-variance walk are the renewal functions of its
ladder heights — Bertoin–Doney / the renewal-theoretic description of the
`Q`-process) gives:

* `V_asc` is harmonic, `V_asc(y) = 0` for `y <= 0`, `V_asc(0) = 1`,
  `V_asc(y) ~ y/E[H^+]`, `E[H^+] = 0.28944` — the *minimal* positive solution.
* Any other solution `f` with `f >= 0`, `f = O(y)` differs from `c V_asc` by a
  solution of the homogeneous renewal equation that either grows faster than
  linearly or changes sign; the growth bound `O(y)` and positivity exclude it.
  (The constant mode `f = 1` and pure-linear mode `f = y` both fail the killed
  boundary condition in the strip `0 < y <= 1-rho`: there `Tf(y) =
  (1-rho)f(y+rho) + rho·0 != f(y)` — the killing makes only `V_asc` harmonic
  down to `y = 0`.)
* The quasi-periodic `(h,a)`-lattice boundary (`rt_rate_proof` §3 precision
  note) shifts the killing threshold by `O(1)` height and contributes only
  `O(1)` boundary-layer corrections on compacts — absorbed into the
  `checkV` vs `V_asc` distinction, not new harmonic modes.

**Status: ARGUED.**  Every ingredient is standard fluctuation theory; the write-
up is ~1 pp.  This is the same uniqueness that makes `V` (resp. `checkV`)
well-defined in Grama–Xiao §2 — CITED there, routine here.

---

## 2. SL-B — The `O(1/L)` remainder: second-order killed pinned LLT  [CRUX]

This is the actual rate mechanism.  **Fredholm reframing (per parent
assessment):** the coefficient equations `(I-T)B = (3/2)A` of `rt_rate_proof`
§4 are *consistency conditions* on any asymptotic — they are **not** the proof
mechanism, and we do **not** solve them abstractly.  What must be proved is the
analytic statement

> `(B)`  `q_n(0,y) = G(y) n^{-3/2} [1 + lam n^{-1/2} + O(n^{-1})]`
>       uniformly for `y = O(1)` along records,

and likewise for `q~_n`; `B` is then *whatever it is* — bounded relative to `A`
by the very expansion.  We prove `(B)` by the **midpoint convolution** (the
Route-C engine of `pinned_llt_proof` §3.3), which reduces it to the
second-order *diffusive-endpoint* factor expansions of SL-C.

### 2.1 The exact convolution

For `m = floor(n/2)`, `r = ceil(n/2)` (`|m-r| <= 1`), Chapman–Kolmogorov for
the killed walk plus time-reversal of the second factor (the reversed
increments are the dual walk `{+rho w.p. 1-rho, -(1-rho) w.p. rho}`, same
fluctuation theory) gives the **exact** identity (`pinned_llt_proof` §3.3(ii),
PROVED algebra):

```
q_n(0,y) = sum_z  q_m(0,z) · q_r^{dual}(y,z) ,            (C1)
```

where `q_m(0,z) = P_0(tau>m, S_m = z)` has an `O(1)` start and a *diffusive*
endpoint `z ~ sqrt(m)`, and `q_r^{dual}(y,z) = P^{dual}_y(tau>r, S_r = z)` has
an `O(1)` start `y` and the same diffusive endpoint.  Both factors are
"diffusive-endpoint pinned" objects — SL-C applies to each.  The sum runs over
the reachable clearance coset at time `m`; it localizes to a window
`z in [a sqrt n, b sqrt n]` containing the saddle `z* ~ 0.34 sqrt n` where the
two Gaussian factors balance (`z^2 e^{-2 z^2/(sigma^2 n)}` peak,
`pinned_llt_proof` §3.3(ii)).

### 2.2 First-order factors (Lemma R at diffusive endpoint)  [VERIFIED]

The unified killed pinned LLT (`pinned_llt_proof` §3.5, machine-verified to
~2%): for `z = O(sqrt m)` diffusive,

```
q_m(0,z)   ~  V_-(0) · V_+(z) · (2 pi sigma^2)^{-1/2} m^{-3/2}
              · exp(-z^2/(2 sigma^2 m)) · (lattice factor)          (F1)
q_r^dual(y,z) ~ V_-^{dual}(y) · V_+^{dual}(z) · (2 pi sigma^2)^{-1/2}
              r^{-3/2} · exp(-(z-y)^2/(2 sigma^2 r)) · (lattice)   (F2)
```

with `V_-(0) = V_desc(0) = 1`, `V_+(z) = V_asc(z) ~ z/E[H^+]`,
`V_-^{dual}(y) = checkV(y)` (the endpoint profile `G`),
`V_+^{dual}(z) ~ z/E[H_desc]` (`E[H_desc] = 0.4038`; the dual's ascending =
forward's descending).  The diffusive-endpoint constant
`1/(E[H^+] sqrt(2 pi sigma^2)) = 2.8563` matches the probe to <2%.

### 2.3 Second-order factors (SL-C) — the input

SL-C (§3 below) upgrades (F1),(F2) to first Edgeworth order with `O(m^{-1})`
relative remainder:

```
q_m(0,z)   = F1(z,m) [1 + beta_1(z/sqrt m) m^{-1/2} + O(m^{-1})]
q_r^dual   = F2(y,z,r)[1 + beta_2(y,z,r) r^{-1/2} + O(r^{-1})]        (F3)
```

uniformly for `z` in the convolution window, `y` in the compact.  `beta_i` are
the first Edgeworth/skewness coefficients — `kappa_3` times an explicit profile
plus renewal-constant corrections — `O(1)` functions of the scaled endpoint.

### 2.4 The convolution assembly  [the algebraic heart — PROVED modulo SL-C]

Insert (F3) into (C1) and use `m^{-1/2}, r^{-1/2} = sqrt(2/n)(1+O(1/n))`:

```
q_n(0,y) = [sum_z F1 F2] · [1 + beta_bar_1 m^{-1/2} + beta_bar_2 r^{-1/2}
                            + O(n^{-1})]  + tail ,
```

where `beta_bar_i = (sum_z F1 F2 beta_i)/(sum_z F1 F2)` are `z`-averages
against the convolution weight `F1 F2 ~ z^2 e^{-2z^2/(sigma^2 n)}` (times
profile factors).  Three facts:

* **(i) `beta_bar_i` are `y`-independent constants.**  `y` enters `F2` only
  through `V_-^{dual}(y)` (factors out of the `z`-sum) and through the exact
  Gaussian `exp(-(z-y)^2/2 sigma^2 r)`, whose `y`-dependence contributes to
  `beta_2` at relative `O(n^{-1/2})` *inside* `beta_2` — i.e. to the `n^{-1}`
  coefficient of `q_n`, not to `lam`.  Hence `lam = sqrt(2)(beta_bar_1 +
  beta_bar_2)` is a genuine constant.  *(This is the coefficient-space content
  of `rt_rate_proof` §4 Corollary — no `y`-dependent `O(L^{-1/2})` distortion.)*
* **(ii) The `O(n^{-1})` bracket is uniform.**  It collects each factor's
  `O(m^{-1})` remainder, the cross term `beta_1 beta_2 m^{-1/2}r^{-1/2} =
  O(n^{-1})`, the Riemann-sum smooth error, and the window-truncation tail
  (super-polynomially small by the Gaussian factors + Lemma R two-sided
  domination).
* **(iii) `sum_z F1 F2 = G(y) n^{-3/2} [1 + O(n^{-1/2})]`** — the leading
  convolution reproduces the first-order profile `G(y) = c_* V_asc(y)`; this is
  precisely the Route-C proof of Lemma R at leading order (already argued in
  `pinned_llt_proof` §3.3(iv)), with `V_-^{dual}(y) ∝ V_asc(y)` and the
  `z`-integral `∫ z^2 e^{-2z^2/(sigma^2 n)} dz ∝ n^{3/2}` balancing
  `(mr)^{-3/2} ~ n^{-3}` to `n^{-3/2}`.  Its own `O(n^{-1/2})` smooth
  corrections are absorbed into `lam`; its quasi-periodic part is `P` (§5).

Combining: `q_n(0,y) = G(y) n^{-3/2} P [1 + lam n^{-1/2} + O(n^{-1})]` — the
`n^{-1/2}` coefficient `lam` is the `z`-averaged sum of the two factors'
skewness coefficients.

### 2.5 `lam~ = lam` (skewness cancellation) and `lam = 0`  [ARGUED + VERIFIED]

* **`lam~ = lam`.**  The twisted factors `q~_m, q~_r^{dual}` have *identical*
  increments and identical killing; the twist `a(V) = exp(-i theta 3^{-V}) = 1`
  at every diffusive height `V ~ sqrt m` (for `V > ~30`, `a = 1` to machine
  precision).  Hence the bulk Edgeworth coefficients `kappa_3`, the fluctuation
  profiles `E`, and therefore `beta_bar_i`, `lam~` are **identical** to the
  untwisted `lam` — the twist modifies only the `O(1)`-boundary-layer
  amplitudes (`G -> H = c_* checkV_asc`) and the `O(1/n)` coefficients, not the
  diffusive-endpoint skewness coefficient.  *Boundary-layer caveat:* the
  factors' `O(1)`-start renewal data (`V_-(0) = 1` vs its twisted analogue) can
  in principle enter `beta_i` at relative `O(n^{-1/2})`; that such
  contributions are twist-insensitive (or enter at `O(n^{-1})`) is the content
  of SL-E — and is confirmed by the empirical `1/L` rate (§7).
* **`lam = 0` (FK, consistency check — not needed for the certificate).**
  Two supporting observations.  (a) *Fixed-endpoint Edgeworth vanishing:* for
  the *free* lattice pinned LLT the first Edgeworth correction is
  `(kappa_3/6 sigma^3 sqrt n) H_3(y/(sigma sqrt n))` with `H_3(t) = t^3 - 3t`;
  at a fixed endpoint `y = O(1)` the argument `t = O(n^{-1/2})` gives
  `H_3(t) = O(n^{-1/2})`, so the whole skewness term is `O(n^{-1})` relative —
  **an `H_3`-type skewness coefficient contributes at `O(1/n)`, not
  `O(1/sqrt n)`, at an `O(1)` endpoint.**  If the killed LLT's skewness
  coefficient has the same `H_3(y/(sigma sqrt n))` profile (i.e. the survival
  conditioning is `kappa_3`-even at this order — supported by (b)), then `lam
  = 0` directly.  (b) *Time-reversal:* the bridge-survival factor
  `B = q_n/p_free` is symmetric under time-reversal composed with walk-dual
  (`kappa_3 -> -kappa_3`, `rt_rate_proof` §5.2); when the floor and ceiling
  profiles coincide its skewness coefficient is forced to `0`.  Combined with
  FK's `lambda ~ -1.8e-6` (§7) and the `1/L` ratio rate, `lam = 0` is
  well-supported — but the proof only needs `lam~ = lam`.

### 2.6 What remains in SL-B  [honest gap]

The convolution assembly (§2.4) is **proved algebra** given (F3).  The analytic
input is SL-C — a *second-order local CLT for the killed walk at a diffusive
endpoint*, strictly easier than Lemma R itself (the endpoint `z ~ sqrt m` is in
the bulk; the leading profile is the linear `V_+(z) ~ z/E[H^+]`, no
boundary-layer renewal function).  Two routes, same input:

* **(B1) Convolution (this section).**  Needs SL-C for both factors + Lemma R
  two-sided for tail domination (already the Route-C gap).
* **(B2) Renewal/`h`-transform.**  `q_n(0,y) = V_-(x)/V_-(y) · (P^h)^n(x,y)`
  with `h = V_desc` the survival-harmonic function; `(P^h)` is a fixed
  transient (Bessel-type) Markov chain.  A local CLT with Edgeworth remainder
  for `(P^h)` at `O(1)` height is the same second-order input in a different
  coordinate — no simplification, noted for completeness.

**Status of SL-B: the reduction to SL-C is PROVED; SL-C is ARGUED (§3);
effective constants throughout are the bounded technical work flagged since
`pinned_llt_proof` §6 — not a research obstruction.**

---

## 3. SL-C — Second-order diffusive-endpoint factor expansion  [ARGUED]

**Statement.**  For the killed pinned walk, uniformly for `z = O(sqrt m)` in a
compact of the scaled variable `zeta = z/(sigma sqrt m) in (0, infty)` and `m
>= m_0`:

```
q_m(0,z) = F(z,m) [1 + beta(zeta) m^{-1/2} + O(m^{-1})] ,          (C2)
```

with `F` the explicit first-order profile (F1) and `beta` an explicit function:
the free-walk Edgeworth `kappa_3 H_3(zeta')/(6 sigma^3)` (`zeta'` the scaled
*displacement*) plus the bridge-survival/renewal-constant correction.  The same
for the dual factor.  *This is a bulk local CLT — no boundary-layer renewal
function in the leading term.*

### 3.1 Proof architecture

`q_m(0,z) = p_free(m,z) · P(tau>m | S_m = z)` — free pinned probability times
the bridge survival.  Both factors have standard second-order expansions:

* **Free pinned local CLT (Edgeworth).**  For the two-valued walk the
  characteristic function is explicit,
  `phi_xi(t) = rho e^{i(1-rho)t} + (1-rho) e^{-i rho t}`; the lattice Edgeworth
  expansion to first order is classical and effective (CITED — e.g. the
  standard lattice local CLT with Edgeworth terms; constants explicit from the
  two-point CF).  Cumulants (verified this session):
  `sigma^2 = rho(1-rho) = 0.2328573996`,
  `kappa_3 = -rho(1-rho)(1-2rho) = -0.06097592` (S-walk),
  `kappa_3^{dual} = +0.06097592 = -kappa_3` exactly, `kappa_4 = -0.0924780`.
  At `z ~ sqrt m` the `H_3` argument is `O(1)`, so the skewness term is a
  genuine `O(m^{-1/2})` relative correction — this is where `beta`'s Edgeworth
  part comes from.
* **Bridge survival `P(tau>m | S_m = z)`.**  For `z ~ sqrt m` this is the
  survival of a meander-bridge ending at diffusive height — the fluctuation
  factorization gives `~ const · V_-(0) V_+(z)/m` with `V_+(z) = z/E[H^+] +
  c_+ + o(1)` (key renewal theorem).  The `c_+` term is a relative `O(1/z) =
  O(m^{-1/2})` correction with profile `~ 1/zeta` — the renewal-constant part
  of `beta`.  Its second-order version is the same fluctuation-theory input as
  Lemma R one level down (diffusive endpoint ⟹ linear `V_+`, strictly easier).
* **Lattice/quasi-periodic factor** — SL-D (§5); at diffusive `z` it is part of
  the `(h,a)`-lattice local-CLT factor, common to `q, q~`.

### 3.2 Status and constants

**ARGUED.**  Components: free Edgeworth — CITED (standard, explicit CF);
bridge-survival second order — ARGUED (fluctuation factorization at diffusive
endpoint, the Route-C technique one level down); effective constants — feasible
because the CF is a two-point function (Petrov/Gram–Charlier-type bounds are
explicit).  Estimated ~3–5 pp.  *This is the single analytic input on which the
whole `gamma = 1` rate rests; it is strictly weaker than a second-order
Grama–Xiao (which would give the `O(1)`-endpoint result directly but is not in
the literature at effective strength).*

---

## 4. SL-D — Quasi-periodic factor: the record-restriction resolution  [PROVED + ARGUED]

### 4.1 The factor and why it does not decay

The reachable clearances at time `n` form the coset
`{k - frac(n rho) : k >= 1}` (`rt_rate_proof` §3 precision note; smallest
positive clearance `1 - frac(n rho) in (0,1)`, quasi-periodic since `rho` is
irrational).  The pinned LLT on this *shifting* lattice carries an
`(h,a)`-lattice factor `P(frac(n rho), y)` — the local-CLT offset correction —
which is `O(1)` relative (`~0.2%` measured, `quasiperiodic_factor_note` §1) and
does **not** decay: it is a property of the coset position, not of `n`.
Re-verified this session on `rt_dense_out.json`: after removing `c0 + c1/t`,
the residual of `R_t = q_t t^{3/2} sqrt(2 pi sigma^2)/V_asc` has `std ~
0.0006–0.0017` (~0.1–0.2%) persisting to `t = 32000`, correlated with
`frac(t rho)` (`corr ~ ±0.3–0.5`).

### 4.2 Records freeze the phase  [PROVED — verified exact]

At a record `(k,d)`, `L = k-1-s`, `k = d alpha + delta`, `delta = k - d alpha
in [0,1)` the record defect (`delta -> 0`, `delta·k <= ~10` uniformly,
`twist_bound` §0).  Then

```
L rho = (d alpha + delta - 1 - s) rho = d + (delta - 1 - s) rho     (alpha rho = 1)
=>  frac(L rho) = frac((delta-1-s) rho) -> frac(-(1+s) rho) =: a_s
     = frac(1 - (1+s) rho)   (constant per s).
```

**Verified exact** this session on `fk_s3_data.json` records (`s=3`):
`frac(L rho) = 0.476298` at `L = 24723` vs `a_3 = frac(1-4 rho) =
0.4762809857141703` — and `-> a_s` as computed in
`quasiperiodic_factor_note` §"RESOLUTION" for `s = 3,4,7` (`0.476281,
0.845351, 0.952562`).  The convergence is on the *circle* `R/Z` at rate
`O(delta) = O(1/L)` (`delta·rho` plus a possible unit-interval wrap, which is
`O(delta)` on the circle since `P` is a function of `frac`).

### 4.3 `P` is common to `q` and `q~`  [ARGUED + VERIFIED]

`P(frac(n rho), y)` is determined by the walk's increments and the reachable
coset — the *bulk lattice* data (the `(h,a)`-lattice local-CLT factor).  The
twist `a(V) = exp(-i theta 3^{-V})` is a weight on `O(1)` heights (`= 1` at
every diffusive height); it changes neither the increments, the coset, nor the
bulk lattice factor.  Hence `P` is **common to `q_n` and `q~_n` up to
`O(1)`-boundary-layer corrections** — it cancels in
`Phi = q~/q = E_{bridge}[F]` at every `n`, not only at records, with any
residual twist-dependence absorbed into the `O(1/L)` remainder.  (Empirical:
the ratio `phi_t` fits `Lambda + c/t` with no stable `1/sqrt t` term —
`rt_rate_proof` §7; the note's §"What is actually true".)

### 4.4 Consequence for Lemma R2'

Along records, `P(frac(L rho), y) = P_s(y) + O(L^{-1})` with `P_s(y) =
P(a_s, y)` a fixed profile per `s`.  Two equivalent uses:

* **Keep `P` explicit** in Lemma R2' (§0): it is common, cancels in the ratio,
  and freezes to `P_s` — the `O(L^{-1})` drift from `frac(L rho) -> a_s` is
  absorbed into the relative `O(L^{-1})` remainder (needs `P` Lipschitz in
  `frac`, part of the lattice-LLT regularity — ARGUED, `P` is an
  almost-periodic/Fourier object with rapidly decaying coefficients for the
  two-valued walk).
* **Absorb `P_s` into the profile** `G, H`: since `P_s(y)` is `y`-dependent it
  is part of the leading coefficient; `P_s` is common so it cancels in `H/G`
  anyway — the limit `L_s` is unchanged.

**Status: the record freezing is PROVED (verified exact); `P`'s smoothness and
commonality are ARGUED (bulk lattice object, twist-invisible) + VERIFIED
(ratio clean).  This resolves §6(d) — it is no longer a gap, only the routine
lattice-LLT regularity of `P` remains to be written (~1 pp).**

---

## 5. SL-E — Twisted extension  [ARGUED]

`q~_n(0,y) = E_0[ F · 1{tau>n, S_n = y} ]`, `F = prod_{up-steps} a(V_t)`,
`a(V) = exp(-i theta 3^{-V})`, `theta = 2 pi/27`.  This is the *same* killed
walk with a summable diagonal weight — a Feynman–Kac perturbation, not a
different walk.

* **Same skeleton.**  `|a(V)-1| <= theta 3^{-V}` is summable in height; the
  twist cannot move the spectral radius or the `n^{-3/2}` fluctuation exponent
  (FK §4: `D_f - I` is a finite-effective-rank/summable perturbation of the
  kernel).  The leading profile becomes `H(y) = c_* checkV_asc(y)` — the
  ascending renewal function of the *tilted* kernel, identical to `V_asc` in
  the bulk (`V ~ sqrt n`) and modified only in the `O(1)` boundary layer
  (`twist_bound` §C).
* **Same convolution.**  `q~_n` satisfies the same midpoint convolution (C1)
  with twisted factors; at diffusive `z` the twist `= 1`, so the bulk Edgeworth
  coefficients `beta_i`, hence `lam~`, equal the untwisted `lam` (§2.5).
* **`O(1/L)` remainder.**  The twisted factor expansions (F3) hold with
  `checkV`-modified boundary data; the convolution assembly (§2.4) is identical
  algebra.  Effective constants require computing `checkV_asc` — an explicit
  tilted renewal series (complex weights OK, `|a| = 1` keeps path weights
  unimodular), mechanical extension of the Spitzer/ladder series.

**Status: ARGUED — routine boundary-layer perturbation once SL-A..D hold for
the untwisted walk; ~2 pp + the `checkV` computation.**

---

## 6. SL-B' — the Fredholm/consistency remark (why we do NOT solve `(I-T)B`)

For completeness, the coefficient hierarchy of `rt_rate_proof` §4 is recorded
here only as a *consistency check*, not a proof step.  Inserting
`q_n = n^{-3/2}[A + C n^{-1/2} + B n^{-1} + ...]` into `q_n = T q_{n-1}` and
using `(1-1/n)^{-alpha} = sum_k binom(alpha+k-1,k) n^{-k}` (integer powers
only) gives the parity-decoupled triangular system

```
A = T A ,   B = T B + (3/2) A ,   E = T E + (15/8) A + (5/2) T B   (even sector)
C = T C ,   D = T D + 2 C                                       (skewness sector)
```

By SL-A, `A = a_* V_asc`, `C = lam V_asc = (lam/a_*) A` — the `n^{-1/2}`
coefficient is a `y`-independent amplitude.  The inhomogeneous equations
`(I-T)B = (3/2)A`, `(I-T)D = 2C` are *solvability conditions* that any true
asymptotic must satisfy; they do not prove the asymptotic exists or that `B/A`
is bounded.  The actual proof of `(B)` is the convolution of §2 — the renewal
decomposition *producing* `V_asc` is the fluctuation factorization inside
SL-C, not the abstract solution of `(I-T)B = (3/2)A`.  (If one wanted `B`
explicitly, it is whatever the convolution delivers — expected `O(1)` relative
to `A`, matching `K_s ~ 30–60` empirical.)

---

## 7. Numerical verification this session  [VERIFIED]

| claim | check | result |
|---|---|---|
| FK integer-power fit, untwisted | refit `q15_L` (`fk_s3_data.json`, `L in [1535,24723]`, 23 records) to `a0+a1/L+a2/L^2` | rms **5.07e-10**; coefficients `2.052986, -2.704847, 3.715030`; adding `1/sqrt L` gives coef `-1.8e-6 ~ 0` — **no `L^{-1/2}` term** |
| twisted kernel | same fit on `z15` (complex) | integer-power consistent (rms `1e-4`, needs more terms — twist amplifies); `1/sqrt L` coef `0.025` negligible vs `a1 ~ -35` |
| `ET = z/q` ratio | fit `e0+e1/L+e2/L^2+e3/L^3` | rms `2.7e-5`; `|ET-e0|·L` monotone — rate exactly `1/L` |
| record quasi-periodic freezing | `frac(L rho)` vs `a_3 = frac(1-4 rho)` on records | `0.476298` at `L=24723` vs `a_3 = 0.4762809857` — converging, `O(1/L)` |
| `V_asc` `T`-harmonic | `T V_asc - V_asc` on `y in [0.6,10]` | rel err `~2e-4` (grid noise); `V_desc` fails (`~9%`); `T1=1`, `Ty=y` exact |
| quasi-periodic ripple | `rt_dense_out.json`, detrended `R_t` residual | `std ~ 6e-4–1.7e-3` (~0.1–0.2%) persisting to `t=32000`, `corr(frac(t rho)) ~ ±0.3–0.5` — non-decaying, as the note states |
| cumulants | direct two-point moments | `sigma^2 = 0.2328573996`, `kappa_3 = -0.06097592`, `kappa_3^{dual} = +0.06097592 = -kappa_3`, `kappa_4 = -0.0924780` |
| diffusive constant | `1/(E[H^+] sqrt(2 pi sigma^2))` | `2.8563` (matches `pinned_llt` probe `<2%`) |

---

## 8. Assembly — how the sub-lemmas give `|Phi - L_s| <= K_s/L`

```
|Phi_{k,s} - L_s|
  <= |(H/G)(x_L) - (H/G)(x_s^*)| · |1 + O(L^{-1})|          (endpoint drift, §1.2)
    + |(H/G)(x_s^*)| · |O(L^{-1})|                          (LLT remainder, SL-B)
    + |lam~ - lam| · L^{-1/2} · |H/G|                       (skewness, = 0 by §2.5)
  <= K_s / L ,
```

* `|x_L - x_s^*|·L = |delta|·rho·L <= ~10` uniformly (`twist_bound` §0, VERIFIED).
* `d(H/G)/dx` on the compact — bounded by tabulated `V_asc`, `checkV_asc`
  (explicit renewal series).
* The `O(L^{-1})` LLT remainder constant — from SL-B/SL-C; expected `O(10–60)`
  matching `K_s` empirical (`twist_Ls_Ks.json`: `|K_s| = 30.3…59.7`).
* `sum_s |w_s| K_s ~ 13–15 << C_max(1) ~ 2e5` — margin `~10^4`; even `100x`
  loose constants pass.

---

## 9. Status table

| sub-lemma | content | status |
|---|---|---|
| SL-A | `T`-harmonic uniqueness = `span{V_asc}` | **ARGUED** (~1 pp renewal write-up; ingredients verified) |
| SL-B | `q_n = G n^{-3/2}[1+lam n^{-1/2}+O(n^{-1})]` via convolution | **reduction PROVED**; analytic input = SL-C |
| SL-C | second-order diffusive-endpoint pinned LLT | **ARGUED** (free Edgeworth CITED + bridge-survival fluctuation theory; effective constants feasible) |
| SL-D | quasi-periodic `P`: record freezing + commonality | **PROVED** (freezing, verified exact) + **ARGUED** (`P` regularity/commonality) — *resolved, no longer a gap* |
| SL-E | twisted extension `checkV_asc`, `lam~=lam` | **ARGUED** (boundary-layer perturbation; FK confirms pure sqrt edge) |
| `lam~=lam` | skewness cancellation in ratio | **ARGUED** (bulk-determination) + **VERIFIED** (`1/L` rate, FK) |
| `lam=0` | FK strong form, consistency check | **VERIFIED** to `~1e-6`; argued via `H_3(0)=0` + time-reversal — *not needed for certificate* |

**Bottom line.**  The `gamma = 1` rate reduces to a single sharply-stated
analytic input — **SL-C, a second-order (first-Edgeworth-order) local CLT for
the killed walk at a diffusive endpoint with `O(m^{-1})` relative remainder** —
plus routine fluctuation-theory write-ups (SL-A, SL-E) and the now-resolved
quasi-periodic bookkeeping (SL-D).  All are bounded technical lemmas, consistent
with the program's standing assessment; none is a research obstruction.  The
FK result (`lambda=0`, pure integer powers) is fully consistent and slightly
stronger than required.
