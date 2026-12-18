# Exact conjecture statements — the certificate's proof obligations
(consolidated 2026-12-11; every statement has exact measured targets)

## C1 — THE SATURATION LEMMA (the whole certificate)
Let Phi_{k,s} be the scan memory characteristic at strict upper record layer
k, gap sum s. Then for the dominant term:
  sum over semiconvergent steps j>14 of |Phi_{k(j+1),3} - Phi_{k(j),3}|
    + branch-jump tail < 0.032 - 0.112_contribution_margin
MEASURED: decrements contract at power q ~ 2.2+-0.05 in length, uniform over
j=1..14, normalized decrements converging to ~0.0499 nonzero constant.
SUFFICIENT: any proof of power > 1 with effective constants.

## C2 — THE EXACT IDENTITY (the algebraic heart)
In the cocycle decomposition T(n2,d2) = sum_x F B [Yfwd + 2^{-(alpha x-m)}
Ybwd], the drift sum and the new-position accrual sum satisfy an exact
relation whose residual contracts. MEASURED STRUCTURE: gross terms stable at
+-5.2 across lengths 481-4697, net fraction halving per interval
(11.8% -> 3.5% -> 1.8%).

## C3 — THE UNIVERSAL KERNEL (chain-level exact object)
The frozen positive-bridge chain has height-only transition kernel
P(digit1|h) with:
  P = 1 exactly for h <= 1 (strip forcing, skip-free down-steps)
  P -> rho as h -> infinity
  measured values 0.8405(h=1.1), 0.8129(1.6), 0.7700(2.2), 0.7327(3.2),
  0.7086(4.3), 0.6884(5.9)
CONJECTURED: exact closed-form structure in alpha/beta/rho; the kernel is
the h-transform harmonic correction in one-dimensional form.

## C4 — CHAIN CONVERGENCE RATE
The finite-length bridge chain converges to the frozen kernel at power ~2.6
in remaining length. MEASURED: exponents 2.53-2.64 across six probe states.
Candidate exact values: 1+alpha = 2.585 or 8/3 = 2.667.

## C5 — LATTICE LOCAL LIMIT STRUCTURE (the classical input)
The positive exact-weight bridge mass distribution over lattice cosets is
the classical meander marginal h*exp(-h^2/(2 beta p)) modulated by exact
coset arithmetic. MEASURED: peak positions sqrt(beta p) confirmed at
positions 20/50/100; shape ratios within 30% everywhere.

## C6 — EDGE DENSITY LAWS
Near-edge frozen accrual density: exponent ~1 positions 5-20 crossing over
to 3/2 deeper. Exact small-position values: pos1 = 1, pos2 = 2/3 EXACTLY
(positivity forcing); pos5 = 0.29232 (within 1.6e-4 of beta/2 — unresolved
whether coincidence).

## C7 — HEIGHT-ARRIVAL LAW (converged, exact target)
Memory arrives on converged height distribution h<1/1-2/2-3/3-4/4-5/5+ =
9.5/17.6/19.3/16.8/12.8/24.1%. Candidates for closed forms untested.

## THE CF KEYSTONE (proven arithmetic fact, not conjecture)
scan layers = CF semiconvergents of ln2/ln3 = [0,1,1,1,2,2,3,1,5,2,23,...]:
8, 65, 485 direct convergents; then 485+j*1054, j=1..22 maximum before
branch jump to 24727. Exact identity 3^rho = 2 (rho = ln2/ln3).

## C8 — Lemma LE: monotone local exponents of scan-layer assembly increments (certificate-critical, sharp form of C1; CORRECTED — supersedes the withdrawn log-concavity formulation)

Increments d_j = |A(k_{j+1}) - A(k_j)| along the scan layers — the sparse
upper-record lengths (CF convergents/semiconvergents of alpha = log2 3; the
computed prefix k = 485 .. 24727 is one arithmetic CF-level run of spacing
1054) — have local exponents q_j = log(d_j/d_{j+1}) / log(k_{j+1}/k_j) that
are EVENTUALLY MONOTONE NONDECREASING in j.

MEASURED (extended 2026-12-12, data/cst-assembly-track-ext.json): floor 2.062
across all 22 computed exponents (k up to 24727); strictly increasing over the
final 18 consecutive intervals: 2.062 -> 2.674. Increment directions coherent
(single real relaxation structure). Noise floor 9 orders below signal.

SUFFICIENCY: monotone local exponents propagate any certified floor q* > 1
forward — increments beyond the certified range decay at least as fast as
power q* in length, and the tail sum over the sparse record set converges
with explicit constants (the records are geometrically sparse across CF
levels, so the tail is smaller than the arithmetic-progression model used in
CONDITIONAL_CERTIFICATE.md §3 — that bound is conservative). The certificate
closes. Measured floor 2.06 at k=24727 gives tail ~0.0014 vs slack 0.049
(margin ~35x, growing with length).

NOTE on the withdrawn version: an earlier draft claimed log-concavity of the
increments — direction error; power-law-type sequences are log-CONVEX (ratios
increase toward 1, measured 12/12). Log-concavity is the wrong shape family
here; monotone local exponents are the correct propagation-capable shape.
