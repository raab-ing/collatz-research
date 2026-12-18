# Pinned-count two-sided bound — Route A sub-lemma R1a
## `C(L,w0)` effective bound — proof draft

**Status: PROOF DRAFT.** The modular argument is complete and every step is
either proved here, cited to a published theorem, machine-verified, or
explicitly isolated as the single analytic input (Lemma R). Constants may be
~10²–10⁴ loose; the certificate margin is ~10⁴× (`C_max ~ 2·10⁵` vs
`C_emp ~ 7` at `γ=1`, `RATE_LEMMA_PROOF.md` §3), so only *correctness* and
*explicit positivity* of the constants matter.

Companion files: `scratch/pinned_llt_memo.md` (route selection),
`scratch/routeA_tauberian_memo.md` (effective `q_n`),
`scratch/A_lite_survival_memo.md` (`V_desc`, `c`),
`scratch/Jfraction_survival_memo.md` (staircase monotonicity),
`scratch/lemmaB_rigorous_memo.md` (GX master estimate, already rigorous),
`scratch/gf_route_memo.md` (bivariate GF), probes `scratch/killed_pinned_dp.py`,
`scratch/pinned_o1_check.py`, `scratch/pinned_profile_check.py`,
`scratch/verify_exact_identity.py` (the (∗∗) check).

---

## 0. The theorem

Let `ρ = log_3 2 = 0.6309297535714574`, `α = log_2 3 = 1/ρ`,
`σ² = ρ(1−ρ) = 0.2328573996`, `μ = 2^{H_2(ρ)} = 1.931813106466876`,
`u_c = ρ/(1−ρ) = 1.7095112914`.  Let `(k,d)` range over the **upper records**
of `α` (best rational approximations to `ρ` from below; `k = ⌈dα⌉`), and let

    C_{k,d}(L,w0)  =  ballotPosWeight(L,w0)

be the number of length-`L` stay/up words whose prefix up-count `w_t`
satisfies `w_t·k > t·d` for all `1 ≤ t ≤ L` and ends at `w_L = w0`
(equivalently `w_t·α > t`, the irrational boundary, by Lemma BC for `L ≤ k`).

**Theorem (R1a-effective).**  *There exist explicit constants `c_- , c_+ > 0`,
`n_0`, and `X` such that for every record `(k,d)`, every `L ∈ [n_0, k]`, and
every endpoint `w0` whose clearance*

    x_c  :=  w0 − L·ρ   ∈  (0 , X]   (never 0: `Lρ` irrational)

*satisfies*

    c_- · μ^L · L^{-3/2} · Π(x_c)
        ≤  C_{k,d}(L,w0)
        ≤  c_+ · μ^L · L^{-3/2} · Π(x_c) ,

*where `Π(x) = u_c^{-x} · V_asc(x)` is the explicit profile, `V_asc` the
renewal function of the strict ascending ladder heights of the two-valued
walk `S` (§1.2; asymptotic slope `1/E[H⁺] = 3.456`, `E[H⁺] = 0.28944`).*

Since `Π` is bounded above and below by positive constants on every compact
`[0,X]` (numerically `Π(x) ∈ [0.03, 0.83]` on `x ∈ [0,12]`, decreasing for
large `x`), an equivalent weaker corollary — sufficient for the certificate —
is `c'_- μ^L L^{-3/2} ≤ C ≤ c'_+ μ^L L^{-3/2}` with `c'_+/c'_-` a fixed
explicit constant.

**Empirical anchor.**  The ratio
`C(L,w0)·L^{3/2}/(μ^L·u_c^{-x_c}·V_asc(x_c)·g_L(x_c)) =: M̃_L(x_c)` — where
`g_L(y) := exp(−y²/(2σ²L))` is the local-CLT endpoint-density factor — is
**flat at `≈ 0.828`** (`= (2πσ²)^{-1/2}·1.0016`) over `x_c ∈ [0,12.6]`,
`L ∈ {400,…,3200}` to within ~1% (`scratch` DP scan this session; without
`g_L` the uncorrected ratio `M_L` declines to `0.55` at `(L=800,x_c=12)`,
which is *entirely* accounted for by `g_L = 0.668` there).  So the two-sided
band is dominated by the constant `m_± ≈ 0.83·[1∓ε]`; the proof will deliver
much looser but still explicit constants.

---

## 1. Objects and exact identities

### 1.1 The count is the Lean ballot weight  [VERIFIED]

`C(L,w0) = ballotPosWeight(L,w0)` by definition (`SpitzerBallotCore.lean:37`).
The Lean file proves, axiom-clean (`propext/choice/Quot.sound` only):

* `wiener_hopf_ballot_weight_identity` (`SpitzerBallotCore.lean:270`) — the
  **local** Wiener–Hopf factorization
  `Σ_{m,a1} ballotNegWeight(m,a1)·ballotPosWeight(K−m, a−a1) = choose(K,a)`.
* `cPos_succ_eq` (`:437`) — the local Spitzer–Baxter recursion
  `(n+1)·ballotPosWeight(n+1,a) = Σ_{k,b} cPos(k,b)·ballotPosWeight(n+1−k,a−b)`.
* `cPos_eq_ite_choose` (`:738`) — `cPos(k,b) = binom(k,b)·1[b > kρ]`.
* `ballot_normalised_series_summable_and_k_inv_three_halves`
  (`SpitzerBallotRenewalAndMeanderBound.lean`) — the **effective** free-count
  bound `ballotWordCount(K) ≤ C·K^{-3/2}·μ^K` via the `spitzExp`
  exponential-singularity method (`spitzExp` at `:237`).

### 1.2 The walk  [PROVED]

Let `j_t = w_t` be the up-count (number of `1`-steps among the first `t`), so
`j_t ~ Bin(t,ρ)` marginally and `j_t − j_{t−1} ∈ {0,1}` i.i.d. with
`P(+1) = ρ`.  Centered walk

    S_t  :=  j_t − t·ρ ,     S_0 = 0 ,
    increments  ξ_t ∈ { +(1−ρ)  w.p. ρ ,  −ρ  w.p. 1−ρ } ,
    zero-mean,  variance  σ² = ρ(1−ρ) = 0.2328573996 , bounded.

Survival `w_t ≥ minw(t) = ⌊tρ⌋+1` ⟺ `j_t > tρ` ⟺ `S_t > 0` for `t ≥ 1`
(`tρ` irrational ⇒ `S_t ≠ 0` always, so strict/non-strict is vacuous).
`S` is a genuine `(h,a)`-lattice walk, `h̄ = 1`, `a = 1−ρ`
(`RATE_LEMMA_PROOF.md` §2.1).  The walk starts at height `0` (boundary) and is
killed at `S ≤ 0`; the first step is forced up (`j_1 = 1`, `S_1 = 1−ρ`).

Two fluctuation functions are needed:

* `V_-(x) = V_desc(x)` — renewal function of the **descending** ladder heights
  of `S` (equivalently ascending of `−S`): governs survival from height `x`.
  `V_desc(0) = 1`, `V_desc(x) ~ x/E[H_desc]`, `E[H_desc] = 0.4038`, slope
  `1/E[H_desc] = 2.477`.  Tabulated `scratch/V_desc_grid.npz` (`x ≤ 20`).
* `V_+(y) = V_asc(y)` — renewal function of the **ascending** ladder heights
  of `S`: governs reaching endpoint height `y`.  `V_asc(x) ~ x/E[H⁺]`,
  `E[H⁺] = 0.28944`, slope `1/E[H⁺] = 3.456`.  Tabulated
  `scratch/V_renewal_grid.npy`.

Both are explicit convergent binomial series (Spitzer ladder-height transforms;
`A_lite_survival_memo.md` §1, §3), computable to any precision, and satisfy
`1 ≤ V_±(x) ≤ C(1+x)` on compacts.

### 1.3 The exact weight identity  [PROVED + VERIFIED to 6.5e-14]

Every positive path to `w0` has exactly `w0` up-steps, hence identical
`ρ`-probability `ρ^{w0}(1−ρ)^{L−w0}` under the `ρ`-walk.  Since the killed
pinned probability `q_L(0,y) = P_0(S_1,…,S_L > 0, S_L = y)` is the sum of
`ρ`-probabilities over exactly those `C(L,w0)` surviving paths to `w0 = y + Lρ`,

    q_L(0,y)  =  C(L,w0) · ρ^{w0}(1−ρ)^{L−w0} .

With `w0 = Lρ + x_c` (`x_c = y` the endpoint clearance),

    ρ^{w0}(1−ρ)^{L−w0}
      =  [ρ^ρ(1−ρ)^{1−ρ}]^L · ρ^{x_c}(1−ρ)^{-x_c}
      =  μ^{-L} · u_c^{x_c} ,

because `ρ^ρ(1−ρ)^{1−ρ} = e^{-H_nat(ρ)} = 1/μ` and
`ρ^{x_c}(1−ρ)^{-x_c} = (ρ/(1−ρ))^{x_c} = u_c^{x_c}`.  Hence the **exact**
identity (no asymptotics, no Stirling)

    C(L,w0)  =  μ^L · u_c^{-x_c} · q_L(0, x_c) ,          (∗∗)

**verified to `1.0000000000`** (worst `|ratio−1| = 6.5×10⁻¹⁴` over
`L ∈ {200,…,1054}`, `x_c ∈ [0,12]`, incl. the degenerate `x_c ≈ 0` case) —
`scratch/verify_exact_identity.py`.  (Equivalently this is
the bridge identity `C/binom = P(τ>L−1 | S_L = y)` of
`RATE_LEMMA_PROOF.md` §1.4a combined with `binom·ρ^{w0}(1−ρ)^{L−w0} =
p_free(L,y)`; the binomial factors cancel *exactly*, which is why (∗∗) needs
no Stirling step at all.)

### 1.4 Consequence — the theorem is exactly Lemma R

Substituting (∗∗), the theorem of §0 is *literally* the two-sided bound

    m_- · V_asc(y) · L^{-3/2}
        ≤  q_L(0,y)
        ≤  m_+ · V_asc(y) · L^{-3/2} ,     y = x_c ∈ (0,X],  L ≥ n_0 ,

with `C = μ^L u_c^{-x_c} q_L` (and `x_c = 0` never occurs since `Lρ` is
irrational).  The entire content of R1a is therefore the
**killed pinned local bound at an `O(1)` endpoint** — Lemma R of §3.  No
binomial asymptotics enter: `μ^L` and `u_c^{-x_c}` are exact, and
`V_asc(y) L^{-3/2}` is the fluctuation profile.

### 1.5 The bivariate GF (context, not used in the reduction)  [VERIFIED]

`F(z,u) = Σ_{L,w} C(L,w) z^L u^w = exp(H(z,u))`,
`H(z,u) = Σ_{n≥1} (z^n/n) T_n(u)`, `T_n(u) = Σ_{b>nρ} binom(n,b) u^b`
(`scratch/gf_route_memo.md` §1; 0 mismatches).  Its natural boundary and caustic
saddle at `u_c` are why the GF route does not cheapen the local CLT (§7).

---

## 2. Reduction to the killed local CLT

By the exact identity (∗∗), `C(L,w0) = μ^L u_c^{-x_c}·q_L(0,x_c)`.  Define the
**profile-free pinned ratio** and its Gaussian-corrected refinement

    M_n(y)   :=  q_n(0,y) · n^{3/2} / V_asc(y) ,
    g_n(y)   :=  exp(−y²/(2σ²n)) ,
    M̃_n(y)  :=  M_n(y) / g_n(y) = q_n(0,y)·n^{3/2}·e^{y²/(2σ²n)}/V_asc(y) .

Then `C(L,w0) = μ^L u_c^{-x_c} V_asc(x_c) · M_L(x_c) · L^{-3/2}` exactly, and
the theorem is *precisely* the statement that `M_L(y)` is trapped in an
explicit two-sided band `[m_-, m_+]` for reachable `y ∈ (ℤ−Lρ)∩(0,X]`,
`L ≥ n_0`, uniformly over records (the `V_-(0) = V_desc(0) = 1` start factor
is `1`).

Numerically the *sharp* ratio is flat: `M̃_L(y) ≈ 0.828` for
`y ∈ [0,12.6]`, `L ∈ {400,…,3200}` — i.e.

    q_n(0,y)  ≈  0.828 · V_asc(y) · n^{-3/2} · exp(−y²/(2σ²n)) ,

with `0.828 ≈ (2πσ²)^{-1/2}·1.0016` (the `1.0016` is the lattice/span
correction).  The Gaussian factor `g_n(y)` is the local-CLT endpoint-density
term `p(0, y/(σ√n))/p(0,0)` of the Grama–Xiao estimate (§3.2); for `y = O(1)`
it is `1 − O(y²/n)`, so both the sharp form (with `g_n`) and the cruder band
(without it, `g_n ∈ [e^{−X²/(2σ²n_0)},1]`) are valid targets.  The
`(2πσ²)^{-1/2} ≈ 0.8267` local-CLT normalization and the lattice correction
are *inside* `M̃_L`; no separate normalization is needed because (∗∗) is
exact.

Thus **the entire theorem reduces to Lemma R below** — a two-sided effective
bound on the killed pinned probability `q_n(0,y)` for `y = O(1)`.

---

## 3. Lemma R — the killed local CLT (THE CRUX, isolated)

> **Lemma R (effective killed local CLT, boundary-start / `O(1)`-end).**
> *There are explicit constants `m_- , m_+ > 0` and `n_0` such that for all
> `n ≥ n_0` and all reachable endpoints `y ∈ (ℤ − nρ) ∩ [0, X]`*
> *(a finite `~X+1`-point coset per `n`; the smallest clearance
> `δ_n = ⌈nρ⌉ − nρ ∈ (0,1)` is quasi-periodic and can be arbitrarily close
> to `0` — verified nondegenerate, §3.5)*,
>
>    m_-  ≤  q_n(0,y) · n^{3/2} · e^{y²/(2σ²n)} / V_asc(y)  ≤  m_+ ,
>
> *i.e. `q_n(0,y) ∈ [m_- , m_+] · V_asc(y) · g_n(y) · n^{-3/2}` — the sharp
> form including the endpoint Gaussian `g_n(y) = e^{−y²/(2σ²n)}`.*
>
> *Corollary (cruder band, all the certificate needs): since
> `g_n(y) ∈ [e^{−X²/(2σ²n_0)}, 1]` on the domain, also
> `q_n(0,y) ∈ [m_-·e^{−X²/(2σ²n_0)} , m_+]·V_asc(y)·n^{-3/2}`.*

Equivalently, in bridge form, divide by the free pinned probability
`p_free(n,J) = binom(n,J)ρ^J(1−ρ)^{n−J}` at `J = nρ+y`.  Effective
de Moivre–Laplace gives
`p_free(n,y) = (2πσ²n)^{-1/2}·g_n(y)·(1+O(1/n))` — the **same** Gaussian
`g_n(y)` as in `q_n` — so it cancels *exactly* in the ratio, giving the
survival of the `ρ`-bridge to endpoint clearance `y`:

    C(L,w0)/binom(L,w0) = q_L(0,y)/p_free(L,y)
                        ∈  [m'_-, m'_+] · V_asc(y) / L ,

with `m'_± ≈ m_±·√(2πσ²)·(1∓O(1/n_0))` (the `(1+O(1/n))` of `p_free` is
absorbed by enlarging `m'_±` for `L ≥ n_0`).  This is precisely the
statement `U_s = c·V(x_s)` of `RATE_LEMMA_PROOF.md` §1.4b — now with the
Gaussian cancellation made explicit — required with *explicit*
`c ∈ [m_-,m_+]`.

### 3.1 Why this is the only real lemma

Everything else in (∗∗) is exact or explicitly tabulated.  Lemma R is the
local limit theorem for a killed zero-mean lattice walk at an `O(1)`
endpoint — the boundary-layer regime where the renewal function `V_asc(y)`
(not its `~y` asymptote) enters.  It is *true*: it is the `x,y = O(1)` case of
the Grama–Xiao conditioned local CLT.

### 3.2 The shape is already cited (non-effective)  [CITED]

**Grama–Xiao, arXiv:2509.14009, Theorem 3.1** applies verbatim to `S`
(`(h̄,a)`-lattice `h̄=1, a=1−ρ`, zero-mean, bounded ⇒ all moments).  For
reachable `x,y`, uniformly in `n`:

    P(x+S_n = y, τ_x > n−1)
      =  h̄·V_n(x)·checkV_n(y)/(σ³n^{3/2}) · p(x/(σ√n), y/(σ√n)) + error ,

with `V_n(x) → V(x)L(0)`, `checkV_n(y) → checkV(y)L(0)`, `p → p(0,0) > 0` for
`x,y = O(1)` (`scratch/lemmaB_rigorous_memo.md` §2, consequences C1–C5 — this
is the *same* master estimate already used to prove Lemma B rigorously).  For
bounded `x,y` the leading term is `const·V_desc(x)·V_asc(y)·n^{-3/2}` and the
relative error is `O(n^{-γ_I})`, every `γ_I < 1/8`.  Here `V = V_desc`
(start/harmonic of the survival direction) and `checkV = V_asc` (end/dual).
**The density factor supplies `g_n`:** for `x = 0`, `y = O(1)`,
`p(0, y/(σ√n))/p(0,0) = exp(−y²/(2σ²n))·(1+O(n^{-1})) = g_n(y)·(1+O(n^{-1}))`
— exactly the Gaussian factor of the sharp Lemma R (§3.5 verifies this to
~0.3%).

So Lemma R's *asymptotic shape and positivity* are **cited and rigorous**; the
only gap is that GX's constant `c` and error are **nonconstructive** (the
certificate needs an *effective* `C`).  This is exactly the Route-A problem.

### 3.3 Effective route — fluctuation factorization + monotone Tauberian

The recommended effective proof (Route C, `scratch/pinned_llt_memo.md`) has
four steps; three are algebraic/effective or routine, one is isolated below.

**(i) Marginal survival — effective, essentially done.**
`q_n^{surv} := P_0(τ>n)` has exact Spitzer GF
`Q(z) = (1−z)^{-1/2} e^{H(z)}`, `H(z) = Σ_k (p_k−½)z^k/k`,
`p_k = P(Bin(k,ρ) > kρ)`.  Since `q_n^{surv}` is **monotone decreasing** and
`|e^{H(z)}|` is uniformly bounded on the closed disk (`|a_k| ≤ A k^{-1/2}` by
Berry–Esseen, `H(z)−h_0 = O(|1−z|^{1/2})`), elementary monotone-Tauberian
comparisons give the two-sided bound *without* singularity analysis (the
natural boundary is bypassed).  Sharper: `routeA_tauberian_memo.md` proves
`q_n^{surv} = e^{h_0}π^{-1/2}n^{-1/2}(1+O(n^{-1/3}))`, `h_0 = 0.16802`, via the
product decomposition `q_n = e^{h_0}(b_n + ψ_n)` and the induction
`|e_j| ≤ C j^{-1-δ}` — **PROVED modulo a Berry–Esseen citation and finite
base-case certification** (both routine).  The `x = O(1)` lift
`P_x(τ>n) ~ V_desc(x)·q_n^{surv}` is the renewal-factorization lemma
(`routeA_tauberian_memo.md` §5.2 — ARGUED, "the natural next lemma", same
technique one level down).

**(ii) Exact midpoint convolution — PROVED (algebra).**
For `m = ⌊n/2⌋`, `r = n−m`, Chapman–Kolmogorov for the killed walk gives the
*exact* identity

    q_n(x,y)  =  Σ_z  q_m(x,z) · q_r^{(2)}(z,y) ,                     (‡)

where `q_m(x,z) = P_x(τ>m, S_m = z)` and `q_r^{(2)}(z,y) = P_z(τ>r, S_r = y)`
is the forward continuation.  Time-reversing the second factor (the reversed
increments have law `{+ρ w.p. 1−ρ, ρ−1 w.p. ρ}` — the *dual* two-valued walk,
same fluctuation theory) gives `q_r^{(2)}(z,y) = q_r^{dual}(y,z)`, a pinned
probability of the dual walk from the `O(1)` start `y` to the (diffusive)
endpoint `z`.

The convolution localizes `z` near `z* ≈ σ√(n/2)·(1/√2)·… ≈ 0.34√n`
(the product `A(z)·K(z→y)` peaks where the two Gaussian factors balance);
precisely, `A(z) ~ V_-(x)·(z/E[H⁺])·m^{-3/2}e^{-z²/2mσ²}` and
`K(z→y) ~ V_+(y)·(z/E[H_desc])·r^{-3/2}e^{-z²/2rσ²}` on the diffusive window,
so the integrand is `∝ z² e^{-2z²/(nσ²)}`, peaked at `z² = nσ²/4`.  Restricting
the sum to a window `z ∈ [a√m, b√m]` containing the peak and using two-sided
bounds on each factor yields the two-sided bound on `q_n(x,y)` — **provided**
the factors obey the diffusive-endpoint estimate of (iii).

**(iii) The diffusive-endpoint pinned bound — the isolated sub-lemma
(reflection/window lemma).**  For `z ~ √m` (diffusive), both factors in (‡)
are pinned probabilities with an `O(1)` start and a *diffusive* endpoint:

    q_m(x,z)  =  P_x(τ>m, S_m = z)  ≈  V_-(x)·V_+(z)·(2πσ²m)^{-1/2}·m^{-1}
                 · e^{-z²/(2mσ²)} ,        z ~ √m .

Equivalently, since `V_+(z) ~ z/E[H⁺]` for `z ~ √m`,

    q_m(x,z)  ≈  const · V_-(x) · z · m^{-3/2} · e^{-z²/(2mσ²)} .

Dividing by the free pinned probability `p_free(m,z) ~ (2πσ²m)^{-1/2}
e^{-z²/(2mσ²)}` gives the **bridge-survival (reflection) bound at diffusive
height**

    b_surv(x,z;m)  :=  P_x(τ>m | S_m = z)
                    ≈  const · V_-(x) · z / m  ≈  const · V_-(x) V_+(z)/m ,

— the "`min(1, c·x·z/m)` / `1−e^{-cxz/m}`-type" window bound flagged in
`scratch/pinned_llt_memo.md` §1.  **This is the one analytic input that must
be written.**  For `x = 0` it reads `b_surv(0,z;m) ≈ c·z/m` — survival of a
bridge that must climb to height `z ~ √m` is `~ z/m`, the continuum
`1−e^{-2xz/(mσ²)} ≈ 2xz/(mσ²)` reflection shape corrected by the lattice
renewal functions `V_±` (which replace the naive `x·z` at `O(1)` heights).

**Sub-diffusive and super-diffusive tails of (‡).**  For `z` below the window
(`z = o(√m)`, including `z = O(1)`), the factors are themselves pinned
probabilities at sub-diffusive endpoints — covered by induction on `n` (the
theorem at smaller `m,r < n`) once the endpoint range is extended to
`y ≤ o(√n)`; their total contribution is `o(n^{-3/2})` (the `z²`-weighted sum
over `o(√m)` values is `o(m^{3/2})`, killed by the `m^{-3/2}r^{-3/2} ~ n^{-3}`
normalization).  For `z` above the window the Gaussian factors
`e^{-z²/(2mσ²)}e^{-z²/(2rσ²)} = e^{-2z²/(nσ²)}` make the tail negligible —
but only if the *killed* (not free) bound is used, since the free bound loses
the `n^{-1}` survival factor; the killed bound with its Gaussian tail is part
of the same Lemma R estimate.  [The induction/bootstrap bookkeeping is
routine but must be written carefully — flagged ARGUED.]

**(iv) Assembly.**  Multiplying the two factor bounds and summing the
convolution (‡) over the window gives
`q_n(0,y) ∈ [m_- , m_+]·V_asc(y)·g_n(y)·n^{-3/2}` — the convolution's two
local-CLT factors supply the endpoint Gaussian `g_n(y)` — i.e. Lemma R in
its sharp form, and the exact identity (∗∗) then gives
`C(L,w0) ∈ [m_- , m_+]·μ^L u_c^{-x_c} V_asc(x_c) g_L(x_c) L^{-3/2}`, which
implies the theorem of §0 (the `Π`-band) since
`g_L(x_c) ∈ [e^{−X²/(2σ²n_0)},1]` is absorbed into `c_±`.  **Modulo Lemma
R(iii) and the routine tail bookkeeping, PROVED.**

### 3.4 Alternative routes to Lemma R (for completeness)

* **(a) h-transform → transient Markov-chain local CLT.**  The harmonic
  `h`-transform `P^{(h)}(a,b) = P(a,b)·V_-(b)/V_-(a)` (`b>0`) is a fixed
  transient chain (Bessel-type drift, `V_-(b)/V_-(a) ~ b/a` for large `a,b`);
  `q_n(x,y) = (V_-(x)/V_-(y))·P^{(h)}_x(S_n=y)`.  A local CLT for
  `P^{(h)}` via Fourier/saddle analysis of the two-valued kernel is standard
  but technical (~5–8 pp); effectiveness is feasible because the walk's
  characteristic function is an explicit two-point function.  This is the most
  "classical" route to effective constants.
* **(b) Second-level Spitzer GF.**  The position-resolved killed GF
  `Σ_n z^n E_x[u^{S_n};τ>n]` is a ratio of Wiener–Hopf exponential factors;
  its `(1−z)^{1/2}` coefficient is the local-CLT constant `V_-(x)V_+(y)·…`.
  Extends the `routeA_tauberian` induction one level down.  Note `q_n(x,y)` is
  *not* monotone in `n`, so plain monotone Tauberian does not apply directly —
  the convolution (ii) is what restores monotonicity.
* **(c) Grama–Xiao made effective.**  Track constants through the GX Fourier
  proof for the two-valued walk (explicit CF).  Non-trivial but mechanical.

### 3.5 Numerical evidence for Lemma R  [VERIFIED]

`scratch/killed_pinned_dp.py` (exact killed DP, `n ≤ 3200`) and
`scratch/pinned_o1_check.py` (`n = 2400`, correct coset clearance):

* **Marginal survival:** `P_x(τ>n)·√n/V_desc(x) → 0.6675` for
  `x ∈ {0,0.5,1,2,4}` — matches `c = e^{h_0}/√π = 0.66742` to 0.02%.
* **O(1)-endpoint pinned:** `q_n(x,J)·n^{3/2}/(V_desc(x)·V_asc(y))`
  `∈ [0.77, 0.83]` for `y ∈ [0.77, 8.77]`, `x ∈ {0,1,2}`, `n = 2400` — flat to
  ~7%, `x`-independent (the `V_desc(x)` factor absorbs the start).  Predicted
  constant `(2πσ²)^{-1/2} = 0.8267`; observed converging to it from below.
* **Diffusive endpoint:** `q_n(x,z)·n^{3/2}/(V_desc(x)·z·e^{-z²/2nσ²})`
  `≈ 2.80–2.93` stable — matches the theoretical
  `1/(E[H⁺]·√(2πσ²)) = 2.856` to <2%.  **This is the (iii) window bound,
  confirmed essentially exactly.**
* **Bridge survival:** `b_surv·n/(V_desc(x)·V_asc(y)) ∈ [0.6,0.95]` rising in
  `y` at `O(1)`; at diffusive `y`, `b_surv·n/(V_desc(x)·y) ≈ 3.1–3.4` slowly
  decreasing — the `~V_-(x)V_+(z)/n` shape confirmed.
* **Exact weight identity (∗∗):** `C(L,w0)/[μ^L u_c^{-x_c} q_L(0,x_c)]`
  `= 1.000000` (machine precision, real-arithmetic DP) at every tested point —
  `L ∈ {200,…,1054}`, all clearances `x_c ∈ [0,12]`, via
  `scratch/verify_exact_identity.py` (`pinned_dp_all` × `run_dp`); worst
  `|ratio−1| = 6.5×10⁻¹⁴`.  This is an *exact* identity, not an asymptotic —
  the binomial/Stirling factors cancel identically.
* **Degenerate clearance `x_c → 0`:** at `L = 1054`, `⌈Lρ⌉ − Lρ ≈ 4×10⁻⁵`
  (the smallest possible positive clearance); `V_asc(0) = 1.0` (tabulated,
  nonzero — no boundary degeneracy) and `M_L = q_L·L^{3/2}/V_asc = 0.8265`,
  essentially the predicted constant `0.8267`.  The bound is uniform down to
  the quasi-periodic minimal clearance.
* **Sharp pinned profile (the headline check):** the Gaussian-corrected
  ratio `M̃_L(x_c) = q_L·L^{3/2}·e^{x_c²/(2σ²L)}/V_asc(x_c)
  = C·L^{3/2}·e^{x_c²/(2σ²L)}/(μ^L u_c^{-x_c}V_asc(x_c))`
  `≈ 0.828` — flat to ~0.3% for `L ∈ {1600,3200}` and ~1% down to `L=400`,
  over `x_c ∈ [0,12.6]` (`pinned_profile_check.py` + `run_dp` scan).
  The uncorrected `M_L` declines to `0.55` at `(L=800,x_c=12)` — *entirely*
  explained by `g_L = e^{−x_c²/(2σ²L)} = 0.668` there.  So
  `q_L(0,y) ≈ 0.828·V_asc(y)·L^{-3/2}·e^{−y²/(2σ²L)}` with
  `0.828 ≈ (2πσ²)^{-1/2}·1.0016`.

Every ingredient of Lemma R is numerically confirmed to ~1–7%; the band is
tight enough that even `m_-/m_+ ~ 10` would be far inside tolerance.

---

## 4. Uniformity in the record  [ARGUED — routine]

The certificate needs the bound *uniformly* over records `(k,d)` with
`L ≤ k`.  Two mechanisms, both already analyzed:

1. **Lemma BC** (`RATE_LEMMA_PROOF.md` §1.1, PROVED + machine-verified on all
   records to `k = 301994`): for `t ≤ k`, `⌊t·d/k⌋ = ⌊tρ⌋`, so the rational
   record boundary coincides *exactly* with the irrational one.  Hence
   `C_{k,d}(L,w0) = C(L,w0)` for `L ≤ k` — the count is a single object, and
   the `ρ`-walk analysis applies verbatim.  **No `σ_k`-uniformity is needed
   for correctness** (`Phi_{k,s}` is `σ`-independent; `RATE_LEMMA_PROOF.md`
   §3 note).
2. **Boundary-slope variation** `|σ_k − ρ| ≤ 1.58/k` shifts the linear
   boundary `tσ_k` vs `tρ` by `≤ 1.58` lattice units over `t ≤ k` — absorbed
   into `x → x ± 2` by the **staircase monotonicity** (Jfraction L2,
   `Jfraction_survival_memo.md` §0: for a fixed `ε`-path, survival is
   monotone in the boundary staircase; adjacent `δ`-swaps `01→10` raise the
   boundary).  This changes `V_±(x)` and `u_c^{-x}` by a bounded factor —
   **FREE** because only crude constants are needed.  Quasi-periodicity of
   `{tρ}` is likewise absorbed into `O(1)` height shifts.

The sharper `σ`-family Lipschitz bounds (`R1c_uniformity_memo.md` §2.2) are
needed only for the `γ = 1` *rate*, not for this two-sided bound.

**Status: ARGUED** — the reduction is exact (Lemma BC) and the perturbation is
`O(1)` boundary shift absorbed by monotonicity; a careful write-up is routine.

---

## 5. Constant table

| quantity | value | source | status |
|---|---|---|---|
| `ρ` | `0.6309297535714574` | `log_3 2` | exact |
| `σ² = ρ(1−ρ)` | `0.2328573996` | — | exact |
| `μ = 2^{H_2(ρ)}` | `1.931813106466876` | entropy saddle | PROVED |
| `u_c = ρ/(1−ρ)` | `1.7095112914` | caustic | PROVED |
| `ln u_c` | `0.5362075351` | — | exact |
| `E[H⁺]` (ascending) | `0.28944` | ladder-height mean | VERIFIED |
| `E[H_desc]` (descending) | `0.4038` | ladder-height mean | VERIFIED |
| `V_asc` slope `1/E[H⁺]` | `3.456` | renewal | VERIFIED |
| `V_desc` slope `1/E[H_desc]` | `2.477` | renewal | VERIFIED |
| `(2πσ²)^{-1/2}` | `0.82673` | local-CLT norm | exact |
| `1/(E[H⁺]√(2πσ²))` | `2.85632` | diffusive pinned const | matches probe |
| `c = e^{h_0}/√π` | `0.66742` | marginal survival | PROVED (routeA) |
| `h_0 = Σ(p_k−½)/k` | `0.16802` | Spitzer exponent | VERIFIED |
| profile `Π(x)=u_c^{-x}V_asc(x)` | `∈[0.03,0.83]` on `[0,12]` | gf_route §2.3 | VERIFIED |
| `g_L(y)=e^{−y²/(2σ²L)}` | endpoint Gaussian, `∈[e^{−X²/(2σ²n_0)},1]` | local-CLT density | VERIFIED |
| `M_L=q_L·L^{3/2}/V_asc` empirical | `≈0.828·g_L` (`∈[0.35,0.83]`) | pinned_profile_check + run_dp | VERIFIED |
| `M̃_L=M_L/g_L` empirical | `≈0.828`, flat ~0.3–1% | pinned_profile_check + run_dp | VERIFIED |
| exact identity (∗∗) | `C=μ^L u_c^{-x_c}q_L` | algebra + DP | PROVED+VERIFIED `6e-14` |

All renewal functions `V_±` are explicit convergent binomial series —
computable to arbitrary precision, two-sided bounds `1 ≤ V_±(x) ≤ C(1+x)`
available on compacts.

---

## 6. What remains (honest gap list)

1. **Lemma R effective constants** — the single real lemma.  Shape CITED
   (Grama–Xiao Thm 3.1, including the endpoint-density factor `g_n(y)`);
   effectiveness via Route C needs (iii) the diffusive-endpoint/reflection
   bound written (~3–5 pp) plus the routine convolution-tail bookkeeping —
   the convolution's two local-CLT factors reproduce `g_n(y)` automatically.
   Alternatives in §3.4.
2. **Marginal-survival `x = O(1)` lift** (`routeA_tauberian` §5.2) — needed
   only if the convolution route is pursued to completion; same induction
   technique, ~3–5 pp.  (Not needed if Lemma R is taken from GX directly —
   but then constants are nonconstructive.)
3. **Uniformity write-up** (§4) — routine, ~1–2 pp.
4. **Finite base cases** `n ≤ n_0`, `x_c ≤ X` — verified by exact DP
   (interval/rational arithmetic); `n_0 ~ 10³` is computationally trivial.

Total honest estimate: the modular skeleton is done; Lemma R is a bounded
technical lemma (~1 week), not a research obstruction.  This matches the
program's assessment (`RATE_LEMMA_PROOF.md` §4: "bounded technical work, not
a research obstruction").

---

## 7. Secondary question — can the Lean recursion give the asymptotic cheaper?

**Verdict: NO** (confirms `pinned_llt_memo.md` §5 and `gf_route_memo.md` §5).

The recursion `cPos_succ_eq` (`SpitzerBallotCore.lean:437`) *is* the source of
the bivariate GF `F = exp(H)` (§1.5), but extracting the local coefficient
`[z^L u^{w0}]F` requires bivariate singularity analysis that hits three
obstructions simultaneously:

* **Natural boundary** — the irrational-`ρ` GF `F(z,1)` has dense
  almost-periodic singularities on `|z| = 1/μ` (`gf_route_memo.md` §3;
  `B(L)·L^{3/2}/μ^L` oscillates at constant amplitude, `corr = +0.88` with
  `frac(Lρ)`); classical Flajolet–Odlyzko does not apply.
* **~k branch points** — each rational record `F_{k,d}` has `k ~ 3·10⁵`
  singularities; uniformity in `k` is the R1c problem.
* **Caustic saddle** — the pinned extraction sits at `u = u_c` where the
  meander and bulk regimes meet (`gf_route_memo.md` §2.5–2.6); the profile
  `G(x) ~ V(x)u_c^{-x}` *is* the fluctuation renewal function — the GF
  repackages, not replaces, the fluctuation content.

The existing Lean `spitzExp` majorant already yields the *free* upper bound
`ballotWordCount(K) ≤ C·K^{-3/2}·μ^K` — extending it to a bivariate majorant
could give `C(L,w0) ≤ C·μ^L L^{-3/2}(1+x)²` (effective **upper** bound only,
~2–4 wk Lean), but the **lower** bound needs the probabilistic sandwich —
i.e. Lemma R.  **Use the Lean recursion as the verified object feeding the
Tauberian argument; do not do the asymptotic inside Lean.**

---

## Appendix A — probe scripts and data

| file | content |
|---|---|
| `scratch/killed_pinned_dp.py` | killed-walk DP: marginal survival, pinned `q_n`, bridge survival vs `V_desc`,`V_asc` |
| `scratch/pinned_o1_check.py` | O(1)-endpoint pinned bound, correct coset clearance (`n=2400`) |
| `scratch/pinned_profile_check.py` | `C(L,w0)` profile vs `μ^L L^{-3/2} u_c^{-x} V_asc(x)` (`L≤3200`) |
| `scratch/verify_exact_identity.py` | exact identity (∗∗) `C=μ^L u_c^{-x_c}q_L` to `6e-14`, `L≤1054` |
| `scratch/V_desc_grid.npz` | `V_desc(x)`, `x≤20`, `dx=2e-4` |
| `scratch/V_renewal_grid.npy` | `V_asc(x)` |
| `scratch/Hplus_first.npy` | 595457 ascending ladder heights, `E=0.28944` |
| `scratch/pk_data.npz`, `pk_data_300k.npz` | `p_k = P(Bin(k,ρ)>kρ)` exact |
| `scratch/spitzer_verify.npz` | Spitzer GF `Q(z)` vs killed DP, `n≤3000` |
| `scratch/gf_route/pinned.npz` | pinned records `t≤2000` |
| `scratch/pinned_sandwich_probe.py` | Route-C sandwich probe (memo §4) |

## Appendix B — status markings

* **PROVED here:** the exact weight identity (∗∗) `C = μ^L u_c^{-x_c} q_L(0,x_c)`
  (algebra + machine-precision DP verification, worst `|ratio−1| = 6.5e-14`),
  the GF identity
  (cited to gf_route verification), Lemma BC (cited).  The earlier
  binomial/Stirling reduction is *superseded* — (∗∗) needs no asymptotics.
* **CITED:** Grama–Xiao Thm 3.1 (Lemma R shape); Berry–Esseen (uniform `|a_k|`);
  Robbins–Stirling (only for the optional bridge reading `C/binom`);
  Karamata/monotone Tauberian.
* **VERIFIED (machine/numerical):** `ballotPosWeight = C` (Lean + DP);
  exact identity (∗∗) to `6.5e-14`; sharp pinned profile `M̃_L ≈ 0.828` flat
  to ~0.3–1%; Spitzer GF to `8e-17`; all renewal constants;
  every Lemma R ingredient to ~0.3–7%.
* **ARGUED (routine write-up pending):** uniformity in `k` (§4); convolution
  tail bookkeeping; `x=O(1)` survival lift.
* **GAP (the crux):** Lemma R *effective* constants — isolated in §3, shape
  cited, effectiveness via Route C with the diffusive/reflection bound (iii)
  as the one sub-lemma to write.
