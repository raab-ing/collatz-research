# Proof skeleton: uniform moment bounds and convergence for bridge memory

Status: proof skeleton modulo cited heat-kernel inputs (2026). Not yet a
complete proof: the cited inputs must be verified to apply with the needed
uniformity, and epsilon-management is unfinished. This document records the
exact structure of the argument so gaps are explicit.

## 0. Setup (all exact)

- Height walk: steps +beta = alpha-1 w.p. rho = 1/alpha, -1 w.p. 1-rho,
  zero mean, variance sigma^2 = beta (exact identity: rho beta^2 + (1-rho) = beta).
- Lattice: span alpha, positions at time t in coset -t + alpha Z; weight is
  the integer lattice coordinate. Positivity H_t > 0 fixed boundary.
- V = positive harmonic function for the killed walk (renewal function),
  Vhat the dual. Documented bounds y <= Vhat(y) <= y + beta.
- Bridge measure: rho-walk conditioned positive on [0,n] and pinned H_n = y
  with y bounded (strict layers: y -> 1 - epsilon). Identical to the uniform
  exact-weight word measure.
- Memory: Y = sum_{t: b_{t+1}=1} 2^{-H_t}, increments positive, bounded by 1.

## 1. Mean-bound skeleton

Position contribution factorization (Markov property, exact):

```
c_n(t) = sum_h 2^{-h} rho p_t^+(0,h) p_{n-t-1}^+(h+beta, y) / p_n^+(0,y)
```

**Step 1 — backward/forward ratio bound.** For t <= n/2, y bounded:
the heat-kernel asymptotics for the fixed-endpoint regime give uniformly

```
p_{n-t-1}^+(h+beta, y) / p_n^+(0,y)
   <= C1 (V(h+beta)/V(0)) ((n-t-1)/n)^{-3/2}
   <= C2 V(h)/V(0)
```

where the first inequality is the fixed-endpoints kernel asymptotic
`p_m^+(a,b) ~ c V(a) Vhat(b) m^{-3/2}` applied to numerator and denominator,
valid because y stays bounded and (n-t)/n in [1/2,1].
INPUT NEEDED: Grama-Xiao arXiv:2509.14009 uniformity in the spatially bounded
regime, or Caravenna-type fixed-endpoint asymptotics; must confirm the error
is uniform in h (the geometric weight 2^{-h} then absorbs large-h error).

**Step 2 — reduction to the meander marginal.**

```
c_n(t) <= C2 rho sum_h 2^{-h} p_t^+(0,h) V(h)/V(0)
        = C2 rho E^{h}[ 2^{-H_t} ]  (up to the up-step weighting)
```

where E^h is the h-transformed positive meander: the h-transform identity
`P^h_t(0,h) = p_t^+(0,h) V(h)/V(0)` is exact (telescoping harmonic ratios).

**Step 3 — meander marginal decay.** For fixed h, the positive kernel
asymptotic `p_t^+(0,h) ~ c V(0) Vhat(h) t^{-3/2}` gives

```
E^h-marginal at fixed height h  ~  c' V(h) Vhat(h) t^{-3/2}
```

and since V grows at most linearly (Vhat(y) <= y+beta, similar for V),
`sum_h 2^{-h} V(h) Vhat(h) < infinity` geometrically. Hence

```
c_n(t) <= C3 t^{-3/2}   uniformly in n and in t <= n/2.
```

INPUT NEEDED: uniformity of the fixed-x kernel asymptotic in x up to the
geometrically-tailed range; standard heat-kernel remainder control.

**Step 4 — summation.** Sum over t <= n/2: sum t^{-3/2} converges; the right
half is symmetric (time reversal swaps V and Vhat). Therefore

```
sup_n E[Y_n] < infinity.                                        [TARGET A]
```

Numerically: mean -> ~13.54 along strict layers, so the truth is strong.

## 2. Second-moment skeleton

E[Y^2] = sum_{t1,t2} joint position correlations. For t1 < t2 both in left
half, insert kernel convolutions over intermediate states and apply the same
heat-kernel factorization; the geometric weighting 2^{-(h1+h2)} controls all
large-height error terms. Expected result: sup_n E[Y_n^2] < infinity.
Numerically variance -> ~43.2. WORK NOT YET EXPANDED — this is the main
remaining mechanical piece. Higher moments analogous but increasingly tedious.

## 3. Tightness and convergence skeleton

1. Moment bounds give tightness and uniform integrability of (Y_n).
2. Finite-window convergence: on any fixed time window [0,T], the positive
   bridge marginal converges to the h-transformed meander (classical —
   fixed-endpoint kernel asymptotics, same inputs). Same for the right edge
   under time reversal, with endpoint height y_s entering only the right edge.
3. Middle vanishing: positions in [T, n-T] contribute mean <= C4 T^{-1/2}
   uniformly (summation of the t^{-3/2} bound), hence vanish as T -> infinity.
   STRONGER STATEMENT NEEDED for the middle: the same heat-kernel convolution
   in the scaling regime.
4. Therefore every subsequential limit of Y_n is the sum of two independent
   meander edge memories; uniqueness gives convergence in distribution.
   The characteristic Phi_infty(s) = phi_L(1/27) phi_R(1/27; y_s) follows.

## 4. What this does NOT yet give

- Convergence RATES. The heat-kernel remainders are o(1) without explicit
  rates in general; rates are needed for a certified nonvanishing evaluation.
  Possible route: exact DP computation at length 15241 + rigorous coupling
  error bounds, or spectral analysis of the strict-layer transfer cocycle.
- Nonvanishing itself. Once convergence is proved, the target is the single
  fixed number phi_L phi_R ~ magnitude 0.45 — attack via quantitative
  refinement, Bernoulli-convolution-type Fourier analysis, or arithmetic
  structure of memory mod 3^d.

## 5. Validation status of the inputs

- Survival constant P(tau>t) t^{1/2} = 0.667 stable over three octaves.
- Fixed-excess kernel t^{3/2} stabilization confirmed numerically.
- Bridge-to-meander fixed-position marginal convergence: decrements halve
  with each doubling of n (measured at t=50,100,200 across n=988,1976,3952).
- Marginal products c(t) t^{3/2} cluster around 8-9 at converged positions.
- rho-measure bridge equals uniform exact-weight word measure (numerically
  exact: mean 12.4255 vs sampler 12.42 at n=484).


## 6. Literature inputs verified in detail (2026, arXiv:2509.14009 inspected)

Key confirmations from the Grama-Xiao text itself:

1. **Rates exist.** Theorem 2.1 (their [25]): persistence approximation
   `|P(tau_x>n) - V_n(x)/(sigma sqrt n)| <= (c/sqrt n) R_{n,delta}(x)` with
   `R_{n,delta}` involving power terms `n^{-delta/4}`. Our increments are
   bounded, so delta can be chosen large — strong power rates.
2. **The product heat-kernel form is exact in shape.** Equation (1.7):
   `P(x+S_n=y, tau>n-1) ~ V_n(x) Vhat_n(y)/(sigma^3 n^{3/2}) p(x/(sigma sqrt n), y/(sigma sqrt n))`
   uniformly for `x,y in Z_+` with `|y-x| <= sigma sqrt(q n log n)`, refining
   Caravenna WITH a rate function `r_n(x,y)`.
3. **Uniformity range suffices.** The memory weighting 2^{-h} makes heights
   beyond O(1)-ish irrelevant polynomially and beyond O(sqrt(t log t))
   irrelevant super-polynomially, so the uniformity window covers everything
   the moment proof needs. The mean-bound assembly therefore has no
   uniformity gap in principle.
4. Boundary is strict negativity `tau_x = inf{k: x+S_k < 0}` — matches
   coefficient positivity exactly.
5. Lattice coset bookkeeping: positions at time t lie in coset -t+alpha Z
   (the walk is lattice span alpha with rotating coset). Standard lattice
   local-limit bookkeeping applies; this must be tracked carefully in the
   writeup but is not an obstacle.

## 7. Certificate-via-rates path (strategic note)

The heat-kernel rates are power-law in n. Strict layers grow arithmetically
(1054 per layer). Exact DP resonance values are computable to length 15241 in
seconds. If constants can be made effective for this specific two-valued walk
(bounded increments — much easier than the general case), then the limit
evaluation becomes certifiable: exact computation at finite length plus a
rigorous power-law tail bound. This avoids needing abstract nonvanishing
theorems entirely. Effectiveness of constants is the central obstacle;
general heat-kernel literature constants are usually ineffective, but the
skip-free two-valued walk may admit direct exact renewal analysis.


## 8. Exact harmonic-function structure (2026 literature)

The harmonic function has the exact probabilistic form (arXiv:2110.05123
and references): `V(x) = -E[S_{tau_x}]` where the walk starts at 0 and tau_x
is the exit time of the shifted walk x+S. Since exit requires the unshifted
walk near -x,

```
V(x) = x + E[undershoot(x)]
```

where the undershoot below 0 on exit lies in (0,1) — the walk is downward
skip-free, so crossing 0 lands in (-1,0). Therefore exactly

```
x < V(x) < x + 1     for all x,
```

consistent with the documented undershoot bounds y <= Vhat(y) <= y+beta in
ENDPOINT_GAP_LIMIT.md. For simple symmetric integer walk this reduces to the
classical V(x)=x+1. For our walk the undershoot distribution is governed by
the dense-lattice fractional positions — itself a mixed radix 2/3 object
worth exact study. Effectiveness consequence: all harmonic factors in the
heat-kernel asymptotics are pinched between explicit linear functions, so the
only ineffective constants remaining are the heat-kernel error constants
themselves.
