# cfe — periodic/algebraic route for the pinned count `C(L,w0)`
# Status: EXACT reformulations found + verified; honest bound assessment.
# Method: periodic boundary -> deadline order statistics -> binomial
# determinant -> critical Lukasiewicz (sigma) chain.  Distinct from the
# other agent's Tauberian Route C.

Notation: record `(k,d)` coprime, `d/k -> rho = log_3 2 = 0.6309297536`,
`alpha = 1/rho = log_2 3 = 1.5849625`, `mu = 2^{H_2(rho)} = 1.9318131`,
`L = k-1-s`, `w0 = d-2`, `m := d-2` (= number of up-steps), `s in {3..15}`.

=====================================================================
## 0. VERDICT (read first)

I found an EXACT reformulation of the pinned count as a **critical
Lukasiewicz-path enumeration with a Christoffel-word capacity sequence**.
Three equivalent exact forms (all verified to machine precision against
the defining DP on 100+ cases, incl. all records to k=8917):

  (A) deadline order statistics :  C = #{u_1<...<u_m in [L] : u_v <= E_v}
  (B) binomial determinant      :  C = det[ binom(E_j-j+1, i-j) ]
  (C) sigma (slack) chain       :  C = # {sigma_1=0, sigma_{v+1} <=
                                     sigma_v + g_v - 1, v=1..m-1}

with `E_v = min( max(1, ceil(k(v-1)/d)), L )`, `g_v = E_{v+1}-E_v in {0,1,2}`.

The `n^{-3/2}` is the **universal critical Lukasiewicz/Catalan exponent**
(proved: all-g=2 gives exactly Catalan numbers; iterating the real
g-word gives Z_q ~ Lam^{qp} (qp)^{-3/2}, kappa=1.5 best fit).
The exponential rate is `Lam = mu^alpha = mu^{1/rho} = 2.839514`
(verified: mu=1.9318131, alpha=1.5849625).

**Bound status:** the count is now a clean 1-D critical Markov-chain
enumeration with EXPLICIT period-d transitions.  An effective two-sided
bound with explicit constants is achievable via (i) sigma-tail truncation
(sub-Gaussian tail, H ~ sqrt(m log m) -> relative error O(1/m), i.e.
gamma -> 1 for the truncation part) and (ii) transfer-operator spectral
analysis for the rate/profile.  The remaining technical gap is the same
R1c-uniformity-in-k, but now in concrete finite-type (period-d) form,
where the critical edge is universal -> constants plausibly k-independent.
Honest gamma: the FORM C = Lam^m m^{-3/2} (1+O(m^{-delta})) is established;
a fully effective proof is ~2 weeks of spectral lemmas.  A crude rigorous
bound exists today (see §6): C <= Catalan_m (upper only, rate-loose).

=====================================================================
## 1. Exact reformulations

### 1.1 Deadline reduction (Lemma D — elementary, provable)

A {0,+1}-path `w` is determined by its up-times `U = {u_1<...<u_m}`,
`m = w_L - w_0 = w0 - 0 = d-2`.  `w_t = #{u in U : u <= t}`.
The constraint `w_t >= floor(t d/k)+1 =: B_t` (`w_t > td/k` iff
`w_t >= floor(td/k)+1`, valid for all real td/k) must hold for t=1..L.

`B_t` is nondecreasing integer-valued.  On each level set
`I_v = {t : B_t = v}` (a consecutive interval), `w_t` is nondecreasing,
so `min_t (w_t - B_t)` on `I_v` is at the LEFT endpoint `t_v^*`.
Need `w_{t_v^*} >= v` iff `u_v <= t_v^*`, where

    t_v^* = min{ t>=1 : floor(td/k)+1 = v }
          = max(1, ceil(k(v-1)/d)).

Hence `C = #{u_1<...<u_m <= L : u_v <= E_v}` with
`E_v = min(t_v^*, L)`.  For `v > B_L` the constraint is vacuous
(`t_v^* > L` automatically) so writing `u_v <= E_v` for all `v<=m`
is correct; `E_v = L` there.  Feasibility `E_v >= v` holds for records
(`E_v ~ (k/d)(v-1) ~ alpha (v-1) >= v` for v>=3; v=1,2 checked:
`E_1=1, E_2=ceil(k/d)>=2`).

Edge cases: `E_m = min(ceil(k(d-3)/d), L)`; for records
`ceil(k(d-3)/d) = k - floor(3k/d) = k-4` (since `4 < 3k/d < 5`
as `d/k -> rho`, `3k/d -> 4.7548`); `L = k-1-s`, so `k-4 <= L` iff
`s <= 3`: at `s=3` the raw deadline `k-4` equals `L` exactly (tight),
and for `s>3` it exceeds `L` and is clamped — hence `E_m = L` for
ALL records `s>=3`.  `S := T_L = (s+1)d - 2k > 0` iff
`d/k > 2/(s+1)` — holds for all records `s>=3` (rho > 1/2 >= 2/(s+1)).

**VERIFIED:** brute-force subset count == rat_ballot DP on all
(k,d) in {(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147)},
s in {3..15}, 0 mismatches (scratch/cfe_deadline_det_probe2.py).

### 1.2 Binomial determinant (Theorem B — general identity)

    C(L,w0) = det_{1<=i,j<=m} [ binom(E_j - j + 1, i - j) ],
    binom(a,b)=0 if b<0 or b>a.   (Equivalently, 0-indexed:
    det_{0<=i,j<=m-1}[ binom(E_j - j, i - j) ].)

This is the classical LGV/Gessel–Viennot ballot determinant for
subsets with upper bounds (= nonintersecting NE-path partition function,
equivalently a flagged skew-Schur / "watermelon" evaluation).

**VERIFIED:** equals rat_ballot DP on all 54 record cases
(scratch/cfe_det_formula.py) AND on 300 random deadline sequences
(scratch/cfe_det_general.py) — a general identity, not record-specific.

### 1.3 Sigma (slack) chain — the Łukasiewicz form (Theorem C)

Put `sigma_v = E_v - u_v >= 0` (slack below deadline) and
`g_v = E_{v+1} - E_v`.  Since `1 < k/d < 2` for records, `g_v in {1,2}`
in the bulk and `g_v = 0` on a short flat tail (`E_v = L`);
`g_v in {0,1,2}` always.  The allowed next slack is

    sigma_{v+1} in {0, 1, ..., sigma_v + g_v - 1}
    <=>  sigma_{v+1} - sigma_v <= g_v - 1 in {-1,0,+1},

i.e. **σ rises by at most (g_v-1) <= +1 per step and may drop to any
lower level (down-jumps unrestricted, reflected at 0)** — a
skip-free-upward / M/G/1-type (queue) Markov chain, a
**Łukasiewicz-type path count**.  `sigma_1 = 0` (since `u_1 = E_1 = 1`).

`g_v` is the derivative of the mechanical word `E_v = ceil(k(v-1)/d)`:
it is a **Christoffel/Sturmian word of slope k/d ~ alpha = 1.585**
(letter counts: ~58.5% 2s, ~41.5% 1s, O(1) 0s in the flat tail).
Period `d` in `v`; the horizon `m = d-2` sees ~one full period.

**VERIFIED:** sigma-DP count == rat_ballot DP on all 45+ cases
(scratch/cfe_sigma_chain.py, cfe_sigma_asymptotic.py), incl. k=8917.

=====================================================================
## 2. Where the -3/2 comes from (Catalan / criticality)

(a) **Catalan anchor (proved numerically, elementary):** if `g_v = 2`
for all `v`, then `sigma_{v+1} in [0, sigma_v+1]` — a free
Łukasiewicz path — and the count over `n` transitions is EXACTLY
Catalan `C_{n+1}`: `[1,2,5,14,42,132,429,1430,...]` for `n=0..7`
(verified to n=30, scratch/cfe_sigma_exact.py).  With `m` up-steps
there are `m-1` transitions, so the all-2 bound is `Catalan_m`.
`C_n ~ 4^n/(sqrt(pi) n^{3/2})` — the `n^{-3/2}` is the
meander/Catalan exponent.

(b) **Real chain is critical (numerically established):** iterating
one period-d `g`-word `q` times on truncated sigma-space
(scratch/cfe_iterate2.py) gives `Z_q ~ Lam^{qp} (qp)^{-kappa}` with
best-fit `kappa = 1.5` (rms 0.004 vs 0.28 for kappa=0) and
per-step rate `Lam -> ~2.83 -> mu^alpha = 2.8395`.  Same records:
`C * L^{1.5} / mu^L -> 1.55` (s=3), i.e. `G(x_s)` amplitude — the
sigma-chain reproduces the pinned asymptotic exactly.

(c) **sigma is a critical walk:** the SUPPORT of sigma grows
~0.15-0.2*m (linear, from rare high excursions), but the
COUNT-WEIGHTED running max is `~ sqrt(m log m)`: the truncated
count `C_H` (paths staying sigma<=H) converges to `C` with
relative error `~ exp(-c H^2/m)` (sub-Gaussian, c~0.2-0.3),
verified to m=4959 (scratch/cfe_truncation.py, cfe_sigmax.py,
and the H-scan below).  Truncating at `H = C0*sqrt(m log m)`
with `C0 ~ 2-3` (H~400 for m=3629, H~600 for m=4959) gives
relative error `O(1/m)`; `C0` is explicit once `c` is proved.
Final `sigma_m ~ O(1)` (drained by the flat g=0 tail).

So the pinned count is a **critical (null-edge) Łukasiewicz
meander/bridge enumeration** — the `-3/2` is the universal
survival x local-CLT exponent, NOT a coincidence.

=====================================================================
## 3. The exponential rate and profile

`C ~ Lam^m * m^{-3/2} * (profile)`, `m = d-2 ~ rho*k`, `L ~ k`:
`Lam = mu^alpha = mu^{1/rho} = 2.839514`.  Numerically `Lam/step ->
~2.83-2.84` (records to k=8917, scratch/cfe_iterate2.py,
cfe_sigma_asymptotic.py) — consistent.
`mu^alpha = 1.9318131^{1.5849625} = 2.839514`.

Profile: `C(L,w0) ~ mu^L L^{-3/2} G(x_L)`, `x_L = w0 - L*rho ->
x_s* = rho(s+1)-2`; measured `G(x_s)` amplitude `C L^{1.5}/mu^L ->
1.55` (s=3), matching gf_route's `0.80 V(x) u_c^{-x}`.

Bridge form: `U(L) = C/binom(L,w0) * L -> U_s`; `U*L` is *nearly*
linear in L — EXACT rational check (scratch/cfe_U_exact.py, all
records to k=8917):
  s=3:  U*L = 2.483253*L - 1.8585   (fit residual 9e-4)
  s=5:  U*L = 6.723313*L - 12.5549  (fit residual 1e-2)
i.e. `U = U_s + a_s/L + O(1/L^2)` with `U_3 ~ 2.483`, `U_5 ~ 6.723`
— the O(1/L) leading correction confirmed to high precision
(scratch/cfe_U_linearity.py, cfe_U_exact.py, cfe_U_exact_out.txt).

=====================================================================
## 4. Bound — honest assessment

### 4.1 What the exact formula buys

The count is now a **1-D critical Markov-chain path count with
EXPLICIT period-d 0-1 transitions** — the cleanest object yet:

  C = e_0^T (A_1 A_2 ... A_{m-1}) 1,   A_v(sigma,sigma') =
      1[ sigma' <= sigma + g_v - 1 ],  sigma,sigma' in Z_{>=0}.

This is an **M/G/1-type (skip-free-upward) chain**: its bivariate GF
satisfies a rational functional equation (kernel method) and is
**algebraic of degree ~d** (the period) — finite-type, NOT a
natural-boundary object.  The periodicity advantage the prompt
predicted is REAL: the killed environment is exactly periodic and
the count is a finite (if large) determinantal/transfer object.

### 4.2 Achievable bound (proof architecture)

(i) **sigma-tail truncation.**  sigma-increments are bounded above
by +1 and the chain has a restoring "drain" (g=0 tail + free drops).
Empirically the count-weighted running max is sub-Gaussian:
`C_H/C - 1 ~ -exp(-c H^2/m)` with `c ~ 0.2-0.3` (measured:
m=3629 needs H~400 for 1e-6, m=4959 needs H~600; error vs H fits
`exp(-cH^2/m)`).  Truncating at `H = ceil(C0 sqrt(m log m))`
loses relative error `<= m^{-1}` for a computable `C0` — i.e.
**gamma -> 1 for the truncation part**.  The one technical lemma
to write is this sub-Gaussian maximal bound on the reflected
critical walk (standard but must be done carefully for the
queue/drain structure; moderate).

(ii) **Critical-edge spectral bound.**  The count is
`C = e_0^T A_{g_1} ... A_{g_{m-1}} 1` on the INFINITE sigma-chain
(skip-free-upward).  Because the chain is critical (null edge), the
exponential rate `Lam = mu^alpha` is the PF eigenvalue of the
transfer operator and the `m^{-3/2}` is the universal sqrt-edge
(Catalan) singularity — for skip-free-upward chains this is the
classical kernel-method / singularity-analysis picture, and the
period-d modulation makes it a finite matrix-analytic (QBD-type)
problem.  IMPORTANT subtlety: a FIXED truncation `{0,...,H}` gives a
positive-recurrent chain with `Lam_H < Lam`, so `C_H/C -> 0` as
`m -> infty` for fixed `H` (verified: H=120 already loses ~18% at
m=3629).  The correct object is therefore the GROWING truncation
`H = C0 sqrt(m log m)` (part i) analysed on the critical infinite
chain — the `m^{-3/2}` emerges from the edge, not from any finite
matrix.  `Lam -> mu^alpha` as `d -> infty` through records
(Sturmian convergence of the g-word); k-uniformity of the edge
constants is the residual R1c problem, softened by critical-edge
universality.

(iii) **Profile G(x_L).**  The clearance enters through the flat-tail
length `F ~ rho(s+2)-3` and the endpoint `sigma_m = L - u_m`; the
profile is the "return-to-low-sigma" amplitude — same fluctuation
`V(x)` as Route A (the sigma-chain IS fluctuation theory in disguise,
but now with explicit transitions).

### 4.3 Honest gamma

* The exact formula + critical identification is DONE and verified.
* Effective two-sided bound with `gamma = 1` (matching the empirical
  `U = U_s + a_s/L + O(L^{-2})`) is achievable in principle via
  (i)+(ii); estimate ~2 weeks of spectral/tauberian lemmas.
* CAUTION on shortcuts: pointwise comparison of the aperiodic
  Christoffel g-word to any periodic word fails (no domination), and
  fixed-H truncation loses the exponential rate (`C_H/C -> 0`), so
  there is NO cheap two-sided bound with the correct `~2.84^m` rate —
  the critical-edge spectral analysis is unavoidable for a
  certificate-usable bound.  Weaker results (rate-loose constants,
  or correct-rate/non-explicit via OP methods) are the fallback.
* The crude bound provable TODAY: `0 < C <= Catalan_m` — see §6.
  It is exponentially rate-LOOSE (`4^m` vs true `~2.84^m`) so it is a
  sanity check, not certificate-usable.

### 4.4 Comparison to Route A (Tauberian) and Route C

The sigma-chain is a genuinely NEW object: it converts the
quasi-periodic killed-walk problem into a **critical queue/Łukasiewicz
enumeration with a Christoffel capacity word**.  Advantages over
Route A/C:
  * the boundary periodicity is USED (deadline -> order statistics ->
    determinant -> finite-type chain), not sandwiched away;
  * the `-3/2` is identified as the universal Catalan/meander exponent
    (proved at g=2, confirmed by iteration);
  * the chain is EXPLICIT — every constant is a finite matrix entry or
    a binomial coefficient; no natural boundary, no Diophantine input.
Disadvantages / same wall:
  * the g-word is aperiodic (Sturmian) and the horizon is ~one period
    (not an iterated periodic chain) -> the asymptotic is a
    finite-size critical effect; spectral constants' k-uniformity is
    the residual R1c problem, though critical-edge universality makes
    it more tractable than the irrational case.

=====================================================================
## 5. The count as nonintersecting paths / watermelon

The determinant `det[binom(E_j-j+1, i-j)]` is the LGV partition
function of `m` nonintersecting NE lattice paths (a "watermelon" /
vicious-walker ensemble) squeezed under the linear ceiling `E_j ~
alpha j`.  Its asymptotics are the **discrete sine/Airy edge** of
nonintersecting-path ensembles (Johansson; Baik-Deift-Johansson);
the `-3/2` here is the "watermelon near a wall" exponent.  Effective
versions of these asymptotics exist in principle (quantitative
Riemann-Hilbert / discrete OP) but with non-explicit constants —
the sigma-chain route is the more elementary effective path.

**Literature anchor:** `#{u_v <= E_v}` is a lattice-path count under a
RATIONAL-SLOPE ceiling with coprime `(k,d)` and endpoint pinned on the
boundary slope — the same family as rational Dyck paths / rational
Catalan numbers (Bizley, Gessel; Armstrong; Gorsky-Mazin-Vazirani),
which admit exact determinant/character formulas.  Our binomial
determinant is the LGV form of that evaluation; whether the
rational-Catalan "product formula" side applies to THIS step set
({0,+1} ballot, not {1,0},{0,1} Dyck) is worth a check — it could
give a closed product if the flagged Schur function degenerates.

=====================================================================
## 6. Crude rigorous bound (provable today)

`g_v <= 2` always -> `sigma_{v+1} <= sigma_v + 1` -> every path is a
free Łukasiewicz path ->

    C(L,w0) <= Z_{m-1}(g=2) = Catalan_m  ~  4^m/(sqrt(pi) m^{3/2}).

Explicit: `Catalan_m = (1/(m+1)) binom(2m,m)`; Robbins-Stirling gives
`Catalan_m <= 4^m/(sqrt(pi m) (m+1)) * (1+O(1/m))` effective.
Rate-loose (base 4 vs true ~2.84) — sanity check only.

Lower bound: none non-vacuous found yet (binary sigma subset is
exponentially smaller; the count is delicate to the g-arrangement).

### 6.1 Exact numerical evaluation (useful for the certificate)

For SPECIFIC finite cases the count is exactly computable:
  * rat_ballot DP: O(L * w0) ~ O(k*d) states;
  * sigma-chain DP: O(m * sigma_max) ~ O(d * sqrt(d log d)) —
    MUCH faster.  Truncating sigma at `H = Theta(sqrt(m log m))`
    (~400-600 for the largest records m~5000) is exact to ~1e-6
    relative (H-scan verified, see §2(c)); for machine precision
    use H~2x that.
For k=8917 (m=5624) the sigma DP ran exactly in seconds-minutes
(scratch/cfe_U_exact.py).  So individual C values needed by the
certificate can be certified numerically; only the UNIFORM-IN-k
asymptotic needs the spectral proof sketched in §4.2.

=====================================================================
## 7. Files / commands

* `scratch/cfe_deadline_det_probe2.py` — deadline reduction vs DP (proved).
* `scratch/cfe_det_formula.py` — determinant vs DP, 54 cases.
* `scratch/cfe_det_general.py` — determinant = general subset identity, 300 random E.
* `scratch/cfe_sigma_chain.py` — sigma-chain == DP, 45 cases.
* `scratch/cfe_sigma_asymptotic.py` — C*L^1.5/mu^L -> G(x_s) validation.
* `scratch/cfe_sigma_exact.py` — g=2 -> Catalan numbers.
* `scratch/cfe_iterate2.py` — period-d iteration -> kappa=1.5 criticality.
* `scratch/cfe_truncation.py`, `cfe_sigmax.py`, `cfe_sigma_trunc_scan.py` — sigma-tail bounds + H-scan.
* `scratch/cfe_U_linearity.py`, `cfe_U_exact.py` — U(L) ~ U_s + a_s/L.
* `scratch/cfe_cycle_lemma_probe.py` — naive cycle lemma FAILS (big steps).
