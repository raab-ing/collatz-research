# EXACT determinant formula for the pinned count C(L,w0) — VERIFIED

Status: NUMERICALLY VERIFIED EXACT (integer) on 12/12 testable cases across
records and s in {3,5,8}.  Proof of the determinant identity itself = routine
LGV/Jacobi-Trudi (flagged Schur) — flagged for the det_ subagent.

## Statement

For record `(k,d)`, `L = k-1-s`, `w0 = d-2`, `m = d-2`:

    C(L,w0) = det[ binom(E_j - j + 1,  i - j + 1) ]_{i,j = 1..m}

with Sturmian deadlines  `E_j = min(ceil(k*(j-1)/d), L)`,  j=1..m
(gaps `E_j - E_{j-1} in {0,1,2}` — mechanical word of slope ~d/k ~ rho).

Equivalently `C = #{u_1 < ... < u_m : u_j <= E_j}` (increasing up-time
positions under the deadline ceiling) = number of nonintersecting lattice
paths / flagged SYT under a Sturmian ceiling.

## Verification

`scratch/` test (this session): for (k,d,s) in {(65,38),(149,87),(27,16),
(46,27)} x s in {3,5,8}, `det_bareiss` of the binomial matrix equals the
exact ballot DP `rat_ballot_dp` to the last digit (12/12).  E.g.
  k=65 d=38 s=3 L=61 m=36:  C = 2070263869816958  (both methods)
  k=149 d=87 s=3 L=145 m=85: C = 3424...7183        (both methods)

## Why it matters

- `C ~ mu^L L^{-3/2} G(x_L)` empirically.  In the determinant the exponent is
  manifest: `L^{-1/2}` single-walk local CLT + extra `L^{-1}` NONINTERSECTION
  repulsion (vicious-walker / Karlin-McGregor exponent).
- Opens a DETERMINANT-asymptotic route to the O(1/L) relative remainder
  (strong Szego / Fisher-Hartwig / Eynard-Mehta biorthogonal / flagged-Schur
  methods) — potentially cleaner than the killed-walk Edgeworth expansion.
- The quasi-periodic Sturmian flags are the SAME obstruction as the walk route,
  but determinantal methods sometimes handle oscillatory symbols better.
- Possible exact product formula (rational Dyck / plane-partition analog)
  would give the rate immediately via Stirling — worth hunting (det_ agent).

## Reproduce

Formula + Bareiss determinant: see session code in `scratch/` (det_bareiss,
E_list).  Cross-check DP: `rat_ballot_dp` in `rational_ballot.py`,
`scratch/cfe_det_general.py` (hedge's independent formulation).
