# Second-order pinned LLT & the `gamma = 1` rate — proof document

**Status: PROOF SKELETON with the reduction fully rigorous and the analytic
content isolated into three named sub-lemmas.**  This is the RATE deliverable
(`routeA_assembly_spec.md` §4, `aa6be431`).  Target:

    |Phi_{k,s} - L_s|  <=  K_s / L ,   L = k-1-s ,

equivalently `|A(k) - A_inf| <= C/k`, `gamma = 1`, `C ~ O(10)` empirical vs
`C_max(1) ~ 2e5` (margin ~10^4).  All constants below are explicit or
explicitly tabulated; correctness (not sharpness) is what the certificate
needs.

Companion files: `archive/scratch/pinned_llt_proof.md` (Lemma R two-sided, exact
identity `(**)`), `archive/scratch/twist_bound_memo.md` (reduction `Phi = D/C`,
`L_s = H^{(0)}/G^{(0)}`), `archive/scratch/renewal_recursion_memo.md` (the exact
recursion used in §3), `certificate/routeA_assembly_spec.md` (certificate spec),
probes `archive/scratch/rt_rate_probe2.py`, `archive/scratch/rt_profile_probe.py`,
`archive/scratch/rt_dense_out.json`, `archive/scratch/rt_profile_out.npy`.

**Updates since first draft (incorporated below):**
* `archive/scratch/fk_rate_memo.md` — the pinned kernel `q15_L = q_L L^{3/2}` fits
  `a0+a1/L+a2/L^2` with rms **5e-10** on records: **no `L^{-1/2}` term**
  (`lam = 0`, pure square-root edge, integer powers only), same for the
  twisted kernel.  Lemma R2 simplifies — the skewness cancellation is *not*
  needed for `gamma=1`; the real content is the `O(1/L)` relative remainder.
* `archive/scratch/quasiperiodic_factor_note.md` — `q_n` carries a non-decaying
  `O(1)` quasi-periodic factor `P(frac(n rho)) ~ 0.2%`, so a pointwise power
  series for `q_n` is false; **but** at records `frac(L rho) -> a_s =
  frac(1-(1+s)rho)` (verified exact), `P` freezes to a per-`s` constant
  common to `q, q~` and cancels in `Phi`.  Lemma R2 is stated **along the
  record subsequence** (§2, §6(d)).
* **`certificate/rt_sublemmas.md`** — the §6 sub-lemmas written out in full:
  SL-A harmonic uniqueness, SL-B the `O(1/L)` remainder via midpoint
  convolution (the crux), SL-C second-order diffusive-endpoint factor
  expansion, SL-D quasi-periodic record resolution, SL-E twisted extension.

---

## 0. Logical skeleton

```
|Phi_{k,s} - L_s| <= K_s/L
   <--(exact, twist_bound §B)-->  Phi = q~_L(0,x_L)/q_L(0,x_L),  x_L = x_s^*+O(1/L)
   <--(Lemma R2', rt_sublemmas)-- >  q_L  = G(y) L^{-3/2} P(frac(L rho),y)
                                     [1 + lam L^{-1/2} + O(L^{-1})]
                                  q~_L = H(y) L^{-3/2} P(frac(L rho),y)
                                     [1 + lam~ L^{-1/2} + O(L^{-1})]
                                  ALONG RECORDS; P common to q,q~ -> cancels
   <--(skewness cancellation, §5)->  lam~ = lam (bulk-determined); FK shows
                                     lam = 0 empirically (pure integer powers)
   <--(endpoint drift, twist_bound)-> (H/G)(x_L) = L_s + O(1/L)
```

**Lemma R2** is the whole analytic content.  Everything else is exact algebra
or already argued in `twist_bound_memo.md` §B.  The proof of Lemma R2 splits
into the *existence* of the second-order expansion — now isolated into the
five sub-lemmas SL-A..E written out in **`certificate/rt_sublemmas.md`** — and the
*skewness cancellation* (§5), which is a consistency check rather than a
necessity since FK shows `lam = 0` (`rt_rate_proof` §7).

---

## 1. Exact reductions  [PROVED — cited]

### 1.1 The count identity  [VERIFIED to 1e-16]

`C(L,w0) = ballotPosWeight(L,w0)` and, with `x_c = w0 - L*rho` the endpoint
clearance,

    C(L,w0)  =  mu^L * u_c^{-x_c} * q_L(0, x_c)          (exact, pinned_llt (**))

where `q_L(0,y) = P_0(S_1,...,S_L > 0, S_L = y)` is the killed pinned
probability of the centered `(h,a)`-lattice walk
`S_t = j_t - t*rho`, increments `{+(1-rho) w.p. rho, -rho w.p. 1-rho}`,
`rho = log_3 2`, `sigma^2 = rho(1-rho) = 0.2328573996`, `mu = 2^{H_2(rho)}`,
`u_c = rho/(1-rho)`.  The twisted count satisfies the parallel identity with
`q~_L(0,y) = E_rho[F * 1{tau>L, S_L=y}]`, `F = exp(-i theta B_L)`,
`theta = 2pi/27`.  The common factor `mu^L u_c^{-x_c}` cancels exactly:

    Phi_{k,s} = D(L,w0)/C(L,w0) = q~_L(0,x_L) / q_L(0,x_L) ,   x_L = w0 - L*rho .   (R1)

### 1.2 Endpoint clearance  [VERIFIED]

`x_L = x_s^* - delta*rho`, `x_s^* = rho(s+1)-2`, record defect `delta = k-d*alpha
in [0,1)`, `delta*L = O(1)` (`twist_bound` §A, machine-checked `k<=301994`).
So `x_L -> x_s^*` at rate `O(1/L)`, and the renewal functions `V_asc`,
`V_desc`, `checkV` are Lipschitz on compacts ⇒ the leading-coefficient ratio
`(H/G)(x_L) = L_s + O(1/L)` (`twist_bound` (B4), ARGUED — routine).

### 1.3 What must be proved

By (R1) and the expansion of §2,

    Phi = [H(x_L)/G(x_L)] * [1 + O(L^{-1})] = L_s + O(1/L) ,

*provided* Lemma R2 holds for **both** `q_L` and `q~_L`.  The twisted
extension is a boundary-layer perturbation (`a(V) = e^{-i theta 3^{-V}} = 1`
for `V >~ 30`, `twist_bound` §C) — routine once the untwisted lemma is in
hand, but it must be stated because the `O(L^{-1/2})` coefficient's
*cancellation* is what produces `gamma = 1` rather than `gamma = 1/2`.

---

## 2. The second-order expansion — statement of Lemma R2

> **Lemma R2 (second-order killed pinned LLT, `O(1)` endpoint).**
> *There are explicit `c_* > 0`, renewal profiles `G(y) = c_* V_asc(y)`
> (untwisted) and `H(y) = c_* checkV_asc(y)` (twist-modified ascending
> renewal function), a quasi-periodic lattice factor `P(frac(n rho), y)`,
> and a constant `Y`, such that **along the record subsequence**
> (`frac(L rho) -> a_s`, §6(d) of `rt_sublemmas.md`), uniformly for
> `y in (Z - n*rho) cap [y_-, Y]`, `n >= n_0`:*
>
>    q_n(0,y)  =  G(y) n^{-3/2} P [ 1 + lam n^{-1/2} + b(y)/G(y) n^{-1}
>                                 + O(n^{-3/2}) ] ,
>    q~_n(0,y) =  H(y) n^{-3/2} P [ 1 + lam~ n^{-1/2} + b~(y)/H(y) n^{-1}
>                                 + O(n^{-3/2}) ] ,
>
> *where `lam, lam~` are `y`-independent constants and `b, b~` are the
> `O(1/n)` coefficient functions, and `P` is **common to `q` and `q~`**
> (bulk lattice artifact, twist-invisible — `rt_sublemmas` §5).  Along
> records `P -> P_s(y)` (per-`s` constant) and its `O(1/L)` drift is
> absorbed into the remainder.  The decisive points: the `n^{-1/2}`
> coefficient is **at most a constant amplitude** (`lam, lam~ in R`, not
> functions of `y`), `lam~ = lam`, and — per FK (`fk_rate_memo` §2,
> re-verified §7) — `lam = 0` empirically (pure integer powers).*

`G(y) = c_* V_asc(y)` with `c_* = (2 pi sigma^2)^{-1/2} * c_lat`,
`c_lat ~ 1.0027` the lattice/span correction (`pinned_llt` §2, empirical
`M~_L -> 0.828`).  `checkV_asc` is the ascending renewal function of the
*tilted* walk — identical to `V_asc` in the bulk and modified only in the
`O(1)`-height boundary layer by the twist (`twist_bound` §C).

**Corollary (the rate).**  The quasi-periodic factor `P` is common to `q` and
`q~` (bulk lattice, twist-invisible) and cancels in the ratio `Phi = q~/q`
(`rt_sublemmas` §5.3; any `O(1)`-boundary-layer residual is `O(1/L)`, absorbed
in the remainder).  Inserting the expansions into (R1),

    Phi = (H/G)(x_L) * [1 + (lam~ - lam) L^{-1/2}
                        + (b~/H - b/G + lam^2 - lam~ lam ... ) L^{-1}
                        + O(L^{-3/2})] .

Since `lam~ = lam` (§5) the `L^{-1/2}` term vanishes **identically** (and FK
shows `lam = lam~ = 0` anyway — pure integer powers, §7), and
`(H/G)(x_L) = L_s + O(1/L)` (§1.2) gives

    |Phi_{k,s} - L_s| <= K_s / L ,   K_s = |d(H/G)/dx|*O(1) + |b~/H - b/G|
                                      + O(1)  — explicit once §6 is done.   (R2)

So **Lemma R2' + `lam~ = lam` ⟹ `gamma = 1`.**  Even if `lam != 0`, the ratio
is clean; `lam = 0` is *not* required for the certificate (FK confirms it
empirically to `~1e-6`, §7 — a consistency check, not a hypothesis).

---

## 3. The exact clearance recursion  [PROVED — algebra]

This is the structural engine.  Write the killed pinned probability in
*clearance* coordinates `y = J - n*rho + x` (`J = j_n` the up-count, `x` the
start clearance).  The DP transition
`q_n(J) = (1-rho) q_{n-1}(J) + rho q_{n-1}(J-1)` (stay / up) becomes, after
pulling back one step (`stay` raises clearance by `rho`, `up` lowers it by
`1-rho`), the **exact** recursion

    q_n(y) = (1-rho) q_{n-1}(y+rho) + rho q_{n-1}(y+rho-1)
           =:  (T q_{n-1})(y) ,        y > 0 ,                    (R)

with `q_n(y) = 0` below the killing threshold.  *Precision note:* the
reachable clearances at time `n` form the quasi-periodic coset
`{k - frac(n rho) : k = 1,2,...}` (the smallest positive clearance is
`1 - frac(n rho) in (0,1)`, quasi-periodic since `rho` is irrational); the
recursion holds on this coset and the "`y <= 0` killed" boundary is really
this `O(1)` quasi-periodic threshold.  On any fixed compact `[y_-,Y]` with
`y_- > 0` the boundary detail is an `O(1)` height shift — absorbed into the
sub-lemma (d) quasi-periodicity bookkeeping, not into the leading analysis.

`T` is a positive shift operator on the clearance line: it samples `f` at
`y+rho` and `y+rho-1 = y-(1-rho)` and averages with weights `1-rho, rho`.
Properties (verified numerically this session, `rt_rate_proof` checks):

* `T 1 = 1`, `T y = y` — constants and linear functions are `T`-harmonic.
* `T V_asc = V_asc` to `~1e-5` (grid noise) for `y >= 0.5` — the ascending
  renewal function is `T`-harmonic.  This is the fluctuation-theoretic
  content: `V_asc` is the renewal function of ascending ladder heights, and
  (R) is its last-step decomposition.
* `T` is sub-Markovian only in the strip `y <= 1-rho` (where the down-lobe
  `y+rho-1 <= 0` is killed); in the bulk `T1 = 1`.  Hence `T^n` decays like a
  *critical* killed semigroup — the `n^{-3/2}` pinned exponent.

So `q_n = T^n q_0` is an honest Markov-operator iteration; the asymptotics
of `T^n` are a renewal/quasi-compact spectral problem.

---

## 4. Coefficient equations — where the `n^{-1/2}` term comes from

> **Fredholm caveat (per parent assessment).**  The coefficient equations
> below are *consistency conditions* on any asymptotic — they are **not** the
> proof mechanism, and we do **not** solve `(I-T)B = (3/2)A` abstractly.  The
> actual proof of the `O(1/L)` remainder is the midpoint-convolution
> reduction of `rt_sublemmas` §2 (analytic input SL-C); `B` is then whatever
> the convolution delivers.  This section is retained as the coefficient-space
> bookkeeping that identifies *why* the rate is exactly `1/L` and why the
> `n^{-1/2}` coefficient is a `y`-independent amplitude.

Insert the asymptotic series (clearance `y = O(1)`, the certificate regime),
writing the coefficients at **absolute** powers of `n`:

    q_n(y) = A(y) n^{-3/2} + C(y) n^{-2} + B(y) n^{-5/2}
           + D(y) n^{-3} + E(y) n^{-7/2} + ... .

The decisive algebraic fact: `(n-1)^{-alpha} = n^{-alpha}(1-1/n)^{-alpha}`
and `(1-x)^{-alpha} = sum_k binom(alpha+k-1,k) x^k` contains **only integer
powers of `1/n`**.  Consequently each coefficient `c_j(y')` in `q_{n-1}`,
when expanded about `n`, lands on a *fixed parity class* of powers of
`n^{-1/2}`.  Collecting coefficients of `q_n = T q_{n-1}` at each power of
`n^{-1/2}` gives a **triangular, parity-decoupled** system.  Writing the
series in *relative* powers `q_n = n^{-3/2}[A + C n^{-1/2} + B n^{-1} +
D n^{-3/2} + E n^{-2} + ...]`, the equations are:

**Even sector** (relative orders `0,-1,-2,...` — absolute `n^{-3/2},n^{-5/2},
...`; the "Gaussian/renewal" corrections):

    A = T A                                   (H0)  leading, T-harmonic
    B = T B + (3/2) A                         (H1)  <- (1-1/n)^{-3/2} first corr.
    E = T E + (15/8) A + (5/2) T B            (H2)  <- second corr. + B feedback

**Skewness sector** (relative orders `-1/2,-3/2,-5/2,...` — absolute `n^{-2},
n^{-3},...`; the "Edgeworth" corrections):

    C = T C                                   (S0)  <- (n-1)^{-2} leading
    D = T D + 2 C                             (S1)  <- (n-1)^{-2} second corr.
    ...                                       (S_k) driven by lower C,D,...

*Derivation of the drivers.*  `(1-1/n)^{-3/2} = 1 + (3/2)n^{-1} +
(15/8)n^{-2} + ...` and `(n-1)^{-2} = n^{-2}(1 + 2n^{-1} + 3n^{-2} + ...)`.
The `(3/2)` in (H1) is `(1-1/n)^{-3/2}`'s first correction applied to `A`;
`(15/8)A + (5/2)TB` in (H2) collects `A`'s second correction and `B`'s own
`(1-1/n)^{-5/2}` first correction (`5/2`).  In the skewness sector, `C`
enters via `(n-1)^{-2} = n^{-2}(1 + 2n^{-1} + ...)`, so `D`'s driver is `2C`.
*(An earlier draft mis-assigned `(15/8)A` to the `D` equation; the parity
decoupling above is the correct bookkeeping — verified by expanding
`(n-1)^{-alpha}` to the needed order.)*

**Lemma H (harmonic uniqueness — the one fluctuation input).**  *The
`T`-harmonic functions on `(0,infty)` that vanish on `(-infty,0]` and have
at most linear growth form a one-dimensional space `= span{V_asc}`.*

*Argument (renewal theory):* `T f = f` is, on the clearance orbit, the
renewal equation for the ascending ladder-height renewal function; the
killed boundary condition `f = 0` on `y <= 0` plus positivity and `O(y)`
growth select the minimal nonnegative solution, unique up to scale by the
standard renewal theorem (the constant mode `f=1` and the pure-linear mode
`f=y` both fail the boundary condition `f(y<=0)=0` — `y` is negative there,
`1` is nonzero — while `V_asc` vanishes for `y<0`, `V_asc(0)=1`, and grows
linearly).  The quasi-periodic `(h,a)`-lattice corrections are absorbed into
the `O(1)`-height boundary layer and do not generate new harmonic modes on
compacts.  **Status: ARGUED — a clean renewal-uniqueness write-up (~1 pp);
the ingredients (`V_asc` harmonic, boundary conditions) are verified.**

**Corollary (skewness = constant amplitude).**  By Lemma H, `A = a_* V_asc`
and `C = lam * V_asc = (lam/a_*) A`.  Hence the `n^{-1/2}` *relative*
coefficient is a **constant `lam` independent of `y`**:

    q_n(y) = A(y) n^{-3/2} [ 1 + lam n^{-1/2} + (B(y)/A(y)) n^{-1} + ... ] .

There is **no `y`-dependent `O(L^{-1/2})` distortion** — the first
correction is a pure amplitude.  This is the coefficient-space form of the
skewness cancellation: whatever the `O(L^{-1/2})` Edgeworth term is, it
cannot bend the profile `A(y)`; it can only rescale the overall amplitude by
`1 + lam n^{-1/2}`.

---

## 5. The skewness cancellation in the ratio `D/C`  [the new point]

The certificate needs `|Phi - L_s| = O(1/L)`, i.e. the `L^{-1/2}` terms of
numerator and denominator must match.  Two equivalent ways to see it; both
are recorded because they rest on different inputs.

### 5.1 Bulk-cumulant argument (primary)

The `n^{-1/2}` relative coefficient `lam` is the **first Edgeworth
(skewness) correction** of the killed pinned LLT.  The cleanest way to see
its cancellation is that this coefficient is **odd under time-reversal**.

In the convolution picture (`pinned_llt` §3.3(ii))

    q_L(0,y) = sum_z q_m(0,z) q_r^{dual}(y,z) ,   m = floor(L/2), r = ceil(L/2) ,

each factor has a *diffusive* endpoint `z ~ sqrt(L/2)` where a second-order
local CLT applies.  Its `O(m^{-1/2})` relative coefficient has the form

    kappa_3 * E( zeta ; walk ) ,   zeta = z/(sigma sqrt m) ,

where `kappa_3 = rho(1-rho)(1-2rho)` is the third cumulant and `E` is a
profile built from `sigma^2`, the renewal functions, and the lattice span —
*all* `kappa_3`-even quantities.  (The free pinned part contributes the
standard `kappa_3 H_3(zeta)/(6 sigma^3)`; the survival-conditioning part
contributes a `kappa_3`-proportional correction of the same parity — the
point is that **every** `O(m^{-1/2})` term is proportional to `kappa_3`,
because `kappa_3` is the only cumulant odd under `X -> -X` at this order.)

The **dual** walk (time-reversed increments `{+rho w.p. 1-rho,
-(1-rho) w.p. rho}`) has `kappa_3^* = -kappa_3` — exact antisymmetry — while
`sigma^2`, the span, and the renewal profile `E` are unchanged (the dual
shares the same fluctuation theory).  Hence the dual factor's coefficient is
`-kappa_3 * E`.  For `m ~ r` and `z` in the convolution window the profiles
`E` coincide to `o(1)`.  The product's `O(L^{-1/2})` coefficient is therefore

    kappa_3 E (1/sqrt m - 1/sqrt r)  =  O(L^{-3/2})   (since |m-r| <= 1) ,

**the skewness terms cancel identically** and what survives is `O(1/L)`.
Hence `lam = 0` at the order that matters; more invariantly, the
`n^{-1/2}` coefficient is a **bulk-determined constant** — it depends only
on the walk's cumulants and fluctuation profile, *not* on the `O(1)`-height
boundary weights.

For the **twisted** walk the increments are unchanged (the twist
`a(V) = e^{-i theta 3^{-V}}` is a *weight* on `O(1)` heights, `= 1 + O(3^{-30})`
at every diffusive height `V ~ sqrt L`), so `kappa_3`, the profile `E`, and
hence `lam~` are **identical** to the untwisted `lam`.  Therefore

    lam~ = lam   (bulk-determined; twist only touches the boundary layer).   (SC)

and the `L^{-1/2}` term cancels in `Phi = q~/q` *exactly*, whether or not
`lam = 0`.  **Status: the mechanism is proved modulo the second-order
diffusive-endpoint factor expansions (SL-C, `rt_sublemmas` §3); the
`kappa_3` antisymmetry and twist-insensitivity of the bulk coefficient are
exact — and FK confirms `lam = 0` outright (§7).**

### 5.2 Time-reversal / bridge-survival argument (secondary, for `lam = 0`)

`B(L,y) = q_L(0,y)/p_free(L,y) = P(tau>L | S_L = y)` is the bridge survival.
The bridge is time-reversal symmetric: reversing gives the *dual* walk
(`kappa_3 -> -kappa_3`) conditioned to stay below the ceiling `y` (the
floor/ceiling duality of `cocycle_route` ID-6).  If the `O(L^{-1/2})`
Edgeworth coefficient of `B` were `kappa_3 * P_f(y,L)` in the forward
description it must equal `-kappa_3 * P_d(y,L)` in the reversed one; when the
floor and ceiling profiles coincide (`P_f = P_d`, the expected symmetry) the
coefficient is forced to `0`, i.e. `lam_B = 0`, hence `lam = 0` for `q_L`.
This is consistent with — and would explain — the *empirical* exactness of
`U = C/binom * L = U_s + a_s/L` with **no** `1/sqrt L` term (§7).  The
profile-coincidence `P_f = P_d` is the technical point; **not needed for the
certificate** (only `lam~ = lam` is), recorded for completeness.

### 5.3 Why `gamma = 1`, not `gamma = 1/2`

If one only had the *two-sided* Lemma R (`q_L in [m_-,m_+] V_asc L^{-3/2}`),
`|Phi - L_s| = O(1)` — no rate (`gamma = 0`).  The second-order expansion
gives `O(L^{-1/2})` *unless* the skewness cancels; the cancellation
(`lam~ = lam`, §5.1) promotes it to `O(L^{-1})`, i.e. `gamma = 1`.  If the
cancellation somehow failed (`lam~ != lam`), the bound would degrade to
`O(L^{-1/2})`, `gamma = 1/2` — still inside the certificate window
(`C_max(0.5) ~ 30` vs `C_emp ~ 13`, tight; `gamma >= 0.55` comfortable).

---

## 6. The remaining analytic sub-lemmas — written out in `rt_sublemmas.md`

Lemma R2 is *proved* once the following are discharged.  They are now written
out in full in **`certificate/rt_sublemmas.md`** (SL-A..E), which also incorporates
the FK (`fk_rate_memo.md`) and quasi-periodic (`quasiperiodic_factor_note.md`)
updates.  Summary of status:

* **(a) Harmonic uniqueness (Lemma H, §4 / SL-A).**  One-dimensionality of the
  `T`-harmonic space on `(0,infty)` with killed boundary + linear growth.
  Renewal-theory argument written in `rt_sublemmas` §1 (~1 pp); ingredients
  (`V_asc` harmonic, boundary conditions) verified numerically.  **ARGUED.**

* **(b) The `O(1/n)` coefficient / `O(1/L)` relative remainder — THE CRUX
  (SL-B).**  *Reframed per parent assessment:* the coefficient equations
  `(I-T)B=(3/2)A` (§4 (H1)) are **consistency conditions**, not the proof
  mechanism — we do not solve them abstractly.  What is proved in
  `rt_sublemmas` §2 is the reduction of
  `q_n(0,y) = G(y)n^{-3/2}[1 + lam n^{-1/2} + O(n^{-1})]` to the
  second-order **diffusive-endpoint** factor expansions via the exact midpoint
  convolution `(C1)`; the `O(n^{-1})` remainder then follows by algebra.  The
  analytic input is SL-C.  **Reduction PROVED; analytic input ARGUED.**

* **(c) Second-order diffusive-endpoint factor expansions (SL-C).**  For the
  convolution `(C1)`, each factor `q_m(0,z)`, `z ~ sqrt m`, needs
      `q_m(0,z) = [leading] * [1 + beta(zeta) m^{-1/2} + O(m^{-1})]`
  with the skewness coefficient `beta` identified — this fixes `lam` and makes
  the `O(n^{-1})` remainder rigorous.  A **bulk** local CLT for the killed walk
  at a diffusive endpoint — strictly easier than the `O(1)`-endpoint Lemma R
  (no boundary-layer renewal function in the leading term; `V_+(z) ~ z/E[H+]`
  is linear there).  Decomposed in `rt_sublemmas` §3 into the free lattice
  Edgeworth (explicit two-point CF — CITED) times the bridge-survival
  fluctuation factor (ARGUED).  ~3-5 pp.  *This is now the single analytic
  input on which `gamma = 1` rests.*

* **(d) Quasi-periodic-series justification — RESOLVED (SL-D).**  The
  earlier draft's claim that quasi-periodic corrections are "absorbed or `o`"
  was **incorrect** — they are `O(1)`, non-decaying (`quasiperiodic_factor_note`
  §1, re-verified §7).  The resolution: at **record** lengths
  `frac(L rho) -> a_s = frac(1-(1+s)rho)` (verified exact), so the factor
  `P(frac(L rho),y)` freezes to a per-`s` constant `P_s(y)`, **identical for
  `q` and `q~`** (bulk lattice, twist-invisible) and hence cancelling *exactly*
  in `Phi = q~/q` at every `L`.  Lemma R2 is stated along records with `P`
  explicit (§2); `rt_sublemmas` §4 gives the proof (`P` Lipschitz in `frac` ⇒
  `O(1/L)` drift absorbed).  **PROVED (freezing) + ARGUED (`P` regularity).**

* **(e) Twisted extension (SL-E).**  `q~_n` satisfies the same convolution
  with `O(1)`-height weights `a(V) = 1` at diffusive heights; the leading
  coefficient becomes `checkV_asc`, `lam~ = lam` (§5.1/§2.5 of
  `rt_sublemmas` — the skewness coefficient is bulk-determined).  Boundary-
  layer perturbation theory — routine once (a)-(d) hold for the untwisted
  walk.  ~2 pp + the `checkV` series computation.

---

## 7. Numerical evidence  [VERIFIED this session]

New probes `rt_rate_probe2.py` (dense per-`t` sampling, `L <= 32000`, twist
included) and `rt_profile_probe.py` (full clearance profile, `rt_profile_out.npy`,
2556 rows) plus the earlier `rt_dp_out.json` (`t <= 31000`).

* **Pinned LLT shape.**  `R_t = q_t t^{3/2} sqrt(2 pi sigma^2)/V_asc(yhat)`
  `-> ~1.0027` (`= c_lat`, the lattice correction on top of `(2 pi sigma^2)^{-1/2}`),
  flat to `~1e-4` after quasi-period averaging — confirms `G(y) = c_* V_asc(y)`.

* **No clean `1/sqrt t` term resolved — consistent with `lam = 0`.**  Profile-
  averaged `M_t` fits: pure `t^{-1}` gives `rms ~ 1.1e-4`; adding `t^{-1/2}`
  improves to `~8e-5` with coefficient `ch ~ -0.3..-0.6` that is
  **range-dependent and drifts with the Fourier cutoff `K`** (`-0.50 -> -0.25`
  as `K: 8 -> 48`).  This is the signature of a *quasi-periodic artifact*
  (the `(h,a)`-lattice modulation `g(frac(t rho))` has rich Fourier content),
  **not** a genuine power law.  Nonparametric backfitting `M_t = power + g(frac(t rho))`
  leaves `ch ~ -0.47` but only `~15%` rms gain.  **Verdict: numerics are
  consistent with `lam = 0` but cannot exclude a small constant `lam`; this
  does not affect the certificate, which needs only `lam~ = lam` (§5).**

* **The ratio `Phi = qt/q` — the actual certificate quantity — is clean.**
  `Phi_t -> Lambda(yhat)` fits `Lambda + c/t` with `rms ~ 1e-3` and **no
  stable `1/sqrt t` coefficient** (the `c_{1/2}` estimates flip sign and
  change magnitude between `t>=6000` and `t>=15000` subsets — pure noise).
  Combined with `twist_Ls_Ks.json` (`Phi = L_s + K_s/L`, `|Phi-L_s|*L`
  bounded `~30-60`, stable/decreasing on deep records), this is direct
  evidence that **`lam~ = lam` and the `O(L^{-1})` rate holds in the ratio** —
  `gamma = 1` is real.

* **`V_asc` is `T`-harmonic** to `~1e-5` (grid noise) on `y >= 0.5`;
  `f(y)=y`, `f(y)=1` harmonic exactly (`~1e-16`) — confirms §3-4 structure.

* **`U = C/binom * L = U_s + a_s/L` essentially exact** (`measure_U_records.py`,
  `main_agent_verifications` §64-75) — the untwisted diagnostic shows `gamma=1`
  and suggests `lam = 0` for `q_L`.

* **FK pinned-kernel fit (`fk_s3_data.json`, re-verified this session).**
  `q15_L = q_L L^{3/2}` on the 23 records `L in [1535,24723]` fits
  `a0+a1/L+a2/L^2` with **rms 5.07e-10** (`2.052986 - 2.704847/L +
  3.715030/L^2`); adding a `1/sqrt L` term gives coefficient `-1.8e-6 ~ 0`.
  **No `L^{-1/2}` term — `lam = 0`, pure integer powers**, same for the
  twisted kernel (`z15`, `1/sqrt L` coef `0.025` negligible).  `ET = z/q`
  fits `e0+e1/L+e2/L^2+e3/L^3` (rms `2.7e-5`), `|ET-e0|·L` monotone — the
  ratio rate is exactly `1/L`.  This is the strongest evidence that
  `gamma = 1` and that `lam = 0` (§5.2 mechanism).

* **Record quasi-periodic freezing (re-verified).**  `frac(L rho) ->
  a_3 = frac(1-4 rho) = 0.4762809857`; at `L = 24723`, `frac = 0.476298`
  (`O(1/L)` convergence on the circle).  Confirms §6(d)/SL-D: the
  quasi-periodic factor `P` freezes to a per-`s` constant at records.

---

## 8. Assembly — what `K_s` looks like

Once §6(a)-(e) are written, `K_s` is assembled from four explicit pieces
(`twist_bound` §B, (B4) and §D):

    |Phi_{k,s} - L_s|  <=  [ |d(H/G)/dx| * |x_L - x_s^*| * L
                          + |b~/H - b/G|          (lam-terms cancel: lam~=lam)
                          + endpoint-drift const ] / L .

* `|x_L - x_s^*| * L = |delta| * rho * L <= ~10` uniformly (measured).
* `b~/H - b/G` are the `O(1/L)` LLT coefficients — whatever the convolution
  of `rt_sublemmas` §2 delivers (bounded relative to the profiles); expected
  `O(10-60)` matching `K_s` empirical.
* `d(H/G)/dx` is a derivative of an explicit renewal-function ratio on a
  compact — bounded by tabulated `V_asc`, `checkV_asc` values.

`C_emp ~ 13`, `C_max(1) ~ 2e5` ⇒ even constants `100x` loose pass with `>100x`
margin.  **The certificate does not need sharp constants — only that §6
sub-lemmas deliver *some* explicit bound.**

---

## 9. Bottom line

* **`gamma = 1` is the correct and achievable rate.**  The reduction
  `Phi = q~/q` is exact; Lemma R2 (second-order killed pinned LLT, stated
  along records with the common quasi-periodic factor `P`) is the sole
  analytic input; the `O(L^{-1/2})` Edgeworth skewness coefficient is
  **bulk-determined, `y`-independent, and cancels identically in the ratio**
  (`lam~ = lam`, §5.1) — and FK shows `lam = 0` outright (§7), so the
  `O(L^{-1})` relative remainder is all that matters.
* **Sub-lemmas written out (`rt_sublemmas.md`):** SL-A harmonic uniqueness,
  SL-B the `O(1/L)` remainder via the exact midpoint convolution (reduction
  PROVED; analytic input = SL-C), SL-C second-order diffusive-endpoint factor
  expansion (the single remaining analytic input — a bulk local CLT, strictly
  easier than Lemma R), SL-D quasi-periodic record resolution (PROVED),
  SL-E twisted extension.  The `(I-T)B=(3/2)A` coefficient equations are
  consistency conditions, not the proof mechanism (`rt_sublemmas` §6).
* **Honest gaps:** harmonic uniqueness write-up, the SL-C second-order
  diffusive-endpoint LLT with effective constants, twisted `checkV` series.
  All bounded technical lemmas, not obstructions — consistent with the
  program's standing assessment.
* **Fallback:** if `lam~ != lam` somehow (it should not — and `lam=0`
  empirically), the same machinery gives `gamma = 1/2`, still inside the
  certificate window but tight (`C_max(0.5) ~ 30` vs `C_emp ~ 13`).
  `gamma = 1/3` (survival Tauberian) fails; `gamma < 0.45` fails outright.
