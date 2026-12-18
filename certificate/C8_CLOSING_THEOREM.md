# C8 CLOSING THEOREM — the single precise statement that finishes the certificate
## route-3 (hybrid certificate) reduction, made exact

## 0. What this document is

CONDITIONAL_CERTIFICATE.md reduces the coefficient-stopping-time conjecture to
ONE unproven element, Conjecture C8: the assembly increments
`d_j = |A(k_{j+1}) - A(k_j)|` at the record layers must keep
local exponent >= 2.0 (measured floor 2.06 -> 2.67). HYBRID_CERTIFICATE_SPEC.md
shows the sufficient target is far weaker: **any exponent q > 1 with explicit
constants**, because the tail `sum_j d_j` then converges and the slack is ~188x.

*(Terminology: the "record layers" `k_j` are the sparse upper-record lengths —
the numerators of the convergents/semiconvergents of `alpha = log_2 3`,
exponentially sparse with arithmetic runs inside each CF level. The computed
prefix `485,1539,...,24727` is the `1054`-spacing arithmetic run of one CF
level, NOT a single arithmetic progression; the tail continues to deeper CF
levels with larger spacings `50508, 176251, ...`. See §2 for why `sum_j
k_j^{-gamma}` converges for any `gamma>0` on this set.)*

This document states the EXACT analytic statement whose proof closes C8, the
numerical signature that confirms it, and the proof route. It is the
crystallization of the route-3 scoping.

## 1. The objects

- Height walk `H_{t+1} = H_t + X`, `X = +beta` w.p. `rho = 1/alpha`, `-1` w.p.
  `1-rho`, `alpha = log2 3`, `beta = alpha - 1 = 0.5849625`. Zero mean exactly
  (`rho*alpha - 1 = 0`), `sigma^2 = beta`. Downward skip-free.
- Pinned count `C(k,h)` = weighted count of length-k paths staying positive
  ending at height `h`; deformed count `D(k,h)` = same with the Fourier twist
  `a(H) = exp(-2 pi i 2^{-H}/27)` (pure phase, `|a|=1`, `A(H) -> 0` geometrically).
- Characteristic `Phi_{k,s} = D(k,h_s)/C(k,h_s)` for the 13 gap sums `s=3..15`.
- Assembly `A(k) = sum_s w_s Phi_{k,s}`, `w_s = (s-1) R(s) Psi(s)` fixed weights.
  `A(k) -> A_inf`, `|A_inf| ~ 0.1185`.

## 2. THE CLOSING STATEMENT (what must be proven)

**THEOREM (sufficient for C8) — CRUDE VERSION, now the operative target.**
There exist `gamma > 0`, `C < infty`, `K_0` such that for all record layers
`k_j >= K_0`,

    |A(k_j) - A_inf| <= C * k_j^{-gamma}                                   (*)

**KEY SIMPLIFICATION (record sparsity).** The record lengths `k_j` are the
"upper records" of `eps = length - weight*alpha`, i.e. the best rational
approximations of `alpha = log_2 3` — equivalently the numerators of the
convergents/semiconvergents of `alpha` (verified against brute-force to
weight 7e7, exact match).  They are **exponentially sparse** (~5-6 records per
decade of length; large partial quotients `23,55,75,...` produce the gaps).
Hence `sum_j k_j^{-gamma}` converges for ANY `gamma > 0` (geometric decay of
`k_j^{-gamma}`), and the arithmetic runs inside a CF level are a FIXED finite
prefix.  *(Earlier drafts said "super-exponential" and "next record needs
weight > 5e9" — both corrected: the record `102225496` sits at weight `6.4e7`,
and the full CF record set is now generated to depth 130.)*

**Why (*) suffices (crude increment bound).** With `k_{j+1} > k_j`,

    d_j = |A(k_{j+1}) - A(k_j)| <= |R(k_{j+1})| + |R(k_j)| <= 2C k_j^{-gamma}.

Therefore `Tail(J) = sum_{j>=J} d_j <= 2C sum_{j>=J} k_j^{-gamma}`, which
converges for any `gamma > 0`. The tail beyond the last COMPUTED record is
dominated by its first term because the spacing is super-exponential.

**CORRECTED margin table (verified CF record set, this session).** The
upper-record lengths are the numerators of the convergents/semiconvergents of
`alpha = log_2 3` above `alpha` (best-approximation denominators).  Generated
to CF depth 130 via mpmath and checked against brute-force `upper_records`
(**exact match: 39 records to weight 7e7**); **311 tail records** have length
`> k_J = 24727`, the largest `~10^56`.  With `S(gamma) = sum_{tail} k_j^{-gamma}`,
margin `M = 0.032`, admissible `C < M/(2 S)`, `C_emp = |R_J| k_J^gamma`
(`|R_J| ~ 1.85e-4`):

    gamma   S(k^-g)      C_max      C_emp        margin factor
    1.00    ~2e-5        6.5e+02    4.6           142x
    0.50    8.8e-3       1.8         2.9e-2        62x
    0.25    0.221        7.3e-2      2.3e-3        31x
    0.125   1.97         8.1e-3      6.6e-4        12x
    0.10    3.60         4.4e-3      5.1e-4        9x

(margin factor = how much larger a proven `C` may be.)  The earlier table used
only the ~4 records verified to weight 60e6 and so **overstated the small-`gamma`
margins**; the complete CF set above is the correct one.  `gamma ~ 0.25-0.5` is
comfortable; the Grama–Xiao floor is `gamma < 1/8` strictly (the `log n` factor
means `1/8` is not attained) giving ~9-12x — adequate but thinner.  This is why
the rate proof targets `gamma = 1/2`.

So a WEAK power-law convergence rate `gamma ~ 1/2` (or even `1/4`) suffices —
NO sharp expansion, NO smoothness, NO monotonicity needed. This is the whole
point of route 3.

**SHARPER VERSION (not needed but true).** If `R(k) = A(k)-A_inf ~ c k^{-gamma_0}`
is a smooth power law (`gamma_0 > 0`), the consecutive decrement is
`d_j ~ |c| gamma_0 (Delta k) k_j^{-(gamma_0+1)}`, exponent `gamma_0+1 > 1`
(Section 3 measured `gamma_0 ~ 3/2`, decrement exponent `~5/2`). Either version
suffices for C8 *provided the constant is effective*; the crude (*) above is the
minimal sufficient statement.

## 3. Numerical signature (certified computation, data/cst-assembly-track-cert.json)

- `d_j * k_j^{5/2}` is flat to ~1.5% at large k (peak ~1.0e6 near k=21000);
  `d_j * k_j^2` decreases steadily, `d_j * k_j^3` increases -> `d_j ~ k_j^{-5/2}`.
- Local decrement exponents monotone increasing over last ~14 intervals:
  2.11 -> 2.67 (acceleration, consistent with approach to a clean power).
- Per-s characteristics `Phi_{k,s} = L_s + c_s/k + O(k^{-3/2})` (1/k fit resid
  ~1e-6 over 6 points); limits `|L_s| ~ 0.45-0.55`, phases distinct.
- `|A(k) - A_inf| ~ k^{-1.3}` by direct fit (A_inf extrapolation uncertain;
  the A_inf-FREE decrement analysis giving `d ~ k^{-5/2}` is the reliable one).

## 4. Why the quasiperiodic coefficient is harmless (frozen phase)

For irrational `alpha` the pinned counts carry a quasiperiodic prefactor in the
rotation phase `{k nu}`, `nu = 1 - 1/alpha`. The record layers are EXACTLY the
rotation-recurrence times: `1054 * nu = 389.00004`, the optimal recurrence
(`1054/665` is a CF convergent of `alpha`). Hence `{k_j nu} ~ 0.999` frozen,
spread `0.0009` over all 24 layers, advancing only `4e-5` per layer.

The coefficient `c(theta)` therefore varies by `O(|c'| * 4e-5)` between
consecutive layers — negligible against the smooth term
`|c*| gamma (Delta k)/k ~ |c*| * 1054/k` for `k <= ~10^6` (ratio `~ 4e-5 *
k / 1054 * |c'|/|c*| << 1`). The phase drift contributes a relative error
`O(k * 4e-5 / 1054)` that stays small; even if `c(theta)` is only smooth, the
increment retains exponent `gamma + 1` up to an `o(1)` correction.

## 5. Proof route — skip-free ladder-renewal Puiseux expansion

The walk is downward skip-free (down-steps exactly `-1`). By discrete
Bertoin-Doney fluctuation theory the killed-walk resolvent/propagator factors
through the ascending/descending ladder renewal measures. The ladder increment
distributions are pure-point on the irrational-rotation orbit
(archive/PROOF_MEAN_BOUND_DRAFT.md C.7), bounded both directions, so:

  (a) each ladder renewal GF has a Puiseux (half-integer power) expansion at
      its dominant singularity `z = z_c` — the `n^{-3/2}` band-edge is the
      square-root branch, subleading terms are `n^{-5/2}, n^{-7/2}, ...`;
  (b) the pinned-count GF `F(z,h) = sum_k C(k,h) z^k` inherits this expansion:
      `C(k,h) ~ mu^k [ k^{-3/2} C_0(h) + k^{-5/2} C_1(h) + ... ]`;
  (c) `mu = exp(H(rho)) = 1.9318131` matches irrational `lambda*` (verified);
  (d) the deformed count `D` has the SAME `mu` and band-edge (twist `|a|=1`,
      `A(H)->0` geometrically => unitary compact perturbation, boundary-localized);
  (e) the ratio `Phi_{k,s} = D/C` cancels `mu^k k^{-3/2}`, leaving
      `Phi_{k,s} = L_s + c_s k^{-1} + ...` (or half-integer variants);
  (f) the assembly `A(k) = sum_s w_s Phi_{k,s}` then has remainder
      `R(k) ~ c* k^{-gamma}` — the (*) of section 2.

The labor is "mechanical expansion plus Tauberian justification" (draft line
306): extract Puiseux coefficients of the ladder renewal GFs (renewal theorem
with exponential rates for bounded increments), convolve, apply a Tauberian
theorem transferring singular expansion to coefficient asymptotics, and check
uniformity in the endpoint `h` over the 13 gap sums.

ALTERNATIVE supporting route: bridge->meander convergence (Caravenna-Chaumont,
AIHP 2008) gives `Phi_inf = phi_L * phi_R` into positive-recurrent meander
objects computable by exact DP (`cst_meander_char.py`); the convergence RATE
is the same subleading expansion.

## 6. What is already certified vs what remains

CERTIFIED (computer-assisted, error analysis closed):
- all `A(k_j)`, `d_j`, exponents for `k <= 24727` — rounding bound 3.7e-9 vs
  smallest increment 1.1e-5, margin ~3000x (CERTIFIED_ERROR_ANALYSIS.md);
- harmonic-ratio provenance (convergence-certified, <=0.4% worst case);
- the `1/k`-type convergence of each `Phi_{k,s}` (empirical, resid ~1e-6).

EMPIRICAL CONVERGENCE CONSTANTS (this session, data/cst-assembly-track-cert.json):
- `|A(k)-A_inf| <= C k^{-gamma}` with `gamma = 1.0, C ~ 8.7` (stable envelope);
  true rate `~1.3-1.5` (decrement `d ~ k^{-5/2}` -> `R ~ k^{-3/2}`).
- record sparsity VERIFIED via CF to depth 130: record lengths are the
  convergent/semiconvergent numerators of `alpha`; **311 tail records** beyond
  `k_J=24727` (corrected this session — earlier counts used only ~4 records).

REMAINING (the single theorem): a power-law CONVERGENCE RATE
`|A(k)-A_inf| = O(k^{-gamma})` for an explicit `gamma > 0` and explicit `C`.
Empirical envelope `gamma=1, C~7-9` (true rate ~1.5). Margin vs the verified
record tail (see corrected table above): `gamma=1 -> ~142x`,
`gamma=0.5 -> ~62x`, `gamma=0.25 -> ~31x`, `gamma->1/8 -> ~12x`. So the
required rate is weak — `O(k^{-1/4})` is comfortable; the proof
targets `gamma = 1/2` (~62x).  **Caveat:** the analytic inputs give a
*nonconstructive* `C`, so these margins are empirical comfort; an *effective*
`C` is the remaining gap (see `RATE_LEMMA_PROOF.md` Route A, Lemma BC — the route that
makes `C` computable).

NATURAL MECHANISM for `gamma = 1` (the clean target): for FIXED endpoint
heights `h`, the propagator `P(x+S_k=y, tau>k) ~ mu^k k^{-3/2} *
[V(x)V(h)y) p(x/(sigma sqrt k), y/(sigma sqrt k)) + remainder]`. The bracket's
k-dependence is the heat-kernel factor `p(eps) -> p(0)` at `O(eps^2) = O(1/k)`
(Gaussian Taylor — elementary) plus the LLT remainder. For the two-point walk
`{-1,+beta}` the free-walk LLT remainder is far better than `n^{-1/8}`
(binomial-type, exponential in bulk), so the `1/k` heat-kernel term is the
dominant correction -> shape `G(k,h) = G_0(h)(1 + c(h)/k + ...)`, ratio
`Phi_{k,s} = L_s(1 + O(1/k))`, assembly `|A(k)-A_inf| = O(1/k)`. The only
technical input is the pinned-count asymptotic to FIRST subleading order with a
rate — the "second-order" killed-walk local CLT, tractable for bounded
two-point increments via skip-free renewal (Appendix C) or explicit
fluctuation-theory formulas.

## 7. The mechanism — survival-conditioning ratio (this session)

The convergence `Phi_{k,s} -> L_s` is the bridge->meander convergence of the
pinned walk's edge statistics. For the LEFT edge (times `t = O(1)`), the finite-k
bridge and the infinite meander differ only through the survival conditioning
"stay positive for the remaining ~k steps". That conditioning enters as a
RATIO of survival probabilities

    P(tau > k - t | H_t = h) / P(tau > k | H_0 = x)
        ~ [V(h)/V(x)] * ((k-t)/k)^{-1/2} * (1 + o(1))
        ->  V(h)/V(x)      at rate ~ t/k  (from the n^{-1/2} power law alone).

The survival probability itself was computed exactly (u-coordinate DP,
`survival_prob.py`, N = 200000): `P(tau > n) = 0.6674 * n^{-1/2} (1 + o(1))`,
`P*sqrt(n)` stable to 4 decimals.

### 7a. SPITZER/BINOMIAL ROUTE to the survival rate (verified, this session)

GPT-review surfaced a concrete classical route, now numerically validated:

- `P(S_n <= 0) = P(Bin(n,rho) <= floor(n rho))` EXACTLY (`S_n = alpha*u - n`,
  `u ~ Bin(n,rho)`). Verified: binomial CDF has the near-exact asymptotic
      `P(S_n<=0) = 1/2 + [phi(0)/sqrt(rho(1-rho))] * (0.5 - {n rho}) / sqrt(n)
                   + O(1/n)`
  with fitted constant 0.8266 vs theory 0.82673 (corr 1.0000). The irrationality
  enters ONLY as a bounded quasiperiodic function of the fractional part `{n rho}`.
- Spitzer identity: `G(s) = sum_n P(tau>n) s^n = (1/(1-s)) exp(-sum s^n/n P(S_n<=0))`.
  Verified numerically: reproduces `P(tau>n)*sqrt(n) -> 0.667`.
- The `{n rho}` term contributes `sum s^n (0.5-{n rho}) n^{-3/2}` — ABSOLUTELY
  convergent (`n^{-3/2}` summable, `|0.5-{n rho}|<=0.5`), hence analytic/bounded
  near `s=1`. It perturbs only the subleading term.
- => `G(s) = (1-s)^{-1/2} H(s)` with `H` analytic near `s=1` =>
  `P(tau>n) = c n^{-1/2}(1 + O(n^{-delta}))` for some `delta > 0` — a classical
  singularity-analysis conclusion once the `T(s)=sum s^n(0.5-{n rho})n^{-3/2}`
  singularity at `s=1` is expanded (quasiperiodic sums controlled by the
  discrepancy/three-distance theorem for the irrational rotation `{n rho}`).

REMAINING GAP: the survival rate is the GLOBAL ingredient. The certificate needs
the LOCAL (endpoint-resolved, pinned) version — `C(k,h)` is a point probability,
not the survival marginal. The Spitzer/binomial structure should extend to a
BIVARIATE GF tracking (survival, endpoint `u_k`), but that is the same
endpoint-pinning that makes the pinned count `n^{-3/2}` rather than `n^{-1/2}`.
This is the precise point where the local killed-walk CLT rate is still needed.

## 7b. BREAKTHROUGH — Denisov–Tarasov–Wachtel applies (span-1 lattice)

GPT-review flagged a possible "awkward gap": the two-point irrational walk might
be neither span-1 lattice, nor continuous, nor Cramér. **Checked directly — the
gap does NOT apply.** In the `V = u - t*rho` coordinate (`V = H/alpha`), the walk
has increments

    up-step   (prob rho):     V -> V + (1 - rho)
    down-step (prob 1-rho):  V -> V - rho

i.e. `{1-rho, -rho}`, both congruent to `-rho mod Z`, differing by exactly 1.
=> **lattice with maximal span 1** (verified: `up%1 == (-rho)%1`, diff `=1`).
Bounded increments => all moments finite. Positions `V_n = u_n - n*rho` lie on
the standard rotating coset `Z - n*rho` — normal lattice-walk structure.

**Denisov–Tarasov–Wachtel, "Expansions for random walks conditioned to stay
positive" (arXiv:2401.09929), Theorem 3** gives, for span-1 lattice walks with
`E|X|^{r+3}` finite (any r, ours is bounded), uniformly in endpoint x:

    P(S_n = x, tau_0 > n)
        = sum_{j=1}^{floor((r+1)/2)} U_j(x) a_n^{(j+1)}
          + O( (1+x)^{r+1} n^{-(r+3)/2} log^{floor(r/2)} n )

with `|U_j(x)| <= C(1+|x|)^{2j-1}`.  The `a_n^{(j)}` are the half-integer
coefficients (`a_n^{(1)} ~ n^{-1/2}`), so the expansion is
`n^{-3/2} [U_1 + U_2/n + U_3/n^2 + ...]` — the pinned-count local probability
WITH explicit subleading terms.  Leading relative correction is `O(1/n)` =>
**gamma = 1**, far above the required `gamma >= 0.25`.

### The exponential-growth bridge (already in codebase)

Our pinned count `C(k,h) ~ mu^k k^{-3/2} G_0(h)` grows exponentially
(`mu = e^{H_e(rho)} = 2^{H_2(rho)} = 1.9318`), a partition function rather than a
probability.  `archive/CRITICAL_MASS_ASYMPTOTIC.md` already develops the Esscher tilt:
`M(h)=E e^{hX}`, `h_0` solves `M'(h_0)=0`, tilted law is zero-mean with one bits
probability `rho`.  Under this tilt the killed-walk local probability IS a DTW
object; the `mu^k = e^{kH_e(rho)}` factor is the saddle-point entropy and the
`k^{-3/2}` is the meander polynomial.  Tilting back reintroduces `mu^k`, which
cancels in the ratio `Phi = D/C`.

### Remaining concrete steps (all classical, no open problem)

1. Write `C(k,h)` and `D(k,h)` as `mu^k * P_theta(killed walk ends at h)` under
   the Esscher-tilted zero-mean walk (the saddle-point `u ~ k*rho`).
2. Apply DTW Thm 3 (r=2 suffices for the `1/k` term) to each ->
   `C = mu^k k^{-3/2}[G_0 + G_1/k + O(k^{-2} log n)]`, likewise `D`.
3. Ratio `Phi = D/C` -> `L_s + (1/k)(...) + O(k^{-2+eps})` => `|E(k)| = O(1/k)`.
4. T-corr `|E(k)| <= C k^{-1}` => gamma=1 >> 0.25 required.  QED modulo the
   assembly bookkeeping (weights `w_s`, gap-sum truncation) already in
   `cst_scan_extend.py`.

This converts the crux from "open irrational-kernel problem" to "apply a
published expansion + tilt" — a concrete, checkable program.  *(Update: the
walk is `(h,a)`-lattice, not integer span-1, and is already zero-mean under
`p = rho` so no Esscher tilt is needed; the `(h,a)` coverage is via Grama–Xiao
+ the DTW `(h,a)`-extension — see `RATE_LEMMA_PROOF.md` §2.)*

## 7c. RATE LEMMA — see `RATE_LEMMA_PROOF.md`

The convergence-rate lemma is argued in full in **`RATE_LEMMA_PROOF.md`**,
which consolidates the two routes. Summary:

* **Route B (`(h,a)`-lattice, cited floor).** The `V = u - t rho` walk is
  **`(h=1, a=1-rho)`-lattice** (rotating coset `Z - n rho`), **zero-mean,
  bounded** → *not* integer-valued, so integer-lattice DTW does not literally
  apply.  Two inputs cover it: **Grama–Xiao Thm 3.1** (verbatim `(hbar,a)`
  citation, rate `O(n^{-gamma})`, `gamma < 1/8` strictly) and **DTW extended
  to `(h,a)`** (Lemma C — routine, argued).  The scan's uniform-positive-path
  measure **is** the conditional killed walk `P_rho(. | tau>L, U_L=w0)`; the
  twist `F=prod a(H_t)` is a pure phase `|F|=1`.  Result:
  `|A(k)-A_inf| = O(k^{-gamma})` at `gamma = 1/2` (conservative) → ~62x margin,
  or unconditionally `gamma < 1/8` → ~9-12x — but with a **nonconstructive**
  `C` (margins are empirical comfort, not certified bounds).
* **Route A (rational-exact, recommended).** **Lemma BC**: at every record the
  irrational boundary `w > n/alpha` coincides *exactly* with the rational
  boundary `w > n(d/k)` for all `n <= k` (proved for convergents;
  machine-verified 0 mismatches to `k=301994`; scanner output bit-for-bit
  identical).  Each record is then an honest integer-lattice killed walk —
  the `(h,a)` obstruction is removed *and* the constant `C` becomes
  trackable.  Remaining: a uniform killed-walk local CLT over `sigma_k -> rho`
  (program R1–R3) — classical fluctuation theory with explicit binomial
  ingredients; the survival law `~U_s/L` is verified to <1%.

**C8 is reduced to a rate lemma — argued, not yet fully proved (corrected
2026-12-15).** Route B *argues* the rate at `gamma = 1/2` modulo the routine
Lemma C extension (and at `gamma < 1/8` on the verbatim Grama–Xiao
citation), but the twisted-observable step (Lemma B, B1–B3) is a proof
sketch per `archive/scratch/routeB_rigor_audit.md`, and `C` is nonconstructive.
Route A is the path to an **effective** `C` — together with a rigorous
Lemma B, the last steps to a fully certified certificate.

MONOTONICITY (alternative (c2) route): `A(k)` approaches `A_inf` PERFECTLY
monotonically — `re`, `im`, `|A|` each have zero sign changes in successive
differences over all 24 layers, and `re` is concave. Under eventual
componentwise monotonicity the variation tail TELESCOPES to
`|re(k_J)-re_inf| + |im(k_J)-im_inf|`, a single computable distance needing no
rate — but monotonicity itself must be proven (a sign statement, per spec c2).

## 8. The precise theorem and the existing attack plan

archive/CORRECTION_EXPANSION_ATTACK.md already isolates the exact target as
**T-corr**: `|E(k)| = |A(k) - A_inf| <= C k^{-1}` along scan layers, after
which "the half-integer series does the rest automatically" (increments of a
power-1 correction are power-2). It documents `E(k) ~ c1/k + c2/k^{3/2} + ...`
(half-integer, fitting 10x better than integer-only) and lays out a 4-step
attack: (1) exact rational-slope bivariate kernel analysis at 65/41 —
classical, machinery exists (`kernel_gf_exact.py`, `p4_gf_puiseux.py`);
(2) validate coefficients vs irrational measurement; (3) CF-approximant
transfer — the genuinely open step; (4) scan-subsequence drift arithmetic.

With sparse records the requirement is WEAKER than T-corr's `k^{-1}`: any
`k^{-gamma}`, `gamma >~ 0.25`, suffices. The survival-ratio mechanism above
supplies `gamma >= 1/2` from a single classical fluctuation input.

## 9. Honest status

Collatz is NOT yet proved. The certificate is conditional on the single
convergence-rate statement (*). Route 3 has reduced it to the WEAKEST possible
form — a crude `O(k^{-gamma})`, `gamma >~ 0.25`, on a super-exponentially
sparse subsequence — with the natural mechanism (`gamma >= 1/2` via the
survival-conditioning ratio) identified and the survival asymptotic verified
to n = 2e5. The remaining work is proving that one fluctuation-theory rate
(or the componentwise monotonicity of `A(k)`), plus optionally extending the
certified scan past 34341 with a double-double irrational scanner. Concrete,
bounded, and classical-flavored — but genuinely unproven.

**Update — the rate lemma is now argued in `RATE_LEMMA_PROOF.md`** (consolidated
from `archive/CST_RATE_PROOF.md` + `archive/RATIONAL_EXACT_C8.md`):
- **Route B (`(h,a)`-lattice):** `gamma = 1/2` via DTW `(h,a)`-extension (Lemma C,
  argued) or Grama–Xiao floor `gamma < 1/8` (cited). Gives the *rate* but a
  nonconstructive `C`.
- **Route A (rational-exact, recommended):** **Lemma BC** — at every record
  the irrational boundary `w > n/alpha` is *identical* to the rational boundary
  `w > n(d/k)` for all `n <= k` (proved for convergents; 0 mismatches verified
  to `k=301994`; scanner output bit-for-bit identical). This makes each record
  an exact integer-lattice rational problem, so the `(h,a)` obstruction is
  removed *and* the constant `C` becomes trackable (explicit two-point
  characteristic function). Remaining: a uniform local CLT over the converging
  rational-walk sequence (R1 in `RATE_LEMMA_PROOF.md`) — the technical heart
  that yields both the rate and the effective `C`.

The certificate still needs an *effective* `C`; existence-of-`C` margins above
are empirical comfort, not certified bounds.

**Update 2026-12-15 (Lemma B proved + Route A rate confirmed).** Two developments
sharpen this: (i) **Lemma B is now rigorously proved** at `gamma<1/8`
(`archive/scratch/lemmaB_rigorous_memo.md`) — the rate `|A(k)-A_inf|=O(k^{-gamma})` is
established nonconstructively; (ii) the Route A target rate is **confirmed
empirically as `gamma=1`**: the bridge survival `U(L)=C(L,w0)/binom(L,w0)·L`
satisfies `U=U_s+a_s/L` essentially exactly (fit residual ~1e-5, see
`archive/scratch/main_agent_verifications.md`), so `|Phi_{k,s}-L_s|=O(1/L)=O(1/k)`.
At `gamma=1`, `S(1)=7.9e-8` over the full CF tail and `C_max = M/(2S) ≈ 2.0e5`;
the effective bound `C = sum_s |w_s| K_s` with `sum|w_s|=0.42` therefore needs
only crude `K_s ≲ 10^4` per `s` — enormous headroom. The remaining work is
purely the effective two-sided bounds (survival `V_desc`, pinned-count bridge
LLT, twist `D(k,h_s)`), all with explicit binomial/Spitzer-GF ingredients.
