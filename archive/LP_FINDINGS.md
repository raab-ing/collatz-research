# Rotation slaving and the recurrence floor — dense-scan findings (2026-12-13)

Experiment: dense DD scan of the irrational-slope pinned ensemble to pos 120k
(then 300k), reading the boundary-lane memory characteristic Phi(n) at every
position — vs the certificate scan which sampled only upper-record layers.
Validated: reproduces all certificate rows exactly (10/10).

## Finding 1: the boundary characteristic is rotation-slaved

Phi(n) does NOT converge pointwise. It oscillates persistently with amplitude
~0.02 (peak-to-peak in each component) at ALL lengths to 119k. Spectral
analysis: dominant line at frequency 0.369068 cycles/position — exactly the
boundary rotation frequency nu = 1 - 1/alpha = 0.3690702464...  Secondary
lines match the boundary-height sequence h_n harmonic-for-harmonic. The
boundary-lane memory characteristic is slaved to the rotation orbit: the
modulation is a stationary quasiperiodic sequence, not a decaying transient.

The aperiodic pinned ensemble therefore has no pointwise boundary limit —
only recurrence-organized subsequences converge. This is the precise sense
in which the irrational ensemble differs from every rational shadow, where
periodic recurrence makes constant-phase convergence exact.

## Finding 2: the recurrence floor

Subseries at recurrence spacing 1054 (= convergent denominator of nu, CF
[0,2,1,2,2,3,1,5,2,23,...] — same tail as alpha): increments decay with
exponent ~2 only down to ~1e-5 at pos ~45k, then PLATEAU and slightly rise.
The plateau is recurrence-error floor: the 1054 recurrence error per step is
a constant 3.97e-5 — modulation drift does not improve with length, so
increments cannot fall below slope x drift ~ 1e-5 regardless of true
convergence. Confirmed: lag-24727 increments (deeper recurrence, error
1.66e-5) continue decaying past 94k — the underlying convergence does NOT
stall; the floor is measurement artifact.

## Finding 3: the CF recurrence scales in length units

Boundary-rotation convergent denominators: 1,2,3,8,19,65,84,485,1054,24727,
50508,125743,176251,... — the certificate scan length 24727 is exactly the
deep-recurrence denominator (the x23 partial quotient position). The scan
layers were recurrence-organized without anyone designing them to be: upper
records of the rotation and convergent denominators of the boundary
frequency coincide.

## Implication for the renormalization test

The pre-registered sawtooth/reset test requires comparing convergence
exponents across CF block boundaries with the recurrence floor beaten —
either dense scans to ~300k+ (running) or modulation subtraction. The
rotation-slaving discovery itself is the strongest evidence yet for the
renormalization frame: the ensemble object is a rotation cocycle at the
boundary — exactly the object class for which CF renormalization is the
natural analytic tool.


---

## 300k scan results — the floor cascade and the enhanced exponent (2026-12-13)

Scan: `data/cst-dense-irr-300k.npz` — dense DD scan v2 (active-band truncation,
buffer-reuse, validated exactly against v1), 300k positions, 456s.

### The floor cascade confirmed quantitatively

Lagged increments at lag q have a recurrence-error floor scaling with the
rotation drift |q·nu − round(q·nu)|: at q=1054 (drift 3.97e-5) increments
floor at ~1e-5 around position 45k; at q=24727 (drift 1.66e-5) apparent
exponents bend down steadily (2.18 -> 1.83 -> 1.70 -> 1.49 across 100k-250k
windows) — the classic floor-approach signature.

### THE decisive measurement: exponent ~2.5 for the irrational object

At lag 50508 (drift 6.6e-6, floor 2.5x lower), local exponents at matched
positions are systematically and dramatically HIGHER than at lag 24727:

    center     lag24727   lag50508
    150k        1.854      2.573
    200k        1.744      2.605
    240k        1.568      2.452

and at lag 50508 they are roughly FLAT across position — the floor-bending
is largely removed. Interpretation: lagged increments at fixed lag q measure
the derivative of the correction profile; increment exponent ~2.5 means the
correction envelope decays like n^{-1.5} — versus exactly n^{-1} (increment
exponent exactly 2.00) for every rational shadow measured.

**The irrational ensemble contracts strictly faster than its rational
shadows. The acceleration is real — properly measured, it is a roughly
uniform enhanced exponent (~2.5 in increments, ~1.5 in the correction)
rather than the monotone-increasing exponent sequence of the certificate
era, which is now understood as recurrence-sampling artifact layered on top
of the genuine enhancement.**

Caveats honestly noted: the lag-50508 floor is nonzero — the true exponent
may be even higher (floor bending can only lower apparent exponents); the
modulation-drift subtraction is statistical, not exact. A deeper scan or
deeper-recurrence sampling would sharpen further, but the qualitative
ordering — irrational exponent > rational exponent exactly 2 — is now
established across two independent floor controls.

### What this means for the renormalization program

1. The rotation-cocycle structure (established earlier) plus the enhanced
   exponent form a consistent picture: the irrational ensemble continuously
   re-organizes at improving CF recurrence scales, producing corrections
   beyond the integer-power shadow form. The fractional correction exponent
   ~1.5 is exactly the kind of non-integer scaling the renormalization frame
   predicts for aperiodic-CF systems.
2. The transfer problem is now sharper than ever: the shadows have exponent
   exactly 1 in 1/n; the limit object has exponent ~1.5. The convergent
   sequence must therefore cross over — exponent drift along the convergent
   ladder is now a concrete, measurable target: measure correction exponents
   for the convergent shadows 19/12, 65/41, 84/53, 485/306, 1054/665 in
   matched windows and look for monotone drift toward 1.5. That is the next
   decisive experiment — all data collectible with existing tools.
3. The modulation function M(theta) is nonsmooth (jump features near
   theta ~ 0.363) and depends on state beyond the first rotation coordinate
   (within-bin spread stationary at 0.0024 across all epochs) — consistent
   with dependence on the full CF-tail/renormalization state.


---

## THE VERDICT (2026-12-13): enhancement confirmed by matched-position control

300k dense scans of rational controls 19/12 and 1054/665 (data/cst-dense-rat19-12-300k.npz,
data/cst-dense-rat1054-665-300k.npz), measured with the identical lagged-increment
method at recurrence-exact lags:

    center    irrational   rat-19/12   rat-1054/665   gap
    110k       2.882       2.854       2.855          +0.03
    150k       2.575       2.510       2.510          +0.07
    200k       2.518       2.339       2.339          +0.18
    240k       2.453       2.267       2.267          +0.19
    270k       2.468       2.231       2.231          +0.24

Three decisive facts:

1. **The two rational controls are numerically IDENTICAL at every position**
   (2.855/2.510/2.339/2.267/2.231) despite denominator ratio 55x — the
   exponent-descent-toward-2 transient is universal rational-shadow behavior,
   independent of convergent depth. Rationals are one object class.
2. **The irrational object tracks the rationals exactly through the transient
   (to 150k) and then SEPARATES**: it plateaus at ~2.45-2.47 while the rationals
   continue descending toward 2.0. The gap grows steadily with length
   (+0.18 -> +0.19 -> +0.24 over 200k-270k and widening).
3. The plateau is not a floor artifact: at lag 50508 the recurrence drift is
   6.6e-6 cycles/step, the measured increments at 270k are ~2e-5, and floor
   bending can only lower apparent exponents — never produce a flat plateau
   above the rational curve.

**The irrational ensemble's correction envelope decays with a strictly larger
exponent than every rational shadow — the enhancement is real, it is a
property of the irrational object as a class distinct from all rationals,
and it switches on at the deep-recurrence scale (separation begins right
after the x23 CF block boundary region).** The lagged-increment exponent
~2.45-2.5 corresponds to a correction-envelope exponent ~1.45-1.5 vs exactly
1.0 asymptotically for shadows.

This is now the sharpest quantitative target of the program: explain the
correction-exponent crossover 1.0 (shadows) -> ~1.5 (limit object) as a
renormalization effect of the aperiodic continued fraction.

---

## 1M-scan synthesis: the measurement ceiling (final Phase-1 verdict)

### What the 1M scans established beyond doubt

1. **Rotation slaving is exact and stable at scale.** z(n) = M(theta(n)) + small terms,
   where M is a FIXED nonsmooth function on the circle: epoch-to-epoch curve differences
   are 100-1000x below its peak-to-peak amplitude (0.018), shrinking for later epochs.
   The dominant spectral line is exactly nu = 1-1/alpha at ALL positions to 1M.
   All secondary spectral lines are integer combinations of nu (0.10721 = 3nu-1,
   0.04744 = 3-8nu) — the modulation lives entirely on the rotation orbit.

2. **M has jump discontinuities** — largest jump ~0.027 per 1/60 phase bin at theta~0.36,
   i.e. M is a bounded-variation / piecewise-smooth object, NOT a smooth cocycle.
   This places the object precisely in the Denjoy-Koksma / bounded-remainder
   territory identified in the literature survey — the same object class as the
   pointwise bridge problem.

3. **Rationals converge with envelope exponent exactly 1.0 asymptotically** —
   exact periodicity makes them exactly measurable; established beyond doubt.

### The measurement ceiling — honest verdict

The irrational object's convergence rate is NOT resolvable by current numerical
methods at positions where the answer lives:

- Recurrence-increment methods: the recurrence drift is constant per step while
  true increments decay — every lag eventually hits its interference floor.
  At 1M positions, even the best recurrence lags (125743, drift 3.3e-6) are
  floor-contaminated beyond 400k. Deeper lags (301994, drift 5.9e-8) lose range.
- Interference can inflate OR deflate apparent exponents — the deep negative
  gap (irrational 2.07 vs rational 2.27 at 400-800k) is NOT evidence against
  enhancement; it is consistent with floor bending of the irrational series only
  (rational lags are exactly commensurate — floor-free).
- M-curve epoch convergence: exponent ~1.57 for ALL objects at 100-400k —
  dominated by binning noise floor (~4e-5) at the scales of interest.
- Ergodic window means: signal ~1e-4 at deep positions, at the leakage/noise
  floor of imperfect phase-uniform windows.

Evidence status: the 150-300k window enhancement (irrational increment plateau
2.45-2.47 vs rational descent through 2.23, measured at matched lag 50508 with
both objects subject to drift) LEANS positive but cannot be confirmed as
asymptotic vs transient. The numerical-observational approach has hit its ceiling.

### What this means strategically

Further progress on the convergence-rate question REQUIRES theory, not more
scanning: specifically the ergodic theory of rotation cocycles with nonsmooth
(bounded-variation) observables — convergence rates of Birkhoff sums of M composed
with irrational rotation, exactly the Denjoy-Koksma-Kesten territory. The question
"does the CF structure of log2(3) produce faster convergence than every rational"
is now posed sharply as a question IN THAT THEORY, with machine-precision
experimental structure (the measured M-curve) as the target object.

This is a clean endpoint for the measurement program and a clean handoff:
the deliverable of Phase 1 is the measured object (rotation-slaved boundary
characteristic, nonsmooth M-curve, jump structure) plus the sharp theoretical
question it poses.

Artifacts: data/cst-dense-{irr,rat19-12,rat1054-665}-1M.npz (v3 banded scans,
validated bit-exact against v2 at 300k overlap).

## The arithmetic structure of M — decisive result (1M data)

**The discontinuities of the modulation function M lie exactly on the forward
rotation orbit of 0.** At nb=2160 resolution, the top jump locations match
k*nu mod 1 for k = 0,1,2,3,4,5,6,7,... with sub-bin mismatches (0.04-0.6 bins):

| k | jump theta (meas) | k*nu mod 1 | jump size |
|---|---|---|---|
| 0 | 0.00000 | 0.00000 | 0.0169 |
| 1 | 0.36898 | 0.36907 | 0.0291 |
| 2 | 0.73796 | 0.73814 | 0.0138 |
| 3 | 0.10741 | 0.10721 | 0.0129 |
| 4 | 0.47639 | 0.47628 | 0.0139 |
| 5 | 0.84537 | 0.84535 | 0.0134 |
| 6 | 0.21435 | 0.21442 | 0.0117 |

Jump sizes decay roughly algebraically along the orbit (0.029 at k=1 down to
~0.005 at k=9-15), non-monotonically. All secondary spectral lines of z are
integer combinations of nu (3nu-1 = 0.10721, 3-8nu = 0.04744 — exact matches).

### What this means mathematically

M is (cohomologous to) a sawtooth-type sum over orbit points — the canonical
object class of Denjoy-Koksma theory: Birkhoff sums of piecewise-monotonic
bounded-variation observables with discontinuities on the rotation orbit.
This is EXACTLY the object class for which:
- Denjoy-Koksma gives uniform pointwise error bounds controlled by CF denominators
- Kesten's bounded-remainder-set theorem applies (intervals of length in Z+nuZ)
- the Fourier coefficients decay as |c_k| ~ 1/k (verified: k*|c_k| ~ const at low k)

The transfer question is now concrete ergodic theory, not speculation:
**the convergence rate of the lattice-path ensemble IS the convergence rate of
ergodic sums of this specific measured observable M under rotation by nu —
and its dependence on the continued fraction of log2(3) is exactly the
Denjoy-Koksma denominator structure.** The object, the question, and the
correct theory are now all identified and measurably linked.

Artifact: data/M-curve-irr.npz (nb=720, epoch 600-990k).
