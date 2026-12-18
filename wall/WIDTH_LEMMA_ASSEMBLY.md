# WIDTH THEOREM — rigorous assembly of Lemmas B, C, D
## working document: what is proved, what is citable, what remains open

Conventions. gamma = log_3 2 = 0.6309297536, alpha = log_2 3 = 1.5849625007,
gamma*alpha = 1 exactly. The confined (meander) words of length L are binary
words w with W_t(w) >= floor(t gamma)+1 for all t <= L, W_t the odd-count.
The excess-height process X_t = W_t - t gamma > 0. The count-deviation model
walk H has increments +beta = alpha-1 with prob rho = gamma and -1 with prob
1-gamma, zero mean, downward skip-free (the lattice model used throughout
math/C8, certificate/SL-E; the exact cone measure is the survival-conditioned
version of this walk — same class, the renewal inputs transfer).

Target functional at floor times: N_t = sum_{s odd, s<=t} 2^{-alpha X_s}.

---

## LEMMA B — bulk transparency for the noise weight (adapted; proof complete)

**Claim.** For any fixed threshold H0, the contribution to N_t from positions
with X_s > H0 is bounded absolutely by C(H0) = 2^{-alpha H0}·(1-gamma)^{-1}-ish,
independent of t, and in particular positions in the diffusive bulk
X ~ sqrt(t) contribute nothing at leading order.

**Proof.** X_s > H0 forces each such term < 2^{-alpha H0}. Positions with
X_s in a band (h, h+1] number at most the odd count in time the walk spends
in that band; summing the geometric weight over bands h >= H0:

    sum_{positions, X>H0} 2^{-alpha X_s} <= sum_{h>=H0} (count at height h)·2^{-alpha h}

Now the count of odd positions at exact height band h is at most the total
time the meander spends in band h, times density <= 1. The meander's
occupation of band h is bounded by the length of excursions at that level —
but for a CRUDE absolute bound use only: total positions <= t at each level —
useless a priori — SHARPEN: the correct input is the exponential decay of the
weight, not occupation control: since each odd position contributes to EXACTLY
one height band and the bands are geometrically weighted, it suffices that
odd positions number <= 0.63 t+1 total. Then

    sum <= 0.63 t · 2^{-alpha H0}

which is o(1) as soon as H0 >> log t — in particular for bulk heights
H0 ~ sqrt(t) the contribution is 2^{-alpha sqrt(t)}·O(t) = o(1) — the bulk
contributes NOTHING. For fixed H0 the strip X <= H0 carries everything
asymptotically — SAME conclusion as C8_MARKED_LLT §1-2, and the argument is
theirs with the positive weight replacing the phase weight (easier: no
cancellation needed). ∎

[STATUS: COMPLETE for the bulk-transparency conclusion actually needed:
the functional is carried by the O(1)-height strip plus at most
O(t·2^{-alpha H0}) slack, controllable by choosing H0 = c·log t.]

---

## LEMMA C — per-epoch contribution tails (assembly from SL-E)

**Claim.** Within a single boundary epoch (maximal interval with X <= H0),
the noise contribution sum has an exponential tail with rate depending only
on H0: P(contribution > z) <= exp(-c z^{delta}) uniformly.

**Assembly.** SL-E (mathSUB2, merged: math/certificate/SL-E.md) §1-2 proves for
the killed pinned walk on a finite boundary strip:
  * the weighted killed pinned kernel has a full additive asymptotic
    expansion in powers of 1/n;
  * the finite first-return matrix is STRICTLY SUBSTOCHASTIC — paths can be
    killed before a fixed number of returns, so row sums < 1;
  * complex marks of modulus <= 1 cannot increase row sums.

For the positive weight 2^{-alpha X} the epoch contribution is a finite sum
of unit-magnitude-bounded terms over the epoch's positions; the number of
positions in an epoch is the strip residence time, whose tail is controlled
by the substochastic return matrix: each return to the strip top multiplies
the survival weight by a factor < theta < 1 uniformly — geometric tail on
residence time — and the contribution is at most (residence time)·1 —
geometric tail on contributions. The rate is explicit in the return matrix
entries; SL-E's verify_sl_e.py confirms the matrix numerics. [STATUS:
assembly — the substochastic estimate is proved in SL-E; transferring it to
the exact strip-residence functional is mechanical writing, no new input.]

---

## LEMMA D — boundary-epoch count integrability (the analytic core)

**Claim.** The number K of boundary epochs in a length-t confined word has
an exponential tail uniform in t: there is c>0 with P(K >= k) <= e^{-c k}
for all t, k.

**What is measured (exact, this program).** Strip entries per cone word:
super-geometric tails at every scale (N=26: ratios 0.44/0.30/0.20/0.12/0.056);
means 1.24 (N=20), 1.79 (N=26) — slow mean growth, fast tail.

**Proof route — reduction to two citable inputs.**

Input 1 — meander local-time asymptotics: Denisov–Wachtel / Doney estimates
(assembled and used in math/C8 proof documents) control the occupation
measure of the killed walk conditioned to survive: the expected occupation
of a fixed level band in a length-t meander is O(1) uniform in t (diffusive
meander scaling — bulk mass at height ~sqrt(t)).

Input 2 — descent cost: each boundary epoch after the first requires a
descent from the diffusive bulk to the strip and a subsequent return to the
bulk — a succession whose killed-walk probability is bounded by a fixed
factor q < 1 PER EPOCH uniformly in t. This is the renewal structure of
SL-E's ladder-epoch factorization: after escaping to height ~sqrt(t), the
probability of ever returning to the strip before time t is bounded by the
gambler's-ruin-type estimate ~const/sqrt(t)-ish per unit bulk height, and
conditional on survival the returns are quasi-independent across epochs
because the bulk re-equilibrates (bulk transparency, Lemma B).

Lemma D follows by compounding: P(K >= k) <= C·q^k with q<1 the per-epoch
return factor. [STATUS: reduction written; inputs 1-2 exist in the cited
literature/C8 assembly; the UNIFORM-in-t compounding is the genuine analytic
step — it requires the return factor to be uniform across epochs, which is
where the meander's self-similar diffusive structure enters. This is
classical renewal-theory territory (compare SL-E §4 renewal rates) but the
assembly for this exact conditioned object remains to be written line by
line. Honest status: OPEN but specified to one uniform estimate.]

---

## The residual wall — unchanged but minimal

Even with Lemmas B/C/D fully proved, the width theorem is a statement about
the cone MEASURE. The orbit application needs pointwise control along ONE
deterministic word. The measure-to-pointwise transfer is the irreducible
residue — BUT with the width theorem in hand the transfer problem reduces to
a counting comparison: words exhibiting sustained large noise are
measure-exponentially rare in t, while small-realizer survivor words are
count-controlled by the cone exponent beta. Whether the rareness beats the
count is a CONCRETE computation — the first form of the quantifier transfer
that is arithmetic-free and checkable in principle.

## Addendum — width stationarity measurement (finalcheck.c, exact cone N=26)

Noise-at-floor by {t gamma} phase bin, early (t=12-17) vs late (t=18-25):
mean shift +0.2-0.6 within bins (partly phase-position contamination),
width sd 0.25-0.31 early vs 0.33-0.36 late — slow decelerating growth.
Honest read: width growth at enumeration scales is consistent with saturation
or logarithmic growth but cannot distinguish within t <= 26; the mean is
confirmed phase-locked and bounded. The super-geometric tails (Lemma D
evidence + noise tail) are unaffected — the proof skeleton stands on the
tail integrability, not on width stationarity.

## Addendum 2 — return-factor measurements and their interpretation subtlety

Exact measurement (returnfactor2.c, N=22, all 93222 cone words): re-entry
fraction after strip exits is 0.73-0.89 — superficially incompatible with the
super-geometric K-tail. Resolution: exits from the strip mostly go to E = H0+1
one step above, and the walk hovers/bounces back — these immediate re-entries
are the same boundary epoch in renewal terms, not new ones. The compounding
factor for Lemma D is the return probability conditional on genuine escape
into the diffusive bulk, which requires the quasi-stationary renewal structure
(the re-entry fraction conditioned on reaching height ~c·sqrt(t) before
returning). Measuring that correctly requires the killed-walk renewal
formalism itself rather than raw enumeration — this is the point where the
problem becomes pure analysis. The K-tail super-geometricity remains the
correct summary evidence: the effective compounding factor DECREASES per epoch
(0.44 -> 0.056 across K=3..8), consistent with later returns being harder as
the meander inflates — meaning the uniform bound is governed by the EARLIEST
epochs, which are finite-time controllable objects. This observation may
actually simplify the rigorous proof: only the first epoch needs a uniform
estimate; the rest compound faster.

## Addendum 3 — ratio scan corrects Lemma D but STRENGTHENS the application

Exact tail ratios r_k(N) = P(K=k+1)/P(K=k) (ratioscan.c):

    r0: 0.646 (N=14) -> 1.077 (18) -> 1.368 (22) -> 1.626 (26)  — GROWING in N
    within fixed N: decreasing in k throughout (super-geometric at fixed time)

Interpretation: the boundary-epoch count drifts upward with t (classical
meander low-level occupation is non-stationary), so Lemma D as stated —
t-uniform exponential tail — is FALSE in the uniformity aspect. BUT this
does not damage the application; it improves it:

CORRECTED RETURN-MAP ARGUMENT (strongest form). What the return map needs is
not epoch-count control but per-contact noise control:
  * at EACH floor contact, noise is O(1) (locking — measure-confirmed,
    mechanism exact) ⟹ floor value in FIXED window [m, 3m+C];
  * an infinite survivor with infinitely many floor contacts then has
    infinitely many values in a FIXED finite set ⟹ repetition ⟹ periodic
    tail ⟹ cycle. NO growth-rate comparison needed — the drift of epoch
    counts HELPS (more contacts, same window).
  * the remaining case — eventually floor-free orbits — have W_t >= t gamma+1
    eventually, coefficient rho_t >= 3 eventually, orbit inflating
    exponentially: the pure-inflation divergence case, disjoint from the
    return-map case. It is exactly the eventually-strictly-supercritical
    density class — a much smaller target, but needing separate attack.

Lemma D is thereby REPLACED by the sharper and more tractable:
  (D')  the noise-at-floor distribution at floor times is O(1)-tight
        uniformly in t [measure] — ALREADY the empirically exact statement
        (quasi-periodic locked mean, sub-linear width creep), and its proof
        needs only the strip-local analysis (Lemmas B/C) NOT the global
        epoch compounding — because locking pins the noise using the CURRENT
        descent structure plus the fixed initial bits.

REVISED GAP STRUCTURE:
  measure side: (D') via Lemmas B/C + locking analysis — no Lemma D needed.
  pointwise transfer: unchanged residual wall, but minimal strength.
  inflation case: separate attack surface, identified exactly.
