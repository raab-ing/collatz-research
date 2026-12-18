# Algebraic GF / kernel method for C(L,w0)  (agent b1313e86)

## KEY FACT: zeta in closed form
mu = 1.9318 = rho^{-rho}(1-rho)^{-(1-rho)} EXACTLY (verified to 4 digits).
zeta = rho^rho (1-rho)^{1-rho} = 0.51769. Boundary constraint contributes
ONLY polynomial L^{-3/2}, not exponential rate (critical walk).

## Kernel/GF form (T=kZ coords, steps {+(k-d),-d}, boundary T>=1)
F(z,u) meander GF; kernel 1 - z(u^{k-d}+u^{-d}); clear u^{-d}: u^d - z(u^k+1)=0.
d small Puiseux roots u_i(z) ~ zeta_d^i z^{1/d}. Meander GF ALGEBRAIC:
  M(z,u) = prod_{i=1..d}(u-u_i(z)) / (u^d - z(u^k+1)).
Pinned = forward meander x backward meander -> L^{-1/2} x L^{-1} -> L^{-3/2}.

## Effective constants
- zeta(d,k): smallest positive root where kernel double-root on saddle;
  -> zeta(rho) smoothly, algebraic LOW degree (not ~k). Continuous in r.
- c(d,k): renewal/ladder function on d-sublattice; -> rho-constant, bounded
  below (endpoint T_L bounded away from 0). Explicit via small-root product
  prod(1-u_i(zeta)) and saddle P'' values.
- gcd(k-d,d)=gcd(k,d)=1 -> single dominant singularity, NO periodic osc.

## Uniformity in d/k->rho: FEASIBLE
- Minimal poly degree ~k (intractable elimination at k~3e5) BUT factored
  small-root form needs no elimination; c,zeta continuous in r.
- Normalized Z-coords: compact r-family, |Y|<=1, Var=r(1-r) bounded below,
  |phi_r|^2=1-4r(1-r)sin^2(t/2) spectral gap, endpoint O(1) off boundary.
- d-sublattice evals -> integrals by equirepartition (CF convergents favorable).

## RECOMMENDED ROUTE for effective constants
Route C (WH/resolvent) > Route B' (factored algebraic GF) > Route A (DTW cite).
For gamma=0.5 need only g(u)=A0+O(u^{1/2}) Holder-1/2 (WEAKER than analytic).
WH factors = small roots u_i(z); Newton identities extract symmetric functions
WITHOUT solving d~190000 roots. Constants explicit algebraic in r.

## UNCERTAINTY
- T_0=0 on killed set; first step forced up -> start meander at T=1 (boundary
  factor, not form).
- c(r) converges to rho-value but not identically; uniformity via Route-C ests.
- TWISTED D(L,w0) NOT algebraic -> still needs defect-series/resolvent arg.
- zeta(r) smooth family -> zeta(rho), not constant.

## VERDICT
Untwisted C(L,w0): effective constants FEASIBLE via WH/resolvent Holder-1/2.
Twisted D(L,w0): the genuine remaining gap (defect series / resolvent perturb).
Uniformity: feasible. This is the concrete path to effective K_s.
