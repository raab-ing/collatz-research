# det_pllt — determinant/enumeration route for the pinned-count `O(1/L)`

**Status: investigation complete.**  Verdict up front:

* **NEW structural result (verified): the quasi-periodic ENVIRONMENT freezes
  completely at records.**  The deadline sequence is *record-independent*:
  `E_v = min(bitlen(3^{v-1}), L)` — the Beatty/Sturmian sequence of the
  *irrational* slope `alpha = log_2 3`, truncated at `L`.  `C(L,w0)` depends
  on the record `(k,d)` only through `(m = d-2, s)`.  Zero interior defects on
  all 37 known records (exact arithmetic).  Tail length `F_s = floor((s+1)rho)-2`
  is an exact closed form.  `c_s` (the `O(1/L)` coefficient) is
  record-independent to ~1e-5.
* **But the `O(1/L)` still reduces to the SAME critical-fluctuation wall** as
  the killed-walk LLT — now in its cleanest possible form (a *fixed*,
  non-quasi-periodic-lattice critical chain).  No product formula, no periodic
  sandwich, annealed rate `!=` quenched rate: the shortcuts are ruled out.
* **Net sharpening:** the quasi-periodic *lattice* factor that obstructs the
  LLT route (`P(frac(n rho))`) is **absent** in the sigma-chain formulation —
  the only quasi-periodicity left is the (frozen) Sturmian environment word.
  The remaining sub-lemma is a second-order expansion of ONE explicit
  partition function per `s` — genuinely the same fluctuation content, but
  with all environment/lattice quasi-periodicity already quotiented out.

Companion scripts (all `scratch/detpllt_*.py`, this session):
`detpllt_probe1..18.py`.  Prior: `cfe_pinned_periodic_memo.md`,
`det_rate_memo.md`, `quasiperiodic_factor_note.md`, `slc_proof_memo.md`.

Notation: `rho = log_3 2 = 0.6309297536`, `alpha = 1/rho = log_2 3 = 1.5849625`,
`mu = 2^{H_2(rho)} = 1.9318131`, `Lam = mu^alpha = 2.839514`, `m = d-2`,
`L = k-1-s`, `s in {3,...,15}`.

=====================================================================
## 1. FROZEN ENVIRONMENT — the new exact fact  [VERIFIED]

### 1.1 Statement

For every record `(k,d)` (all 37 in `det_records_kd.json`, `k` up to
301994, checked with 120-digit arithmetic — `detpllt_probe4.py`):

    ceil(k(v-1)/d) = ceil(alpha (v-1))      for ALL v = 1,...,m = d-2.

Hence the deadlines satisfy

    E_v = min( ceil(alpha (v-1)), L )  =  min( bitlen(3^{v-1}), L ),

**completely independent of `(k,d)`** — the record enters `C` only through
`m = d-2` and the clamp level `L = k-1-s`.

`bitlen(3^{v-1})` is exact: `ceil(alpha(v-1)) = ceil(log2(3^{v-1})) =
bit_length(3^{v-1})` since `3^{v-1}` is never a power of 2 (for `v>=2`;
`v=1` gives 1 both ways).  This makes the frozen environment *fully explicit*
— no `alpha` needed.

### 1.2 Why it holds (defect analysis)

`ceil(k(v-1)/d) > ceil(alpha(v-1))` iff an integer lies in
`(alpha(v-1), k(v-1)/d]`.  Since `k(v-1)/d - alpha(v-1) = (v-1)·delta/d`
with `delta = k - d·alpha > 0`, a defect at `j = v-1` requires

    frac(alpha·j)  >  1 - j·delta/d      (window width < delta).

For CF-convergents/semiconvergents `delta = O(1/d)`, so the window is
`O(j/d^2)`; by the three-distance theorem `{frac(alpha j): j=0..d-1}` is a
near-uniform grid, and the number of `j` with `frac(alpha j)` in the window
is `O(delta·d) = O(1)` — empirically **zero** on all 37 records (the record
family appears to avoid the Diophantine near-misses; a proof for the full
family needs the specific CF data of `alpha = log_2 3`, which is
transcendental — its CF is not explicitly known).  **Even if `O(1)` defects
occur they are amplitude-harmless**: a single `±1` deadline change moves `C`
by a bounded factor (`detpllt_probe8.py`: `C'/C in [0.93, 1.01]`, ~1% per
defect, position-dependent) — absorbed into the `O(1)` amplitude `A_s`, not
the rate or the `O(1/L)` structure.

### 1.3 Consequences (all verified)

* **`C = C(m,s)` exactly.**  `detpllt_probe3.py`: sigma-chain count under the
  frozen `E*_v = min(bitlen(3^{v-1}), L)` equals the record count on every
  tested case (the `E`-sequences are *identical*, so the counts are trivially
  equal once §1.1 holds).
* **Flat tail length is exact:** `F_s = #{v<=m : ceil(alpha(v-1)) > L} =
  floor((s+1)·rho) - 2` — verified identical across 3 records for all
  `s=3..15` (`detpllt_probe7.py`): `F = [0,1,1,2,3,3,4,4,5,6,6,7,8]`.
  (Derivation: `E*_v > L` iff `v-1 > L·rho ≈ d-(1+s)rho`.)
* **`c_s` record-independent:** per-`s` fit `M/NORM = K_s + c_s/L` over 5 deep
  records (`k>=22619`) leaves rms `1e-5..2e-5` (`detpllt_probe5.py`) — i.e.
  the quasi-periodic phase `frac(L·rho)` contributes *nothing detectable* at
  `O(1/L)` in `C` itself (cf. `quasiperiodic_factor_note.md`, which found the
  same for the killed-walk ratio).
* **Universal offset:** `L - alpha·m -> 2·alpha - 1 - s = 2.1699 - s`
  (`= O(1)`, `s`-dependent).  So `C(m,L)` along records is a one-parameter
  family `C(m; c_s)` — the certificate needs the asymptotic for `L =
  alpha·m + c` with `c` in the bounded range `{-0.83,...,-12.83}`.
* **Amplitude ratios are `m`-independent:** `log C(s) - log C(s')` is constant
  in `m` to ~1e-3 (`detpllt_probe15.py`) — `A_s/A_{s'}` exact.

### 1.4 The quasi-periodic oscillation that remains — and its phase is ALSO frozen

The sigma marginal `P_v(sigma)` is *not* stationary in `v`: `P(sigma=0)`
oscillates `0.30 <-> 0.43` with period `~m/2` (`detpllt_probe14.py`) — the
CF-hierarchical (substitution) structure of the Sturmian word sampled over
one Diophantine period.  This is *internal* to the count and integrates out
in `C(m,s)`.

**Both quasi-periodic phases freeze at records** (verified, `python` check):
the *endpoint* phase `frac(L·rho) -> a_s = frac(1-(1+s)rho)` (prior note) AND
the *environment-truncation* phase

    frac(alpha·m) = frac(alpha(d-2)) = frac(k - delta - 2alpha)
                  -> frac(-2alpha) = 0.830075      (delta = k-d·alpha -> 0),

converging monotonically at rate `O(1/m)` (records give `0.8289 -> 0.830075`).
So `C(m,s)` samples the *fixed* Sturmian environment at a *fixed* Diophantine
phase — any quasi-periodic modulation of the count itself is constant along
records and absorbed into `A_s`.  This is the cleanest possible sampling:
the record subsequence sees a single point of the `(endpoint-phase,
environment-phase)` torus per `s`.

=====================================================================
## 2. The object in cleanest form — and where `-3/2` lives

Frozen environment + sigma-chain (`cfe` §1.3):

    C(m,s) = #{ sigma_1=0 ; sigma_{v+1} in {0,...,sigma_v + g*_v - 1} },
    g*_v = ceil(alpha(v+1)) - ceil(alpha v)  in {1,2}   (Sturmian, ~58.5% 2s),
    last ~F_s steps have g=0 (flat drain),  sigma_m free.

* **Sigma marginal is concentrated at {0,1,2,3}** (stationary-ish,
  `P(0)~0.30-0.32`, `P(1)~0.30-0.32`, `mean~1.3`, `P(>5)~1.5%`,
  `P(>12)~3e-5`) — `detpllt_probe11b/14.py`, identical at `m=251` and
  `m=3629`.  The bulk of the count is a *finite-state* critical chain.
* **The `-3/2` lives in rare diffusive excursions** to `sigma ~ sqrt(m)`:
  truncation ratios `C_H/C` (`detpllt_probe13.py`, log-space DP, `m=3629`):
  `H=40 -> 5.8e-3`, `H=60 -> 0.28`, `H=80 -> 0.75`, `H=120 -> 0.995`,
  `H=160 -> 1.0`.  Effective state space `H_eff ~ 2.3-2.5·sqrt(m)`
  (`H~40` at `m=251`, `H~140` at `m=3629`).  Tail loss fits
  `exp(-c H^2/m)`, `c~2` — sub-Gaussian, diffusive.  **This is exactly the
  killed-walk fluctuation scale — the sigma-chain IS fluctuation theory in
  disguise** (confirms `cfe` §4.4).
* **`-3/2` verified cleanly:** `log C - m·log Lam` grows at slope `1.50`
  per `ln m`-ratio across all `s` (`detpllt_probe15.py`): e.g. `s=3`,
  `m=2964 -> 15599`: `-12.79 -> -15.28`, `Delta=2.49`, `ln(m-ratio)=1.658`,
  slope `=1.503`.  `log C/m -> log Lam = 1.04363` from below.
* **Amplitude:** `C ~ Lam^m m^{-3/2} A_s`, `log A_3 ~ -0.80` (`A_3~0.45`,
  includes `u_c^{-x_s*} V(x_s*)` and lattice factors).  `A_s/A_{s'}` exact
  in `m`.

=====================================================================
## 3. Approaches tried — honest results

### 3.1 Flagged Schur / product formula — NEGATIVE (confirms det_rate)

* No product/closed form (prior agent's evidence stands: large prime
  factors, quasi-periodic leading-minor ratios, cycle lemma fails).
* The flag `a_j = E*_j - j + 1 ~ (alpha-1)(j-1)` is *linear in j* but
  *aperiodic* (Beatty) — the flagged Schur `s_{(1^m)}` with Beatty flags has
  no hook-length/product degeneration (not a ribbon/rectangle; matching
  `det[h_{lambda_i-i+j}(1^{b_j})]` fails as before).
* Determinantal/OP asymptotics (Johansson/Baik-Deift-Johansson "watermelon"
  edge) apply in principle but inject the aperiodic flag into the symbol —
  same natural-boundary obstruction, now *without* the lattice-phase excuse
  (the environment is fixed; the obstruction is the critical edge itself).

### 3.2 Periodic majorant/minorant sandwich — IMPOSSIBLE (new, clean)

The chain count `C(g)` is monotone in each `g_v` (nested constraint sets —
`sigma_{v+1} <= sigma_v+g_v-1` enlarges with `g_v`).  A periodic majorant
`g^+ >= g*` pointwise would need `g^+_v = 2` at every position where `g*_v=2`.
But the Sturmian 2-set `{v : frac(alpha v) >= 1-alpha}` is **dense in every
residue class mod p** (equidistribution) — so the only periodic majorant is
`g^+ == 2` everywhere = Catalan (`4^m`, rate-loose).  Similarly the only
periodic minorant is trivial.  **No nontrivial periodic comparison exists** —
the quasi-periodicity is essential, not a perturbation.  (Consistent with
`det_rate` §5.ii; now proved structurally.)

### 3.3 Period-product rate is density-dominated (heuristic for `Lam`)

For *periodic* `g`-words, the period-product PF rate `rho(prod T_{g_v})^{1/p}`
(truncated sigma, `detpllt_probe16/17/18.py`) depends **mostly on the 2-density**,
with only a weak arrangement correction (`~1e-4..1e-3`, does *not* self-average
away with `p`).  At density `alpha-1 = 0.585` it gives `~2.845` vs true
`Lam = 2.8395` (residual = density rounding + `H`-truncation + arrangement).
So `Lam` is heuristically "the PF rate of the effective chain at 2-density
`alpha-1`" — but there is no self-averaging theorem, so this is *not* a proof
and gives no effective handle.  (The i.i.d.-annealed rate `3.11`, §3.4,
is a different — operator-averaged — object and is *not* close.)

### 3.4 Annealed (i.i.d.) transfer operator — rate mismatch

Replace `g_v` by i.i.d. `Bern(p2 = alpha-1 = 0.585)` for `g=2`:
`E[C_m] = e_0^T (p2 T_2 + (1-p2) T_1)^m 1` — a *fixed* matrix power.
Truncated PF rate (`detpllt_anneal.py`, `H=320`): **3.116 != Lam = 2.8395**
(and `g=2` const gives `->4` = Catalan ✓).  The annealed rate is ~10% *higher*
than even the density-dominated quenched rate — operator-averaging
`E[T_g]` destroys the arrangement information entirely; annealed `!=`
quenched, no Jensen shortcut.

### 3.5 Exact recursion along CF denominators — unlikely

The records are CF approximants of `alpha`; the Sturmian word has hierarchical
(substitution) structure at the CF denominators, and the sigma marginal shows
the corresponding `~m/2` oscillation (§1.4).  An approximate recursion
`C(q_{n+1}) ~ M_n C(q_n)` plausibly exists, but `alpha = log_2 3` is
transcendental — its partial quotients are not explicitly known/unbounded,
so uniformity over records is again the wall.  (Not pursued numerically —
low expected yield for effective bounds.)

### 3.6 Renewal / last-passage decomposition — same wall

Decompose `C` by returns to `sigma=0` (`P(0)~0.31`/step — frequent) or by the
flat-tail drain (`sigma_m <= sigma_{m-F_s} - F_s`, `F_s = O(s)`).  The
environment is time-inhomogeneous (Sturmian) so returns are *quasi*-renewals;
the excursion GF inherits the aperiodic word — same obstruction, now in GF
form.  The flat tail contributes an `O(1)`-degree polynomial weight
`binom(h, F_s)` in the endpoint height `h = sigma_{m-F_s}` — its `m`-dependence
is absorbed by the `sqrt(m)`-tail of `h`, consistent with the observed
`-3/2` (no extra power — verified numerically).

=====================================================================
## 4. Sharp reduction — the cleanest remaining sub-lemma

Everything above reduces the certificate's need to:

> **(P-DET)** For the *fixed* Sturmian-driven sigma-chain (Beatty word
> `g*_v` of slope `alpha`, flat tail `F_s`), prove
> `C(m,s) = Lam^m · m^{-3/2} · A_s · (1 + c_s/m + O(m^{-2}))`
> uniformly for `s` in the certificate range, with `Lam = mu^alpha`,
> `A_s = a(x_s*)·(explicit lattice/tail factors)`, `|c_s|` bounded.

Equivalently, in walk language this is **the pinned killed-walk LLT at `O(1)`
endpoint clearance** — Lemma R / SL-C's `beta_U` — i.e. the determinant route
*confirms* the reduction to the same fluctuation content rather than bypassing
it.  **What the frozen environment buys (genuine sharpening):**

1. No quasi-periodic *lattice* factor `P(frac(n rho))` exists in this
   formulation — the walk's rotating-coset artifact is absent; `sigma in Z`
   is a fixed lattice.  The only quasi-periodicity is the environment word,
   which is *frozen* at records.
2. The count is ONE explicit integer sequence per `s` — no environment
   averaging, no Diophantine phase freedom remains.
3. The `s`-dependence is exactly two clean parameters: tail length
   `F_s = floor((s+1)rho)-2` and clearance `x_s* = rho(s+1)-2` (equivalently
   offset `c_s = 2.17-s`).

The remaining analytic content is precisely the **second-order expansion of a
critical (null-edge) Markov-chain partition function at its spectral edge** —
equivalently the excursion/renewal GF's singular expansion, or the
`sqrt(m)`-excursion tail's `O(1/m)` term.  Two concrete attack routes remain:

* **(a) Sigma-tail truncation + finite-type analysis.**  Prove the
  sub-Gaussian maximal bound (`C_H/C - 1 ~ -exp(-cH^2/m)`, `c~2` measured —
  `cfe` §2(c), `detpllt_probe13.py`) to truncate at `H = C0 sqrt(m log m)`
  with `O(1/m)` loss; then analyse the *growing*-window chain on the
  critical infinite edge — the `-3/2` and `c_s/m` are the edge singularity's
  first two terms.  This is the `cfe` §4.2 program, now with the environment
  frozen (no phase averaging needed).
* **(b) Excursion/renewal GF.**  `C` decomposes at returns to the boundary
  layer `sigma in {0,...,H0}`; the excursion GF `R(x)` has a square-root
  singularity at `x_c = 1/Lam` giving `-3/2`; `c_s/m` is the next singular
  coefficient.  For the *fixed* Sturmian word this is a concrete (if
  quasiperiodic) kernel computation — the honest remaining work.

Both are the SAME fluctuation theory as the LLT route; the determinant form
is cleaner (explicit transitions, no lattice phase) but not fundamentally
easier.  **Honest gamma assessment unchanged: form established, effective
`O(1/L)` ~ the same order of work as SL-C/Lemma R.**

=====================================================================
## 5. What would CLOSE it (and what won't)

* A **product/closed form** for `C` at the Beatty flags — ruled out
  numerically (prior agent) and structurally (not a ribbon/rectangle flag).
* A **periodic comparison** — impossible (§3.2, proved).
* An **exact recursion** along record denominators — blocked by
  transcendence of `alpha`'s CF (§3.5).
* The **sigma-truncation lemma** (§4a) — the one piece of "soft" analysis
  that IS doable and would reduce (P-DET) to a finite-window critical-edge
  problem; moderate effort, worth doing regardless of route.
* The **excursion-GF singular expansion** (§4b) or equivalently the
  killed-pinned LLT — the genuine analytic core; same wall as SL-C.

=====================================================================
## Appendix — numerics

| quantity | value | source |
|---|---|---|
| interior deadline defects, all 37 records | **0** | `detpllt_probe2/4.py` (exact) |
| `F_s` tail length | `floor((s+1)rho)-2` = `[0,1,1,2,3,3,4,4,5,6,6,7,8]` | `detpllt_probe7.py` |
| single `±1` defect `C'/C` | `[0.93, 1.01]`, ~1% | `detpllt_probe8.py` |
| `c_s` (`s=3..15`) | `-1.23, -3.69, -7.66, -12.98, -20.05, -29.13, -40.29, -52.96, -67.55, -83.84, -101.71, -121.18, -142.29` | `detpllt_probe5.py` |
| `c_s` vs `x_s*` | `~ -2.21 x^2 + 0.37 x - 0.98` (rms 0.2) | `detpllt_probe14.py` |
| annealed PF rate (`p2=0.585`, `H=320`) | `3.116` (`!= 2.8395`) | `detpllt_anneal.py` |
| periodic-word PF rate @ density `~0.585` | `~2.845` (`~2.84` at `alpha-1`); arrangement spread `~1e-3` (not self-averaging) | `detpllt_probe16/17/18.py` |
| `C_H/C` at `m=3629` | `H=40:5.8e-3, 60:0.28, 80:0.75, 120:0.995, 160:1.0` | `detpllt_probe13.py` |
| `-3/2` slope check | `1.503` per ln(m)-ratio | `detpllt_probe15.py` |
| sigma marginal | `P(0)~0.31,P(1)~0.31,P(2)~0.19, mean~1.4`, oscillates `~m/2` | `detpllt_probe11b/14.py` |
| `log A_3` | `~-0.80` (`A_3~0.45`) | `detpllt_probe15.py` |

**Bottom line.**  The frozen-environment theorem is a genuine new exact
reduction: at records the count is a *fixed* critical-chain partition
function per `s`, with the quasi-periodic lattice factor absent and the
quasi-periodic environment frozen.  It does **not** by itself yield the
`O(1/L)` — that remains the critical-fluctuation (sigma-excursion /
renewal-GF / killed-pinned-LLT) content, now isolated as sub-lemma (P-DET)
in its cleanest form.  Recommend: (i) prove the sigma-tail truncation lemma
(soft, worthwhile); (ii) attack (P-DET) via the excursion GF or equivalently
hand the frozen formulation to the LLT route as a cross-check.
