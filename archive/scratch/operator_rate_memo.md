# operator_rate_memo.md — polynomial rate for `mu_v -> M(phi_v)` (the `P_v -> nu_{phi_v}` cocycle)

**Status: NOT PROVED at `gamma>=0.5`.**  This session produced (i) several new
*proved/verified* structural facts about the count-weighted sigma-chain
marginal `P_v`, (ii) a reduction of the convergence to a **finite-dimensional
positive matrix cocycle**, (iii) a Lyapunov computation locating the bottleneck
(section-tracking, not fiber contraction), and (iv) a precise statement of the
remaining analytic lemma.  Verdict and the exact open statement are in §6.

Companion files (this session): `operator_rate_probe.py`, `operator_contract.py`,
`operator_W1.py`, `operator_tail.py`, `operator_tail2.py`, `operator_murate.py`,
`operator_unipotent.py`, `operator_lyap.py`, `operator_fidelity*.py`.

Notation as in the other memos: `alpha=log_2 3`, `rho=log_3 2`,
`mu=2^{H_2(rho)}=1.9318131`, `Lam=mu^alpha=2.8395137`, `log Lam=1.0436328`;
`g_v in {1,2}` is the Sturmian/Christoffel word (`g_v=2 iff {alpha(v-1)}>=2-alpha`);
`P_v[sigma]=f_v[sigma]/C_v` is the count-weighted marginal of the sigma-chain
`sigma_1=0, sigma_{v+1} in {0,...,sigma_v+g_v-1}`; `mu_v=E_{P_v}[sigma]`;
`M(phi)` is the quasi-stationary section mean, `nu_phi` the section measure.

=====================================================================
## 0. VERDICT (read first)

**`gamma>=0.5` for `mu_v -> M(phi_v)` is NOT proved here.**  What IS established:

* `P_v -> nu_{phi_v}` is a convergence of a **normalized positive operator
  cocycle over the Sturmian rotation**, and `mu_v -> M(phi_v)` is its first
  moment (`|mu_v-M(phi_v)| <= W_1(P_v,nu_{phi_v})`).
* The state `P_v` is **effectively finite-dimensional**: `P_v` has a uniform
  exponential tail `~ e^{-n}` (verified to `n~560`), so the survival vector
  `S_v(t)=P_v(sigma>=t)` lives on `t<=~40` to accuracy `1e-16`, and a truncated
  `K~90` recursion reproduces `S_v`/`mu_v` to `3e-4`/`1e-3` (§3).
* Hence the problem is a **finite-dimensional positive matrix cocycle**
  `F_v = L_{g_{v-1}} ... L_{g_1} F_0` over the Sturmian base; `nu_{phi_v}` is
  its top Oseledets direction (§4).  This is the standard setting of
  multiplicative-ergodic / random-matrix-product theory.
* The measured rate `|mu_v-M(phi_v)| ~ v^{-1.15}` is **polynomial and
  CRITICAL**: the truncated cocycle's Lyapunov gap `lambda_1-lambda_2`
  shrinks with the truncation `K` (`0.014->0.008->0.006` for `K=30,40,50`),
  indicating the true operator sits at a zero-gap point — the `v^{-1.15}` is
  the quasi-stationary `C(phi_v)/v` defect, the SAME wall as the
  `int C/h = -3/2` solvability in `quasistationary_memo.md` and the renewal
  equation `(I-T)B=(3/2)A` in `renewal_recursion_memo.md`.

**Reduction achieved.**  `gamma>=0.5` follows from *any* of the following
equivalent statements (each is the same open lemma in different language):

  (R1) `P_v -> nu_{phi_v}` in `W_1` at rate `O(v^{-1/2})`  (then
       `|mu_v-M(phi_v)| <= W_1 = O(v^{-1/2})`).
  (R2) The finite matrix cocycle `(L_1,L_2)` over the Sturmian rotation has
       projective convergence `S_v -> S_{phi_v}` at `O(v^{-1/2})`.
  (R3) The quasi-stationary expansion `mu_v = M(phi_v) + C(phi_v)/v + o(1/v)`
       holds with `C` bounded (BV on the circle) — i.e. the cohomological
       equation for the `1/v` defect is solvable.

None of (R1)-(R3) is a citable theorem in the literature for this QP-driven
critical positive cocycle; see §5 for the closest results and why they do not
literally apply.

=====================================================================
## 1. New PROVED / VERIFIED structural facts (this session)

Let `S_v(t)=P_v(sigma>=t)` (survival), `Z_v=g_v+mu_v`.  All verified numerically
to the stated precision (`operator_rate_probe.py`, `operator_contract.py`,
`operator_tail*.py`).

**(S1) `P_v` is monotone nonincreasing** — `P_v[sigma+1] <= P_v[sigma]` for all
`sigma`, 0 violations over `4e4` steps.  Structural reason:
`P_{v+1}[n] = S_v(n-g_v+1)/Z_v` is a translate-dilate of the *survival*
function `S_v`, which is nonincreasing.

**(S2) Exact one-step recursions.**
  `P_{v+1}[n]        = S_v(n-g_v+1)/Z_v`
  `S_{v+1}(t)        = J_{S_v}(t-g_v+1)/Z_v`,   `J_S(a)=sum_{u>=a}S(u)`
  `P_{v+1}[0]        = 1/Z_v`
  `mu_v              = sum_{t>=1} S_v(t)`,   `Z_v = g_v + mu_v`.
`J_S(a)` is finite only for `a>=0` (`S(u)=1` for `u<=0`); in the recursion
`a=t-g_v+1>=0` always.

**(S3) `P_v` has a UNIFORM exponential tail `~ e^{-n}`** — `log S_v(t)` has
slope `~-0.94..-1.0` stable from `t=5` to `t~560` (`operator_tail2.py`),
`P_v[n]~n^{0.73}e^{-0.99n}`-type decay, effective support `n<=~30`,
`mu_v~1.28` bounded.  This is what makes the state effectively finite-dimensional.

**(S4) The "uniform-successor chain" `Q` is a DIFFERENT object** — the Markov
chain `sigma_{v+1}~Unif{0..sigma_v+g_v-1}` has `mu_Q ~ 0.585`, while
`mu_P ~ 1.28`.  `P_v` is the `W_v=prod(sigma_j+g_j)`-SIZE-BIASED marginal of `Q`
(many-to-one), NOT `Q` itself; there is no per-state Radon-Nikodym weight
relating them (the size-bias is path-space).  **This rules out the naive
"P_v is a Markov-chain marginal" route for option (B).**

**(S5) Transient FORGETTING is polynomial `~v^{-2}`** — two orbits
`P_v, P'_v` from different initial conditions under the SAME `g`-word satisfy
`dW_1(P_v,P'_v) ~ v^{-2}` (log-log slope `-2.00`, `operator_contract.py`),
faster than the section rate `v^{-1.15}`.  Interpretation: the `C(phi_v)/v`
quasi-stationary term is UNIVERSAL (depends only on the section + `g`-word), so
orbit-differences cancel it and decay at the *next* order `v^{-2}`.  For
heavy-tail initial conditions forgetting is slower (`d~0.1` at `m=2000` for a
`0.7^n` init vs `1e-5` for light inits) — convergence depends on the initial
tail.

**(S6) `G_v -> G_{phi_v}` on `|x|<0.768` is POLYNOMIAL `v^{-1.15}`, not
exponential** — resolving an apparent paradox.  The affine cocycle
`G_{v+1}=alpha_v G_v + beta_v` contracts orbit-differences exponentially on
`|x|<=0.7`, but `G_v` and the section `G_{phi_v}` follow DIFFERENT recursions
(`r_v=g_v+mu_v` vs `r^s=g_v+M(phi_v)`); the coefficient drift
`mu_v-M(phi_v)~v^{-1.15}` forces `G_v-G_{phi_v}~v^{-1.15}` on the disk.  Hence
`P_v[n]->nu_{phi_v}[n]` is polynomial `v^{-1.15}` for each fixed `n` (Cauchy/
Fourier on `|z|=rho<0.768`), and `mu_v` inherits it because `mu_v` is
effectively the finite sum `sum_{n<=~30} n P_v[n]` (`P_v` tail `e^{-n}` makes
`n>30` contribute `<1e-13`).

=====================================================================
## 2. The count measure is a normalized positive operator cocycle

`P_{v+1} = N( P_v K_{g_v} )`, `K_g[sigma,sigma']=1[sigma'<=sigma+g-1]`,
`N` = normalize to mass 1.  Equivalently on survival functions,
`S_{v+1} = L_{g_v} S_v / Z_v(S_v)` with `(L_g S)(t)=J_S(t-g+1)` — a positive
(Perron-Frobenius-type) operator.  This is a **normalized positive-operator
cocycle over the minimal (Sturmian) base** `phi_v = phi_0 + alpha v mod 1`.

* Existence of the quasi-stationary section `nu_phi`, the pressure
  `log Lam = int log(g(phi)+M(phi)) dphi`, and the top Oseledets direction are
  the content of the **multiplicative ergodic theorem for positive operators**
  (Ruelle 1982; Hennion; Keller) — already used in `mobius_cocycle_memo.md`.
* The RATE `v^{-gamma}` is the *projective* convergence rate of the cocycle —
  the part those theorems do NOT give.

=====================================================================
## 3. Finite-dimensional reduction (new)

Because `P_v` has the uniform `e^{-n}` tail (S3), the survival vector
`S_v=(S_v(1),...,S_v(K))`, `K~40-90`, determines `P_v` to `O(e^{-K})`, and
`mu_v=sum_{t=1}^K S_v(t)+O(e^{-K})`.  The truncated recursion

  `S_{v+1}(t) = J^{(K)}_{S_v}(t-g_v+1)/Z_v`,  `Z_v=g_v+sum_{t=1}^K S_v(t)`,
  `J^{(K)}_S(a)=sum_{u=a}^{K} S(u)`  (with `J^{(K)}_S(0)=1+sum_{u=1}^K S(u)`)

is a **finite-dimensional projective positive cocycle** on `R^K_+`.  Verified:
`K=90` reproduces `S_v` to `3e-4` and `mu_v` to `1.3e-3` at `v=1.5e4`
(`operator_fidK.py`); the residual decays like `~e^{-0.04 K}` — a slow
boundary-penetration (itself a signature of the near-critical, weakly
contracting fiber).

Equivalently, the UNNORMALIZED vector `F_v = L_{g_{v-1}} ... L_{g_1} F_0`
(`(L_g x)(t)=sum_{u>=t-g+1} x(u)`, augmented with the `S(0)=1` coordinate) is a
product of explicit `0-1` matrices; `S_v` is its projective image under the
linear functional `Z_v`.  `nu_{phi_v}` is the top Oseledets direction of this
matrix cocycle.

**Consequence.**  `P_v -> nu_{phi_v}` at rate `v^{-gamma}`  <=>  the projective
orbit `F_v/||F_v|| -> u_{phi_v}` (top Oseledets direction) at rate `v^{-gamma}`.
This is now a question about a *finite positive matrix cocycle over an
irrational rotation* — the classical setting for Oseledets/Lyapunov analysis.

=====================================================================
## 4. Where the rate lives: fiber vs section-tracking

Numerical Lyapunov spectrum of the truncated cocycle over Sturmian steps
(QR algorithm, `operator_lyap.py`):

  K=30: lambda ~ [1.000,1.024,1.038],  gap12 ~ 0.014
  K=40: lambda_1 ~ 1.0407, lambda_2 ~ 1.0324,  gap ~ 0.0082
  K=50: lambda ~ [1.027,1.036,1.041],  gap12 ~ 0.006
  ~17 exponents clustered in `[0.6,1.05]` (near-degenerate top cluster),
  rest down to `-inf` (the fixed `S(0)=1` coordinate and truncation artifacts).

**The gap `lambda_1-lambda_2` SHRINKS as the truncation `K` grows**
(`0.014 -> 0.008 -> 0.006` for `K=30,40,50`), indicating the
infinite-dimensional limit is CRITICALLY DEGENERATE (`lambda_1=lambda_2`) —
the polynomial convergence is intrinsic, not a finite-size artifact.

So the fiber contraction is itself only weakly positive — the gap closes as
`K->infty`, i.e. the true cocycle sits at a **critical (zero-gap) point**.
The `v^{-1.15}` rate is therefore the *critical* convergence rate of the
normalized positive operator cocycle, equivalently the quasi-stationary
`C(phi_v)/v` defect of the moving section `nu_{phi_v}` (the two viewpoints are
the same `1/v` mechanism — the slow Oseledets direction IS the section drift,
self-consistently generated by the `r_v = g_v + mu_v` feedback, cf. S6).

This is exactly why the constant-environment case is exactly solvable
(`mu_v = c - 6/(v+2)` for `g==c`, the critical `1/v` rate) while the QP case
needs the section `M(phi)`, `C(phi)` and the cohomological solvability.

=====================================================================
## 5. Closest citable results — and why none literally gives `gamma>=0.5`

* **Multiplicative ergodic theorem / Ruelle–Perron–Frobenius for positive
  operators** (Ruelle 1982; Hennion; Keller–Liverani): gives the section
  `nu_phi`, `log Lam`, and (with a spectral gap) exponential convergence.
  Our fiber gap closes as `K->infty` (critical, `lambda_1=lambda_2`), and the
  effective rate is the quasi-stationary `1/v` defect, so these give
  existence, not `v^{-gamma}`.

* **Critical Galton–Watson Yaglom `O(1/n)`** (Kesten–Stigum; Athreya–Ney;
  Kersting–Vatutin GWVE): our `P_v` is the size-biased spine of a
  Łukasiewicz walk of plane trees with Sturmian-prescribed arity — NOT a GW
  process (`gwve_citation_memo.md` already ruled this out).  The `1/v`
  mechanism is the same *type* but there is no citable theorem for the
  deterministic QP-arity Łukasiewicz spine.

* **Subgeometric / polynomial ergodicity of Markov chains**
  (Jarner–Roberts 2002; Meyn–Tweedie; Douc–Fort–Moulines–Soulier): needs a
  genuine Markov chain with drift/minorization.  `P_v` is a NON-Markov
  path-measure marginal (S4: the size-bias `W_v` is path-space, no finite
  Markov reduction found); the associated spine `Q` is a different object
  (`mu_Q~0.585`).  Does not apply to `P_v`.

* **Iterated random functions / Diaconis–Freedman**: our fiber map is
  measure-valued/projective, not an IFS on `N`; polynomial (non-contractive)
  rates in that literature need extra hypotheses not verified here.

* **Grama–Xiao `O(n^{-gamma})`, `gamma<1/8` (nonconstructive)**: proved for the
  *pinned* local CLT (a different, lattice quantity).  Even if an analog held
  for `mu_v`, `gamma~1/8` gives only ~9-12x certificate margin (C8 doc) — the
  task targets `gamma>=0.5`.

=====================================================================
## 6. The remaining analytic lemma (precise open statement)

`gamma>=0.5` for `mu_v -> M(phi_v)` is implied by EITHER:

  (A) `P_v -> nu_{phi_v}` in `W_1` at `O(v^{-1/2})` — a polynomial
      subgeometric-ergodicity statement for the normalized positive operator
      cocycle; OR

  (B) the quasi-stationary expansion
        `mu_v = M(phi_v) + C(phi_v)/v + o(1/v)`
      with `C` bounded (BV on `S^1`) — equivalently the cohomological equation
      for the `1/v` defect is solvable on the Sturmian shift.  This is the
      SAME solvability wall as `int C/h = -3/2` (`quasistationary_memo.md` §5.3)
      and the renewal equation `(I-T)B=(3/2)A` (`renewal_recursion_memo.md` §3),
      now seen to be the `1/v` coefficient of the *operator* convergence.

A proof of (B) with `C` BV gives `gamma=1` (better than needed); a proof of
(A) at `O(v^{-1/2})` gives exactly `gamma=1/2`.  For C8 itself the requirement
is weaker than `gamma>=1/2` but NOT literally any `gamma>0`: the margin is
`C_max = M/(2 sum_tail k_j^{-gamma})`, which shrinks as `gamma->0`
(`C8_CLOSING_THEOREM.md` margin table: `gamma=1 -> ~142x`, `gamma=0.5 -> ~62x`,
`gamma=0.25 -> ~31x`, `gamma->1/8 -> ~12x`).  So a comfortable certificate needs
roughly `gamma >= 1/4`, and `gamma >= 1/8` is about the floor — still far below
the empirical `v^{-1.15}` and below the `gamma=1/2` target.

=====================================================================
## 7. What would close it (concrete next steps)

1. **Drift/subgeometric ergodicity for the truncated cocycle.**  On the
   `K`-dim survival space, find a Lyapunov/drift function `V(S)` and a small
   set giving Jarner–Roberts-type `O(v^{-gamma})` convergence of
   `S_v -> S_{phi_v}`.  The near-degenerate top spectrum (`lambda_1~lambda_2`)
   suggests the right `V` weights the slow directions; this is the most
   promising *direct* route but requires constructing `V`.

2. **Solve the cohomological equation (B).**  Write
   `mu_v - M(phi_v) = u(phi_{v+1}) - u(phi_v) + C(phi_v)/v + o(1/v)`; the
   obstruction is a coboundary on the Sturmian shift.  For constant `g` the
   `1/v` coefficient is explicit (`mu_v=2-6/(v+2)`); extending to the Sturmian
   word is the analytic core.

3. **Two-scale homogenization.**  Separate the fast exponential convergence
   on `|x|<0.768` (pgf disk) from the slow `1/v` boundary layer at `x->1`
   (the moment hierarchy `mu->M2->M3->...`).  The boundary layer is an
   infinite triangular moment system; a finite-moment closure at order `p`
   would give `gamma ~ 1/p`-type rates — `gamma>=1/2` needs closure at order
   `<=2`, i.e. control of `M2_v` — the same non-closing obstruction.

=====================================================================
## 8. Honest bottom line

* Proved/verified this session: monotonicity (S1), exact recursions (S2),
  uniform `e^{-n}` tail (S3), `Q != P_v` / `P_v` non-Markov (S4), `v^{-2}`
  forgetting (S5), polynomial-on-disk resolution (S6), finite-dimensional
  reduction (§3), critically-degenerate Lyapunov spectrum (§4).
* NOT proved: `gamma>=0.5` (or even `gamma>1/8`, the C8 floor) for
  `mu_v -> M(phi_v)`.
* The problem is now sharply reduced to the projective convergence rate of a
  finite positive matrix cocycle over the Sturmian rotation — equivalently
  the `1/v` quasi-stationary/cohomological lemma (B).  This is genuinely the
  same analytic wall as the rest of C8 (the `-3/2`/renewal solvability),
  expressed in operator-cocycle language.  No citable theorem currently
  delivers the polynomial rate for this QP critical positive cocycle.
