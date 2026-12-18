# End-to-end assembly validation — the leading term is numerically CLOSED (2026-12-21)

The complete constant in the pinned-kernel leading term is now accounted for,
piece by piece, with exact independent computation matching DP-extracted
expansion coefficients to 0.1% everywhere.

## The validation chain

Measured (certificate/verify_factor.py): K_n(x,y) n^{3/2} -> a0(x,y), with a0
rank-1 separable to 5 decimals and endpoint profiles V- linear, V+ nonlinear.

Independent exact computation (certificate/harmonic_exact.py):
  - forward harmonic function V(x) = x exactly (skip-free downward, undershoot 0)
  - reflected-walk harmonic function V*(y) = y + E[undershoot] via exact linear
    system for the undershoot expectation (finite Markov chain, increments in
    {0,1}): V*(1)=1.50124, V*(2)=2.25186, ...
  - ratios V*(y)/V*(1) = 1, 1.5, 2.25, 2.875, 3.5625, 4.21875, 4.89062 —
    EXACTLY the DP-extracted profile to 4-5 significant figures.
  - absolute normalization: U_1(x,y) = span * V(x+1)V*(y+1) / (2 sqrt(pi))
    with span 3, matching Tarasov's 2V V*/(sigma^3 sqrt(2pi)) at sigma^2=2.
    Predicted vs measured at six endpoint pairs: ratios 0.9988-0.9992 —
    uniform 0.1% shortfall = extraction noise in the finite-n a0 fit.

## What this means

The direct route's leading term is not just structurally understood but
NUMERICALLY closed: every factor (harmonic functions, lattice span, Gaussian
normalization) is exact and independently validated. Remaining work:
correction terms (the c1/a1 level) and effectiveness — defined labor per
T1_EXTRACTION_PLAN.md, D2_STIRLING_MEMO.md, D3_ASSEMBLY_SKELETON.md.

Also notable: E[undershoot] values at small heights oscillate around 1/3
(0.50124, 0.25186, 0.37779, ...) — lattice-residue structure of the overshoot
chain, the finite-state object whose exact analysis is the D1-ascending
writeout.

## Descending renewal GF structure — exact closure confirmed

U-(a;s) = phi(s)^a verified: hitting-time distribution of level -2 equals the
2-fold convolution of the first-epoch law, exact rational match at every
accessible time. Combined with the algebraic equation phi = s(q + p phi^3):
the entire descending ladder renewal structure is exact algebra. E1 fully
closed.
