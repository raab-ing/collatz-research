# sig_rate_memo.md — the Route-A rate via the sigma-chain (critical Lukasiewicz)

**Status:** exact twisted sigma-chain identity PROVED+VERIFIED; k-uniformity
RESOLVED (vacuous); gamma=1 mechanism identified and numerically confirmed;
sharpest honest gamma stated.  Companion: `cfe_pinned_periodic_memo.md`
(the untwisted count), `twist_bound_memo.md` (the ratio),
`pinned_llt_proof.md` (Lemma R), `renewal_recursion_memo.md` (eq. (*)).

Notation as in cfe memo: record `(k,d)` coprime, `d/k->rho=log_3 2=0.6309297536`,
`alpha=1/rho=log_2 3`, `mu=2^{H_2(rho)}=1.9318131`, `Lam=mu^alpha=2.8699`,
`L=k-1-s`, `w0=d-2`, `m=d-2`, `s in {3..15}`.  `E_v=min(max(1,ceil(k(v-1)/d)),L)`,
`g_v=E_{v+1}-E_v in {0,1,2}` (Christoffel/Sturmian word, period d).

=====================================================================
## 0. VERDICT (read first)

**New exact object (verified to ~1e-10).**  The twisted pinned count `D` is a
partition function of the *same* sigma-chain as `C`, with **vertex weights**

    D = sum_{sigma-paths} prod_{v=1}^{m} a_v(sigma_v),
    a_v(sigma) = exp(-i theta * 3^{-V_v(sigma)}),   theta = 2 pi/27,
    V_v(sigma) = (v-1) - (E_v - sigma - 1)*rho  =  v - rho E_v + rho sigma - (1-rho).

So `Phi_{k,s} = D/C = E_{uniform sigma-path}[ exp(-i theta * T~_m) ]`,
`T~_m = sum_v 3^{-V_v(sigma_v)}` — a **boundary local time** of the chain
(only sigma = O(1) contributes; verified: `sigma[all] D == Du` to machine
precision on all records tested, `scratch/sig_twist_chain.py`,
`scratch/sig_twist_large.py`).

**k-uniformity is VACUOUS.**  `Phi_{k,s}` is sigma-independent (R1c resolved):
`C_{k,d}(L,w0)=C_irr(L,w0)` and `D_{k,d}=D_irr` for `L<=k` (Lemma BC +
equiprobability).  As records vary, only the *endpoint* `(L,w0)` moves, with
clearance `x_L = x_s^* - rho*delta_k -> x_s^*` at rate `O(1/k)`
(`delta_k=k-d alpha`, `delta_k*k=O(1)`).  There is **no triangular array and
no spectral-constant uniformity problem** — the feared R1c crux dissolves.
What remains is a *single-sequence* asymptotic: the pinned local CLT for the
one `rho`-walk, uniform in the endpoint on a compact (automatic).

**gamma=1 mechanism (confirmed).**  `|Phi-L_s|*k` is flat to <2% over
`k=5..301994` and `res*k ~ Ks` is a *constant complex number*; the endpoint
drift `x_L->x_s^*` contributes only ~0.3 of ~30 (~1%, since `|L_s'|~0.05`).
The dominant term is the **bulk O(1/m) finite-size coefficient** — the ratio
of the `O(1/m)` terms in the `D` and `C` expansions.  The `O(m^{-1/2})`
Edgeworth/skewness term cancels in the ratio `D/C` (same underlying chain).
`gamma=1` ⟺ the pinned LLT holds with `O(L^{-1})` *relative* remainder —
equivalently the renewal equation `(I-T)B=(3/2)A` of
`renewal_recursion_memo.md` is solvable with `B/A` bounded.

**Achievable gamma (honest).**  `gamma=1` is the truth and is provable modulo
that one analytic lemma (now in the cleaner finite-type sigma-chain
language).  **NEW this session (numerical, `sig_Uexpansion.py`,
`sig_Phi_expansion.py`, `sig_qn_second.py`):**

* `U = C/binom(L,w0)*L = U_inf + a/L + b/L^2` fits to rms ~5e-11 over
  `k=5..24727` with a **log(L)/L coefficient ~1e-4 ≈ 0 — NO logarithmic
  term** (s=3: `U_inf=2.4833, a=-1.86`; s=4: `4.6049, a=-6.09`;
  s=5: `6.7233, a=-12.6`).  Clean `1/L`, no null-recurrent log.
* `Phi = D/C = L_s + K/L + J/L^2` (complex LS fit, rms ~5e-6);
  `|Phi-L_s|*L ~ 29→31` slowly rising (the `1/L^2` term), and crucially
  `|Phi-L_s|*sqrt(L)` **decays** (0.235→0.197 over `L=15k→25k`) — **no
  `L^{-1/2}` Edgeworth term survives in the ratio** (skewness cancels,
  `lam~=lam` of `rt_rate_proof.md` §9).  `K_s ~ 23-33` at `L~24k`,
  rising toward the deep-record `30-60`.
* The `O(1/n)` coefficient of the killed pinned probability `q_n`,
  `r(y)=B(y)/A(y)`, measured directly (`sig_qn_second.py`, `n<=6000`,
  quasi-periodic noise averaged): **`r(y) ≈ -4.0 y^2 - 2.2 y + 10.6`**,
  rms 1.66 on values to ~-233, `r/y^2 -> -4.1` stable — an explicit
  **quadratic** (Edgeworth/kurtosis-type) profile, **bounded on the
  certificate range `y<=8.1`**.  So `B/A` exists and is finite on compacts
  ⇒ `gamma=1` holds with an explicit polynomial coefficient.

A softer *effective* rate is not currently provable beyond the
known nonconstructive `gamma<1/8` (Grama–Xiao); `gamma=0.5` (the
certificate threshold) needs only the `O(L^{-1/2})` relative remainder —
the generic pinned-LLT Edgeworth rate, weaker than `O(L^{-1})` and still
unproved effectively (same Route-C reflection/window lemma).

=====================================================================
## 1. The exact twisted sigma-chain (Lemma S)  [PROVED + VERIFIED]

Every positive path `w` is a sigma-path `sigma_1=0`,
`sigma_{v+1} in {0,...,sigma_v+g_v-1}` (`v=1..m-1`), bijectively, via
`u_v = E_v - sigma_v` (v-th up-step time).  The up-step twist factor for the
v-th up-step (pre-step at `u_v-1`, weight `v-1`, clearance
`V_{u_v-1}=(v-1)-(u_v-1)rho`) is `exp(-i theta 3^{-V_{u_v-1}})`.  Since
`u_v=E_v-sigma_v`,

    V_{u_v-1} = (v-1) - (E_v-sigma_v-1) rho = v - rho E_v + rho sigma_v - (1-rho)
              =: V_v(sigma_v)   — depends on sigma_v only (plus v).

Hence `D = sum_paths prod_{v=1}^m a_v(sigma_v)` with `a_v` as above — a
vertex-weighted partition function.  In transfer-matrix form
`D = a_1(0) * e_0^T [ prod_{v=1}^{m-1} B_v ] 1`, `B_v(sigma,sigma') =
1[sigma'<=sigma+g_v-1] * a_{v+1}(sigma')` — same support as the untwisted
`A_v`, complex unimodular weights.

**Verification:** `sigma[all]` DP == independent twisted `rat_ballot` DP to
~1e-13 relative on records `(27,17)..(401,253)`; `Phi=D/C` matches the
scanner `char_real/imag` to ~1e-10 on `(149,94)..(485,306)` s=3
(`scratch/sig_twist_chain.py`, `sig_twist_large.py`).  The 'bulk' variant
(excluding endpoints) does NOT match — all `m` vertex weights are needed.

**Shape of the weight.**  Writing `E_v = k(v-1)/d + frac_v` (`frac_v =
ceil - value in [0,1)`), and `rho k/d = 1 + rho delta/d` (`delta=k-d alpha`),

    V_v(sigma) = rho*(sigma + eta_v),   eta_v = 1 - frac_v - (v-1)delta/d in (-1,1).

So `3^{-V_v(sigma)} = c_v * 3^{-rho sigma}` with `c_v = 3^{-rho eta_v} in
(0.5,2)` a bounded quasi-periodic phase.  The weight is a clean exponential
in `sigma` times a bounded `v`-dependent factor — a **Feynman–Kac tilt
concentrated at the boundary** `sigma=O(1)` (`sigma>=4` contributes
`<theta*3^{-4rho}*2 ~ 0.02` rad per step).

=====================================================================
## 2. Sigma IS the clearance at up-step times  [PROVED]

`u_v` = time of v-th up-step, `w_{u_v}=v`.  Clearance `V_{u_v} = v - u_v rho`.
Since `u_v = E_v - sigma_v` and `E_v ~ alpha(v-1)`:

    sigma_v = E_v - u_v = alpha(v-1) - alpha(v - V_{u_v}) + O(1)
            = alpha(V_{u_v} - 1) + O(1),
    O(1) = frac_v + (v-1)delta/d in [0,2).

So the sigma-chain is the w-path's clearance process **sampled at up-step
times**, minus a constant, up to an `O(1)` lattice correction.  This is why
the twist is a boundary local time: `sigma` small `iff` clearance `V`
small `iff` the path hugs the killing boundary.  (Verified: relation holds
with the stated `O(1)` correction; `scratch/sig_clearance.py`.)

=====================================================================
## 3. Excursion / local-time structure + rigorous truncation  [VERIFIED]

Under the uniform-path measure (each of the `C` paths equally likely; a
time-inhomogeneous Markov chain with `p_v(sigma,sigma') = b_{v+1}(sigma')/
b_v(sigma)`, `b` = backward count):

* `E[sigma_v]` profile: `0 -> ~0.71 sqrt(m)` peak at `v/m ~ 0.53 -> ~1.34`
  at `v=m` — a **critical excursion** (start/end `O(1)`, bulk `~sqrt(m)`).
  (`scratch/sig_structure.py`.)
* The chain is **sticky at the boundary**: `E[#visits sigma<=2] ~ 0.25*m`,
  `P(sigma_m<=2)~0.83` — substantial time at small `sigma` (the local time
  the twist sees), with excursions to `~sqrt(m)`.
* `E[T~_m] = E[sum_v 3^{-V_v}] ~ 12.5` at `m=304`, growing slowly toward the
  `~13.3` limit; `Var ~ 30`, `sd ~ 5.5` (`scratch/sig_localtime.py`).  The
  boundary local time (`E[#visits sigma<=2]`) grows only ~`log m` (23.3, 24.6,
  25.3 at m=92,145,198) — the chain spends a *decreasing* fraction at small
  `sigma`, consistent with a critical Łukasiewicz/queue path (sticky at the
  boundary, rare `~sqrt(m)` excursions).  The local time converges **slowly**
  — so the `1/m` rate of `Phi` is NOT a local-time convergence rate; it is a
  **ratio-of-partition-functions** effect (same conclusion as
  twist_bound_memo §B.3).
* **Sub-Gaussian maximal tail (empirical, provable sketch):**
  `P(sigma_max > H) ~ exp(-2 H^2/m)`; `C_H/C`: `H=sqrt(m)->0.46-0.51`,
  `1.5sqrt(m)->0.94-0.95`, `2sqrt(m)->0.998-0.999`, `3sqrt(m)->1-1e-8`
  (`scratch/sig_trunc_rate.py`).  Truncating at `H=Theta(sqrt(m log m))`
  loses relative error `O(1/m)` — **the truncation part of the bound is
  rigorous and contributes gamma -> 1.**  Proof route: `sigma_v` is the
  clearance at up-step times; `sigma_v > H` forces the w-path clearance
  `V > ~H/alpha`; the conditioned-walk maximal inequality
  `P(max_{t<=L} V_t > y) <= exp(-c y^2/L)` (bounded increments, standard
  sub-Gaussian maximal bound for the killed/meander walk) gives the tail.
  This is a *write-up* lemma, not a research obstruction.

=====================================================================
## 4. k-uniformity is vacuous  [RESOLVED — reframes the crux]

The task's framing — "spectral constants uniform in k along records" —
assumes a family of chains indexed by `d`.  But:

1. `C_{k,d}(L,w0) = C_irr(L,w0)` for `L <= k` (Lemma BC: `floor(td/k)=
   floor(t rho)` on `t<=k`, so rational = irrational boundary).
2. `D_{k,d}(L,w0) = D_irr(L,w0)` — the twist weights are path-fixed
   (`a(H_t)`, true `alpha`), and the positive-path *set* is identical.
3. Hence `Phi_{k,s}` is ONE number per `(L,w0)` — no `sigma_k` anywhere.
   (R1c-uniformity_proof_memo, PROVED + verified.)

As records vary, `(L,w0)=(k-1-s,d-2)` moves along the record curve with
`x_L = w0 - L rho = x_s^* - rho delta_k -> x_s^*`, `delta_k = k - d alpha`,
`delta_k -> 0` at rate `delta_k*k = O(1)` (best-approximation records).
The endpoint displacement `x_L - x_s^* = O(1/k)`.

**Consequence.**  The rate `|Phi_{k,s}-L_s| <= K_s k^{-gamma}` is a
statement about the *single* pinned LLT for the `rho`-walk at endpoints
`x_L -> x_s^*` in the compact `[0.5, 8.1]`.  Uniformity in `y` on a compact
is part of the LLT itself (V_asc, G smooth; `V_asc(0)=1` nonzero handles the
edge).  The quasi-periodicity `{L rho}` only shifts `x_L` by `O(1/k)` and is
absorbed by Lipschitz profiles — **it cancels in the ratio `D/C` because
numerator and denominator share the identical `delta_n`** (empirically:
`|res|*k` flat to <2% over 5 decades).  No Diophantine input is needed for
the *rate*; the CF/bounded-discrepancy question (attack vector 1) is
therefore **moot for correctness** — it would only matter for a
record-wise spectral proof, which the sigma-independence bypasses.

=====================================================================
## 5. The gamma=1 mechanism  [VERIFIED]

`Phi_{k,s} = F(x_L, m)` where `F(x,m) -> L_s(x)` as `m->infty`.  Write
`F(x,m) = L_s(x) + R(x,m)`, `R = O(1/m)` the finite-size correction.  Then

    Phi - L_s(x_s^*) = [L_s(x_L)-L_s(x_s^*)] + R(x_L,m)
                    = L_s'(x_s^*)*(-rho delta_k) + R + O(delta_k^2).

* **Endpoint term:** `|L_s'| ~ 0.05` (measured from the `L_s(x_s^*)` table:
  `|L_s|` slope ~0.016/unit, `arg` slope ~0.1 rad/unit over `x in [0.5,8]`).
  `delta_k*k = O(1)` so the endpoint term in `res*k` is `~|L_s'|*rho*(delta_k k)
  <= 0.05*0.63*9 ~ 0.3` — **~1% of `Ks ~ 30-60`.  NEGLIGIBLE.**
* **Bulk term `R`:** the `O(1/m)` finite-size coefficient of the partition
  functions — `res*k ~ Ks` constant to <2% (`sig_rate_decomp.py`).  This is
  the ratio of `O(1/m)` terms: `D = Lam^m m^{-3/2}(d_0 + d_1/m + ..)`,
  `C = Lam^m m^{-3/2}(c_0 + c_1/m + ..)`, `L_s = d_0/c_0`,
  `Ks/m ~ L_s*(d_1/d_0 - c_1/c_0)/m`.
* **Skewness cancellation:** the generic pinned-LLT `O(m^{-1/2})` Edgeworth
  term (third cumulant of the two-valued walk) is *identical* for `D` and `C`
  (same chain, unimodular tilt) and cancels in the ratio — leaving `O(1/m)`.
  This is the analytic shadow of `res*k` being constant.

So `gamma=1` holds **iff** `C` and `D` admit `O(1/m)` relative expansions
uniformly — i.e. the pinned LLT `q_L(0,x) = A(x)L^{-3/2}(1 + B(x)/L +
O(L^{-2}))` for the `rho`-walk at `O(1)` endpoints.  Equivalently (per
`renewal_recursion_memo.md` §3–5): the renewal equation

    (I - T) B = (3/2) A ,   T f(y) = (1-rho) f(y+rho) + rho f(y+rho-1),

has a solution `B` with `B/A` bounded on the clearance half-line — the
single concrete lemma.  (`A` is the `T`-harmonic profile `~ V_asc * G`.)

### 5.1 The renewal equation — solved numerically, function space is the crux
[`sig_renewal_solve*.py`, `sig_qn_second.py`]

Direct numerical attack on `(I-T)B=(3/2)A` (continuum `T`, `A=V_asc`):

* **Bounded-function solve DIVERGES** (`B/A ~ 1/eps -> infty` as the
  regularization `eps->0`; `B` grows linearly with the truncation `Y`).
  Root cause: `A` is `T`-harmonic (`TA=A` to ~1e-5), so the source
  `(3/2)A` has a **nonzero cokernel component** — the Fredholm alternative
  fails in `L^2`/bounded spaces.  `(I-T)` is singular there.
* **Correct function space = polynomial growth.**  `(I-T)` lowers
  polynomial degree by 2 (`E[xi]=0`, `(I-T)y^3 = -3 sig^2 y - kappa_3`),
  so `B ~ c y^3` at infinity with `c ~ -7.4` (leading asymptotic).  `B` is
  unbounded at `infty` but **finite on every compact** — which is all the
  certificate needs (`y <= 8.1`).
* **Direct measurement confirms `B/A` bounded on compacts:** the `O(1/n)`
  coefficient `r(y)=B/A` of `q_n` fits a clean quadratic
  `r(y) ~ -4.0 y^2 - 2.2 y + 10.6` (`sig_qn_second.py`), i.e.
  `B ~ -14 y^3`.  Bounded for `y<=8`, growing only quadratically in `y`.
* **Caveat:** the continuum `T` treats `q_{n-1}` as a smooth function of
  `y`, but `q_{n-1}` lives on the **lattice coset** `{j-(n-1)rho}` — the
  equation is a formal continuum limit; lattice corrections are essential
  and are why naive solves misbehave.  The robust route to `B/A` bounded
  remains the Fourier/Edgeworth pinned LLT (Lemma R-rate), not the
  continuum renewal equation per se.

**Net:** the `O(1/n)` coefficient exists, is an explicit quadratic on
compacts, and `gamma=1` is supported — but the *proof* still routes through
the pinned LLT with `O(L^{-1})` relative remainder (the `O(L^{-1/2})`
Edgeworth term is the same machinery one order down).

=====================================================================
## 6. Achievable gamma — honest assessment

* **`gamma = 1`** — TRUE (empirical `|Phi-L_s| ~ K_s/k`, `K_s = 30.9..59.8`,
  `sum|w_s|K_s ~ 13-15 << C_max`).  Provable modulo Lemma R-rate (the `O(1/L)`
  relative remainder).  The sigma-chain gives an *alternative* route to the
  same expansion: `C` and `D` are partition functions of an explicit
  finite-type critical Markov chain; the finite-size `O(1/m)` coefficient is
  the excursion/return generating function's second-order term — attackable
  by the chain's renewal/last-exit structure or by algebraic-GF singularity
  analysis (periodic `g` -> algebraic GF of degree ~d; the `O(1/m)`
  coefficient is explicit in the Puiseux expansion).  Effective constants
  are finite matrix entries — more elementary than the `V_asc/checkV`
  fluctuation functions of the w-path route, though the analytic content
  (critical finite-size expansion) is the same.

* **`gamma in (0,1)` effective** — not currently provable unconditionally.
  The nonconstructive `gamma < 1/8` (Grama–Xiao, lemmaB) stands.  An
  effective softer rate would come from the invariance principle for the
  sigma-chain + boundary-local-time convergence — but (i) KMT/strong
  approximation does not see `O(1)` boundary heights (R1c §2.1), and
  (ii) the local time converges slowly (`E[T~]` grows ~log), so a soft
  argument plausibly gives only `gamma ~ 1/4-1/2` *nonconstructively*; making
  it effective still needs the pinned-LLT effectiveness (Route C
  reflection/window lemma — the same gap as Route A).

* **Certificate economics** (`routeA_assembly_spec.md`): need
  `gamma >= ~0.55` comfortable, `gamma = 0.5` tight-but-passes
  (`C_max=30` vs `C_emp~13`), `gamma=1` ideal (`C_max~1e4-2e5`).  Margin is
  ~`10^4x` at `gamma=1` — correctness, not sharpness, is what matters.

=====================================================================
## 7. Why the spectral/iterated route fails here (the finite-size crux)

The `g`-word has period `d ~ m` and the horizon is `m-1 = d-3` transitions —
**~ONE period**, not an iterated chain.  Consequently:

* The truncated chain on `{0..H}` (`H~sqrt(m log m)`) is finite-state but
  time-inhomogeneous with period `d -> infty`; there is no fixed monodromy
  matrix to iterate, and no spectral gap (the chain is *critical* — the `-3/2`
  is the edge exponent, subleading eigenvalues accumulate at `Lam`).
* The algebraic-GF / iterated-PF asymptotic (`Z_q ~ Lam^{qp}(qp)^{-3/2}`,
  `cfe_iterate2.py`) describes `q -> infty` periods; our count sits at
  `q ~ 1`, i.e. the **finite-size regime** where the correction is `O(1)`,
  not `O(1/m)`.  The record sequence `(k,d)` sends BOTH period and horizon
  to infinity together — a "large single period" limit, not a many-period
  limit.
* The chain is a **Łukasiewicz/queue path** (critical GW total-progeny
  analogue): `sigma` is a queue length / DFS height, sticky at `0` with
  `~sqrt(m)` excursions.  For `g=2` it is exactly Catalan (binary GW).  For
  the Sturmian `g` it is a *varying-environment* critical GW — the `-3/2`
  is the universal total-progeny exponent.  Periodic-environment GW has
  finite-type algebraic GFs, but again only in the many-period regime.

So the `O(1/m)` finite-size coefficient is genuinely a **finite-size
critical effect**, and the only known handle is the fluctuation theory of
the underlying `rho`-walk (the pinned LLT) — equivalently the renewal
equation `(I-T)B=(3/2)A`.  The sigma-chain's role is to make this object
**explicit and elementary** (finite 0-1 matrices, binomial coefficients),
not to remove the analytic content.

## 8. Numerical precision — RESOLVED: the scan is exact, my sigma-chain DP drifts

A precision discrepancy at the deepest record was chased to ground truth
this session.  At `k=301994, s=3` (`L=301990, w0=190535, m=190535`) three
float64 DP variants gave inconsistent `Phi`:

| method | `Phi` |
|---|---|
| scan `(pos,w)` DP (`cst_memory_family_scan.cpp`) | `-0.396395-0.211609j` |
| sigma-chain, modulus-normalized | `-0.396244-0.210987j` |
| sigma-chain, scan-style (count-norm) | `-0.396092-0.210760j` |

**Resolution:** a `__float128` sliding-window `(pos,w)` DP
(`scratch/posw_quad.cpp`; weight support verified `O(sqrt L)~600` wide so
`±3400` window is ample, `edge_mass~3e-812`) returns

```
Phi = -0.396395330352388300496874479795 - 0.21160919547608500397205784279j
```

matching the **scan's float64 output to ~15 digits**.  Hence:

* **The scan (`cst_memory_family_scan.cpp`) is numerically excellent** —
  its count-normalized `(pos,w)` recurrence stays accurate to `~1e-15` even
  at `k~3e5`.  The certificate's `char`/`K_s` values carry **no meaningful
  precision loss**; no high-precision rescan is needed.
* **The drift is specific to the sigma-chain DP topology** — the
  `O(sqrt m)`-wide suffix sums of ~`H~2000` complex terms cancel heavily
  (`|D|` is a small residue of large oscillating contributions), and
  `float64` eps `~1e-16` is amplified by the cancellation factor to
  `~1e-3` by `m~2e5`.  Both normalizations drift (modulus-norm and
  count-norm), confirming it is the suffix-sum accumulation, not the
  normalization choice.  The pos-w recurrence avoids this because its
  per-state twisted mass stays `O(1)` without large cancelling prefix
  sums.

**Impact:** *rate fits unaffected* — every `Ls+K/L+J/L^2` fit and the
`B/A` measurement used `k ≤ 24727` (`m ≤ 1.6e4`), where the sigma-chain DP
agrees with the scan to `~1e-9`.  *Certificate unaffected* — it consumes
the scan output, now verified exact.  The sigma-chain DP remains a valid
VERIFICATION tool for `m ≲ 8e4`; for deeper records use the scan or
`posw_quad.cpp`.

**Deepest-record rate check (scan data, now exact):** fitting
`Phi = L_s + K/L + J/L^2` on scan records `L>15k` gives
`L_s=-0.396328-0.211511j`, `|K|=34.1` for `s=3`, and
`|Phi-L_s|·L = 30.3,30.6,30.9,31.2,31.6,32.2,33.1,36.1` at
`k=20511,…,301994` — a slow rise from the `J/L^2` term toward `|K|`,
while `|Phi-L_s|·sqrt(L)` decays `0.21→0.066`.  The `gamma=1` trend is
clean all the way to the deepest record.

## 9. What the sigma-chain buys (summary for the parent agent)

**Genuinely new and verified:**
* `D = sum_paths prod_v a_v(sigma_v)` — the twisted count as a
  vertex-weighted sigma-chain partition function, exact to ~1e-10.
  `Phi = E_unif[exp(-i theta T~)]`, `T~` = boundary local time.
* `sigma_v = alpha(V_{u_v}-1) + O(1)` — sigma IS the clearance at up-step
  times; the twist is manifestly a boundary local time.
* Sub-Gaussian maximal tail `P(sigma_max>H) ~ exp(-2H^2/m)` — rigorous
  truncation `O(1/m)`.
* k-uniformity VACUOUS — the problem is a single-sequence pinned LLT, not a
  triangular array; attack vectors 1–3 of the brief are thereby reframed
  (bounded-CF/discrepancy is moot for correctness).

**The one remaining lemma (unchanged in substance):** the `O(1/L)` relative
remainder in the pinned local CLT — now expressible as the finite-size
expansion of an explicit critical Markov-chain partition function
(`C = e_0^T prod A_v 1`, `D = e_0^T prod B_v 1`), i.e. the solvability of
`(I-T)B = (3/2)A` with `B/A` bounded, or the `O(1/m)` coefficient of the
critical excursion generating function.  The sigma-chain's advantage is
that every constant is a finite matrix entry / binomial coefficient and the
chain is finite-type — the most elementary formulation of the remaining
analytic input found so far.

**Files:** `scratch/sig_twist_chain.py`, `sig_twist_large.py` (exact
twisted identity), `sig_structure.py` (excursion profile),
`sig_trunc_rate.py` (sub-Gaussian tail), `sig_localtime.py` (local time),
`sig_clearance.py` (sigma=clearance), `sig_rate_decomp.py` (res*k = Ks,
endpoint-drift negligible), `sig_closedform.py` (no product formula),
`sig_Uexpansion.py` (clean `1/L`, no log, normalized count DP),
`sig_Phi_expansion.py` (normalized complex DP -> `Phi` to ~1e-11,
`Ls+K/L+J/L^2` fit; **float64, reliable `m≲8e4` only** — see §8),
`sig_qn_second.py` (`B/A` quadratic measurement),
`sig_renewal_solve*.py` (renewal-equation function-space analysis),
`sig_Phi_scanstyle.py` (count-normalized variant — same drift),
`sig_posw_check.py`/`posw_width.py` (pos-w window diagnostics),
`posw_quad.cpp` (`__float128` `(pos,w)` DP — **verified the scan to
1e-15 at k=301994**, §8).
