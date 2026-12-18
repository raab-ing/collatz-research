# THE COMPACT FORM — the entire divergence problem on one page

## Setup (all exact, no approximations)

Accelerated map T(x) = x/2 or (3x+1)/2. Iterating t steps from seed m:

    T^t(m) = rho_t · m + n_t,    rho_t = 3^{W_t}/2^t

where W_t is the count of odd steps and the noise n_t obeys the SAME
recurrence as the orbit but from zero: n' = n/2 or (3n+1)/2, n_0 = 0.
The noise depends only on the parity word, never on the seed.

The coefficient rho_t compares against 1 via gamma = log_3 2:
rho_t >= 1 iff W_t >= t·gamma. Non-crossing survival = the meander condition
E_t = W_t - floor(t gamma) >= 1 for all t. Death can only occur at floor-
grazing times (E = 1, floor rising, next bit even).

## The three facts (mechanism exact, numerically verified everywhere)

FACT 1 — TETHER. At floor-grazing times the coefficient is pinned:
rho_t = 3^{1-{t gamma}}·(1 + o) ∈ [1,3), because 3^{t gamma} = 2^t exactly.
So T^t(m) = (coefficient in [1,3))·m + n_t — the orbit value is seed-scale
plus noise.

FACT 2 — LOCKING. The noise at floor times is O(1). Exact identity:
n_t = (phase)·sum over odd positions of 2^{-alpha·X_s}, an exponential
functional of the height X_s = W_s - s gamma. Only low-height positions
contribute; the meander cannot occupy low heights for long (diffusive
inflation); measured noise is 2-8 for all champions to t = 549, tails
super-geometric over the cone.

FACT 3 — PIGEONHOLE. Collatz is deterministic in the value: equal values at
two times force a periodic tail. If a non-crossing orbit touches floor
infinitely often with bounded noise, its floor values live in a fixed finite
window [m, 3m + C] — repetition is forced — the tail is periodic — a cycle.

## The logical consequence

A divergent (never-crossing) orbit must EITHER:
  (i)  eventually stop touching floor — density strictly supercritical
       forever, coefficient >= 3, exponential inflation — the digit-driven
       class (Mahler-type digit distribution); OR
  (ii) touch floor infinitely often with noise escaping every bound —
       the ONLY escape from the pigeonhole.

Measured reality: no orbit ever recorded does either. The entire divergence
problem is the impossibility of (i) and (ii).

## The two gaps (the wall, exactly)

GAP 1 (pointwise locking): prove noise-at-floor is bounded along every orbit
— the measure version is essentially proved/mapped (WIDTH_MEASURE_PROOF.md);
the pointwise transfer is open. This kills case (ii).

GAP 2 (inflation impossibility): prove no orbit stays supercritical forever.
Independent surface, classical-hard flavor (digit distribution). Kills (i).

Note the asymmetry: case (i) is a statement about density alone — arguably
the historically hard core — while case (ii) is NEW territory this program
opened, with mechanism and measure side in hand.

## What compacting revealed

Every layer of the machinery — renewal theory, deviation arches, QSD tails —
exists to serve ONE point: Fact 2. Facts 1 and 3 are simple exact algebra.
The research content of the divergence problem is thereby:

    boundedness of an exponential occupation functional of a digit walk
    at criticality, pointwise in the seed.

Everything else is either classical or bookkeeping.

## Addendum — the crack investigation (cracktest.c): outcome and refocus

TEST: joint distribution of (realizer size, max noise-at-floor) over all
93222 confined words of length 22. RESULT: noise distribution is INDEPENDENT
of realizer size — mean noise 1.57-1.75 bits in every realizer bin, min 0.32,
max ~3.0 everywhere. No separation. This is consistent with (and a new
confirmation of) math/'s realizer-decorrelation wall: noise is a word
functional, realizer is decorrelated from all word functionals.

CONSEQUENCES — two sharpenings, one closure:
  1. Small seeds are NOT special in noise terms — the tether is UNIVERSAL,
     not champion-selective. Every orbit's floor values are tethered to
     seed scale by the same small noise.
  2. Therefore the entire question is the UNIVERSAL height-1 noise envelope:
     E(t) = max over confined words of noise-at-floor-time-t. Orbit words
     included — no measure-to-pointwise transfer needed for this object.
  3. The crack in naive form — exploit smallness of seeds — is CLOSED.

The envelope measured: 0.3, 1.4, 2.1, 2.4, 2.9, 3.0, 3.4 bits at peak times
t = 2, 5, 8, 13, 16, 21, 24 — fitting roughly 0.7·log2(t) (noise ~ t^{0.7}
polynomially) but equally consistent with the extreme-value scaling of the
noise distribution's tail shape. The tail is super-geometric in bits
(noisetail.c: per-quarter-bit inverse-frequencies 3.7, 5.5, 8.3, 14.5 —
accelerating). If the tail is Gaussian-in-bits exp(-c z^2), the envelope
scales as bits ~ sqrt(const·t) — noise ~ 2^{c sqrt t} — the STRETCHED LAW
RECOVERED from extreme-value scaling, and the window grows subexponentially.
THE envelope-vs-contacts race is then decided by constants, not exponents —
the sharpest form of the question yet:

    noise window growth 2^{c1·sqrt t}  vs  floor-contact count growth

— both subexponential, both measured, and the race outcome determines whether
the return-map pigeonhole closes case (ii) or not.

## Addendum 2 — stress test of the pigeonhole itself: the sparsity problem

Honest re-examination exposes a flaw in the naive return-map framing:
champions have EXTREMELY sparse floor contacts (minr547 record: contacts at
t=4-6 then silence until t=545). For an infinite survivor, if contacts
remain super-sparse (t_j growing exponentially), the noise window at the
j-th contact — even polynomially or subexponentially growing — dwarfs the
contact count, and no repetition is forced. The pigeonhole bites ONLY if
contact density outpaces window growth. The two are coupled through the same
height process: avoiding the floor costs inflation; inflation delays but
cannot prevent returns (criticality recurrence); the race is intrinsic and
cannot be decided by scaling arguments separately.

REVISED minimal wall — final honest form: the divergence problem is the
joint large-deviation structure of the height process — a single orbit must
simultaneously (a) avoid floor for long stretches, (b) win coin-flips at
unavoidable contacts, (c) keep noise low at contacts. All three are the SAME
process; independence-based decompositions provably fail to close it; the
wall is the pointwise large-deviation theory of one digit walk. The measure
theory of this walk is essentially understood (this program); the pointwise
theory is the open core — and it is now evident that NO indirect reduction
will circumvent it, because every indirect structure has been shown to be
a consequence of the same height process.

## Addendum 3 — envelope excess grows linearly (extreme-value scaling, exact measurement)

cfenvelope.c over the exact cone: max-noise minus locked-mean at floor time t
is constant on consecutive pairs and grows ~+0.12 bits per 2 steps — LINEAR
in t (slope ~0.06-0.08 bits/step). This is textbook extreme-value scaling:
the max over ~2^{beta t} confined words of any exponentially-tailed
functional must grow linearly in t. Consequences:
  * the universal noise envelope is exponential in t — USELESS for pointwise
    control at scale (extrapolates to ~2^40+ at t=549, vs champions at 2-8);
  * champions/orbit words sit dozens of orders below the envelope — they are
    measure-typical, not extremal — consistent with everything;
  * no realizer separation exists (cracktest) so small-realizer words with
    large noise provably exist in the cone ensemble — the tether for those
    seeds is loose — CONFIRMS the wall in sharpest form: the pigeonhole
    window genuinely fails for a positive-density-of-extremes subset, and
    the only question is whether orbit-self-consistent words avoid it.
  * the self-consistency feedback (does noise escalation disrupt the lattice
    tracking it requires?) is now the ONLY remaining crack-shaped question.

## Addendum 4 — the last crack closes (phasecoh.c, exact enumeration)

Self-consistency hypothesis: noise escalation disrupts the lattice tracking
it requires, hence self-limits pointwise. TEST: lattice-tracking quality of
14-step continuations after floor events, split by noise band (N=24 exact):
  noise<1: lattice deviation 0.5215
  1-1.7:   0.5206
  1.7-2.3: 0.5133
  >2.3:    0.4980   (SMALLER = tighter tracking)
High-noise words continue with BETTER lattice tracking, not worse — the
disruption hypothesis is refuted in the cone ensemble (which consists of
orbit-realizable words, so the feedback is present in the test population).
Combined with cracktest (no realizer separation) and the sparsity flaw of
the pigeonhole, this closes the crack investigation program: every indirect
structure probed reduces to the same pointwise large-deviation wall.

## Addendum 5 — theorem-level assembly completed (NOISE_LOCKING_THEOREM.md)

The measure-side program is now assembled to manuscript standard:
  * EXACT IDENTITY (certified, ratio 1.0 at 27328/27328 floor events):
      n_t = (3/2)3^{-{gamma t}} sum_{s odd} 3^{{gamma s}} 3^{-X_s}
    at floor times — noise sandwiched: (1/2)V_t < n_t < (9/2)V_t with
    V_t the pure exponential height functional.
  * THEOREM A (exponential integrability of the infinite-meander functional):
    proof assembled — geometric epoch count, exponential epoch lengths,
    strip-kernel substochasticity cited from SL-E eq (5), visit bounds
    Cx from SL-E sec.5, two-ended factorization eq (12) giving first-half
    purity of the noise functional.
  * THEOREM B (uniform exponential tails P(n_t > z) <= Ce^{-cz} under the
    cone measure): assembly-level, residuals flagged exactly:
    R1 diffusive lower envelope extraction from Denisov-Wachtel literature,
    R2 lazy-walk time change, R3 finite-N kernel uniformity.
  * Numerics consistent: super-geometric bits tails imply at-least-exponential
    noise-level tails as required.

## FINAL COMPRESSION — the one-series form (exact, this session)

From the certified identity, the entire divergence problem is now this
alternative about ONE deterministic series:

    The exponential height series  S = sum_{s: odd bit} 3^{-X_s}
    of the parity word of a hypothetical divergent orbit:

    CONVERGES (D1):  noise frozen at all future floor times; window fixed
    and finite; pigeonhole AIRTIGHT regardless of contact sparsity (the
    sparsity flaw required a growing window); infinite survival impossible
    unless eventually floor-free (the inflation/Mahler case).

    DIVERGES (D2):   the orbit maintains weighted low-height recurrence
    forever while never hitting a fatal configuration.

NOTE: under D1 the argument is complete and exact — no measure theory, no
estimates. The divergent-orbit problem is precisely: rule out D2, or rule
out the floor-free inflation escape. Nothing else remains. This supersedes
all previous formulations of the wall: it is one series-convergence question
about one walk, stated without any noise recurrence, feedback system, or
return-map machinery.
