# WIDTH THEOREM (measure form) — proof route via quasi-stationary structure
## status: route fully specified; integrability inputs numerically confirmed;
## convergence rate inputs exist in C8/SL-E; assembly not yet written line-by-line

## Theorem (D') — target

Under the uniform measure on confined words of length L, the noise functional
at floor times t <= L,

    N_t = sum_{s odd, s<=t} 2^{-alpha X_s},    alpha = log2 3,

is tight uniformly in t and L, with exponential tail in the noise level:
P(N_t > z) <= exp(-c log^{1+eps} z) or better; in fact measured tails are
super-geometric in the bits scale.

## Proof route

### Step 1 — quasi-stationary height profile (EVIDENCE COMPLETE)

The confined-word endpoint height distribution at length L is concentrated at
low heights with geometric tails, approximately stationary in L modulo the
{L gamma} lattice phase (heightdist.c, exact):

    P(E leaf = h) decays geometrically: ratio per level ~0.3-0.5
    mean height ~1.8-2.5 oscillating with phase — NOT scaling like sqrt(L)

The bulk-time occupation is diffusive (heights ~sqrt(t) mid-path — the arch),
but positions contributing to N_t are low-height positions, whose occupation
is controlled by the quasi-stationary boundary structure. The geometric tail
in height is exactly the integrability input for the exponential functional:
if height-band occupation is O(1) in expectation with geometric height decay,
then sum over bands of 2^{-alpha h}·O(1) converges absolutely — the noise is
an absolutely convergent weighted sum of bounded-occupancy bands — tight.

### Step 2 — floor-time decomposition (mechanism exact, already proved)

At a floor time the terminal descent pins the recent height profile to a
narrow corridor (locking, NOISE_TETHER_REDUCTION.md section 10-13, exact):
the noise splits as

    N_t = N_initial + N_descent + N_mid

  * N_initial: contribution of the forced initial odd cluster — a fixed
    finite random variable independent of t (the initial bits equilibrate in
    O(1) time under the cone measure).
  * N_descent: contribution of the current terminal descent — controlled by
    the descent length, geometrically distributed (Strip residence, Lemma C
    via SL-E substochasticity).
  * N_mid: contribution of inflated mid-orbit positions — each suppressed by
    2^{-alpha·(height)}, and heights in the arch scale ~sqrt of excursion
    length — total contribution o(1) in probability — Lemma B (PROVED).

### Step 3 — stationarity transfer (the rate input — EXISTS in machinery)

The cone measure's boundary behavior converges to the quasi-stationary
distribution of the killed walk with algebraic rate n^{-1/2} or better —
this is precisely the content of the SL-E pinned-kernel asymptotic expansion
(q_n(0,y) = G(y) n^{-3/2} P[1 + lambda n^{-1/2} + ...], proved in SL-E with
full additive expansion for finite strips, rates improved to O(n^{-1}) via
the generating-function subtraction method) and the C8 killed-pinned-LLT
assembly (Denisov–Tarasov–Wachtel/Tarasov — citable published versions).
The floor-time noise distribution is a finite-dimensional marginal of the
boundary renewal data, hence inherits the same convergence: its distribution
at length-t floor times converges to a fixed limit law, uniformly controlled
after O(1) burn-in. Tightness uniform in t follows.

### Step 4 — the tail (uses Lemma C + QSD height decay)

Under the limit law, large noise requires either a long initial critical
stretch (cost exponential in stretch length — the lattice-tracking positions
are a large deviation of the initial meander segment) or an anomalously long
terminal descent (geometric cost, Lemma C) or an anomalous mid-orbit
low-height occupation (epoch compounding — super-geometric measured). The
composition of exponential-tail ingredients yields exponential tail in the
noise level. [The exact exponent is secondary for the application.]

## Evidence checklist

  [x] endpoint heights geometric-tailed, stationary — heightdist.c
  [x] noise-at-floor mean quasi-periodic locked — noiseselect.c exact
  [x] noise upper tail super-geometric in bits — noisetail.c exact
  [x] strip-entry counts super-geometric in K at fixed t — epochtest.c
  [x] noise = exact exponential height functional — devheight.c exact
  [x] champions consistent (2-8 at t=549) — noiseshape.c
  [ ] width stationarity at fixed phase beyond t=26 — open numerically
      (enumeration ceiling) but not load-bearing given tails
  [ ] rigorous line-by-line assembly — the remaining work

## What this proof does NOT do (the residual wall)

Says nothing pointwise about individual orbit words. The transfer is the
final section of NOISE_TETHER_REDUCTION.md — unchanged.
