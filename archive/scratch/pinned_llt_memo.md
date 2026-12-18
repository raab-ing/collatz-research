# Pinned-count bridge local CLT — effective bound routes (subagent 8474e785)
# Status: ANALYSIS. Recommended route + honest gaps. Parent wrote this file
# (subagent was read-only); probe script in scratch/pinned_sandwich_probe.py.

## 0. Context confirmed
- ballotPosWeight(L,w)=C(L,w); bivariate GF F(z,u)=exp(H(z,u)),
  H=Σ z^k T_k(u)/k, T_k(u)=Σ_{b>kρ}C(k,b)u^b — VERIFIED exactly, 0 mismatches
  (scratch/gf_route_memo.md §1). Rational-record F_{k,d} identical for L≤k (Lemma BC).
- Free meander GF B(z)=F(z,1) has dense singularities on |z|=1/μ — NATURAL BOUNDARY
  (quasi-periodic {kρ}); classical singularity analysis FAILS.
- Pinned profile: C(L,w0)~μ^L L^{-3/2}·G(x_L), G(x)≈0.80·V(x)·u_c^{-x};
  U_s/V(x_s)≈1.0026, c≈1.003 k-independent (RATE_LEMMA_PROOF §1.4).
- Certificate tolerance: margins 9x–30000x by γ; only CORRECTNESS matters,
  constants may be ~10^3–10^4 loose.
- C(L,w0)/binom(L,w0)=P_{σ_k}(T_1..T_{L-1}>0 | T_L=T_end) EXACT bridge survival.

## 1. VERDICT — Route C re-aimed at crude two-sided bounds
Route C (fluctuation factorization) powered by ELEMENTARY MONOTONE TAUBERIAN
on the exact Spitzer GF — NOT singularity analysis. Route D staircase sandwich
is the auxiliary lemma for boundary comparisons.

### KEY OBSERVATION (new)
Certificate needs a CRUDE two-sided bound, not the asymptotic. For the
one-sided survival q_n=P_0(τ>n), exact Spitzer GF Q(z)=(1-z)^{-1/2}e^{H(z)}
has |e^{H(z)}|∈[e^{h0-C√|1-z|}, e^{h0+C√|1-z|}] UNIFORMLY on closed disk |z|≤1,
C≤6·C_BE·β3/σ3 explicit from Berry–Esseen (|a_k|≤0.62 k^{-1/2};
H(z)-h0=O(|1-z|^{1/2}) explicit, PROVED modulo Berry–Esseen citation).

Since q_n is MONOTONE DECREASING, elementary Tauberian comparisons give
effective two-sided bounds RIGHT NOW, bypassing the natural boundary:
- Upper: n·q_n ≤ Σ_{k≤n}q_k ≤ e·Q(e^{-1/n}) ≤ e^{1+h0+C/√n}(√n+O(1))
  => q_n ≤ e^{1+h0+C'}/√n  (explicit ~few×0.667).
- Lower: split Q(e^{-1/n}) at k=n via monotonicity
  (Σ_{k>n}q_k e^{-k/n} ≤ q_n·n·e^{-1}/(1-e^{-1})) and solve
  => q_n ≥ c·n^{-1/2}, c≈e^{h0-2C}/8-type explicit. Slack ~10-50x, in tolerance.
NO Diophantine input, NO analytic continuation, NO Tauberian-remainder theorem
for the TWO-SIDED bound. (The O(n^{-δ}) RELATIVE-error for the γ-rate still
needs quantitative Tauberian — sharper theorem, not the crude bound.)

### Lifting marginal -> pinned: exact midpoint convolution
P_x(τ>n,S_n=y) = Σ_z P_x(τ>m,S_m=z)·P_y^rev(τ̂>n-m, Ŝ_{n-m}=z)  (exact, any m).
m=n/2:
- Upper: P_x(τ>m,S_m=z) ≤ P(S_m=z)·b_surv(z), b_surv nondecreasing in z
  (bridge-survival monotonicity — standard, provable by endpoint raising);
  combine survival marginal bound + window [0,c√m] where bridge survival
  effectively ≤min(1,c'·x·z/m) (reflection-principle-type bound, effective
  for lattice walks — THE one analytic input to make rigorous).
- Lower: restrict convolution to z∈[a√m,b√m]; bridge survival bounded below
  by effective discrete-reflection ≥1-exp(-c·x·z/m)-type; free endpoint probs
  effective via Robbins–Stirling; marginal survival gives V(x)·m^{-1/2}.
Result: c_low·V(x)V̂(y)n^{-3/2} ≤ P_x(τ>n,S_n=y) ≤ c_high(1+x)(1+y)n^{-3/2},
all constants explicit. ×binom(L,w0) (Robbins–Stirling effective) gives
C(L,w0)∈[c_low,c_high]·μ^L L^{-3/2}·V(x_L) up to measured u_c^{-x} tilt.

### Precise theorem needed (R1a-effective)
∃ explicit c_low,c_high,n0: ∀ record (k,d), ∀ L≤k with n0≤L, ∀
x=w0-⌊L·d/k⌋∈[0,X] (X≈10):
  c_low·V_{k,d}(x0)V̂_{k,d}(x)L^{-3/2}μ_{k,d}^L u_c^{-x}
    ≤ C_{k,d}(L,w0)
    ≤ c_high(1+x)V_{k,d}(x0)L^{-3/2}μ_{k,d}^L
V,V̂,μ_{k,d} explicit record-lattice renewal fns + entropy rate; x0 start
clearance. Constants ~10^2-10^3 loose OK.

Uniformity in k: record walk = fixed Bernoulli w-walk vs moving boundary tσ_k,
|σ_k-ρ|≤1.58/k => boundary shift ≤1.58 lattice units over t≤k => absorbed
into x→x±2 by staircase monotonicity (L2) — bounded V-ratio factor, FREE
because only crude constants needed. Huge margin makes R1c-uniformity trivial.

## 2. Where every constant comes from
| constant | source | status |
| q_n two-sided Θ(n^-1/2) | Spitzer GF + monotonicity + |H|≤h0+C|1-z|^1/2 | PROVABLE today (Berry–Esseen explicit) |
| free endpoint P(S_n=y) | Robbins–Stirling on binom(n,j) | PROVED effective |
| V(x) renewal fn | explicit binomial series via Spitzer LT ψ(λ)=1-exp(-A(λ)); 1≤V(x)≤(x+1)/E[H+] | computable; E[H+]=0.2894,E[H_desc]=0.4038 |
| μ=2^{H2(ρ)}=1.9318, u_c^{-x} tilt | entropy saddle, exact | PROVED |
| bridge survival in [0,c√m] window | reflection/ballot bound — ONE lemma to write | ARGUED (classical,effective) |
| record/irrational boundary match n≤k | Lemma BC | PROVED machine-verified |
| quasi-periodic vs rational skeleton | L2 staircase monotonicity, O(1) shifts | PROVED (combinatorial) |

## 3. Honest gaps / difficulty
1. Effective meander-window bound (bridge survival ≤/≥ 1-e^{-cxz/m} for
   two-valued lattice walks): the ONLY real lemma to write. Discrete
   reflection for {0,+1} steps vs Sturmian boundary — nonstandard (moving
   boundary) but boundary-only-moves-down helps. ~3-5pp, moderate risk.
   Alt: per-record periodic-skeleton algebra gives it for n≤q² directly.
2. x=O(1) two-sided survival: monotone-Tauberian covers x=0; lift to x∈[0,X]
   via O(1) boundary shifts (crude) — loses only constant factors. Low risk.
3. Full γ=1 rate (relative error O(n^-1)): still needs quantitative Tauberian
   (~3-6pp, δ≈1/4-1/2) OR DTW — but DTW O-constants NON-EFFECTIVE
   (arXiv:2401.09929/EJP31(2026) standard O-notation): gives rate SHAPE not
   constant. Irrelevant for crude theorem.
4. Effort: crude two-sided pinned bound ≈ 8-15pp, ~1 week, low-moderate risk;
   ONLY route where every ingredient is already explicit or combinatorial.

## 4. Probe (parent runs scratch/pinned_sandwich_probe.py)
(i) q_n*sqrt(n) range vs crude bounds; (ii) midpoint convolution exactness;
(iii) pinned ratio band C(L,w0)L/(binom·V(x_s)) in [0.5,5] across records s=3..15.

## 5. Can cPos_succ_eq yield the local asymptotic?
NOT cheaper. The recursion IS the source of F=exp(H) but [z^L u^{w0}] needs
bivariate singularity analysis hitting (a) natural boundary (irrational GF),
(b) ~k branch points (F_{k,d}), (c) caustic saddle at u_c. Existing Lean
spitzExp majorant gives free-count UPPER bound; could extend to bivariate
majorant for C(L,w0)≤C·μ^L L^{-3/2}(1+x)^2 — effective UPPER only (~2-4wk
Lean). LOWER bound needs the probabilistic sandwich. VERDICT: use Lean
recursion as the VERIFIED OBJECT feeding the Tauberian argument; do NOT do
the asymptotic inside Lean.

## 6. Bottom line
Most viable effective two-sided bound is NOT an asymptotic result:
(1) monotone-Tauberian two-sided bounds on exact Spitzer GF Q=(1-z)^-1/2 e^H
    with H uniformly bounded on closed disk (constants explicit via Berry–Esseen);
(2) exact midpoint convolution splitting pinned prob into two one-sided
    meander factors;
(3) ONE effective reflection/window lemma for bridge survival at diffusive ht;
(4) staircase monotonicity absorbing all quasi-periodicity + record-slope
    variation into O(1) height shifts.
Every constant explicit; ~30000x margin makes looseness irrelevant.
Routes A/B remain certified fallbacks; Lean recursion certifies the OBJECT.
