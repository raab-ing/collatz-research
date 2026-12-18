# Grama–Xiao → C8: the propagator bound is a published theorem

Status: proof-sketch. The propagator bound that C8 (and the mean-bound draft)
reduces to is **Theorem 3.1 of Grama–Xiao, arXiv:2509.14009** — already extracted
at `data/grama-xiao-latex.txt`. This note records the exact correspondence, what
it delivers, and the single remaining lemma.

## 1. The walk and the hypotheses (all verified)

Height walk `H_{t+1}=H_t+X_{t+1}`, increments `X=+beta` w.p. `rho`, `-1` w.p.
`1-rho`, with

    alpha = log2 3,  beta = alpha-1,  rho = 1/alpha.

- **Zero mean (exact):** `rho*beta + (1-rho)(-1) = rho*alpha - 1 = 0`.
- **Variance (exact):** `sigma^2 = E[X^2] = beta = alpha-1`.
- **Moments:** increments bounded ⇒ `E|X|^{2+delta}<infty` for every `delta`;
  the Grama–Xiao rate exponent `delta/[8(3+delta)]` can be taken up to `1/8`.
- **Lattice:** `{-1,beta}` are consecutive multiples of `alpha` shifted by
  `-1` (`-1 = beta - alpha`, `beta = -1 + alpha`), so the coarsest lattice is
  `(hbar,a) = (alpha,-1)` — **for any `alpha`, rational or irrational**.
  Positions at time `n` are `u*alpha - n` (`u` = #up-steps), on the coset
  `alpha*Z - n = hbar*Z + n*a`. The paper's lattice case covers arbitrary
  (possibly irrational) span, so **the irrational `alpha=log2 3` case is
  covered directly — no CF-transfer is needed for the propagator bound.**
- **Growth rate:** the pinned-count exponential rate is
  `mu = exp(H(rho)) = rho^{-rho}(1-rho)^{-(1-rho)} = 1.9318131`, matching the
  irrational `lambda* ≈ 1.9318` (CF limit `1.93182`) to 5 decimals. This is the
  *direct* irrational growth rate, not a shadow.

## 2. What Theorem 3.1 delivers

Uniformly in endpoints (window `|y-x| <= sigma sqrt(q n log n)`, which covers
all boundary-scale `x,y=O(1)`):

    P_x(H_n = y, tau > n) = hbar * V_n(x) Vcheck_n(y) / (sigma^3 n^{3/2})
                            * p(x/(sigma sqrt n), y/(sigma sqrt n)) * (1 + r_n(x,y))

with `p` the explicit two-sided killed heat kernel, `V,Vcheck` the killed-walk
harmonic functions (`V(x) = -E[S_{tau_x}]`, `x <= V(x) < x+1` — our undershoot
eigenfunctions `r ~ h e^{kappa h}`, `l ~ e^{-kappa h}` after centering), and
`r_n` an explicit polynomial rate (`O(n^{-1/8+eps} log n)` at boundary scale).

The pinned count is the conditioned-walk probability divided by the common
per-path step weight `rho^u (1-rho)^{n-u}` (all paths in a pinned `(n,d)`
ensemble share it), giving

    a_n[h] ~ mu^n n^{-3/2} C0(h)          (plain pinned count)

which was the wall all session (`G_n(a->b) ~ C(a,b) lam^n n^{-3/2}` is the
two-point special case). Verified numerically for irrational `alpha`: scaled
counts bounded ~1.5–1.9 with the quasiperiodic prefactor.

## 3. The deformed count — compact perturbation (the remaining lemma)

The characteristic is `Phi_{k,s} = D(k,h_s)/C(k,h_s)`, `D` = deformed pinned
count with up-step twist `a(H) = exp(i A(H))`, `A(H) -> 0` **geometrically**
in source height `H` (rational prototype `A(H) ~ 2^{-H/12}`). Hence `a(H)=1+b(H)`
with `|b(H)| <= C e^{-gamma H}`.

**Claim.** `D(k,h) ~ mu^k k^{-3/2} D0(h)` with `D0(h) = C0(h) +` boundary-layer
correction, and `Phi -> L_s = D0(h_s)/C0(h_s)` a nonzero constant.

**Perturbation argument.** Expand `prod a = prod(1+b)` over up-step subsets.
Since `b` decays geometrically, only up-steps at height `O(1)` contribute —
the correction is a *finite* sum of marked-defect kernel convolutions:

    D(k,h) = C(k,h) + sum_{h'=O(1)} b(h') * [forward kernel to (t,h')
                 * defect * forward kernel to (k,h_end)]  + higher defects.

Each segment is a killed-walk kernel controlled *uniformly* by Theorem 3.1;
the convolution over defect position `t` yields `mu^k k^{-3/2}` times a
constant (the `n^{-3/2}` band-edge is preserved — the bulk operator is
unchanged because `a->1` in the bulk). Multi-defect terms carry extra
geometric `b`-factors and are higher order. Verified: `Phi=|D/C| -> ~0.47`
smoothly/monotonically for the rational shadow (data to `n~1714`).

**Residual for full rigor:** (i) the tilted/Feynman-Kac version of Theorem 3.1
(or a perturbation series justified by the geometric `b`-decay and uniform
kernel control); (ii) *smooth* power-law corrections to `C,D` so that the
consecutive record-layer decrements of `Phi` have exponent `>1` — the
sufficient target (measured `~2.2`, slack 10–30x). The record layers
`k_j = 485 + 1054 j` are rotation-recurrence times freezing `{k_j nu} ~ 0.999`,
so the quasiperiodic prefactor is constant on them and the correction is a
smooth `1/k`-type series (Edgeworth), giving decrements `~ k^{-2}`.

## 4. Bottom line

The propagator bound — the single classical estimate C8 reduces to — is a
**published theorem** applicable to irrational `alpha` directly. What remains
is (a) the deformed-count tilted LLT / boundary perturbation and (b) smooth
corrections for the exponent — both technical assembly on a rigorous
foundation, no longer "prove a local CLT from scratch."
