# smooth_audit.md — adversarial audit of `mathSUB/irrational-bridge-smooth.md`

**Target claim.** `|Phi_n - L_s| <= K_s/n` (gamma=1) at convergent record endpoints,
for the irrational Bernoulli killed walk `S_i=sum(B_j-rho)`, `rho=log_3 2`, `B_j~Bern(p)`,
killed at `S<=0`, twist `prod_{up-steps} exp(-i theta 3^{-V_depart})`, `theta=2pi/27`.

**Files audited.** `mathSUB/irrational-bridge-smooth.md` (759 lines, primary),
`mathSUB/irrational-bridge-ratio.md` (unmarked base), `mathSUB/two-point-bridges.md`
(cited (3),(4)-(7),(S6)-type bounds).  Cross-checked against the actual scanner
`cst_memory_family_scan.cpp`, record generator `cst_scan_extend.py::upper_records`,
`scratch/sig_rate_memo.md`, `scratch/twist_bound_memo.md`, `C8_PROOF.md`.

**Numerics run** (scripts in `scratch/`): `audit_smooth_dp.py` (exact `(pos,w)` DP),
`audit_theta.py` (sawtooth `Theta_n`), inline Fourier/`(S5)` checks.

---

## 0. Executive verdict

**Bottom line: PROVED-MODULO-[gaps].**  The reduction of our twist to the smooth
Feynman–Kac kernel `G_{t,n}` is **EXACT and machine-verified** (to ~1e-15 on 8 records,
reproducing scanner `char_real/imag` bit-for-bit).  The record-endpoint cancellation
(`Theta_n = O(1/n)`) is **numerically confirmed** and the one-sided record premise (S9)
holds for **every** record tested.  The claimed rate `|Phi-L_s| <= K_s/k` is consistent
with all available numerics (`|Phi-L_3|*k = 33.3` at k=485 vs `K_3~30.9`).

However the proof is **not a complete rigorous proof**: the central analytic step
(S8)'s Gronwall bootstrap has an **unverified — and at face value non-contractive —
error recursion**; several regularity/BV facts are asserted, not proved; the Diophantine
input (S5) rests on a cited preprint bound; and **`K_s` is never made effective**
(everything is `O()`-level).  For C8 the *rate shape* `gamma>0` would survive even the
weaker finite-type remainder, but **effectivity of the constant is the real gap** —
the document delivers existence, not a computable `K_s`.

---

## 1. Clock identity (S1) and telescoping (S2) — lines 8–66  ⇒  **PROVED-SOUND**

- `T_v = E_v - sigma_v` = v-th up-step time: this is exactly our proved clock bijection
  (`sig_rate_memo.md` §1, `u_v = E_v - sigma_v`).  For the *irrational* walk the identity
  `V_v = S_{T_v-1}` is a **tautology**: `S_{T_v-1} = w_{T_v-1} - (T_v-1)rho = (v-1)-(T_v-1)rho`
  since `w_{T_v-1}=v-1` by definition of the v-th up-step.  **Exact, not approximate.**
- Telescoping (S2): I re-derived it.  `r_i = 3^{-Z_i} = 2(1-2B_i/3) r_{i-1}` (uses `3^rho=2`),
  giving `B_i r_{i-1} = (3/2)r_{i-1} - (3/4)r_i`; summing `i=1..n` and regrouping yields
  `sum B_i r_{i-1} = (3/4)(sum_{i=0}^{n-1} r_i + r_0 - r_n)` — **algebra confirmed**.
- `t = 3theta/4 = pi/18` — confirmed (`3*(2pi/27)/4 = pi/18`).
- **Departure/arrival conventions — VERIFIED EXACTLY for our twist.**  Scanner applies
  `exp(-i theta 3^{-Z_pos})` on the **up** transition `(pos,w)->(pos+1,w+1)` only
  (`cst_memory_family_scan.cpp:54-62`), `Z_pos = w - pos*rho` = departure clearance.
  My DP (`audit_smooth_dp.py`) computes `D/C` (up-only twist) and
  `e^{-it(f(0)-f(y))} G_{t,n}/K_n` (all-departure mark, `t=pi/18`) and they agree to
  **~1e-15** on records `(27,17)…(485,306)`, and both reproduce the scanner CSV exactly.
  So (S3) is **exact for our twist**: `x=0`, `y=w0-L rho`, `n=L=k-1-s`, no excluded-mark
  or prefix/suffix correction needed.  The `2/3` arrival-factor discussion (lines 55-60)
  is for *alternative* mark conventions and does not apply to us.
- Caveat noted by the doc itself (lines 62-66): the clock identity must be checked
  against the path representation — for us it is, via the proved sigma-chain bijection.

## 2. Smooth expansion (S4)/(S8), lines 132–252  ⇒  **ARGUED — central gap**

Claim: `n^{3/2} G_{t,n} = a_t[1+C_n+D_{t,n}] + O(W(x)W(y)/n)`, `a_t=u_t v_t`,
`C_n` = unmarked (ratio-note (6)), `D_{t,n}` = new marked term.

- **(a) Derivative identities (S7), lines 167-174 — essentially correct.**  I verified
  `partial_t G_{t,n} = -i sum_{i+j=n, i>=0, j>=1} G_{t,i} f G_{t,j}` by direct
  differentiation of `prod_{l=0}^{n-1} e^{-itf(Z_l)}`: the `l=m` mark splits the path at
  time `m`; the junction factor `e^{-itf(z)}` from the suffix's first mark cancels the
  explicit `f(z)`, leaving `G_{t,i} f G_{t,j}` with `i+j=n`.  The `u_t,v_t` (Doob) versions
  use the Markov property — plausible, asserted.  **PROVED-WITH-GAP** (infinite-product
  justification sketched only).
- **(b) Gronwall/bootstrap, lines 204-252 — THE GAP.**  The error recursion contains
  `C sum_{0<=l<=n/2} (1+l)^{-3/2} e_{n-l}`.  I computed the `l^1`-type norm of this kernel:
  `sum_{l>=1} l^{-3/2} = zeta(3/2) ≈ 2.61`, and with the (S6) constant `C` and the
  `f`-mass the effective norm is **almost certainly > 1**.  For the ansatz
  `e_j <= M j^{-1/2}` the convolution gives `≈ 2.6·M·n^{-1/2}` — **no contraction**
  (`2.6 > 1`).  Even from `e=O(1)` the convolution is `O(1)`, not `O(n^{-1/2})`, so the
  claimed first improvement `e_n=O(n^{-1/2})` does not follow as written.  In a
  Volterra/renewal reading `e_n = g_n + (K*e)_n` with `||K||_1>1` has a *growing*
  homogeneous mode (`r*>1` solves `sum l^{-3/2} r*^{-l}=1`), so absolute-value Gronwall
  cannot close.  **The ratio note's (9) works only because its kernel is the defective
  first-return operator `F` with `Fd <= eta d`, `eta<1` — that defectiveness is NOT
  exhibited here.**  Possible repairs (FK-weighted return kernel is defective since the
  Doob chain is transient and `f` decays; or `|F^w|<=F` entrywise preserves `eta<1`
  for a *strip* — but `f` is not compactly supported, which is the whole point of the
  smooth extension) are plausible but **absent from the document**.  Severity: **HIGH** —
  this is the load-bearing analytic step for `O(n^{-1})`; without it the best supported
  remainder is unclear (likely `O(n^{-1+alpha})`, still `gamma>1/2`).
- **(c) `D_{t,n} -> Lambda_t Theta_n` — mechanism SOUND (see §5).**
- **(d) `O(n^{-1})` remainder — NOT established** pending (b); degrades to at best
  `O(n^{-1+alpha})` under the finite-type rotation estimates alone.

## 3. Spatial regularity (Section 4), lines 254–322  ⇒  **ARGUED**

BV/dense-jump claims for `u_t,v_t` (jumps at `jp`/`-jp` orbits, summable
`(1+j)^{-3/2}` majorants, `F_t` exponential decay on unit intervals) are justified by a
dominating-path moment bound `(1+i)^{-3/2}` (line 297-301) plus telescoped phase
derivatives.  The argument is a plausible majorant scheme but every bound is
`C_{r,d} W(b+1)` — **existence-level, no uniformity constants exhibited**.  The key
finiteness `sup_xi sum_{z in coset} f(z) W(z)^2 < inf` (line 162) is correct since `f`
decays exponentially against polynomial `W`.  **PROVED-WITH-GAP** (routine but unwritten;
no obvious error).

## 4. `Lambda_t Theta_n` term and sawtooth analysis (Section 5), lines 324–369
⇒ **ARGUED, numerically supported**

- `Lambda_t = -i lambda t int F_t = sum_b Delta_b`: the identification of the total jump
  of `P[H_t]` with `-i lambda t int f u_t v_t` uses "a.c. derivative of `H_t` is
  `i lambda t F_t`" + "total derivative on circle has mass zero".  Structurally plausible
  (`f=e^{-lambda z}` gives the `lambda`); the jump-sum=derivative-mass identity is
  asserted.  **ARGUED**.
- `Theta_n = sum_i ell_n(i)[B(x-ip)+B(y+ip)]` — **verified directly**: at record pins
  `|Theta_n|·n ≈ 0.2–0.7` (`audit_theta.py`, k=149…485, s=3 and s=15) ⇒ `Theta_n=O(1/n)`
  as claimed.  (Note `ell_n`, not `omega_n` — correctly distinguished from `C_n`.)
- Fourier bound `|sum_j ell_n(j) e^{2pi i hpj}| <= C n^{-1}||hp||^{-1/2}` — **checked
  numerically**, ratios 0.5–1.1 for h≤43 at n=2000 ⇒ consistent with `C~1-2`.
- **(S5) `sum_h h^{-2}||hp||^{-1/2}<inf` — VERIFIED NUMERICALLY for `p=rho`**: partial
  sum converges to ≈3.1256 by h=1e5 (tail <1.5e-6 over next 1e6).  The dyadic-block proof
  sketch (lines 360-369) is reasonable; the threshold `mu_irr<5` is consistent with
  `q_{k+1}~q_k^A`, `A<4` ⇔ `mu<5`.  **Caveat: the cited bound `mu_irr<=3`
  ([Chudnovsky, arXiv:2610.28079]) is an external preprint I cannot verify** — for C8
  only `mu<5` is needed and even failure degrades gracefully to `gamma=1-alpha>1/2`.

## 5. Record-endpoint cancellation (Section 6), lines 371–466  ⇒  **PROVED-SOUND (the payoff)**

- **(S9) one-sided record — VERIFIED for every record.**  I confirmed `{k rho} = eps_d·rho`
  exactly (record defect `eps=k-d alpha`, `d=floor(k rho)`), and `{k rho}` is the running
  minimum of `{j rho}` for all `j<=k` (and `j<=k-16`) for **all 38 records** to k=301994.
  With `eps=-1`, `delta={k rho}=O(1/k)`, `N=k=n+O(1)` — matches the doc's setup exactly
  (`y=y_*-delta`, `y_*=rho(s+1)-2 in Z+pZ`, `x_*=0 in Z+pZ`).
- **Hit-counting (S10) — verified structurally and numerically.**  `B(-jp)+B(jp)=0`
  (p irrational ⇒ `{jp}∈(0,1)`).  Every hit has `j>=N` (else contradicts record minimality;
  `{jp}={Np}` forces `j=N`); hits biject to `h>=0` via `h=delta j - Nu ∈ Z_{>=0}`;
  `sum max(N,h/delta)^{-3/2} = O(N^{-3/2}+delta/sqrt N)`.  For our `delta=O(1/N)` this is
  `O(N^{-3/2})`, so `Theta_n=O(1/n)` — **confirmed by direct summation**.
- **(S11) `|Phi-L_s| <= C_s(n^{-1}+delta)` — sound given (S4)/(S8).**  `P_t` bounded on
  compacts, `Lambda_t=O(1)`, `Theta_n=O(1/n)` ⇒ `P_t Lambda_t Theta_n=O(1/n)` — the
  "exact additional test" (line 128) **passes at record pins**.
- **`k delta` bounded:** `delta*k = {k rho}·k = eps·k·rho`, `eps·k<=~10` measured ⇒
  `k·delta=O(1)` — so the doc's own caveat (lines 461-466, linear-in-delta term dangerous
  only if `k delta` unbounded) **does not bite**; the `O(delta)` term is absorbed into `K_s`.
- **`L_s` identification (line 429) — consistent** with the known `phi_L·phi_R(x_s^*)`
  factorization (`twist_bound_memo` B.2): `u_t(0)/R_-(0)` = left-edge FK characteristic,
  `v_t(y_*^-)/(gR_+(y_*))` = right-edge.  I checked `y_*=rho(s+1)-2` is a **continuity
  point** of `v_t` and `R_+` (it is `≡(s+1)p mod 1`, never `≡-jp` for `j>=0`), so the
  one-sided limit is unambiguous here; `x_*=0` is the boundary case handled by left
  limits / `R_-(0)` atom (ratio `u_t(0)/R_-(0)` stays finite).

## 6. `Lambda_t != 0` (Section 8) + finite check — lines 521-548, 693-759 ⇒ **ARGUED (secondary)**

- `Lambda_t = u_t(0)v_t(0)-g` (S14): jump-sum = `i partial_t[u_t(0)v_t(0)]` argument is
  plausible; uses `R_\pm(0)=1` implicitly for `|u_t(0)|<1`, `|v_t(0)|<=g`.  The
  "two prefixes 1101/1110" non-degeneracy argument for `|u_t(0)|<1` is a genuine idea.
  **ARGUED** — and note `Re Lambda<0` is **not needed for the record claim** (it matters
  for diffusive pins/S15 and to show the term is real).
- Finite check `u_{pi/18}(0)!=0` (N=256 interval DP): a serious certified-computation
  sketch — three propagated arrays, 1e-24 downward rounding, degree-16 Taylor phases,
  claimed `<1e-10` total error, bound `|mu_- u_t(0)-J_N| <= p Pr(tau>N)+0.95t(1/B_N-A_N)
  <~0.255 < |Im J_N|~0.293`.  **Plausible but not independently reproduced** (no script
  located); only needed for Section 9, not records.  **ARGUED**.

## 7. Effectivity — **GAP (the certificate blocker)**

The proof delivers **existence** of `K_s`, not a value.  Constants audit:
- **Explicit:** two-point-bridges (3) `55dN/sqrt n + 2M^2/n`; `Lambda_t`, `Theta_n`
  (explicit sums/integrals); record defect `delta={k rho}`.
- **Bounded-but-not-valued:** `C` in (S6) (`W=(1+x)^D`, `D` "sufficiently large" unspecified);
  all Gronwall/profile constants; `C_s` in (S11); rotation-exponent `alpha` (finite type
  known via Baker, value not fixed).
- `K_s` would require tracing `C_s` through the (currently gapped) (S8) argument —
  **no effective `K_s` is produced**.  For C8 (`gamma>0` + explicit `C`) this is the
  remaining work; the empirical `K_s=30.9…59.8`, `sum|w_s|K_s~13-15 << C_max` shows the
  budget is ample *if* constants can be made effective.

## 8. Circularity / twist mismatch — **none found**

- Reduction (S1)-(S3) is algebraic + verified to 1e-15 — **no circularity**.
- The proof uses only *unmarked* `K_n` inputs from the ratio note (stated dependency);
  the twisted object `G_{t,n}` is analyzed independently.  The claim "bypasses a
  second-order killed pinned LLT" is **accurate in mechanism** — it replaces the twisted
  pinned LLT with FK-profile + orbit-cancellation analysis — but it still *inherits* the
  ratio note's unmarked `O(n^{-1})` expansion (itself a derivation, not a published
  theorem), so the dependency is shifted, not removed.
- `n=L=k-1-s` and `k=n+O(1)` consistent; `x=0` bridge-from-0 case covered by the doc's
  own left-limit remarks.

---

## Section-by-section verdict table

| Section | Lines | Claim | Verdict |
|---|---|---|---|
| S1 clock identity | 8-26 | `T_v=E_v-sigma_v`, `V_v=S_{T_v-1}` exact | **PROVED-SOUND** (tautology + proved bijection) |
| S2 telescoping | 27-44 | `sum B_i r_{i-1}=(3/4)(sum r_i+r_0-r_n)`, `t=pi/18` | **PROVED-SOUND** (algebra re-derived; DP-verified 1e-15) |
| conventions | 46-66 | departure/arrival, `x!=0`, prefix/suffix | **PROVED-SOUND** for our case (x=0, departure, no exclusions) |
| S4 statement | 98-130 | `n^{3/2}G_{t,n}=a_t[1+C_n+Lambda_t Theta_n]+O(1/n)` | **ARGUED** (depends on S8 + S5) |
| S6 bounds | 132-159 | `|G_{t,n}|<=K_n<=C WW(1+n)^{-3/2}`, poly-weight ext. | **ARGUED** (plausible extension of (4)-(7)) |
| S7 derivatives | 165-179 | `partial_t` splitting identities | **PROVED-WITH-GAP** (correct structure; infinite products sketched) |
| S8 proof/Gronwall | 181-252 | bootstrap `e_n` to `O(1/n)` | **ARGUED — GAP: convolution kernel `l^{-3/2}` has `l^1` norm ~2.6·C >1, no contraction exhibited; literal reading does not close** |
| Section 4 BV | 254-322 | `u_t,v_t` profiles BV, summable jumps, `F_t` decay | **ARGUED** (majorant scheme plausible, constants unwritten) |
| Section 5 sawtooth | 324-369 | `Lambda_t=sum Delta_b`, `Theta_n` periodization, Fourier bound, (S5) | **ARGUED + numerically supported** (`Theta_n~0.5/n` verified; Fourier bound & (S5) checked) |
| Section 6 records | 371-466 | `Theta_n=O(1/n+delta/sqrt N)`, `|Phi-L_s|<=C_s(n^{-1}+delta)` | **PROVED-SOUND modulo S8** ((S9) verified all records; hit-counting clean) |
| `L_s` ident. | 429-431 | one-sided profile limit | **PROVED-WITH-GAP** (consistent w/ `phi_L phi_R`; continuity verified) |
| Section 7 alt. clock | 468-519 | inhomogeneous-mark replacement | n/a (not needed — (S1) holds for us) |
| Section 8 `Lambda!=0` | 521-548 | `Lambda_t=u_t(0)v_t(0)-g`, `Re<0` | **ARGUED** (not needed for record claim) |
| Section 9 diffusive | 550-691 | (S15) `G/K` expansion | **ARGUED** (separate from records) |
| finite check | 693-759 | `u_{pi/18}(0)!=0` certified DP | **ARGUED** (serious sketch; not reproduced; not needed for records) |

## Numerical checks run (all in `scratch/`)

1. **`audit_smooth_dp.py`** — exact `(pos,w)` killed-walk DP with three twists
   (untwisted count `C`, up-only scanner twist `D`, all-departure `G_{t,n}` at `t=pi/18`).
   Result: `D/C == e^{-it(f(0)-f(y))} G_{t,n}/C` to **~1e-15** on 8 records; both equal
   scanner `char_real/imag`.  **The telescoping reduction is EXACT.**
2. **Record defect/fractional-part** — `{k rho}=eps·rho` exactly; `{k rho}` = running min of
   `{j rho}` for `j<=k` on **all 38 records** ⇒ (S9) holds with `eps=-1`, `delta={k rho}`.
3. **`audit_theta.py`** — `Theta_n(0,y)` at record pins `(k,d,s)`: `|Theta_n|·n ≈ 0.2–0.7`
   ⇒ `O(1/n)` confirmed (dominated by the `O(1/n)` shift error, `delta/sqrtN ~ 1e-4`).
4. **Fourier bound** `|sum_j ell_n(j)e^{2pi i hpj}| <= Cn^{-1}||hp||^{-1/2}` — ratios
   0.5–1.1 ⇒ consistent.
5. **(S5)** `sum_{h<=2e6} h^{-2}||h rho||^{-1/2} ≈ 3.1256`, converged ⇒ holds for `rho`.
6. **Rate consistency** — `|Phi-L_3|·k = 33.3` at k=485 (`K_3~30.9` asymptotic).

## Bottom line for C8

The smooth-extension **mechanism is correct and the record-endpoint payoff is real**:
the twist reduces *exactly* to a fixed smooth FK potential, the arithmetic obstruction
is a single sawtooth `Lambda_t Theta_n`, and at convergent records it is `O(1/n)` —
giving `|Phi-L_s| = O(1/k)` **provided** the smooth expansion (S4)/(S8) holds.

**PROVED-MODULO-[gaps]:**
- **G1 (HIGH):** (S8)'s Gronwall error recursion is non-contractive as written
  (`sum l^{-3/2}≈2.6`); the `O(n^{-1})` remainder — hence `gamma=1` — is not established.
  Plausible repair via defective FK-return kernel, but absent.
- **G2 (HIGH for certificate):** no effective `K_s`; all remainders are `O()`-level.
- **G3 (MED):** (S5) Diophantine input rests on unverifiable cited `mu<=3`; only `mu<5`
  needed and failure degrades to `gamma=1-alpha>1/2` (still sufficient for C8).
- **G4 (MED):** inherits the ratio note's unmarked `O(n^{-1})` expansion — itself a
  derivation; the dependency chain must be audited end-to-end for a certificate.
- **G5 (LOW):** Section-4 BV bounds and `Lambda_t` identities are asserted; Section-9
  finite check not reproduced (irrelevant to records).

Even granting G1 only partially (say remainder `O(n^{-1+alpha})`, `alpha<1/2`), the
record analysis still yields `|Phi-L_s|=O(n^{-1+alpha})` ⇒ `gamma=1-alpha>1/2`, which
**exceeds the C8 threshold** — so the *rate lemma shape* survives; what is missing for a
*certificate* is an effective constant, i.e. G2 (and a completed G1).
