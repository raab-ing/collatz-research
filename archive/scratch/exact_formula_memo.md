# Exact / determinantal formulas for killed two-valued walk counts C(L,w0)

(Agent 87e4f753 findings — condensed)

## (a) Exact formula families for C(L,w0)

1. DETERMINANTAL (Kreweras / Krattenthaler Thm 10.7.1):
   C(L,w0) = det_{1<=i,j<=n} binom(a_i - b_j + 1, j - i + 1)
   a_i=+inf (truncate at w0), b_j=ceil(j*d/k). Size ~L, block-Toeplitz period-k.
   Good for exact numerics; Szego-Widom asymptotics nontrivial.

2. GF closed forms (Bizley; Sato; Banderier-Wallner):
   - Bizley: endpoint ON slope line -> explicit exp GF.
   - Sato: off-line endpoints -> nu x nu matrix of GFs (k x k for period-k).
   - Firoozi-Jedwab-Rattan EJC 2026: flaws closed form.

3. ALGEBRAIC GF / KERNEL METHOD (Banderier-Flajolet) — MOST IMPORTANT:
   Two-valued walk steps {+(k-d),-d}: kernel 1-zP(u) has d small branches;
   meander GF M(z), excursion GF E(z) are explicit ALGEBRAIC functions.
   => C(L,w0) ~ c * zeta^{-L} * L^{-3/2} / Gamma(-1/2), c,zeta EXPLICIT
   algebraic (kernel discriminant + small-root values). BYPASSES
   Tauberian/DTW nonconstructivity. Sources: Banderier-Flajolet 2002;
   Banderier-Wallner arXiv:1609.06473 (basketball walks).

## (b) Correspondence
- Z_n=U_n-nr affine binomial; {T_j>0 forall j} prefix constraint ->
  C(L,w0) IS rational-slope path count. Pure binomial path enumeration.
- Off-line endpoints: determinant/Sato-matrix/kernel-GF (no simple Cat formula).

## (c) Recommended effective route
1. Pinned meander GF via kernel method (k x k matrix GF, algebraic).
2. Singularity analysis: dominant singularity zeta (kernel discriminant root),
   Puiseux coeff of (1-z/zeta)^{1/2} => C(L,w0) ~ c zeta^{-L} L^{-3/2},
   c,zeta explicit algebraic. First correction explicit.
3. Cross-validate vs Thm 10.7.1 determinant + Bizley at moderate L (exact ints).

## Uncertainty flags
- strict vs weak boundary offset; gcd edge cases.
- off-line endpoints: only determinant/Sato/kernel-GF, constants algebraic not elementary.
- single-rank determinant unlikely; k x k matrix GF is the form.
