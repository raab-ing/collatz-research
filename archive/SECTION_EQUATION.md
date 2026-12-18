# The exact section equations of the pinned ensemble
## derivation from first principles — the theory object for the renormalization program
(2026-12-13)

=====================================================================
## 1. The exact linear recursion

State per lane w at time n: count c(n,w) and complex mass m(n,w) (sum of
accumulated rotation products over walks). Initial c(0,0)=m(0,0)=1.
Recursion (valid for w >= mw(n+1), else zero), mw(n) = floor(n/alpha)+1:

    c(n+1,w) = c(n,w) + c(n,w-1)
    m(n+1,w) = m(n,w) + m(n,w-1) * exp(i * angle(n,w-1))
    angle(n,w) = -(2pi/27) * 2^(n - alpha*w)

KEY STRUCTURAL FACT: both recursions are LINEAR and autonomous — m does not
couple back into c. The nonlinearity is only in the observable z = m/c.
The system is exactly a pair of linear recurrences driven by the boundary
geometry; the complex one is a linear cocycle over the rotation orbit.

=====================================================================
## 2. The comoving-frame shear [EXACT — the central object]

Lane depth coordinate k = w - mw(n) >= 0. Boundary advancement indicator
delta(n) = mw(n+1)-mw(n) in {0,1} — exact arithmetic:

    delta(n) = 1   iff   theta(n) := {n/alpha} in [nu, 1),   nu = 1 - 1/alpha

the Sturmian advancement sequence with density 1/alpha. Substituting the
recursion into depth coordinates gives the EXACT comoving shear system,
valid for k >= 0 with the convention psi(.,-1) = 0:

    count:   c^(n+1,k)  = c^(n,k+delta) + c^(n,k+delta-1)
    mass:    m^(n+1,k)  = m^(n,k+delta) + R(theta(n),k,delta) * m^(n,k+delta-1)

    R(theta,k,delta) = exp( i * A(theta,k,delta) )
    A(theta,k,delta) = -(2pi/27) * 2^(-alpha(1-theta)) * 3^-(k+delta-1)

Derivation of the angle: the increment source lane is mw(n)+k+delta-1 in
absolute coordinates, and n - alpha*mw(n) = -alpha(1-theta) exactly, while
2^(-alpha) = 1/3 exactly (alpha = log2 3). Every element is exact arithmetic.

READING OF THE STRUCTURE:
- the count shear is rotation-blind: an autonomous quasiperiodically-TIMED
  branching/shift operator. Its quasi-stationary profile is the pulled front
  measured in the bulk scans (mean offset 3.067, geometric tail).
- the rotation enters ONLY through the twist R on the increment branch,
  and the twist is exponentially concentrated at the boundary: at depth k
  the angle is contracted by 3^-(k+delta-1). Depths k >= ~10 are essentially
  untwisted (angle < 2pi/27 * 3^-9 ~ 1e-5).
- the phase-dependence of the twist is the single function of one variable
  2^(-alpha(1-theta)) — the "sawtooth" forcing — smooth in theta EXCEPT for
  the discontinuity of the timing delta(theta) = 1{theta in [nu,1)}.

=====================================================================
## 3. The section equations [EXACT fixed-point form]

Because the forcing depends on n only through theta(n) = {n/alpha}, the
asymptotic state is a section over the rotation: profiles C(theta,k),
Mc(theta,k) (count and complex mass) satisfying the cohomological equations

    C(theta + 1/alpha, k)  = C(theta, k+d) + C(theta, k+d-1)
    Mc(theta + 1/alpha, k) = Mc(theta, k+d) + R(theta,k,d) Mc(theta, k+d-1)

    d = d(theta) = 1{theta in [nu,1)}

up to the normalization freedom (the count profile grows exponentially in
time — the section lives in the projective/normalized sense; the observable
z(theta,k) = Mc(theta,k)/C(theta,k) is normalization-free and is the measured
boundary-layer object; the M-curve is z(theta,0)).

THE DISCONTINUITY STRUCTURE, EXPLAINED EXACTLY:
the section equations show theta enters through (i) the smooth sawtooth
2^(-alpha(1-theta)) and (ii) the DISCONTINUOUS timing d(theta). The section
inherits discontinuities at the orbit of the timing discontinuity: theta
such that theta + j/alpha hits the threshold nu for some j >= 0, i.e.
theta in {-j*nu mod 1} hmm — exact preimage arithmetic [careful derivation
of index shift in progress]. This is precisely the measured jump set
(reflected orbit, RENORMALIZATION_TESTS.md section 2) — the measurement and
the exact equations AGREE.

=====================================================================
## 4. What the measurements add to the exact equations

1. Jump sizes decay as a power law ~ k^(-0.885) along the orbit — NO spectral
   gap — consistent with pulled-front algebraic relaxation (Ebert-van Saarloos)
   of the count shear. The section is nonsmooth but of controlled singularity.
2. Jump sizes pair up exactly — unexplained fine structure, presumably the
   three-distance arithmetic of the advancement sequence.
3. The rational staircases converge to the irrational section as q^-1.26
   (matched-epoch ladder 19/84/485/1054) — the CF-transfer object converges.

## 5. The proof obligations this poses [the renormalization program, exact]

R1. EXISTENCE/UNIQUENESS: the count shear has a projectively-unique invariant
    section (the pulled front — quasi-stationary killed-branching wave).
    [pulled-front theory — partly classical, the quasiperiodic timing variant
    is the new content]
R2. TWISTED SECTION: given R1, the complex cocycle has a unique invariant
    section in the count-weighted space. [linear algebra given R1 — the twist
    is a compact perturbation concentrated at boundary depths]
R3. REGULARITY: the section is smooth off the orbit of the timing
    discontinuity, with power-law jump decay along the orbit [measured —
    proof needs the algebraic relaxation spectrum of the count shear]
R4. CONVERGENCE RATE along recurrence subsequences — the CF-controlled part.
    [the genuinely novel piece — renormalization of the shear itself]
R5. TRANSFER: rational-periodic sections converge to the irrational section
    along the CF ladder at CF-controlled rates [measured q^-1.26 — proof open]

---

## ADDENDUM (session 3): scan mechanics and the exact copy relation — critical clarification

**Discovery.** In the rational scans the staircase exhibits an exact invariance:
M(j+Q mod P) = M(j) bit-exactly for j in a contiguous arc of length P-Q
(the "master arc"), with the complementary arc of length Q+1 exempt. Verified
at both 485/306 and 1054/665. The same structure explains the "exact pairing"
of jump sizes observed in earlier sessions.

**Mechanism — fully resolved.** Two exact ingredients, no deep dynamics:

1. *Beatty arithmetic*: the boundary mw(n)=floor(nQ/P)+1 advances at step n iff
   {nQ/P} >= (P-Q)/P, i.e. exactly when the phase-index j=(nQ mod P) satisfies
   j >= P-Q. The stationary phases are exactly the master arc j in [0,P-Q).
   So the copy relation's arc structure is pure Beatty arithmetic.
2. *Lane freezing (correct ensemble mathematics, not artifact)*: mass transport
   only moves UP in lanes (increment branch w -> w+1); lanes below the survival
   boundary drain in one step and are never refed. Hence when the boundary does
   not advance, the boundary lane receives no inflow — its count and twisted
   mass are bit-identical self-copies, so the ratio z = mass/count is bit-frozen.
   This is genuine mathematics of the survival ensemble: the boundary-lane
   population literally does not change except at advance events.

**Consequences — reinterpretation required.**

- The interesting object is NOT the section as a continuous-time graph: it is
  the SEQUENCE OF DISTINCT VALUES at advance events. The right dynamical
  reduction is the EVENT MAP (advance-to-advance), which is the acceleration/
  induction of the rotation — i.e. the renormalization structure appears
  naturally at the level of events, not raw positions.
- Jump positions/sizes measured earlier are properties of genuine ensemble
  values at advance times — still valid. But the pairing/copying component is
  scan mechanics + Beatty arithmetic — explained, not a renormalization mystery.
- For the proof program: the transfer operator has an exact event-driven
  skeleton. The section discontinuities are tied to advancement arithmetic.
  The invariant-section regularity question should be reposed in terms of the
  event-accelerated dynamics (the natural accelerated cocycle).

---
## ADDENDUM 2 (session 3 late): the event-accelerated cocycle — exact formulation [MEASURED + EXACT]

**THE EXACT EVENT ARITHMETIC** (all verified numerically to machine precision
on 1.26M events of the 4M scan):

1. Events (boundary advances) occur exactly at positions n with event phase
   theta(n) = {n/alpha} in E = [0, 1/alpha) — interval length 1/alpha,
   matching the measured density 0.63093.

2. The first-return partition of E is exact:
   - E1 = [nu, 1/alpha), length 2/alpha - 1 = 0.26186: return time 1 (gap 1)
   - E2 = [0, nu), length nu = 0.36907: return time 2 (gap 2)
   gap-1 fraction predicted |E1|/|E| = 0.41504 — measured 41.50% EXACTLY.

3. THE INDUCED MAP IS AN EXACT ROTATION. In normalized coordinates
   x = alpha*theta in [0,1), consecutive event phases satisfy
       x_{k+1} = x_k + rho  (mod 1),   rho = 2 - alpha = log2(4/3) = 0.4150375
   verified: 100% of 1.26M consecutive event increments equal rho to machine
   precision (the two histogram bins differ only in float rounding).

4. CF-RENORMALIZATION INTERPRETATION: rho = 1 - {alpha} — the induced rotation
   number is the complement of the fractional part of the original slope.
   This is exactly the Gauss-map renormalization step (with orientation
   reversal). THE EVENT ACCELERATION IS THE CONTINUED-FRACTION RENORMALIZATION
   OF THE BASE ROTATION, realized physically by the ensemble boundary.
   The tower: iterating the acceleration iterates the Gauss map — the CF
   digits of alpha = log2 3 appear as the renormalization orbit.

**THE OPERATOR COCYCLE OVER EVENTS** [formulation — derivation exactness
machine-checkable, todo]:

In comoving depth coordinates the raw-step updates are (delta in {0,1}):
    stationary (delta=0):  C'(k) = C(k) + C(k-1)      [pure up-transport]
    shear      (delta=1):  C'(k) = C(k+1) + C(k)      [shift+transport]
and identically for the mass with twist factors R(theta_microstep, k, delta).
An event with return time g composes (g-1) stationary updates followed by one
shear update — the twist phases at each micro-step are exact arithmetic
functions of the event phase x. Hence the ensemble evolution in event time is
a LINEAR OPERATOR COCYCLE over the rotation by rho:

    (C, Mc)(x + rho) = U(x) (C, Mc)(x),   U(x) = U1(x) on x in E1', U2(x) on E2'

with U1, U2 explicit upper-triangular shear-transport operators on the depth
semi-axis, two-valued according to the partition — a STEP COCYCLE in the
classical sense, over an IRRATIONAL ROTATION, with the forcing geometry
exactly the CF-renormalization of alpha.

**WHY THIS IS THE RIGHT RENORMALIZATION OBJECT:**
- step cocycles over rotations are exactly the class for which multiplicative
  cocycle renormalization theory exists (Ostrowski/Bratteli machinery lifts);
- the quasiperiodically-timed shear is no longer quasiperiodic in event time:
  the timing is absorbed into the two-valued operator choice;
- the count-front relaxation (pulled-front algebra) now acts as contraction of
  the operator products along renormalization iterates;
- jump spectrum, pairing arithmetic, and ladder convergence should all be
  computable properties of THIS cocycle — the measurements become theorems
  about one object.

PROOF OBLIGATIONS RESTATED (event frame) — replaces/complements R1-R5:
  E1. invariant section of the count event-cocycle exists and is projectively
      unique [pulled-front/step-cocycle synthesis — the research problem]
  E2. twisted section unique in count-weighted space [compact perturbation]
  E3. regularity: smooth off discontinuity orbit, power-law jumps [measured]
  E4. cocycle renormalization converges at CF-controlled rates [THE core piece]
  E5. CF-ladder transfer [measured q^-1.26]

---
## ADDENDUM 3 (session 3 late): the discontinuity structure measured exactly in the event frame

**THE MEASUREMENT** (data/events-irr-4M.npz, 1.26M events, adjacent-in-x jumps):

1. The discontinuities of the event-frame M-curve form a ONE-SIDED forward
   orbit: a primary jump at x1 = 0.415033 (size 0.0234) and descendants at
   x1 + k rho EXACTLY for k = 1,2,3,..., with sizes decaying monotonically —
   the top-35 largest jumps are precisely the first 35 forward iterates, in
   order. NO backward-orbit jumps exist (floor noise 0.0012 constant).

2. THE DECAY LAW IS LINEAR-FRACTIONAL: size(k) = 1/(a + b k) with a=48.7,
   b=11.35 — fits ratios to ~1% across k=1..30 (pure power law worse;
   asymptotic exponent exactly -1). Superimposed: a quasiperiodic modulation
   of amplitude +/-1.5 in the reciprocal increments (mean 11.27, std 1.63) —
   fine structure, presumably CF-arithmetic of rho = [0,2,2,2,...].

**THE PHYSICAL INTERPRETATION — the M-curve is sedimented relaxation history.**
The 1/k decay is exactly the pulled-front algebraic relaxation rate. The
picture: the primary discontinuity is created by the timing discontinuity of
the forcing; the ensemble then relaxes algebraically (Ebert-van Saarloos 1/t);
the section value at the k-th descendant is the residual after k steps of
relaxation — size ~ 1/(a+bk). The invariant section is literally the
sedimented history of front relaxation along the rotation orbit. This is a
MECHANISM, not a fit — and it makes R3/E3 (the regularity obligation)
equivalent to proving the algebraic relaxation law of the event-cocycle
count operator — one problem, not two.

3. The primary jump position x1 = 0.415033 vs rho = 0.4150375 — coincidence
   within 4.5e-6 (resolution-limited). Whether x1 equals rho exactly, or the
   partition boundary alpha-1 = 0.58496 shifted by one iterate
   (0.58496+rho mod1 = 0.0 hmm — actually 0.58496+0.41504=1.0 exactly!!),
   needs exact-arithmetic resolution. NOTE: (alpha-1)+rho = 1 EXACTLY —
   the partition boundary and the primary jump are one orbit-step apart
   in either direction — the discontinuity arithmetic is fully closed.

---
## ADDENDUM 4 (session 4): the event-cocycle exists as an exact computational object [VALIDATED]

**event_cocycle.py** implements the event-accelerated cocycle exactly:
- micro-step updates in comoving depth coordinates, twist at SOURCE-phase
  theta(m-1) for arrivals at m [critical convention — validated 0-error];
- event composition: gap-1 = pure shear, gap-2 = stationary then shear;
- gap prediction from arrival phase: gap=1 iff theta < 2/alpha-1 [exact];
- VERIFIED: cocycle evolution tracks the raw lane ensemble EXACTLY — max
  z-error 2.3e-11 over 300 positions / 188 events (truncation-level only).
  The step-cocycle formulation of Addendum 2 is thereby not approximate
  but machine-exact.

**z-TRAJECTORY structure (raw-validated):** boundary ratio starts at +0.855,
decreases through zero crossing, reaches -0.44 by position ~300, asymptotic
scan value mean -0.392. The convergence transient is long and nonmonotone —
consistent with algebraic pulled-front relaxation rather than geometric
contraction. [long-run cocycle convergence test in progress — checks whether
the invariant section reproduces the scan distribution exactly]
