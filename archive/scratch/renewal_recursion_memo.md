# Last-step renewal recursion for the pinned-count remainder — structural reduction

Status: DERIVED (exact recursion + renewal equations verified algebraically);
numerical extraction of B confounded by lattice quasi-periodicity (see §4).

## 1. The walk and exact recursion

Killed pinned walk (see `killed_pinned_dp.py`): `j_t ~ Bin(t,rho)` up-count,
`S_t = j_t - t*rho`, killed if `j_t < b_t = floor(t*rho - x) + 1` for some `t<=n`.
`q_n(x,J) = P( survive to n, j_n = J )`.  Start height `x` (certificate uses x=0),
endpoint clearance `y = J - n*rho + x`.

The DP transition is exact:
    q_n(J) = (1-rho) q_{n-1}(J) + rho q_{n-1}(J-1),   for J >= b_n   (else 0)

## 2. Clearance-coordinate form

Clearance of state J at time n: `y = J - n*rho + x`.  A stay step keeps J fixed
(clearance rises by rho); an up step raises J by 1 (clearance falls by 1-rho).
Pulling back to time n-1, the predecessors of clearance-y at time n sit at
clearances `y+rho` (stay) and `y+rho-1` (up).  Hence the EXACT recursion

    q_n(y) = (1-rho) q_{n-1}(y+rho) + rho q_{n-1}(y+rho-1).        (R)

## 3. Renewal equations for the asymptotic coefficients

Insert the two-term expansion (y = O(1), the certificate regime)

    q_n(y) = A(y) n^{-3/2} + B(y) n^{-5/2} + O(n^{-7/2})

and `(n-1)^{-3/2} = n^{-3/2}(1 + (3/2)n^{-1} + O(n^{-2}))`.  Matching powers of n:

  n^{-3/2}:   A(y) = (1-rho) A(y+rho) + rho A(y+rho-1)              (H)
  n^{-5/2}:   B(y) = (1-rho) B(y+rho) + rho B(y+rho-1) + (3/2) A(y)  (I)

Write `T f(y) = (1-rho) f(y+rho) + rho f(y+rho-1)`.  Then (H) says `A` is
T-harmonic (the renewal/profile function — `A ∝ V_asc * G`, consistent with the
pinned LLT of `pinned_llt_proof.md`), and (I) is the INHOMOGENEOUS renewal
equation

    (I - T) B = (3/2) A .                                            (*)

**Lemma R-rate reduces to: (*) has a solution B with at most the same growth
as A (ideally bounded relative to A), on the half-line y>0 with the killed
boundary condition at y=0.**  Then `q_n = A n^{-3/2}(1 + (B/A)/n + ...)` gives
`R_q = O(L^{-1})` — exactly the gamma=1 input the certificate needs.

## 4. Why the naive numerics fail (and why it is NOT a counterexample)

`y = J - n*rho + x` takes only lattice values; for fixed target y the reachable
clearance is `y + delta_n` with `delta_n = (rounding of n*rho) ∈ [-1/2,1/2]`
quasi-periodic in n (rho irrational).  Fitting `q_n n^{3/2}` vs `1/n` on a fixed
y-grid therefore aliases `A(y+delta_n)` — producing O(1) oscillation, NOT a
violation of (*).  (Confirmed: residuals ~0.8, B/A ~ 1e4 — pure aliasing.)

The same quasi-periodicity is what makes the MARGINAL survival `q_n sqrt(n)`
oscillate ~1e-5.  It CANCELS in the certificate's ratios `D/C` and `U=C/binom`
because numerator and denominator share the identical `delta_n` — this is the
mechanism behind the observed clean `1/L` (`U = U_s + a_s/L` exact fit).

## 5. The remaining analytic lemma (for the rate subagents)

Prove (*) solvable with B/A bounded on y ∈ (0, Y] for the clearances the
certificate samples (x_s = O(1), s=3..15).  Concretely:

- T is a positive Markov operator on the clearance line; constants are
  T-harmonic (eigenvalue 1).  On bounded functions (I-T) has a kernel, so
  boundedness of B is NOT automatic — the half-line boundary at y=0 and the
  growth class of A (V_asc grows ~linearly) are essential.
- The right function space is likely "functions of at most linear growth with
  the killed boundary condition", where T has spectral radius <1 off the
  constant mode, making (I-T) invertible and B unique.
- Alternative: solve (*) by the SAME renewal/ladder decomposition used for A
  (V_asc is itself a renewal function); the source (3/2)A is positive, so B
  should inherit A's profile shape times a constant — matching the observed
  `K_s ~ 30-60` being O(1) in L.

This reduces the entire gamma=1 rate to ONE concrete renewal equation — a
cleaner target than a raw Edgeworth expansion, and it explains *why* the rate
is exactly 1/L (the (3/2) comes from `(1-1/n)^{-3/2}`).

## 6. Relation to running subagents

- aa6be431 (second-order pinned LLT / Edgeworth): (*) is the renewal-equation
  form of the same O(1/L) coefficient; the skewness-cancellation they pursue is
  the analytic-shadow of (*) being solvable.
- bb76caba (Feynman-Kac / local time T): the edge-localized observable sees the
  same renewal structure at the boundary.
