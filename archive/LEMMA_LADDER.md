# LEMMA LADDER — the structured attack on the saturation lemma (C1)
## Each rung: precise statement, why it is believed, how to test numerically, what it unlocks

Notation: positive words length n weight d; scan layers strict upper records
k = 485 + j*1054, n = k-4, d = w_layer - 3. Positional accrual
A(p;n,d) = sum_w 2^{p-1}/3^{w-1} N(p,w;n,d), N = F(p-1,w-1) B(p,w;n,d).
T(n,d) = total memory = sum_p A(p). Increment Delta = T(n2,d2) - T(n1,d1).

---

## L1 — Backward-count rigidity — SOLVED EXACTLY (Update 58)

RESULT: B(p,w;n,d) = G(alpha*w-p, n-p, alpha*d-n) exactly — proven by the
relative-coordinate transformation and verified 228/228 integer-exact.
The entire memory problem is relative-height lattice mechanics.

(Original conjecture statement below, now superseded)

STATEMENT: for fixed p, B(p,w;n,d) as a function of the layer index j
varies only through terminal boundary effects; the RATIO
B(p,w;n2,d2)/B(p,w;n1,d1) depends asymptotically only on (w - rho p) and the
remaining length n - p, not on p itself.

WHY BELIEVED: edges frozen (Update 44); middle equilibrates fast (Update 38,
chain exponent 2.6); measured positional freezing digit-identical across
n = 481..4697 in the lattice mass distributions (Update 45).

TEST: extract B profiles from existing exact CSVs at fixed p across lengths,
compute ratios, check collapse onto functions of remaining length.

UNLOCKS: reduces the increment to a boundary-layer calculation — the only
positions where anything changes are those with small remaining length.

## L2 — The frontier localization

STATEMENT: there exists a window width W(n) (conjecturally growing slower
than n, plausibly ~n^{delta}, delta ~ 1.2 measured for freezing front but
the ACCRUAL frontier may be narrower) such that positions with n - p > W(n)
contribute to drift cancellation exactly, and the entire net increment is
carried by positions in the frontier window plus new positions.

WHY BELIEVED: both edges frozen distinct objects (Update 44); cancellation
tightens as 11.8% -> 3.5% -> 1.8% while gross terms stabilize at +/-5.2 —
the cancellation region is advancing with the edge.

TEST: recompute drift/new-position decomposition restricted to windows of
varying width using existing CSVs; find minimal window capturing net increment.

UNLOCKS: converts C1 into a statement about a SMALL number of positions —
finite-structural in the frontier, exactly where the pinning algebra is exact.

## L3 — The reversal/reflection symmetry of the pinned ensemble (KEY ALGEBRA)

STATEMENT (conjectural, the heart): positive paths from (0,0) to (n,d)
under reversal map to paths with controlled height statistics, and the memory
cocycle factor 2^{-H(u)} transforms the reversal into the completion-weighted
structure — giving an exact relation between prefix-memory sums and
suffix-accrual sums.

WHY BELIEVED: cycle-lemma machinery is rotational; reversal is the involution
underlying it. The measured near-equality of gross fluxes (both ~5.2, stable)
cannot be accidental — it demands an exact pairing, and reversal is the only
natural involution. The strip-coincidence mechanism (both fluxes dominated by
low-height prefixes) is what the pairing looks like before exact bookkeeping.

TEST: compute, for small exact ensembles, the pairing defect: match each path
with its reversal, compare prefix memory vs cocycle-weighted suffix memory
term by term; measure whether the defect distribution concentrates.

UNLOCKS: if a clean involution exists, C2 becomes exact bookkeeping — the
contraction rate becomes a property of the pairing defect, which is a
boundary object (strip visits), hence Ostrowski arithmetic.

## L4 — Strip-visit arithmetic (the number-theoretic core)

STATEMENT: the joint statistics of low-height visits (h in (0,1)) along
positive paths pinned at upper records are controlled by the Ostrowski
expansion of the boundary data — equivalently, the discrepancy sequence of
{r alpha} — and inherit contraction structure from the semiconvergent
denominators with exponent determined by the CF growth.

WHY BELIEVED: scan layers ARE semiconvergents (Update 48); the strip IS the
forcing region (Update 43); height lattice cosets have spacing alpha > 1 so
strip visits are single lattice points — pure arithmetic, no analysis.

TEST: enumerate strip visits exactly in small pinned ensembles; check whether
their position/height joint distribution depends only on Ostrowski digits.

UNLOCKS: the exponent 2.2 explained — and any lower bound > 1 proven
arithmeticallly rather than analytically.

## C1 — THE SATURATION LEMMA (assembly)

L1 + L2 reduce the increment to the frontier; L3 supplies the exact pairing;
L4 controls the pairing defect arithmetically. Assembly: the net increment
is the defect of an exact involution, controlled by strip-visit arithmetic
on semiconvergent layers — contraction exponent follows from CF growth rates.

---

## Attack order and fallback structure

L1 is closest to the data — test first (hours, existing CSVs).
L2 next (days — requires window-resolved decomposition, existing machinery).
L3 is the crux (weeks-months — pure algebra, no measurement can substitute).
L4 is number theory — may exist partially in Ostrowski discrepancy literature;
literature check before attacking.

FALLBACK: if L3 resists, the hybrid certificate (route 3) does not need it —
certified computation + crude effective bounds bypass the exact identity.
The ladder thereby de-risks BOTH routes simultaneously.
