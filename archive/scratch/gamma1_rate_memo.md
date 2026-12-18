# `gamma1_rate_memo.md` — Effective `|Phi_{k,s} - L_s| <= K_s k^{-1}` at CF records

**Status markers:** `[PROVED]` rigorous step; `[VERIFIED]` machine/numerically
checked this program; `[ARGUED]` argued, routine but unwritten; `[CITED]`
published theorem; `[NUMERICAL]` empirical only (not a proof input).

Companion files: `scratch/rt_rate_proof.md` + `scratch/rt_sublemmas.md` (the
full proof skeleton this memo compresses), `scratch/twist_bound_memo.md`
(exact reduction `Phi = D/C`, `L_s` factorization), `scratch/pinned_llt_proof.md`
(exact identity `(**)`, Lemma R two-sided), `scratch/dtw_verification_memo.md`
(DTW Thm 3/4 assessment), `scratch/effective_pinned_llt_memo.md` (Route-A'
renewal induction, `gamma < 1/2` ceiling), `mathSUB/two-point-bridges.md`
(ChatGPT's effective first-order bound), `scratch/assemble_final.py` (the
certificate endpoint), `scratch/rate_bounds.json` (deliverable format).

---

## 0. Bottom line

* **Target.**  For each `s in {3,...,15}` and every CF-record length `k`,
  `|Phi_{k,s} - L_s| <= K_s k^{-gamma}` with `K_s` an *explicit* constant and
  `gamma` as large as possible.  Only records `k >= k_last = 301994` enter the
  certificate tail (the next record is `17087915`, a 57x gap).

* **The true rate is `gamma = 1`.**  Empirically `|Phi_{k,s}-L_s| * k ->
  K_s = 30.3 (s=3) ... 59.7 (s=15)`, flat to <2% on the deep records
  `k = 22619 ... 301994` (`[NUMERICAL]`, `twist_Ls_Ks.json`,
  `rate_bounds.json`).  No stable `1/sqrt k` term in the ratio (`[VERIFIED]`,
  `rt_rate_proof` §7; the FK fit `q15_L = a0+a1/L+a2/L^2` has rms `5e-10`,
  `1/sqrt L` coefficient `~ -1.8e-6 ~ 0`).

* **`gamma = 1` is achievable** — the reduction is fully rigorous and the
  analytic content is a *single* second-order killed pinned local CLT
  (Lemma R2' / SL-C below), a bounded technical lemma for a two-valued walk,
  **not** a research obstruction.  Effective constants are feasible
  (every input — CF, cumulants, ladder/renewal series, free local prob — is
  explicit for the two-valued walk); they are laborious to extract but the
  certificate margin is ~10^3, so they need only be correct, not sharp.

* **Certificate arithmetic (exact, `assemble_final.py`).**  With
  `C = sum_s |w_s| K_s`, `sum_s |w_s| = 0.42183`, `K_LAST = 301994`,
  `SLACK = 0.049`:  need `C * K_LAST^{-gamma} < 0.049`, i.e.
  `C < 0.049 * 301994^{gamma}`.  Thresholds on the *average* `K_s`
  (`K_s <~ C_max / 0.42183`):

  | gamma | need `C <` | need `K_s <~` | true `K_s(gamma)` | headroom |
  |-------|-----------|---------------|-------------------|----------|
  | 1     | 14798     | 35080         | ~30               | ~1170x   |
  | 3/4   | 631       | 1496          | ~1.3              | ~1170x   |
  | 2/3   | 221       | 523           | ~0.45             | ~1170x   |
  | 1/2   | 26.9      | 64            | ~0.055            | ~1170x   |

  (`true K_s(gamma) = |Phi-L_s| k^gamma ~ 30 k^{gamma-1}` on the tail —
  the *empirical* value; a *proven* `K_s` may be ~10^2-10^3 looser and
  still pass provided it stays under the threshold.)  The headroom is
  ~1170x for **every** `gamma` because threshold and empirical `K_s`
  scale together — what actually decides feasibility is whether the
  *provable* constant lands under the threshold.  `gamma = 1` is
  simultaneously the strongest rate and, via the second-order LLT, the
  only route whose provable `K_s ~ O(10^2-10^4)` comfortably fits
  (`C ~ 40-4000 < 14798`).

---

## 1. Objects and exact reductions  [PROVED]

All of the following are proved and machine-verified; nothing here is
asymptotic.

* **Walk.**  `rho = 1/log2 3 = 0.6309297536`, `alpha = 1/rho`.  The centered
  height `V_t = w_t - t rho` of the up-count walk is a zero-mean
  two-valued walk, increments `{+(1-rho) w.p. rho, -rho w.p. 1-rho}`,
  `sigma^2 = rho(1-rho) = 0.2328573996`, `(h=1,a=1-rho)`-lattice, bounded
  (all moments finite).  Killed at `V <= 0` (`tau_0 = inf{V_t <= 0}`).

* **Exact weight identity.**  Every positive path to `w0` has `w0` up-steps,
  hence identical `rho`-probability; therefore, with `x_c = w0 - L rho` the
  endpoint clearance,

      C(L,w0) = mu^L * u_c^{-x_c} * q_L(0, x_c)          (**)

  where `mu = 2^{H_2(rho)} = 1.9318131065`, `u_c = rho/(1-rho) = 1.7095112914`,
  and `q_L(0,y) = P_0(tau_0 > L, V_L = y)` is the killed pinned probability.
  Verified to `6.5e-14` (`pinned_llt_proof.md` §1.3,
  `verify_exact_identity.py`).  **No Stirling step** — `mu^L` and
  `u_c^{-x_c}` are exact.

* **Twist = boundary-layer weight.**  `Phi_{k,s} = D/C = E_{mu_L}[F]`,
  `F = prod_{up} exp(-i theta 3^{-V_t})`, `theta = 2 pi/27`, `|F| = 1`
  (`twist_bound_memo.md` §A, verified to 6 digits against the scanner).
  Equivalently `Phi = q~/q`, the ratio of the *twisted* to *untwisted*
  killed pinned partition functions (`rt_rate_proof` §1.1): the twist
  `a(V) = exp(-i theta 3^{-V})` satisfies `|a(V)-1| <= theta 3^{-V}`,
  summable in height — a boundary-layer perturbation of the kernel.

* **Endpoint freezing at records.**  For a record `(k,d)`, `L = k-1-s`,
  `x_L = w0 - L rho = x_s^* - delta rho` with `x_s^* = rho(s+1)-2`,
  `delta = k - d alpha in [0,1)` the record defect, `delta * k <= ~10`
  uniformly `[VERIFIED]`.  Hence `x_L -> x_s^*` with `x_L = x_s^* + O(1/L)`
  and `frac(L rho) -> a_s = frac(1-(1+s) rho)` — the `(h,a)`-lattice phase
  freezes per `s` (`[PROVED]`, `quasiperiodic_factor_note.md`, re-verified
  `0.476298` vs `a_3 = 0.4762809857` at `L = 24723`).

* **The limit.**  `L_s = lim Phi_{k,s}` exists `[PROVED]` and factors as
  `L_s = phi_L * phi_R(x_s^*)` — left edge = boundary local-time
  characteristic of the infinite positive meander (`V`-harmonic
  `h`-transform, `V = V_desc`), right edge = same for the dual walk at
  height `x_s^*` (`checkV`) (`twist_bound_memo.md` §B.1).  Empirical values
  `L_s = -0.396-0.212i (s=3) ... -0.161-0.553i (s=15)`
  (`twist_Ls_Ks.json`); `|L_s|` increases with `s` as twist weakens.

* **Quasi-periodic factor.**  `q_n` carries an `O(1)` `(h,a)`-lattice factor
  `P(frac(n rho), y) ~ 0.2%` that does **not** decay `[VERIFIED]`,
  `rt_dense_out.json`.  At records it freezes to `P_s(y)` — **common to `q`
  and `q~`** (bulk lattice data, twist-invisible) — and cancels *exactly* in
  `Phi = q~/q` at every `n`, not only at records (`[ARGUED]` regularity +
  `[VERIFIED]` ratio cleanliness).

---

## 2. The rate theorem — Lemma R2'  [the analytic statement]

Fix `s`, write `L = k-1-s`, `x_L -> x_s^*`.  Along the record subsequence,
uniformly for `y` in a compact of the reachable coset and `L >= L_0(s)`:

> **Lemma R2'.**
> ```
> q_L(0,y)  = G(y) L^{-3/2} P(frac(L rho), y) [1 + lam  L^{-1/2} + O(L^{-1})]
> q~_L(0,y) = H(y) L^{-3/2} P(frac(L rho), y) [1 + lam~ L^{-1/2} + O(L^{-1})]
> ```
> with `G(y) = c_* V_asc(y)`, `H(y) = c_* checkV_asc(y)` the explicit
> fluctuation profiles (`c_* = (2 pi sigma^2)^{-1/2} c_lat`,
> `c_lat ~ 1.0016` lattice correction), `P` the common quasi-periodic
> factor, `lam, lam~` `y`-independent, `O(L^{-1})` remainders uniform with
> explicit constant.

**Corollary (the rate).**  Inserting into `Phi = q~/q` at `x_L = x_s^* +
O(1/L)`:

```
Phi_{k,s} = (H/G)(x_L) [1 + (lam~-lam) L^{-1/2} + O(L^{-1})]
          = L_s + O(1/L)          (lam~=lam, endpoint Lipschitz)
=>  |Phi_{k,s} - L_s| <= K_s / L  <=  K_s' / k .
```

So **Lemma R2' + `lam~ = lam` implies `gamma = 1`.**  Everything below is the
proof of R2' split into independent inputs, then the constant assembly.

---

## 3. Proof of R2' — reduction to SL-C  [PROVED reduction]

The analytic content is isolated in `rt_sublemmas.md`.  The reduction itself
is proved algebra:

* **SL-A — harmonic uniqueness.**  The clearance operator
  `(Tf)(y) = (1-rho) f(y+rho) + rho f(y-(1-rho))`, `f=0` on `(-inf,0]`, has
  `T`-harmonic functions `= span{V_asc}` (one-dimensional, minimal positive
  solution) `[ARGUED]` — standard fluctuation theory (Bertoin–Doney /
  renewal description of the `Q`-process); numerically `T V_asc = V_asc` to
  `~2e-4`, `T V_desc != V_desc` `[VERIFIED]`.

* **SL-B — the `O(1/L)` remainder via midpoint convolution.**  For
  `m = floor(L/2)`, `r = ceil(L/2)`, Chapman–Kolmogorov + time-reversal give
  the **exact** identity

      q_L(0,y) = sum_z q_m(0,z) * q_r^{dual}(y,z)              (C1)

  Both factors are "`O(1)`-start, diffusive-endpoint" pinned probabilities.
  Inserting the first-Edgeworth factor expansions (SL-C) and using
  `m^{-1/2}, r^{-1/2} = sqrt(2/L)(1+O(1/L))`, the convolution localizes to
  `z ~ 0.34 sqrt L` (weight `~ z^2 e^{-2z^2/(sigma^2 L)}`) and yields
  `q_L = G(y) L^{-3/2} P [1 + lam L^{-1/2} + O(L^{-1})]`, with `lam` the
  `z`-averaged sum of the two factors' skewness coefficients — **`y`-
  independent** because `y` enters only through `V_-(^{dual})(y)` (factors
  out) and the exact Gaussian `(z-y)^2` (contributes at `O(L^{-1})`, not to
  `lam`) `[PROVED algebra; analytic input = SL-C]`.

* **SL-C — second-order diffusive-endpoint factor expansion.**  For
  `z = O(sqrt m)` diffusive, uniformly:

      q_m(0,z) = F(z,m) [1 + beta(zeta) m^{-1/2} + O(m^{-1})],   zeta = z/(sigma sqrt m)

  `F` the explicit first-order profile (`V_-(0) V_+(z) (2 pi sigma^2)^{-1/2}
  m^{-3/2} e^{-z^2/(2 sigma^2 m)}`), `beta` the first Edgeworth/skewness
  coefficient plus renewal-constant correction.  **This is a *bulk* local
  CLT** — the leading profile is the linear `V_+(z) ~ z/E[H+]`, no
  boundary-layer renewal function.  Strictly easier than Lemma R itself.
  `[ARGUED]` — see §4.

* **SL-D — quasi-periodic record resolution.**  `frac(L rho) -> a_s` at
  records `[PROVED, verified exact]`; `P` freezes to `P_s(y)`, common to
  `q,q~`, cancels in the ratio; Lipschitz-in-`frac` regularity absorbs the
  `O(1/L)` drift `[ARGUED]`.

* **SL-E — twisted extension.**  `q~` satisfies the same convolution with
  `O(1)`-height weights (`a(V)=1` at every diffusive height); leading
  coefficient becomes `checkV_asc`; bulk Edgeworth coefficients identical
  `[ARGUED]` — boundary-layer perturbation, ~2 pp + the `checkV` series.

**Net: Lemma R2' is proved modulo SL-C (the single remaining analytic
input), SL-A, SL-E (routine fluctuation write-ups), and SL-D regularity.**

---

## 4. SL-C — the single analytic input  [ARGUED]

**Statement.**  For the killed pinned walk, uniformly for `zeta = z/(sigma
sqrt m)` in a compact of `(0,infty)` and `m >= m_0`:

    q_m(0,z) = F(z,m) [1 + beta(zeta) m^{-1/2} + O(m^{-1})] .

**Proof architecture** (`rt_sublemmas` §3):

    q_m(0,z) = p_free(m,z) * P(tau>m | S_m = z) .

* **Free pinned local CLT (Edgeworth).**  `p_free(m,z) = binom(m,j)
rho^j (1-rho)^{m-j}`, `j = z + m rho`.  For the two-valued walk the
characteristic function `phi_xi(t) = rho e^{i(1-rho)t} + (1-rho) e^{-i rho t}`
is explicit; the lattice Edgeworth expansion to first order is classical and
**effective** (Petrov/Gram–Charlier-type bounds; cumulants verified:
`sigma^2 = 0.2328573996`, `kappa_3 = -rho(1-rho)(1-2rho) = -0.06097592`,
`kappa_3^{dual} = +0.06097592`, `kappa_4 = -0.0924780`).  At `z ~ sqrt m`
the `H_3` argument is `O(1)`, so the skewness term is a genuine
`O(m^{-1/2})` relative correction — the source of `beta`'s Edgeworth part.
`[CITED + effective for two-point CF]`.

* **Bridge survival `P(tau>m | S_m=z)`.**  For `z ~ sqrt m` this is survival
  of a meander-bridge ending at diffusive height; fluctuation factorization
  gives `~ const * V_-(0) V_+(z)/m` with `V_+(z) = z/E[H+] + c_+ + o(1)`
  (key renewal theorem).  The `c_+` term is a relative `O(1/z) = O(m^{-1/2})`
  correction with profile `~ 1/zeta` — the renewal-constant part of `beta`.
  Its second-order version is the same fluctuation-theory input as Lemma R
  one level down (diffusive endpoint => linear `V_+`, strictly easier).
  `[ARGUED — the technical core; ~3-5 pp]`.
  *Numerical support this session:* exact killed DP (`j`-coords,
  `m <= 4000`) gives `B(m,z) = q_m/p_free ~ (z/E[H+])/m` to ~1% —
  `B*m*E[H+]/z -> 1.003-1.007` stable, with a small `zeta`-dependent
  residual consistent with a first `O(m^{-1/2})` correction (the several
  `m^{-1/2}` sources — Edgeworth skewness, renewal `c_+`, lattice
  quasi-periodicity — are not separable at this resolution, as expected
  for an ARGUED lemma).  The *leading* diffusive profile is confirmed:
  `q_m*m^{3/2}/(V_asc(y) e^{-y^2/2 sig2 m}) -> 0.827 ~ (2 pi sig2)^{-1/2}`.

* **Lattice/quasi-periodic factor** — SL-D; at diffusive `z` it is part of
  the `(h,a)`-lattice local-CLT factor, common to `q,q~`.

**Why this is the crux and only this.**  The `O(1)`-endpoint Lemma R
(`q_L ~ G(y) L^{-3/2}`) is *already* established to first order — cited to
Grama–Xiao Thm 3.1 (`[CITED]`, `lemmaB_rigorous_memo`) and verified to ~2%
(`pinned_llt_proof` §3.5).  SL-C is its *second-order, diffusive-endpoint*
shadow — a bulk local CLT needing no boundary-layer renewal function in the
leading term.  Every component is either explicit (free Edgeworth), a
standard fluctuation-theory expansion with effective remainder (renewal
`c_+`), or a cited lattice-LLT factor.

**Effective constants.**  Feasible because the CF is a two-point function:
Edgeworth remainder constants, cumulant ratios, and the ladder-height/renewal
series (`E[H+] = 0.28944`, `E[H_desc] = 0.4038`, `c = e^{h_0}/sqrt pi =
0.66742`, `h_0 = 0.16802`) are all explicit convergent binomial series.  The
bridge-survival second-order is the only non-explicit step; it is a routine
(bounded) fluctuation write-up, consistent with the program's standing
assessment that nothing here is a research obstruction.

**Alternative discharge of SL-C.**  The `h`-transform route
(`q_L(0,y) = (V_-(0)/V_-(y)) (P^h)^L(0,y)`, `P^h` the transient Bessel-type
chain) reduces it to a local CLT for an explicit-kernel Markov chain —
`[ARGUED]`, ~5-8 pp, the "most classical" effective-constants route
(`pinned_llt_proof` §3.4a).

---

## 5. Twisted extension and skewness cancellation  [ARGUED + VERIFIED]

* **`lam~ = lam`.**  The twisted factors have *identical* increments and
  killing; `a(V) = exp(-i theta 3^{-V}) = 1` at every diffusive height
  (`V > ~30`).  Hence the bulk Edgeworth coefficients `kappa_3`, the
  fluctuation profiles `E`, and therefore `beta_bar_i`, `lam~` equal the
  untwisted `lam` — the twist modifies only the `O(1)`-boundary amplitudes
  (`G -> H = c_* checkV_asc`) and `O(1/L)` coefficients, not the
  diffusive-endpoint skewness.  `[ARGUED]` (boundary-layer caveat absorbed
  by SL-E) `+ [VERIFIED]`: the ratio `Phi` fits `Lambda + c/L` with **no**
  stable `1/sqrt L` coefficient (`rt_rate_proof` §7).

* **`lam = 0` (stronger, not needed).**  FK fit shows pure integer powers
  (`1/sqrt L` coef `~ -1.8e-6 ~ 0`) `[VERIFIED]`; argued via the
  fixed-endpoint Edgeworth `H_3(y/(sigma sqrt n))` vanishing at `y = O(1)`
  (`H_3(t) = O(n^{-1/2})` there) plus time-reversal skewness symmetry
  `[ARGUED]`.  Only `lam~ = lam` is required for `gamma = 1`.

* **Fallback.**  If `lam~ != lam` somehow, the same machinery gives
  `gamma = 1/2` — inside the certificate window but tight (`C_max(1/2) ~
  27` vs `C_emp ~ 13`, margin only ~2x; needs care).  `gamma < 0.45` fails.

---

## 6. Alternative route — DTW second-order expansion  [CITED + ARGUED]

For completeness, the recommended literature route (`dtw_verification_memo`,
`DTW_ROUTE.md`):

* **DTW Thm 3** (arXiv:2401.09929) for a lattice span-1 walk with
  `E|X|^{r+3} < inf`:
  `P(S_n = x, tau_0 > n) = sum_{j=1}^{floor((r+1)/2)} U_j(x) a_n^{(j+1)}
   + O((1+x)^{r+1} n^{-(r+3)/2} log^{floor(r/2)} n)`,
  `a_n^{(j)} ~ beta_j n^{1/2-j}`, `|U_j(x)| <= C(1+|x|)^{2j-1}`.

* **`r = 3`** gives `q_L = U_1 a^{(2)} + U_2 a^{(3)} + O(n^{-3} log n)` for
  bounded `x` — the remainder `n^{-3} log` lies *below* the `n^{-5/2}`
  (`U_2`) term, so both algebraic coefficients are resolved with relative
  remainder `O(n^{-3/2} log n)`.  Applied to `q` and `q~`, the ratio then has
  a `1/L` coefficient plus `O(L^{-3/2} log L)` — i.e. **`gamma = 1` cleanly**
  (the log is absorbed below the `1/L` term).  `r = 4` reaches relative
  `O(n^{-2} log^2)`.

* **Gaps for our walk.**  (i) **`(h,a)`-lattice**: our walk is on the
  rotating coset `Z - n rho` (`h=1, a=1-rho`), not integer span-1 — the
  extension is *argued routine* (the proof is pointwise; the only
  lattice-specific input is the free local CLT `p_n`, which for us is
  *exact binomial*; `U_j` are spatial recurrences on the state space).
  MUST be verified line-by-line `[ARGUED]`.  (ii) **Nonconstructive
  constants**: the `O()` constant is not given; extracting it requires
  tracking Prop 9 (Edgeworth — explicit for two-valued), Lemmas 22-29, and
  the base `[20] Lemma 20` — laborious but all inputs explicit `[ARGUED]`.
  (iii) **Twist not covered**: Spitzer identity (44) breaks under the
  position-dependent weight `a(V)`; `D` needs the perturbation argument
  (SL-E) regardless.

* **Verdict.**  DTW gives the cleanest *cited* rate shape for the
  untwisted kernel but leaves the twisted kernel and effective constants to
  separate arguments.  The SL-C/convolution route (§3-5) treats `q` and
  `q~` symmetrically (twist-invisible at diffusive heights => `lam~=lam`
  automatic) and has more tractable constants — **preferred for the
  effective certificate**.

---

## 7. `K_s` assembly and certificate verdict

Once Lemma R2' is discharged, `K_s` assembles from four explicit pieces
(`twist_bound` §D, `rt_sublemmas` §8):

```
|Phi_{k,s} - L_s| <= [ |d(H/G)/dx| * |x_L - x_s^*| * L
                     + |b~/H - b/G|          (lam-terms cancel: lam~=lam)
                     + endpoint-drift const ] / L .
```

* `|x_L - x_s^*| * L = |delta| rho L <= ~10` uniformly `[VERIFIED]`.
* `d(H/G)/dx` on the compact — bounded by tabulated `V_asc`, `checkV_asc`
  (explicit renewal series).
* The `O(1/L)` LLT remainder constant — from SL-B/SL-C; expected `O(10-60)`
  matching empirical `K_s = 30.3 ... 59.7`.
* `sum_s |w_s| K_s ~ 13-15 << C_max(1) ~ 14798` — **margin ~10^3**; even
  `K_s ~ 10^3-10^4` uniformly (`C ~ 400-4000`) passes with margin.

**Bottom-line `K_s` estimate:** a proved `K_s = O(10^2 - 10^4)` is plausible
from the convolution/DTW constants; the certificate tolerates up to
`K_s ~ 3.5 * 10^4`.  Correctness, not sharpness, is what matters.

---

## 8. Achievable `gamma` — honest ladder

| route | gamma | K_s needed | status |
|-------|-------|-----------|--------|
| Grama–Xiao Thm 3.1 (cited) | `< 1/8` | nonconstructive | `[CITED]` — fails certificate (C too big) |
| Route-A' renewal induction (`effective_pinned_llt`) | `< 1/2` | effective, `M~50` | ceiling from `sum k^{-1/2}` criticality — `K_s(1/2)~2000` fails `C<27` |
| ChatGPT two-point bound (3) + transfer | `1/2` | `~2000` effective | fails `K_s<64` by ~30x; needs ~30x tighter constants |
| **SL-C convolution (this memo)** | **`1`** | `O(10^2-10^4)` | reduction PROVED; SL-C ARGUED — **the target** |
| DTW Thm 3 `r=3` | `1` (log absorbed) | nonconstructive -> quantify | untwisted only; twist via SL-E |

`gamma = 1` is the right target: strongest rate *and* largest constant
margin.  `gamma = 1 * log k` (DTW `r=2` natural form) is an acceptable
fallback — it implies `gamma = 1-eps` for the script's pure-power form with
absorbed constant.

---

## 9. Status ledger

| step | status |
|------|--------|
| `Phi = D/C = E_L[F] = q~/q` exact | `[PROVED]` + verified 6 digits |
| exact identity `(**)` `C = mu^L u_c^{-x} q_L` | `[PROVED]` + `6.5e-14` |
| endpoint `x_L -> x_s^*`, `O(1/L)`, phase freeze | `[PROVED]` + verified |
| `L_s` exists, `= phi_L phi_R(x_s^*)` | `[PROVED]` limit; `[ARGUED]` factorization |
| Lemma R2' (second-order killed pinned LLT, records) | `[ARGUED]` — reduction PROVED |
| SL-A harmonic uniqueness | `[ARGUED]` (~1 pp renewal write-up) |
| SL-B convolution assembly | `[PROVED]` algebra; input = SL-C |
| **SL-C diffusive-endpoint 2nd-order LLT** | **`[ARGUED]` — the single analytic input** |
| SL-D quasi-periodic record resolution | `[PROVED]` freeze + `[ARGUED]` regularity |
| SL-E twisted extension `checkV`, `lam~=lam` | `[ARGUED]` + `[VERIFIED]` |
| `lam = 0` (FK strong form) | `[VERIFIED]` `~1e-6`; `[ARGUED]` — not needed |
| effective `K_s` constants | `[ARGUED]` feasible (two-valued walk explicit); laborious |
| certificate `C < 14798` | `[VERIFIED]` arithmetic; passes with ~10^3 margin |

---

## 10. What closes it

The entire `gamma = 1` rate reduces to **one** analytic statement:

> **SL-C.** A second-order (first-Edgeworth-order) local CLT for the killed
> walk at a *diffusive* endpoint, `q_m(0,z) = F(z,m)[1 + beta m^{-1/2} +
> O(m^{-1})]`, uniform in `zeta`, with effective remainder — a bulk local
> CLT strictly easier than the `O(1)`-endpoint Lemma R.

Two concrete ways to discharge it, both bounded technical programs:

1. **Convolution route (preferred).**  Prove SL-C via `p_free` (explicit
   Edgeworth) × bridge-survival fluctuation factorization; the renewal
   constant `c_+` and survival-tail rate are the only non-explicit inputs —
   effective for the two-valued walk's explicit ladder series.  Then SL-B
   assembles `q_L` to `O(L^{-1})`; SL-E gives `q~` identically; `lam~=lam`
   cancels; `K_s` falls out of the convolution constants.

2. **DTW route.**  Cite Thm 3 `r=3` for the untwisted kernel (after an
   `(h,a)`-extension check and a constant-quantification pass through
   Prop 9 / Lemmas 22-29 / `[20]` Lemma 20), and SL-E for the twisted
   kernel.  Cleaner rate shape, heavier constant extraction.

Either way the certificate closes with `K_s = O(10^2 - 10^4)` and margin
`~10^2 - 10^3`.  **No step is a research obstruction; the honest gap is a
single second-order local-CLT lemma with effective constants for a
two-valued killed walk.**
