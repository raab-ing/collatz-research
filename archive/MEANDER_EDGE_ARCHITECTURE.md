# Meander-edge architecture for the power-of-three resonance

Status: numerically validated architecture (2026). This document supersedes
the earlier framing in which memory was a single opaque heavy-tailed object.
Nothing here is yet a convergence proof.

## 1. Exact algebraic reduction (proved, validated)

Finite resonance factorization (see `PREFIX_MEMORY_FACTORIZATION.md`):

```
G(3^{d-2})/F_k = sum_{s>=3} (s-1) [C^+_{k-1-s}(d-2)/F_k] Psi(s) Phi_{k,s}
```

No independence hypothesis is used: concatenation `W = P 1 0^{g2-1} 1 0^{g1-1} 1`
is exact. `Phi_{k,s}` is the memory characteristic of the shortened positive
prefix of length `k-1-s`, weight `d-2`, endpoint height `y_s -> s+1-2alpha`.

Terminal arithmetic (`TERMINAL_EDGE_POSITIVITY.md`, certified):

```
B_inf = sum_s (s-1) R(s) Psi(s),   |B_inf| >= 0.0892324  (interval certificate)
```

## 2. Excess coordinates (exact, validated)

See `EXCESS_MEMORY_DECOMPOSITION.md`. Writing `W_t = m_t + E_t` with `m_t` the
mechanical minimum weight gives

```
positivity <=> E_t in Z_{>=0}
2^{-H_t} = 3^{-E_t} 2^{-delta_t},   delta_t in (0,alpha),   1/3 < 2^{-delta_t} < 1
```

Memory is a base-3 weighted local time of an integer-valued, downward AND
upward skip-free excess walk, modulated by a bounded rotation factor from the
skew product `theta_{t+1} = theta_t + 1/alpha (mod 1)`.

## 3. The edge decomposition (numerically validated)

Exact uniform sampling of positive parent bridges (`cst_convolution_test.cpp`,
`cst_edge_middle_test.cpp`):

At length n=4700 (k=4701, 30000 samples):

```
mean total memory 13.3507, variance 41.20
independent convolution of halves: variance 40.96, quantiles match to ~0.1
mid-half fraction of mean memory: 0.143 (n=484), 0.067 (n=2592), 0.050 (n=4700) -> 0
corr(left,right) ~ 0.001
```

Characteristic factorization at the resonance frequency 1/27:

```
|E[e^{-2 pi i Y/27}]|      = 0.4526   (measured on total memory)
|phi_L| |phi_R|            = 0.6679 * 0.6821 = 0.4556   (edge product)
ratio                                            0.993
```

Matches the DP scan value `|Phi_{15241,3}| = 0.4510` at the shifted endpoint.

Conclusions supported numerically:

```
Y_bridge = Y_left + Y_right + o(1)     (in probability)
Y_left, Y_right asymptotically independent
Phi_infty(s) = phi_L(1/27) * phi_R(1/27; y_s)      (multiplicative!)
```

The left edge starts exactly at the boundary (meanL~8.1 over half the bridge);
the right edge ends at height y_s (meanR~5.2). They are NOT identically
distributed; the endpoint height s-dependence of Phi enters only through the
right edge.

## 4. The refined proof program

The nonvanishing of the full resonance now decomposes into:

(A) **Edge law theory** — the infinite positive meander's memory functional
    `Y_edge = sum_t b_t 2^{-H_t}` is a.s. finite with controlled tails, and the
    bridge edges converge to it with uniform integrability. Closest literature:
    Véchambre arXiv:1507.02949 (Levy analogue, self-decomposability),
    Hong–Sun 2024 (local time of walks conditioned positive).

(B) **Middle vanishing** — memory in the middle time fraction -> 0 uniformly.
    Microscopic lattice boundary-layer estimate for low excess levels.

(C) **Nonvanishing of the edge characteristics at frequency 1/27** —
    since the total factorizes multiplicatively, it suffices that EACH edge
    law's characteristic is nonzero at 1/27. Numerically both are ~0.67.
    Possible routes: perpetuity/random-affine structure from ladder renewal,
    arithmetic structure of memory modulo 27, or direct magnitude bounds.

(D) **Assembly** — insert rigorous intervals for `|phi_L|, |phi_R|` and the
    endpoint-height dependence into the weighted sum with certified `R(s)` and
    `Psi(s)`. The s=3 channel dominates: measured term magnitudes at k=15241:

```
s=3: +0.102 (weight 0.244 x |Psi|=0.924 x |Phi|=0.451)
s=4: -0.061 partial cancellation
s>=5 contributions each < 0.011, geometrically decaying
net |resonance| ~ 0.11, matching the observed ~0.12 plateau
```

A triangle-inequality certificate would need roughly `|Phi_infty(3)| >= 0.4`
plus geometric tail control; using exact s=3,4 phases relaxes this. Either way
the missing input is entirely in (A)-(C).

## 5. What is exact arithmetic vs. probability

Exact and done: concatenation factorization, terminal Psi closed form,
excess decomposition, carry/mixed-adic reciprocity, strict-layer structure.

Probabilistic and open: everything in section 4(A)-(C). The probabilistic
objects are now classical in shape — a two-valued zero-drift random walk
(steps +beta w.p. rho, -1 w.p. 1-rho) conditioned positive — but with a dense
lattice and a quasiperiodic boundary in the excess frame. The skip-free
structure in BOTH frames is the key technical asset.

## 6. Scope caution

This architecture is supported by exact algebra plus extensive numerics
(lengths to 15241, tens of thousands of exact samples). It is not yet a proof
of convergence, tightness, or nonvanishing for any probabilistic component.

## 7. Per-position marginal evidence (cst_position_marginals.py, cst_tail_profile.py)

Exact rho-measure forward/backward kernel computation (validated: forward and
backward endpoint kernels agree to ratio 1.0000; rho-measure mean 12.4255 at
n=484 matches exact sampler 12.42, confirming the rho-tilted bridge equals the
uniform word measure).

Per-position mean memory contributions c_n(t) at fixed t DECREASE in n and
appear to converge to meander marginals:

```
t        n=988       n=1976      rough limit (doubling extrapolation)
50       0.02326     0.02256     ~0.022
100      0.00957     0.00893     ~0.0083
200      0.00440     0.00374     ~0.0031
```

Estimated decay exponent from converging ratios: p ~ 1.3-1.4 > 1, i.e.
mu(t) = O(t^{-p}) summable — consistent with finite-mean edge laws and the
observed convergence of total means (12.43 -> 12.90 -> 13.13 -> scan-extrapolated ~13.5).
Larger-t ratios look slower only because fixed windows become middle-contaminated
(t/n no longer small); they are not meander marginals.

Memory-position profile (n=1976): first-50 steps 5.58, last-50 steps 2.81;
bulk proportional middle contributes a vanishing fraction (see section 3).

## 8. Heat-kernel verification (2026)

Direct verification of the Grama-Xiao input shapes for the exact rho-walk:

```
survival:  P(tau > t) * t^{1/2} = 0.666, 0.667, 0.667  (t=200,400,600)
fixed-excess kernel: p_t(e) * t^{3/2} stabilizing
  excess 3: 9.71, 10.10, 9.91
endpoint kernel near boundary ~ linear in excess (Rayleigh boundary layer)
```

The uniform heat-kernel machine (arXiv:2509.14009) therefore applies with
quantitative constants already visible at moderate n. The moment-bound proof
is now a concrete analysis exercise rather than a speculative one.

## 9. Measure-theoretic note (important)

The fair-coin word measure makes positivity exponentially rare; all positive
random-walk machinery must be applied in the rho=1/alpha tilted measure, under
which the height walk is zero-mean lattice span-alpha. Exact-weight pinning
makes the tilted bridge identical to the uniform word bridge because the tilt
rho^w(1-rho)^{n-w} is constant on each exact-weight class. Verified
numerically as noted above.

## 10. Frequency spectrum of the memory characteristic (cst_freq_scan.cpp)

Empirical characteristic magnitudes of memory at frequencies theta = 3^{-j},
k=4701, 20000 exact samples (total = full bridge memory, left/right = halves):

```
theta    |total|   |left|   |right|   factorization ratio
1/3      0.0035    0.0606   0.0489    1.16
1/9      0.0647    0.2678   0.2571    0.94
1/27     0.4522    0.6722   0.6756    0.996
1/81     0.8861    0.9414   0.9416    1.00
1/243    0.9860    0.9930   0.9930    1.00
1/729    0.9984    0.9992   0.9992    1.00
```

Consequences:

1. The multiplicative edge factorization holds across the entire spectrum
   (ratio ~1 at every frequency), further confirming the architecture.
2. High frequencies are completely smoothed out: memory is spread over a range
   ~30-40, so modes at memory-frequency 1/3 and above are essentially dead.
   They cannot be persistent obstruction channels.
3. Low frequencies barely cancel: theta <= 1/81 gives magnitude > 0.88.
4. The power-of-three resonance lives exactly at the transition frequency
   theta ~ 1/27 where memory neither smooths nor preserves. The persistence of
   the resonance is therefore a quantitative fact about the limiting variance
   (~43) being on the scale of 27^2/4-ish — not an arithmetic accident.
5. Since the limiting memory distribution is a fixed law (if convergence is
   proved), its characteristic at frequency 1/27 is a fixed complex number of
   magnitude ~0.45. Nonvanishing then reduces to quantitative convergence
   rates plus certified evaluation — no infinite divisibility or exotic
   structure is strictly required. The heat-kernel program is the path to the
   rates.

Note: at theta=1/3 the total characteristic magnitude is 0.0035 — nearly zero.
Any proof route that would require nonvanishing at high frequencies is doomed;
the proof must be specific to the O(1/27) scaling window. This is consistent
with the resonance only appearing at modes z scaling like 3^{d-O(1)}.


## 11. Exact infinite-meander simulation (cst_meander_sim.py, 2026)

The harmonic function is computed exactly (up to horizon truncation) by
backward survival recursion on the integer (weight,time) lattice, with
positivity `3^a > 2^b` exact. Survival constant check: S_800(0) = 0.023599
vs theoretical 0.667/sqrt(800) = 0.023582. The h-transformed meander uses
ratio transitions `rho S(a+1,b+1)/S(a,b)` — normalization cancels.

Canonical edge law (height-0 start, 20000 simulations, 600 steps):

```
mean 7.559   variance 16.18
quantiles: 10% 3.73, 25% 4.68, 50% 6.40, 75% 9.28, 90% 12.93, 99% 21.54
|phi(1/3)|  = 0.060
|phi(1/9)|  = 0.292
|phi(1/27)| = 0.714   arg/pi -0.503
|phi(1/81)| = 0.954
```

Consistency checks: bridge left-half mean was 8.14 (includes middle leakage —
consistent with pure edge mean 7.56). Bridge left-half |phi| was 0.672 vs pure
meander 0.714 (more memory spread -> more cancellation — consistent).
Artifacts: `data/cst-harmonic-survival.npz`, `data/cst-meander-memory-samples.npy`,
`cst_harmonic_meander.py`.

Note the edges differ in distribution, not just initial height: the right edge
is a meander started at the endpoint height y_s > 0 (time reversal of the
pinned bridge), so it starts above the boundary and carries less memory.


## 11. First exact simulation of the infinite positive meander (milestone)

`cst_harmonic_meander.py` computes the harmonic table by exact backward
survival recursion on the (weight,time) lattice: positivity mask via exact
integer comparisons `3^a > 2^b`; survival recursion in the rho measure.
Validation: S_T(0) = 0.0235990 at T=800 vs theoretical 0.667/sqrt(800) =
0.0235820 — matches to 0.07%.

`cst_meander_sim.py` then simulates the h-transformed infinite positive
meander exactly (transition ratios from the harmonic table — no bridge
approximation, no finite-length truncation). The height-0-start edge memory
law, 20000 exact samples:

```
mean 7.5593   variance 16.18
quantiles: q10 3.73, q50 6.40, q90 12.93, q99 21.54
|phi(1/27)| = 0.7143   arg/pi = -0.503
|phi(1/9)|  = 0.292    |phi(1/81)| = 0.954   |phi(1/3)| = 0.060
```

Consistency: bridge left-half empirical char was 0.668 at 1/27 (slightly
smaller because halves include some middle contribution and the right edge
differs); meander edge mean 7.56 vs left-half 8.14 consistent with middle
leakage into the half window. The full bridge characteristic magnitude 0.452
at 1/27 implies the right-edge factor ~0.63 — consistent with a meander
started at positive endpoint height, which should be measured next.

Artifacts: data/cst-harmonic-survival.npz, data/cst-meander-memory-samples.npy.

OPEN: measure the right-edge law — meander started at endpoint height y_s in
time-reversed dual dynamics — and verify phi_L phi_R factorization directly.
OPEN: V(x) harmonic values from horizon-800 ratios are accurate near the
boundary but not fully converged; longer horizons or exact renewal analysis
can refine effective constants.


## 12. Right-edge law measured — full end-to-end validation

The backward (time-reversed) process is a zero-mean walk with increments +1
(prob 1-rho) / -beta (prob rho), started at the exact parent endpoint height
and conditioned positive forever. Parent endpoint heights are EXACT lattice
heights, spaced by exactly 1 per gap increment:

    y_s = alpha(d-2) - (k-1-s);  for layer (4701,2966): y_s = s - 2.171148

`cst_right_edge_sim.py` (s=3 endpoint, y=0.828852, 20000 exact sims):

```
right memory mean 4.802   variance 15.91   (bridge right-half was 5.21 incl. middle leakage)
quantiles: q10 1.01, q50 3.68, q90 10.12, q99 18.5
|phiR(1/27)| = 0.7167   arg/pi = -0.301
```

END-TO-END VALIDATION of the edge factorization:

```
|phiL(1/27)| * |phiR(1/27)| = 0.7143 * 0.7167 = 0.512   (infinite-limit prediction)
finite-n total |Phi| at n=4700:                    0.452
arg sum: -0.503 - 0.301 = -0.804/pi   vs measured finite-n -0.843/pi (s=3)
```

The gap 0.512 -> 0.452 (magnitude) and -0.804 -> -0.843 (phase) is exactly the
residual MIDDLE contribution in finite bridges: middle memory adds variance
(damping the characteristic) while vanishing as n grows. The measurements are
fully consistent with the limiting product structure. CRUCIALLY: the limiting
total magnitude ~0.51 is comfortably ABOVE the 0.4 threshold the resonance
certificate needs — and finite-n values creep UP toward it (scan increments
positive, decaying).

Also notable: |phiL| ~ |phiR| ~ 0.71-0.72 even though means differ (7.56 vs
4.80) — characteristic magnitude is not monotone in the mean.

Artifacts: data/cst-harmonic-backward.npz, data/cst-right-edge-memory-samples.npy.

OPEN: middle-damping quantification — the rate at which |Phi_{k,s}| approaches
the product limit gives the convergence-rate input for the certificate.
OPEN: backward survival table uses float positivity tests (fine at these
ranges since lattice near-misses are ~1e-3, but exact integer tests preferred).


## 13. Tension resolved: truncation error in early meander measurements

The uncorrected tmax=600 meanders predicted edge-sum mean 12.36 and product
magnitude 0.512, but scan means converge to ~13.6-13.8 and |Phi| to ~0.449.
Resolution: memory marginals decay only as t^{-3/2}, so truncation at 600
steps loses O(1) mean per edge. Long-horizon C++ meanders (T=3000 table,
tmax=2000, 20000 exact sims each):

```
left edge:  mean 7.813 at tmax=2000, extrapolated meanL(inf) ~ 8.0-8.3
            growth increments per doubling decay with ratio ~0.7
            == direct confirmation of the t^{-3/2} meander marginal
right edge: mean 5.128 at tmax=2000, extrapolated meanR(inf) ~ 5.4-5.5
edge-sum ~ 13.6-13.8  == scan mean limit. CONSISTENT.
|phiL| 0.6945 (arg -0.513pi), |phiR| 0.6921 (arg -0.310pi) at tmax=2000
product 0.480 and still decreasing toward scan limit ~0.449-0.451
```

Everything reconciles: the middle vanishes, edges converge slowly (power
1/2 in time), and finite-bridge measurements sit exactly where the
truncation-corrected edge picture puts them. The scan's geometric-in-doubling
extrapolation to 0.449 is the right limiting picture.

Consequence for the certificate: the limiting |Phi_infty(3)| ~ 0.45, not
0.51. Still comfortably positive, and the resonance assembly target ~0.11
stands. But proofs of nonvanishing must use the true heavy-tailed edge law —
cheap truncation arguments underestimate memory and overestimate |phi|.

Files: cst_meander_long.cpp, cst_meander_right.cpp,
data/meander-long-samples.bin, data/meander-right-long-samples.bin.
