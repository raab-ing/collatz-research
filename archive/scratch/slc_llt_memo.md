# SL-C — second-order diffusive-endpoint killed pinned LLT  [proof memo]

**Target (rt_sublemmas §3).**  For the killed pinned walk
`q_m(0,z) = P_0(tau>m, S_m=z)` of the centered walk `V_t = w_t - t*rho`
(`rho = log_3 2 = 0.6309297535714574`, increments `{+a,-b}`, `a=1-rho`, `b=rho`,
killed at `V<=0`), uniformly for diffusive endpoints `zeta = z/(sigma sqrt m)`
in a compact of `(0,infty)`:

```
q_m(0,z) = F(z,m) [ 1 + beta(zeta) m^{-1/2} + O(m^{-1}) ]        (C2)
```

with `F` an explicit first-order profile and `beta` an explicit function.
This memo isolates the single analytic input (the second-order bridge-survival
factor `U`), proves everything reducible, gives the explicit `beta(zeta)`
verified to high precision, and marks PROVED/ARGUED/CITED/NUMERICAL honestly.

Notation: `sigma^2 = rho(1-rho) = 0.2328573996`, `sigma = 0.4825530`,
`kappa_3 = rho(1-rho)(1-2rho) = -0.06097592`, `kappa_4 = -0.0924780`,
`E[H+] = 0.2894359255`, `E[H+^2] = 0.0975541329`, `E[H_desc] = 0.4038`,
renewal constant `c_+ = E[H+^2]/(2 E[H+]^2) = 0.582252`,
`K := E[H+^2]/(2 E[H+] sigma) = c_+ E[H+]/sigma = 0.349235`.

---

## 0. Status summary

| Component | Status | Detail |
|---|---|---|
| `q_m = p_free * U` split | **PROVED** | exact identity (§1) |
| Free pinned Edgeworth `beta_free = kappa_3 H_3/(6 sigma^3)` | **CITED + VERIFIED** | lattice Edgeworth (Petrov); two-point CF explicit; matches DP ~1-2% (§2) |
| Bridge-survival leading `U ~ V_asc(z)/m` | **CITED** | classical fluctuation theory (Caravenna/GX); `c_s=0.6674` verified (§3.1) |
| Bridge-survival second-order `beta_U = -K zeta` | **NUMERICALLY VERIFIED (~3%) + mechanism ARGUED** | `K=E[H+^2]/(2E[H+]sigma)=0.349235` to 5 decimals (§3.2) |
| `O(m^{-1})` remainder + quasi-periodic factor | **NUMERICALLY CONFIRMED** | residual `~1e-5` at `m=1e5`; **no significant quasi-periodic factor at diffusive `z`** (§3.3) |
| Total `beta(zeta)` | **VERIFIED numerically** | clean cubic with exact-`V_asc` baseline (§4) |
| Rigorous proof of `beta_U` | **ARGUED — the remaining input** | second-order killed pinned LLT for the quasi-lattice walk (§5) |

**Bottom line.**  SL-C reduces to a *single* analytic input: the
`O(m^{-1/2})` relative expansion of the bridge-survival factor `U(m,z)`.
Everything else (the split, the free Edgeworth, the leading profile, the
assembled `beta`) is proved/cited/verified.  The `U` expansion is a
*second-order local CLT for the killed pinned kernel at a diffusive endpoint*
— strictly easier than the full Lemma R (rt_sublemmas §2.6).  For integer
lattice it is exactly Denisov–Tarasov–Wachtel (arXiv:2412.09145, explicit
`P_2,P_3`); for our `(h,a)`-quasi-lattice walk the quasi-lattice extension is
the precise remaining work.  Numerically the answer is clean:
`beta_U(zeta) = -K zeta`, `K = E[H+^2]/(2 E[H+] sigma)`.

---

## 1. Exact reduction  `q_m = p_free * U`   [PROVED]

Write

```
q_m(0,z) = p_free(m,z) * U(m,z),     U(m,z) := P_0(tau>m | S_m = z) .
```

`p_free(m,z) = binom(m,J) rho^J (1-rho)^{m-J}`, `J = m rho + z`, is the free
pinned probability (exact binomial); `U` is the **bridge survival** — the
probability a bridge `0 -> z` stays positive.  The split is exact.

Since both factors have second-order expansions,

```
beta(zeta) = beta_free(zeta) + beta_U(zeta)          (§4)
```

where `beta_free` is the free-Edgeworth coefficient (§2) and `beta_U` the
bridge-survival one (§3).  This is the same split flagged in
rt_sublemmas §3.1 and slc_proof_memo §1.

---

## 2. Free pinned Edgeworth factor   [CITED + VERIFIED]

The free pinned local CLT with first Edgeworth correction is classical and
effective here because the characteristic function is the two-point function
`phi(t) = rho e^{i(1-rho)t} + (1-rho) e^{-i rho t}`.  For the `(h,a)`-lattice
walk, uniformly for `zeta` in a compact of `(0,infty)`:

```
p_free(m,z) = (2 pi sigma^2 m)^{-1/2} e^{-zeta^2/2}
              [ 1 + kappa_3 H_3(zeta)/(6 sigma^3 sqrt m) + O(m^{-1}) ] ,
H_3(t) = t^3 - 3t ,   zeta = z/(sigma sqrt m) .
```

Hence

```
beta_free(zeta) = kappa_3 H_3(zeta)/(6 sigma^3)
               = -0.0904 zeta^3 + 0.2714 zeta .          (bfcoef = -0.09044)
```

**CITATION.**  Lattice local CLT with Edgeworth terms — Petrov, *Sums of
Independent Random Variables* (Ch. VII); the Gram–Charlier/lattice Edgeworth
for a two-point CF has explicit effective constants (moments `kappa_3,
kappa_4` and CF decay are all computable).  `H_3`'s argument is the scaled
displacement `zeta = O(1)`, so the skewness term is a genuine `O(m^{-1/2})`
relative correction.

**NUMERICAL VERIFICATION (this session, m to 100000).**  Fitting
`p_free*(2 pi sigma^2 m)^{1/2} e^{zeta^2/2}` against `1 + b m^{-1/2} + c m^{-1}`
over `m in [20000,100000]` gives `bpf(zeta)` matching `beta_free` to ~0.01-0.03
across `zeta in [0.5,1.9]` (residual is `O(m^{-1})` Edgeworth-2 contamination,
growing only at the largest `zeta` where `p_free` is tiny).  The dual walk has
`kappa_3 -> -kappa_3`, so `beta_free^{dual} = -beta_free`.

---

## 3. Bridge-survival factor `U` — the crux

`U(m,z) = P_0(tau>m | S_m = z)` is the survival of a meander-bridge ending at
diffusive height `z ~ sqrt m`.  Two levels.

### 3.1 Leading order   [CITED]

For `z ~ sqrt m` the fluctuation factorization gives

```
U(m,z) ~ V_asc(z)/m ,   V_asc(z) = z/E[H+] + c_+ + r(z)
```

(equivalently `q_m(0,z) ~ V_asc(z)(2 pi sigma^2)^{-1/2} m^{-3/2} e^{-zeta^2/2}`;
the `V_desc(0)=1` endpoint factor is absorbed).  Here `r(z)` is the renewal
remainder — bounded quasi-periodic `O(1)` for the quasi-lattice walk — and is
kept inside `V_asc` (hence inside `F`, §4).  This is the classical
first-order killed pinned LLT — Caravenna lattice LLT / Grama–Xiao Thm 3.1
(`(h,a)`-lattice, first order with rate `n^{-delta/8(3+delta)} log n`, more
than enough for the leading term).  `V_asc` is the renewal function of the
ascending ladder height; computed numerically from `Hplus_first.npy`
(595457 ladder heights) via the renewal equation, matching
`V_renewal_grid` to `x<=18`.

**NUMERICAL.**  Fitting `U*m/V_asc(z)` over 79+41 DP checkpoints gives leading
coefficient `A = 1.000` exactly — the `V_asc(z)/m` profile is confirmed.

### 3.2 Second order `beta_U`   [NUMERICALLY VERIFIED + mechanism ARGUED — the analytic core]

**Claimed expansion.**

```
U(m,z) = (V_asc(z)/m) [ 1 - K zeta m^{-1/2} + O(m^{-1}) ] ,
K = E[H+^2] / ( 2 E[H+] sigma ) = 0.349235 .
```

Equivalently `U = (V_asc(z)/m)[1 + beta_U(zeta) m^{-1/2} + O(m^{-1})]` with

```
beta_U(zeta) = -K zeta = -0.3492 zeta .
```

**NUMERICAL VERIFICATION (this session).**  On the killed pinned DP
(`slc_rows_100k.npz`, 41 checkpoints `m in [20000,100000]`, plus
`slc_rows_dense.npz`, 79 checkpoints `m in [800,32000]`), form
`W(m,zeta) = U(m,z)*m/V_asc(z)` and fit `W = A + b m^{-1/2} + c m^{-1}`.
Result: `A=1.000`, and the `m^{-1/2}` coefficient `bU(zeta)` satisfies
`bU(zeta) = -K zeta` with least-squares `K = 0.34925` — matching the renewal
constant `E[H+^2]/(2 E[H+] sigma) = 0.349235` to **five decimals**.  The
residuals `bU + K zeta` are `+-0.015` with no systematic `1/zeta` or `zeta^2`
piece (refined fits give `D/zeta ~ 0.008`, `E ~ -0.005`, negligible) —
consistent with `-K zeta` plus `O(m^{-1})`/fit noise.

**Reconciliation with the prior measurement.**  slc_proof_memo §3.2 measured
`beta_U ~ K(1/zeta - zeta)` — that was relative to the *linear* leading
`z/E[H+]` (dropping the renewal constant `c_+`).  The two are exactly related:
`V_asc(z) = z/E[H+] + c_+`, so expanding `U = (V_asc(z)/m)(1 - K zeta m^{-1/2})`
about the linear baseline produces the extra `c_+ E[H+]/(sigma zeta) = K/zeta`
piece, since

```
c_+ E[H+] / sigma = E[H+^2]/(2 E[H+] sigma) = K      (identity, exact).
```

Thus `beta_U^{linear} = K(1/zeta - zeta)` and `beta_U^{exact-V_asc} = -K zeta`
are the *same* physics; the `1/zeta` term is precisely the renewal constant
`c_+` contribution (confirming the mechanism guess in slc_proof_memo §3.2).

**Mechanism (ARGUED).**  The `-K zeta` term is the second-order fluctuation
correction.  Equivalently, `q_m`'s Gaussian factor sees an effective endpoint
shift `delta z = K sigma = E[H+^2]/(2 E[H+]) = 0.168525`:
`e^{-(z+delta z)^2/(2 sigma^2 m)} = e^{-zeta^2/2}(1 - K zeta m^{-1/2} + ...)`.
The `V_asc(z)` renewal factor stays at unshifted `z` (otherwise a `1/zeta`
piece would appear).  Note `delta z = E[H+^2]/(2 E[H+])` is exactly the
**mean residual life** of the ascending ladder-height law
(`E[H_{res}] = E[H^2]/(2 E[H])`), and `delta z ~ h_0 = 0.16802` only to 0.3%
(probably coincidence).  Physically this is the entropic-repulsion /
Bessel-drift correction of the killed bridge: surviving paths are biased
slightly upward, shifting the effective diffusive endpoint by the mean
ladder-height overshoot `E[H_{res}]`.  In the Wiener–Hopf expansion of §5,
`E[H+^2]` enters through `partial_theta^2 f_+(1,0)` / the second ladder-height
moment, which is where `K` should emerge.

### 3.3 Quasi-periodic factor   [NUMERICALLY — essentially absent at diffusive z]

The `(h,a)`-quasi-lattice walk has a quasi-periodic lattice factor
`P(frac(m rho), z)` in general (SL-D).  At an `O(1)` endpoint this is `O(1)`
relative; at a *diffusive* endpoint `z ~ sqrt m` the killed DP shows it is
**negligible**: after fitting `U*m/V_asc = A + b/sqrt m + c/m`, the residuals
vs `frac(m rho)` are `~1e-5` uniformly (no correlation with `frac(m rho)`).
So at diffusive `z`, `q_m` carries **no significant quasi-periodic factor** —
SL-C can be stated cleanly without it (the `O(1)`-endpoint quasi-periodicity
of SL-D does not propagate to the diffusive bulk).  This also means the exact
`V_asc(z)` used in `F` already absorbs the renewal function's own
quasi-periodic remainder `r(z) = V_asc(z) - z/E[H+] - c_+` (an `O(1)`-in-`z`
oscillation that would otherwise contribute an `O(m^{-1/2})` relative term).

### 3.4 The rigorous input — second-order killed pinned LLT   [ARGUED]

What remains to *prove* is precisely

```
U(m,z) = (V_asc(z)/m)[1 - K zeta m^{-1/2} + O(m^{-1})]   uniformly in zeta-compact,
```

equivalently the `O(m^{-1/2})` coefficient of the killed pinned kernel
`q_m(0,z)` at a diffusive endpoint beyond the free Edgeworth.  This is a
**bulk local CLT** (linear `V_+` regime, no boundary layer) — strictly easier
than the full Lemma R.  Three discharge routes, in order of directness:

**(i) Quasi-lattice extension of Denisov–Tarasov–Wachtel.**  For integer
lattice, DTW arXiv:2412.09145v2 Theorem 1 + Corollary 4 give exactly this
expansion with explicit `P_2(zeta), P_3(zeta)` (`beta_DW = P_3/P_2`).  The
proof is a Wiener–Hopf factorization of the killed pinned GF + singularity
analysis at `t=1`; the WH factors `f_±(t,theta) = E[t^{tau_±} e^{i theta H_±}]`
are lattice-agnostic (built from the ladder-height laws, identical for our
quasi-lattice walk).  The only lattice-specific step is the final Fourier
inversion / `(h,a)`-lattice extraction, which produces the SL-D quasi-periodic
factor — shown negligible at diffusive `z` (§3.3).  Hence the DTW computation
extends to our walk with bookkeeping changes only.  **ARGUED — routine in
principle (~8-12 pp), not yet written.**  Effective constants are available:
the two-point CF `phi` has explicit moments and `|phi(t)|<1-c t^2` off the
lattice, so all WH-factor expansions have effective error bounds.

**(ii) h-transform / Q-process chain LLT.**  `q_m(0,z) = (P^h)^m(0,z)/V_desc(z)`
where `P^h(x,y) = T(x,y) V_desc(y)/V_desc(x)` is the transient two-point chain
(the walk conditioned to survive forever).  Then
`U = (P^h)^m(0,z)/(V_desc(z) p_free)`; the `beta_U` expansion is equivalent to a
local CLT for `(P^h)^m` at `z ~ sqrt m`.  The chain has explicit kernel,
drift `~ sigma^2/x` (Bessel-3-type), and `zeta^2 e^{-zeta^2/2}` profile — a
concrete Markov-chain LLT, provable by Fourier/saddle methods for the explicit
two-point kernel.  **ARGUED (~5-8 pp).**

**(iii) `g`-coordinate integer lazy walk.**  In clearance coordinates
`g_t = J_t - minw(t)` (integer, killed at `<0`, fixed boundary), `U` is the
bridge survival of a *non-homogeneous* lazy walk with independent increments
`xi_s = B_s - q_s` (`B_s ~ Bern(rho)` iid, `q_s` the deterministic Sturmian
boundary-step sequence).  Independent but non-identical increments defeat the
classical Wiener–Hopf factorization; the bounded-discrepancy Sturmian `q_s`
makes it a small homogenizable perturbation.  **ARGUED — least direct.**

**No direct citation exists** for a *second-order* killed pinned LLT at
diffusive endpoints for a quasi-lattice walk: DTW 2412.09145 is integer-only;
Grama–Xiao 2509.14009 Thm 3.1 is `(h,a)`-lattice but first-order only
(rate `n^{-delta/8(3+delta)} log n`, giving `gamma<1/8` — insufficient);
Denisov–Wachtel EJP1467 expansions are span-1-lattice only.

---

## 4. Assembled `beta(zeta)`   [VERIFIED numerically]

Using the **exact `V_asc(z)`** baseline for `F` (which absorbs the renewal
constant `c_+` and the quasi-periodic remainder `r(z)`):

```
F(z,m) = V_asc(z) (2 pi sigma^2)^{-1/2} m^{-3/2} e^{-zeta^2/2} ,
beta(zeta) = beta_free + beta_U
           = kappa_3 (zeta^3 - 3 zeta)/(6 sigma^3)  -  K zeta
           = -0.0905 zeta^3 - 0.0779 zeta          (clean cubic, no 1/zeta)
```

Using the **linear** baseline `F = (z/E[H+])(2 pi sigma^2)^{-1/2} m^{-3/2}
e^{-zeta^2/2}` (fully explicit, drops `c_+`):

```
beta(zeta) = kappa_3 (zeta^3 - 3 zeta)/(6 sigma^3)  +  K (1/zeta - zeta)
           = -0.0904 zeta^3 - 0.078 zeta + 0.349/zeta .
```

The two differ only in where the `O(1)` renewal constant `c_+` sits — the
product `F(1+beta m^{-1/2})` is identical to the order needed.  For the
convolution (SL-B) either convention works; the exact-`V_asc` one gives the
cleaner cubic `beta`.  Note `beta` is **twist-insensitive** (the twist `a`
does not change the bulk/fluctuation structure), and the quasi-periodic
factor is common to `q, q~` and negligible at diffusive `z`, so `lam~ = lam`
and `Phi = q~/q = 1 + O(1/n)` — consistent with `gamma = 1`.

**Numerical `beta` table** (`bp = bpf + bU`, exact-`V_asc` baseline, m to
100000): `beta` is negative and decreasing, `~ -0.04` at `zeta=0.4` to
`~ -0.73` at `zeta=1.9`, matching `-0.0904 zeta^3 - 0.078 zeta` to ~0.02-0.03
(the excess is `O(m^{-1})` Edgeworth-2 / fit noise, largest at high `zeta`).

---

## 5. What remains for full rigor

The single analytic input is the `U` expansion (§3.2).  A complete proof is a
**second-order local CLT for the killed pinned kernel at a diffusive endpoint
for the `(h,a)`-quasi-lattice walk**, in the bulk (`V_+` linear) regime.  The
recommended program (route i):

1. Wiener–Hopf factorization of the killed pinned GF
   `G(t,theta;x,y) = sum_m t^m E_x[e^{i theta S_m}; tau>m]` — lattice-agnostic,
   WH factors explicit for the two-point walk.
2. Singularity expansion at `t=1` to second order in `(1-t)` — yields the
   killed pinned CF `E_x[e^{i theta S_m}; tau>m]` to `O(m^{-1})` relative.
3. `(h,a)`-lattice Fourier inversion at `z ~ sqrt m` — produces `F(z,m)` and
   the quasi-periodic factor (negligible here, §3.3).
4. Divide by `p_free` (Edgeworth, §2) to isolate `beta_U = -K zeta`; identify
   `K = E[H+^2]/(2 E[H+] sigma)` from the `E[H+^2]` term in the WH-factor
   expansion.

All steps are routine fluctuation theory / singularity analysis for an
explicit two-point walk; the quasi-lattice changes only step 3's bookkeeping.
Effective constants are feasible throughout (explicit CF, exponential moment
bounds).  Estimated ~8-12 pages — bounded technical work, not a research
obstruction.

---

## 6. Numerical artifacts (this session)

* `slc_rows_100k.npz` — killed pinned DP, 41 checkpoints `m in [20000,100000]`,
  `rows[i][w] = P(tau>m, j_m = w)`, `z = w - m rho` (script `slc_dp_big.py`,
  numba, ~142 s).
* `slc_rows_dense.npz` — 79 checkpoints `m in [800,32000]` (verified intact).
* `slc_decomp2.npy`, `slc_decomp_100k.npy` — `(zeta, bpf, bU[, bp])` tables.
* `slc_U_extract3.py`, `slc_U_extract4.py` — extraction scripts.
* `Hplus_first.npy` — 595457 ascending ladder heights (`E[H+]=0.2894359255`,
  `E[H+^2]=0.0975541329`).
* `slc_Vasc_big.npz` — `V_asc` renewal solve to `x=250`.
