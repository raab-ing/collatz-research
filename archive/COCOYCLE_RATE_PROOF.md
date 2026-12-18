# Cocycle contraction-rate lemma — proof skeleton

Target statement (the remaining obstruction to C8 for the irrational slope
`alpha = log2 3`):

> **Lemma (contraction rate).** Let `(C_n[k], Mc_n[k])` be the two-matrix
> quasiperiodic cocycle of `event_cocycle.py`, driven by the induced irrational
> rotation `theta -> theta + (2-alpha)/alpha (mod 1/alpha)` with gap `g in
> {1,2}`. Let `z_n = Mc_n[0]/C_n[0]` be the boundary observable. Then `z_n`
> converges to a quasiperiodic section `Z(theta_n)` at a polynomial rate:
> `|z_n - Z(theta_n)| = O(n^{-gamma})` for some `gamma > 0`.

Any `gamma > 0` suffices for the certificate: at the record positions
`k_j = 485 + 1054 j` (CF-convergent combinations of `alpha`), the increments
`|Phi_{k_{j+1},s} - Phi_{k_j,s}|` telescope `R(k)=z(k)-M(theta(k))` and are
`O(k^{-gamma-1})`, hence summable for every `gamma>0` (slack is 10-30x).

## Why the target is relaxed

`../CERTIFICATE_PROOF_SKELETON.md` saturation lemma needs
`sum_{k'>k} |Phi_{k',s}-Phi_{k,s}| < margin`. With increments `~k^{-p}` this
needs `p>1`, i.e. `R(k)=O(k^{-gamma})` for *any* `gamma>0` (logarithmic even
works in principle). Measured: `|R(n)| ~ n^{-0.5}`, increments `~k^{-2.3}` —
far more than enough.

## Decomposition into sub-lemmas

### L1 — count/profile convergence (essentially classical)

`Cc_n[k]` evolves by the birth-death matrices
`M_0: C'[k]=C[k]+C[k-1]` (stationary) and `M_1: C'[k]=C[k+1]+C[k]` (shear),
selected by the rotation orbit. The *total* `sum_k Cc_n[k]` is the positive-word
meander count: `CRITICAL_MASS_ASYMPTOTIC.md` proves
`C_n = 2^n P(T>n) ~ c e^{n H_e(rho)} n^{-3/2}` via **Doney's first-passage
theorem** + the **cycle lemma** `F_k=(1/k)C(k,d)` — both rigorous, published.

Remaining: the *depth-resolved profile* `Cc_n[k]/|Cc_n| -> h[k]` (harmonic
section) at polynomial rate. This is the **local CLT for the meander** —
classical for a fixed environment (Bolthausen; Denisov-Wachtel). For the
cocycle the environment is quasiperiodic; the diffusive `1/N` projective
diameter contraction (measured: `1.0->0.82->0.48->0.21->0.12`) is the same
band-edge mechanism, now modulated by unique ergodicity of the rotation.

Status: mechanism confirmed numerically; rigorous quenched local-CLT rate open.

### L2 — twist equidistribution (the genuinely quasiperiodic part)

`Mc_n[k]` accumulates the phase twist `R=exp(iA)` with
`A(theta,k,delta)=-(2pi/27) 2^{-alpha(1-theta)} 3^{-(k+delta-1)}`.

Key regularity fact (verified): `A` is a **smooth — hence bounded-variation —
function of the rotation coordinate `theta`** (`2^{-alpha(1-theta)} =
C e^{alpha ln2 theta}`). The `k`-dependence `3^{-k}` makes deep lanes
asymptotically untwisted.

The phase accumulated along an orbit is an additive cocycle
`sum_j A(theta_j, k_j, delta_j)` over the joint `(theta,k)` skew dynamics.
Its equidistribution is governed by the rotation's discrepancy; for a BV
cocycle over an irrational rotation, **Denjoy-Koksma / bounded-remainder
bounds** give polynomial control at the CF-convergent denominators
(`q=...485,1054,24727...`, unbounded partial quotients 23,55 -> super-good
approximation -> the measured `~k^{-2.5}` enhancement over rational `~k^{-2}`).

Status: `Var` finite (jump decay `~rank^{-1.04}` summable); cocycle-DK bound
for the skew `(theta,k)` cocycle is the precise open technical lemma.

### L3 — assembly

`z_n = Mc_n[0]/Cc_n[0]`. Write `Mc_n[0] = (phase-weighted count)`. If L1 gives
`Cc_n[0] ~ mu^n n^{-3/2} h[0]` and L2 gives the phase-weighted average
converging to its section at `O(n^{-gamma})`, then `z_n -> Z(theta_n)` at
polynomial rate -> increments summable -> C8.

## Honest assessment

- L1 is classical modulo the *quenched* (quasiperiodic-environment) rate —
  the diffusive mechanism is confirmed; a rigorous local CLT for this cocycle
  is the main analytic work.
- L2 is Denjoy-Koksma for a BV skew-product cocycle — named-theorem territory,
  precisely posed, needs the `(theta,k)` joint-cocycle discrepancy bound.
- This is genuine research (a quenched local limit theorem for a two-matrix
  quasiperiodic positive cocycle), not a shortcut. No collapse to a trivial
  bound is available; the polynomial rate IS the Collatz difficulty here.

## Numerical confirmations (all in data/)

- projective diameter `~1/N` contraction: `contraction_test.py`
- physical-sector contraction `~ev^{-1.27}`: `count_contraction_probe.py`
- `|R(n)| ~ n^{-0.5}`, record increments `~k^{-2.3}` floor `~7e-6`:
  `data/cst-dense-irr-*.npz` via `mcurve_extract.py`
- `Var(M)` finite: jump-size `~rank^{-1.036}` in `data/M-curve-irr.npz`
- records = CF denominators: `1054/alpha=664.99996`, err `3.97e-5`
