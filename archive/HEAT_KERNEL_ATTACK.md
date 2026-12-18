# Heat-kernel attack on the memory moments

Status: literature scaffold + derivation plan (started 2026). No finished
estimates yet.

## 1. Lattice classification (exact, important)

The height walk has steps `+beta = alpha-1` (prob `rho = 1/alpha`) and `-1`
(prob `1-rho`). Since `beta = -1 + alpha`, both steps lie in the coset
`-1 + alpha Z`. Hence after `t` steps,

```
H_t in -t + alpha Z,    H_t = alpha W_t - t,
```

so the weight `W_t` IS the integer lattice coordinate of the span-`alpha`
lattice walk. The walk is **lattice, span alpha** in the standard renewal
sense (characteristic function magnitude returns to 1 at `t = 2 pi/alpha`).
Lattice versions of the conditioned limit theorems therefore apply verbatim;
no non-lattice smoothing is needed. Positivity `H_t >= 0` is a fixed boundary
in height coordinates; in lattice coordinates it is the moving mechanical
boundary `W_t >= m_t` of `EXCESS_MEMORY_DECOMPOSITION.md`.

Moments of all orders exist (bounded increments), so the `2+delta` moment
hypotheses of the cited theorems are satisfied trivially.

## 2. Key literature inputs

1. **Grama & Xiao 2025**, arXiv:2509.14009 — uniform heat-kernel approximation
   for `P(x+S_n = y, tau_x > n)` over all lattice x,y, plus persistence
   asymptotics uniform in x. This is the central machine: it controls the
   forward and backward positive kernels simultaneously in exactly the regime
   needed (bounded endpoints, arbitrary intermediate heights).
2. **Hong & Sun 2024** (J. Appl. Prob.) — scaling limit of the local time of
   walks conditioned positive to Bessel-3 local time, via mixed local-time
   moments. Route toward multi-point control needed for second moments.
3. **Caravenna & Chaumont** / classical conditioned invariance — bridge to
   Brownian excursion in the scaling limit (but the microscopic boundary layer
   is NOT controlled by scaling limits; that is what the heat-kernel local
   theorems are for).
4. **Véchambre** arXiv:1507.02949 — exponential functionals of spectrally
   one-sided Levy processes conditioned positive: finiteness, moments,
   self-decomposability. Continuous analogue and methodological template for
   the edge law.
5. arXiv:1801.08469 — joint LLT for lattice walk occupation measures.

## 3. Moment-bound derivation plan

Memory mean under the positive bridge pinned at bounded endpoint height:

```
E[Y] = sum_t E[ 1{b_t=1} 2^{-H_t} | positive bridge ]
     = sum_t sum_x 2^{-x} rho * p_t^+(0,x) q_{n-t-1}^+(x+beta, y) / p_n^+(0,y)
```

where `p_t^+` is the positive-killed forward kernel, `q^+` the backward
completion kernel. With Grama-Xiao heat-kernel approximations inserted
uniformly, the sum over (t,x) becomes a computable integral-type estimate.
The target theorem:

```
sup_n E[Y_n] < infinity   (and likewise E[Y_n^2], ideally higher)
```

Second moment: pairs of times t1<t2 use three kernel convolutions; each factor
is heat-kernel controlled. This is mechanical but lengthy. Numerically:

```
mean -> ~13.54, variance -> ~43.2 along strict layers (k=15241 scan)
```

so the theorems should be true with room to spare.

## 4. After moments: what still remains

Moment control gives tightness and uniform integrability but NOT:
- convergence in distribution along strict layers (need mixing/renewal input);
- nonvanishing of the edge characteristics at frequency 1/27.
Those are separate problems; see `MEANDER_EDGE_ARCHITECTURE.md` section 4.
The perpetuity/ladder-renewal structure of the edge meander is the most
promising route to both.

## Update: exact overshoot identity

`V(x) = x + E[undershoot(x)]` with undershoot in (0,1) — see
PROOF_SKELETON_MEMORY.md section 8. The harmonic factors in every kernel
asymptotic are therefore pinched between explicit linear functions.
