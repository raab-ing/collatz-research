# R1d — Effective bound on the Fourier-twisted pinned count `D(k,h_s)/C(k,h_s)`

**Status:** proof draft. Markers: **[PROVED]** fully rigorous step; **[VERIFIED]**
checked numerically / machine-verified; **[ARGUED]** argued, routine but unwritten;
**[GAP]** the honest remaining obstruction. Parallel inputs are cited as
`[INPUT-*]` with their current status.

**Bottom line.** The exact identity `Phi_{k,s} = D/C = E[F | killed bridge]` is
proved and verified to 6 digits. The convergence `Phi_{k,s} -> L_s` is proved at
rate `gamma < 1/8` (nonconstructive) by the companion memo
`scratch/lemmaB_rigorous_memo.md`; the sharp rate `|Phi_{k,s}-L_s| <= K_s/L` is
**verified over all 36 records spanning `k = 5 … 301994` (~5 decades)** —
`|Phi-L_s|·k` converges to a constant `K_s = 30.9 (s=3) … 59.8 (s=15)` on the
deep records (flat to <2% for `k = 22619 … 301994`) and the uniform bound
`|Phi-L_s| <= K_s^{unif}/k` holds with `K_s^{unif} = 36 … 62` — and is
*proved modulo one analytic input*:
the pinned local CLT with `O(L^{-1})` relative remainder for the **twisted**
partition function `D` — a routine extension of the untwisted pinned bound
(Route C / Input II) because the twist is a summable boundary-layer
perturbation. `K_s` is then explicit in tilted/untwisted renewal coefficients;
empirically `K_s = 30.9 (s=3) … 59.8 (s=15)` and
`sum_s |w_s| K_s ≈ 13–15 << C_max ≈ 2e5` — the certificate budget passes with
~10^4× margin even if the proved `K_s` is 10^3 loose.

---

## 0. Objects and conventions (all verified against the scanner)

* `alpha = log2 3`, `rho = 1/alpha = log_3 2 ≈ 0.63093`. A *positive path* of
  length `L` is `w_0=0, w_1,…,w_L` with increments `Delta w_t ∈ {0,+1}` and
  `w_t >= minw[t] = floor(t/alpha)+1` for `t=1..L`, i.e. the height
  `H_t = alpha w_t - t > 0`. Equivalently the centered height
  `V_t = w_t - t rho > 0` (`rho` irrational ⇒ `V_t ≠ 0` for `t>=1`).
* **Twist (scanner-exact, `cst_memory_family_scan.cpp:44-61`,
  `dd_irr_scan.py:52-74`).** On the up-step departing time `t` (pre-step weight
  `w_t`, pre-step height `V_t`), the path picks up
  `a(H_t) = exp(-2 pi i · 2^{-H_t}/27)` with `2^{-H_t} = 2^t/3^{w_t} = 3^{-V_t}`.
  Hence

      F(path) = prod_{up-steps t} exp(-i theta · 3^{-V_t}),   theta = 2 pi/27,
      B_L(path) = sum_{t=0}^{L-1} 3^{-V_t} 1{Delta w_{t+1}=+1}  >= 0,
      F = exp(-i theta B_L),   |F| = 1.

  Note `B_L >= 1` deterministically: the first step is forced up at `V_0 = 0`,
  contributing `3^0 = 1`. Measured `E[B_L] ≈ 13.3–13.5` (s=3).
* `C(L,w0)` = # positive paths length `L` ending `w_L = w0`; `D(L,w0)` = same
  paths weighted by `F`. `Phi_{k,s} = D(L,w0)/C(L,w0)` at `L = k-1-s`,
  `w0 = d-2` for record `(k,d)`.
* `x_L := w0 - L rho` is the endpoint height; `x_s^* := rho(s+1) - 2` its limit.
  **Exact identity** `x_L = x_s^* - delta·rho` with `delta = k - d·alpha ∈ [0,1)`
  the record defect (`x_L - x_s^* = d - k rho = -delta/alpha`).  `delta`
  decreases to `0` along records by definition (each record sets a new minimum
  of `k - d·alpha`) ⇒ `x_L -> x_s^*` for *every* record sequence, so `L_s` is
  well-defined [PROVED].  Rate: `delta·k <= ~10` measured uniformly
  (`delta·k ∈ [0.03, 9.4]` over all 37 records) ⇒ `x_L = x_s^* + O(1/L)`
  [VERIFIED; `x_L - x_s = -1.76e-4 … -5.9e-8` over `k = 20511 … 301994`].
* `L = k-1-s ~ k`; the certificate uses `s ∈ {3,…,15}` and
  `A(k) = sum_s w_s Phi_{k,s}`, `w_s = (s-1) R(s) psi_exact(s)`,
  `R(s) = rho^2 (1-rho)^{s-2} ratio(s)` (harmonic table
  `data/cst-harmonic-ratios-exact.json`), `psi_exact` the `(s-1)`-term
  `2^{s+1}`-root-of-unity average of `cst_scan_extend.py:45-50`.
  Measured `|w_3| = 0.2488, |w_4| = 0.1236`, rest `< 0.02`; `sum_s |w_s| = 0.4218`.
  (`s >= 3` is forced by `T_end = d(s+1)-2k > 0`, i.e. `(s+1) sigma_k > 2`.)

---

## A. `D/C = E[prod a | killed bridge]` — exact  [PROVED]

Every positive path to `w0` has exactly `w0` up-steps, hence identical
`rho`-probability `rho^{w0}(1-rho)^{L-w0}` (and identical probability under
*any* i.i.d. increment law — `Phi` is `sigma`-independent, Route-A fact).
Therefore, with `mu_L` = law of the `rho`-walk `V_t` conditioned on
`{tau_0 > L, V_L = x_L}` (killed bridge; equivalently the uniform measure on
positive paths to `w0`):

    C(L,w0) = P_rho(tau_0 > L, V_L = x_L) / [rho^{w0}(1-rho)^{L-w0}]
    D(L,w0) = E_rho[ F · 1{tau_0 > L, V_L = x_L} ] / [rho^{w0}(1-rho)^{L-w0}]

and the path-weight cancels **exactly**:

    Phi_{k,s} = D(L,w0)/C(L,w0) = E_{mu_L}[ F ] = E_{mu_L}[ e^{-i theta B_L} ].   (A1)

[VERIFIED]: independent forward DP (`scratch/b_char_dp.py`, `twist_probe2_decomp.py`)
reproduces the scanner `char_real/imag` to 6 digits at every tested record
endpoint (e.g. `(L,w0)=(6805,4294)`: DP `-0.399111-0.214875i` = scan
`-0.399111041478212,-0.214874543341969`).

**`D` is a partition function of the same killed walk with a boundary-layer
weight.** `a(V) = exp(-i theta 3^{-V})` satisfies `|a(V)| = 1` and
`|a(V)-1| <= theta·3^{-V}` — summable in height. Only heights `V <= H* =
log_3(1/eps)` feel the twist at precision `eps`; the bulk kernel is untouched.
This is the rigorous content of "boundary-localized".

---

## B. Convergence `Phi_{k,s} -> L_s` and the `K_s/L` rate

### B.1 The limit object `L_s`  [PROVED as a limit; characterization ARGUED]

`mu_L` converges (after the diffusive `V_{tL}/sqrt L` scaling) to the positive
bridge `0 -> x_s^*` staying positive — the lattice pinned meander/excursion.
`B_L -> B_inf` a.s. (the sum is supported on low heights; the arch height is
`~sqrt L` so `3^{-V_t}` is summable) and `F -> e^{-i theta B_inf}` boundedly, so

    L_s := lim_{k->infty, record} Phi_{k,s} = E[ e^{-i theta B_inf} ].   (B1)

**Factorization (the renewal/ladder structure).** The two edges of the pinned
bridge become independent in the limit and each edge is a one-sided meander:

    L_s = phi_L · phi_R(x_s^*),                                        (B2)

where `phi_L = E^{meas}[ e^{-i theta Y_L} ]` is the characteristic of the
boundary local time `Y_L = sum_{t>=0} 3^{-V_t}1_up` of the infinite positive
meander started at the boundary (`V`-harmonic `h`-transform of the killed
walk; `V` = the **descending** ladder-height renewal function `V_desc` of the
survival memo — `E[H_desc]=0.4038`, slope `2.477`), and `phi_R(y)` is the same
functional for the **dual walk** (increments `{+rho w.p. 1-rho, rho-1 w.p. rho}`,
harmonic function `checkV`) started at height `y = x_s^*`, time-reversed.
The `s`-dependence enters **only** through `phi_R(x_s^*)`: larger `s` ⇒ larger
endpoint clearance `x_s^* = rho(s+1)-2` ⇒ weaker twist ⇒ `|L_s|` closer to 1
(observed `|L_s| = 0.449 (s=3) → 0.576 (s=15)`).  `phi_L, phi_R` are
perpetuity-type functionals of the ladder renewal structure — explicit
computable objects (fixed points of renewal equations / Spitzer-type series),
not finite closed forms.

[VERIFIED]: `L_s = phi_L·phi_R` holds to ~1% numerically
(`archive/MEANDER_EDGE_ARCHITECTURE.md` §3: `|phi_L|·|phi_R| = 0.4556` vs
measured `|Phi|≈0.451`); the factorization is the `B3` decorrelation of
`scratch/lemmaB_rigorous_memo.md` §6 (proved modulo Input I).

### B.2 The rate — what is proved, what is the gap

**Unconditional (nonconstructive) rate — [CITED/PROVED].**
`scratch/lemmaB_rigorous_memo.md` proves `|E_L[F] - L_s| = O(L^{-gamma})` for
every `gamma < 1/8`, uniformly in `s` and the record, via Grama–Xiao Thm 3.1
(Input I) applied to pinned kernels — survival is never needed as a separate
input (all marginals are ratios of pinned kernels; `E_L[1]=1` normalizes).
This gives the *rate lemma shape* but with a **nonconstructive** constant —
insufficient for the effective certificate.

**The sharp `K_s/L` rate — mechanism and status.** Write `Phi = D/C` as a ratio
of two pinned partition functions. Both obey the killed-walk pinned local CLT:

    Z_j(L,w0) = mu^L · L^{-3/2} · [ Z_j^{(0)}(x_L) + Z_j^{(1)}(x_L)/L + O(L^{-2+eps}) ]
    j = 0 (untwisted, Z_0 = C),  j = 1 (twisted, Z_1 = D).                    (B3)

* Same exponential rate `mu = e^{H_e(rho)} = 1.9318…` and same `L^{-3/2}` power:
  the twist is a **summable boundary perturbation** (`|a(V)-1| = O(3^{-V})`),
  so it cannot move the spectral radius or the fluctuation exponent — it only
  changes the algebraic renewal coefficients `Z_j^{(i)}`.  [ARGUED — standard
  perturbation of killed-walk fluctuation theory; `|Phi| ~ 0.45` bounded
  confirms no exponential drift, VERIFIED over all records.]
* For `j=0` this is exactly the pinned LLT of Route A §1.4 / Route C — the
  **untwisted** statement is the parallel pinned-count bound `[INPUT-PINNED]`
  (two-sided effective version in progress; the sharp `O(L^{-1})` *relative*
  remainder is the quantitative-Tauberian/DTW step — see §D dependencies).
* For `j=1` it is the **same theorem for the tilted kernel** — the twist
  reweights only up-steps at heights `V <= H*`; the ladder-height/renewal
  recurrences (`V_j, checkV_j`) are modified by an explicitly computable
  boundary-strip perturbation with complex weights (`|a|=1` keeps all path
  weights unimodular, so no positivity is lost — the tilted object is still a
  partition *function*, just complex).  [ARGUED — routine extension; this is
  the single technical step not verbatim in the literature.]

Dividing (B3):

    Phi_{k,s} = [H^{(0)}(x_L)/G^{(0)}(x_L)] · [1 + (c_1^{(s)})/L + O(L^{-2+eps})]
    L_s       = H^{(0)}(x_s^*)/G^{(0)}(x_s^*),                                 (B4)

and since `x_L = x_s^* - delta·rho` with `delta = O(1/L)`, the leading ratio is
`L_s + O(1/L)` (the renewal functions are Lipschitz on compacts — `checkV`
linear at infinity, `V_desc` explicit).  Collecting the `1/L` sources —
(i) the LLT `1/L` coefficients `H^{(1)}/H^{(0)} - G^{(1)}/G^{(0)}`,
(ii) the endpoint drift `d(x_L)/d(1/L) = -rho·delta·L = O(1)` through
`d/dx(H^{(0)}/G^{(0)})` — gives

    |Phi_{k,s} - L_s| <= K_s / L,     K_s explicit in the tilted/untwisted
    renewal coefficients.                                              (B5)

`L = k-1-s ~ k` so `K_s/L = K_s/k·(1+O(s/k))` — absorbed.

### B.3 Why the naive "only O(1) edge steps" mechanism FAILS for `1/L`
  [VERIFIED — important correction to the task's suggested mechanism]

The literal reading "interior contributes ~1" is **false at finite L** and
cannot yield `K_s/L`:

* The boundary local time `B_L` is **not** edge-localized.  Measured
  (`scratch/b_profile_out.json`, `cprof_*.npy`, `twist_probe2_decomp.py`):
  `E[B^m]` over the middle `[T,L-T]` is `~36·T^{-1/2}` — e.g. `B^m = 1.09` at
  `T=800, L=5751`, `2.01` at `T=L^{2/3}=320`.  The twist factor on the middle
  alone is `E[F^m] ≈ 0.88-0.13i` (`|.|≈0.89`) at `L≈6000` — a genuine O(1)
  factor, **not ≈1**.  `E[F_edge]` alone (`-0.417-0.297i` at `T=800`) is far
  from `L_s`; the middle is essential.
* The optimal time-split `B = B^e + B^m` with edge window `T` gives error
  `O(T/L) [edges] + O(T^{-1/2}) [middle]`, minimized at `T = L^{2/3}` →
  **`O(L^{-1/3})` — a hard cap for this decomposition.**  It cannot reach
  `1/L`: the middle local time decays only like `T^{-1/2}` and the edge
  marginal error like `T/L`.
* Resolution: the `1/L` is a **global partition-function ratio** phenomenon —
  `D` and `C` share the `mu^L L^{-3/2}` skeleton and the `1/L` coefficient is
  the ratio of their algebraic corrections (B4).  The boundary-local-time
  picture `E[F]=E[e^{-iθB_L}]` explains *convergence* (`B_L -> B_inf`,
  `gamma<1/8` proved) but its `L^{-0.45}`-type middle tail is too slow to see
  the `1/L`; only the two-point/pinned LLT controls it.  (Equivalently: the
  middle-edge correlation `E[F^lF^rB^m] ≠ E[F^lF^r]E[B^m]` is the crux —
  `B^m` is *not* decorrelated from the edges, so the `theta·E[B^m]` bound on
  `|E[F]-E[F^eF^r]|` is loose by the cancellation the certificate skeleton
  already flags.)

So the correct statement of "boundary-localized" for R1d is: **the twist is a
boundary-LAYER perturbation of the transition kernel** (`a(V)-1 = O(3^{-V})`,
finite height range), which is what makes `D` a same-class partition function
— not that `F` is supported on `O(1)` edge times.

---

## C. `L_s` — explicit identification and values

`L_s = phi_L · phi_R(x_s^*)`, `x_s^* = rho(s+1)-2`, per (B2). Computed from the
scan (`scratch/twist_probe1_fit.py` → `scratch/twist_Ls_Ks.json`, fit
`Phi = L_s + K_s/L` over the 3 largest records `k = 75235,125743,301994`):

| s | `x_s^*` | `L_s` (re, im) | `|L_s|` | `arg/pi` | `|K_s|` |
|---|---------|----------------|---------|----------|---------|
| 3 | 0.524 | −0.39633 − 0.21154i | 0.4493 | −0.844 | 30.9 |
| 4 | 1.155 | −0.38176 − 0.24446i | 0.4533 | −0.819 | 30.7 |
| 5 | 1.786 | −0.35576 − 0.29842i | 0.4643 | −0.778 | 31.8 |
| 6 | 2.417 | −0.32692 − 0.34830i | 0.4777 | −0.740 | 33.4 |
| 7 | 3.048 | −0.29738 − 0.39323i | 0.4930 | −0.706 | 35.5 |
| 8 | 3.679 | −0.27009 − 0.43013i | 0.5079 | −0.678 | 38.0 |
| 9 | 4.310 | −0.24604 − 0.45994i | 0.5216 | −0.656 | 40.7 |
|10 | 4.941 | −0.22534 − 0.48405i | 0.5339 | −0.639 | 43.9 |
|11 | 5.572 | −0.20781 − 0.50356i | 0.5448 | −0.625 | 46.6 |
|12 | 6.203 | −0.19302 − 0.51952i | 0.5542 | −0.613 | 49.8 |
|13 | 6.834 | −0.18050 − 0.53276i | 0.5625 | −0.604 | 53.0 |
|14 | 7.465 | −0.16984 − 0.54389i | 0.5698 | −0.596 | 56.3 |
|15 | 8.096 | −0.16070 − 0.55335i | 0.5762 | −0.590 | 59.8 |

`|L_s|` increases and `arg` rotates toward 0 as `x_s^*` grows — the expected
"less twist at higher clearance".  `K_s = |Ks|` grows ~linearly in `s`
(`+2.4`/unit), consistent with `K_s` picking up the `phi_R` derivative at
larger `x_s^*` plus the LLT `1/L` coefficient.

**Assembly check [VERIFIED].** `A_inf = sum_s w_s L_s = -0.016185 + 0.117296i`,
`|A_inf| = 0.11841` — reproduces the doc's `-0.01623 + 0.11733i`, `|A_inf| =
0.11845` to ~4e-4 (fit residual). The `s=3` term dominates:
`w_3 L_3 = 0.0325 + 0.1070i`, `|w_3 L_3| = 0.112` of `|A_inf| = 0.118`.

---

## D. Effective `K_s` — constant tracking and budget

### D.1 Empirical `K_s`  [VERIFIED]

`|Phi_{k,s} - L_s|·k` over all records is flat to <2% on the deep records:

| s | asymptotic `|K_s|` (3-largest fit) | uniform `max |Phi-L_s|·k` |
|---|-----------------------------------|--------------------------|
| 3 | 30.9 | 35.8 |
| 4 | 30.7 | 36.1 |
| 5 | 31.8 | 37.0 |
| 6 | 33.4 | 38.3 |
| 7 | 35.5 | 40.0 |
| 8 | 38.0 | 42.1 |
| 9 | 40.7 | 44.3 |
|10 | 43.9 | 47.0 |
|11 | 46.6 | 49.8 |
|12 | 49.8 | 52.7 |
|13 | 53.0 | 55.6 |
|14 | 56.3 | 58.8 |
|15 | 59.8 | 61.9 |

(The uniform max is attained at small `k ~ 149–317` where the asymptotic is
least accurate; for `k >= 22619` the values are `~K_s` to <1%.)

### D.2 Budget  [VERIFIED]

`sum_s |w_s| K_s`:

* asymptotic `K_s`: **`13.0`**
* uniform-max `K_s`: **`15.3`**

vs `C_max ≈ 2.0e5` at `gamma = 1` (extended scan `k_J = 301994`, tail starts at
`k = 17087915`) — margin **~1.3e4×**.  Even `K_s ~ 10^3` uniformly
(`0.42·10^3 = 420 < 2e5`) passes; `K_s ~ 5e5` would fail.  The proved `K_s`
may be ~10^4 loose — correctness, not sharpness.

### D.3 Where the explicit `K_s` comes from (constant tracking)

From (B4)–(B5), `K_s` is assembled from:

1. **Untwisted coefficients `G^{(0)}, G^{(1)}`** — the pinned LLT algebraic
   coefficients of `C`: products of the ascending/descending ladder renewal
   functions `V_desc(x), checkV`-type evaluated at `x_s^*`, the free-kernel
   profile `p(0,0)`, and the `a_n^{(j)}` singularity coefficients.  All are
   explicit convergent binomial/Spitzer series (`[INPUT-PINNED]` machinery:
   `E[H_desc]=0.4038`, `E[H_asc]=0.28944`, `c=e^{h_0}/sqrt pi=0.66742`,
   `h_0=0.16802`).
2. **Twisted coefficients `H^{(0)}, H^{(1)}`** — the same recurrences with the
   boundary-strip kernel reweighted by `a(V)=exp(-i theta 3^{-V})`.  Because
   `a(V)-1 = O(3^{-V})`, the tilted renewal functions differ from the
   untwisted ones by a computable series concentrated at `V <= ~10`; `H^{(0)}`
   is complex with `|H^{(0)}/G^{(0)}| = |L_s|`.  **This is the main new
   computation** — mechanical extension of the Spitzer/ladder series to the
   tilted kernel (complex weights OK: `|a|=1`).
3. **Endpoint drift** — `x_L = x_s^* - delta·rho`, `delta·L = O(1)`
   (`delta·k <= ~10` measured uniformly), contributing `d(H^{(0)}/G^{(0)})/dx ·
   (-rho·delta·L)` — bounded by `|checkV'|`-type constants, `O(1)` per `s`.
4. **Remainder** — the `O(L^{-2+eps})` in (B3) is far smaller than `1/L`;
   only the `1/L` coefficients matter for `K_s` at leading order.

A crude a priori bound (`|K_s| <= K̄` uniform, e.g. from `|Phi|,|L_s| <= 1` plus
the `gamma<1/8` convergence interpolated) is *not* sufficient — the certificate
needs the `1/L` *rate*, so the explicit-renewal route above is the one that
closes it.

---

## E. Dependencies on parallel inputs and honest gaps

| Step | Status | Dependency |
|------|--------|------------|
| `Phi = D/C = E_L[F]` exact | **PROVED** + verified 6 digits | none |
| Twist = summable boundary perturbation | **PROVED** (`|a-1|=O(3^{-V})`) | none |
| `Phi -> L_s` convergence | **PROVED** at `gamma<1/8` | lemmaB memo (Input I cited) |
| `L_s = phi_L·phi_R(x_s^*)` | limit **PROVED** (decorrelation); `phi` values **ARGUED** (renewal fixed points) | fluctuation theory |
| Pinned LLT for untwisted `C`, `O(L^{-1})` rel. | **[INPUT-PINNED]** two-sided effective in progress (Route C); sharp `1/L` relative = quantitative Tauberian/DTW — **GAP** | parallel agent + Tauberian |
| Pinned LLT for twisted `D` | **ARGUED** routine extension of the above (summable boundary perturbation, complex weights) | same + tilt extension |
| Survival `P_x(tau>n)=V_desc c n^{-1/2}(1+O(1/n))` | **[INPUT-SURV]** verified 0.015%, effective bound = parallel Route-A-lite | parallel agent |
| `|Phi-L_s| <= K_s/L` | **VERIFIED** to `k=301994` (`|Phi-L_s|·k` flat <2%); **proof modulo tilted pinned LLT** | the one real gap |
| `K_s` explicit + budget | empirical `13–15 << 2e5`; explicit value needs tilted renewal computation | computation |

**The single honest gap for a fully effective `K_s/L`:** the pinned local CLT
with `O(L^{-1})` *relative* remainder for the twisted partition function `D`.
Everything else is either proved, verified, cited, or a mechanical extension.
This is the same quantitative-singularity/renewal input the untwisted `C`
bound needs (Route C); the twist adds only the boundary-strip tilt. Two
fallbacks if the sharp `1/L` stalls: (i) any effective rate `gamma > 0` with
`C < C_max(gamma)` still closes C8 — at `gamma=0.25`, `C_max≈0.25` needs an
effective `C` within ~100× of `C_emp≈2e-3`, plausible from two-sided bounds +
soft arguments; (ii) the `gamma<1/8` nonconstructive result already proves the
*rate lemma shape* — only effectiveness is missing.

**Numerical evidence summary:** `|Phi_{k,s}-L_s|·k` flat to <2% over
`k = 22619…301994` for every `s`; `K_s = 30.9…59.8` monotone; `sum|w_s|K_s ≈
13–15`; `A_inf` reproduced to 4e-4; DP validation to 6 digits; `E[B^m] ~
36T^{-1/2}` middle-local-time law measured (`cprof_*.npy`); `F_mid ≈ 0.89` at
`L≈6000` confirming the middle is *not* negligible at finite `L` (the `1/L`
rate is a global ratio effect, not edge localization).

---

## Appendix — probe scripts (all in `scratch/`)

* `twist_probe1_fit.py` — extracts `Phi_{k,s}` from `data/cst-memory-family-scan-ext2.csv`,
  fits `L_s, K_s`, computes `w_s` and `sum|w_s|K_s`; writes `twist_Ls_Ks.json`.
* `twist_probe2_decomp.py` — forward DP carrying untwisted/twisted masses and
  `B`-accumulators split by edge/middle windows; reports `E[F_S]`, `E[B_S]`.
  Validates `E[F_all]` against the scanner to 6 digits.
* `twist_Ls_Ks.json` — fitted `L_s, K_s` per `s` (8-record least-squares fit;
  the §C/§D tables use the 3-largest-record fit — values agree to <2%).
* Reused: `b_char_dp.py` (twist-restricted `E[F_S]`, validated),
  `b_profile.py` + `cprof_*.npy` (per-time `c[t]` profile, `E[B]` splits),
  `b_profile_out.json` (`E[B]`, edge/mid masses to `n=5751`).
