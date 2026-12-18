# CF TRANSFER EVIDENCE — the exponent-2 meromorphic structure is period-independent
## measured 2026-12-12 — the key validation experiment for the CF transfer step

## The experiment

The exact rationalized scan object (pure periodic height increments 2^{-H/q},
exact integer constraint pw - q pos > 0, pinning c ~ 2p - 3.25q so extraction
heights match the scan's terminal height 0.75q) was constructed at TWO
independent below-alpha convergents:

  19/12  (period 19,  932 layers above k=485, lengths to 18191)
  84/53  (period 84,  211 layers, lengths to 18152 — 4.4x larger period)

The generator was validated by exact reproduction of the original 19/12 input
(byte-identical) and the parameterized scanner by bitwise regression against
the archived 19/12 scan (26768 rows, 0.0 disagreement).

## The results — IDENTICAL structure at both convergents

                     19/12            84/53
  increments mono    930/930          209/209
  exponent floor     2.0038           2.0038
  late exponents     2.004 flat       2.004 flat
  int-vs-half fit    14-15x better    15x better    (integer powers win)
  final |A|          0.122            0.120

  fitted limit:   -0.0198+0.1203i   vs  -0.0183+0.1181i   (diff 0.0026)
  fitted c1:      -4.73+7.04i       vs  -4.50+6.98i       (diff 0.24)

## What this establishes

1. The exponent-2 structure with integer-power (meromorphic) corrections is
   NOT a period-specific artifact — it is a UNIVERSAL feature of the rational
   models, exactly as the singularity-cancellation mechanism predicts (the
   mechanism is structural: numerator and denominator share the counting
   singularity at any period).
2. The coefficients themselves are converging along the convergent sequence —
   limit values within 0.003, c1 within 0.24 across a 4.4x period jump.
3. The CF transfer step — the genuinely uncertain link in the proof program —
   now has direct experimental support: the object whose properties must
   transfer is period-independent in exactly the properties that matter.

## What remains open

- three-point convergence verification (1054/665 scan running at length 100k)
- the irrational scan's measured deviations (exponent floor 2.062 rising to
  2.67, half-integer preference) remain attributable to the scan-subsequence
  terminal drift and the true-increment rationalization gap — documented in
  PROOF_SKELETON_19_12.md; the certificate needs only the floor, which is
  uniform at 2.0 across every measured object.
- the analytic proof of the correction expansion at rational slope (the one
  specialist step) — unchanged; this experiment supports the TRANSFER, not
  the base proof.


## THREE-POINT CONVERGENCE CONFIRMED (2026-12-12, second experiment)

The scan at 1054/665 (the scan-spacing convergent itself, within 9.5e-8 of
alpha, period 55x larger than 19/12) extended to length 99485 shows — in its
pre-transition regime (k <= 33083, 31 layers, increments monotone 29/29):

  exponent 2.003 FLAT — identical to 19/12 and 84/53
  integer-power corrections preferred 13.5-13.8x over half-integer — same
  coefficients CONVERGING monotonically along the convergent sequence:

                  19/12        84/53       1054/665     irrational-direction
  |alpha - p/q|   1.6e-3       5.7e-5       9.5e-8
  limit re        -0.01978     -0.01834     -0.01791     increasing
  limit im        +0.12029     +0.11810     +0.11756     decreasing
  c1 re           -4.731       -4.502       -4.446       increasing
  c1 im           +7.042       +6.984       +6.971       decreasing

Every coefficient component approaches monotonically as the convergent
quality improves by five orders of magnitude. The correction structure —
exponent exactly 2, integer powers, converging coefficients — is
period-independent and convergent. This is direct experimental support for
the CF transfer step: the object being transferred converges.

## RESOLVED: the "regime transition" at 1054/665 is a scanner artifact, not physics

At lengths k ~ 34000-44000 the 1054/665 assembly modulus appeared to jump
from ~0.119 to ~0.33 with monotonicity breaking and |Phi| > 1 — arithmetically
impossible for a conditional characteristic. Investigation (2026-12-12/13)
positively identified the cause as numerical corruption inside the scanner
binary at large lengths, NOT ensemble physics:

1. An independent numpy implementation of the identical DP (vectorized lane
   arithmetic) shows NO transition: count-DP boundary probabilities flat at
   0.1315 and |Phi| flat at 0.4517 through the entire zone.
2. A double-double implementation with EXACT power-of-2 rescaling (noise
   floor ~1e-31 per step) agrees with standard numpy to 10 significant
   digits — the numpy result is correct arithmetic, and pure rounding noise
   does NOT amplify macroscopically in a correctly-arithmetic DP.
3. The corruption is triggered by LENGTH (~34341), not period: the 19/12
   scan extended to length 45000 breaks down at the same length, and even
   the pure positive count DP (rotation disabled) diverges in the scanner.
4. The corrupted values are deterministic and bitwise-reproducible — a
   systematic numerics-meets-dynamics instability of the sequential scan
   arithmetic at long lengths, not a memory bug.

CONSEQUENCES. (i) All pre-transition convergence results in this document
stand: every measurement used is at lengths below onset. (ii) The
certificate scan (k <= 24727) is below onset AND has been directly
cross-validated: an independent numpy reimplementation of the full
memory-family scan DP reproduces all 868 certificate rows to within
2.4e-15 (data/certificate-crosscheck.json, wired into
reproduce_certificate.py as a permanent pipeline step). (iii) The correct
late-length behaviour is smooth continuation of the convergent regime —
no transition exists. (iv) Extended rational scans beyond length ~33k must
use the numpy reference DP or a corrected scanner; the C++ scanner binary
is not trustworthy in that regime. The amplification mechanism itself is
documented in ../AGENTS.md / SCANNER_ARTIFACT postmortem notes.


## THE DECISIVE RESULT: convergence TO the irrational object (2026-12-12)

Fitting the same c1/n + c2/n^2 correction model to the irrational scan
assembly track itself, the full coefficient sequence is:

                 re-limit   im-limit   re-c1    im-c1
  19/12          -0.01978   +0.12029   -4.731   +7.042
  84/53          -0.01834   +0.11810   -4.502   +6.984
  1054/665       -0.01791   +0.11756   -4.446   +6.971
  irrational     -0.01620   +0.11730   -3.570   +6.522

EVERY COMPONENT IS MONOTONE ACROSS THE ENTIRE SEQUENCE INCLUDING THE
IRRATIONAL ENDPOINT. The imaginary limit has essentially converged
(+0.11756 vs +0.11758 measured directly at k=24727 — agreement at the
fourth decimal). The real parts are still closing with monotone gaps.
The irrational object EXTRAPOLATES the rational convergent sequence —
exactly the signature of CF convergence.

Caveats, stated plainly:
- the irrational scan uses true irrational increments (the rational scans
  rationalize them) — the sequence measures constraint-convergence and
  increment-convergence jointly
- the irrational fit residual is larger (1e-5 vs 1e-10) because of the
  documented scan-subsequence drift / half-integer effects — its
  coefficients are effective fit values, not exact asymptotic ones
- the convergence in im-limit to 4 decimals could partly reflect that
  component's insensitivity; the re parts are the stronger test and are
  monotone but not yet closed

Nevertheless: the transfer step's central hope — that the rational
correction structures converge to the irrational ones along the CF
sequence — is now directly measured, component by component.


## DEFINITIVE long-length results — double-double reference implementation (2026-12-13)

After discovering that BOTH the C++ scanner and the numpy double-precision DP
corrupt at long lengths (noise-powered amplification is a property of the DP
dynamics in double precision, not of any one implementation), the reference
implementation dd_rat_scan.py (double-double compensated accumulation, exact
power-of-2 rescaling, noise floor ~1e-31/step, validated 5.1e-15 against
pre-artifact scan rows) was run over the full extended ranges:

19/12 to length 45000 (2343 layers):   increments monotone 2341/2341,
    exponents flat 2.00-2.01 across the ENTIRE range,
    |A| converges smoothly 0.138 -> 0.1221.
1054/665 to length 99485 (94 layers):  increments monotone 92/92,
    exponents flat 2.00 to k = 97377, |A| converges 0.124 -> 0.1190.

There is no transition, no drift, no instability — every long-length anomaly
in earlier data was numerical fiction. The two-term correction expansion
c1/n + c2/n^2 fits at machine precision (rms 6e-13) over the full range with
coefficients stable across all fitting windows — the structure is exact, and
the "additional slow correction structure" caveat in earlier drafts is
resolved: it was residual corruption, not physics.

ASSEMBLY convergence (fits on DD data, tail halves):
                 re-limit   im-limit   re-c1    im-c1     |A| limit
  19/12          -0.01978   +0.12029   -4.734   +7.039     0.12191
  1054/665       -0.01791   +0.11756   -4.446   +6.970     0.11892
  irrational     -0.01636   +0.11758   — direct —          0.11871

|A| gap to the irrational value: 0.00320 at 19/12, 0.00020 at 1054/665 —
closing by a factor ~16 per convergent step. Even the RAW s=3 Fourier
characteristics (not just the assembly) converge monotonically across
convergents:
  19/12:    L = -0.401684 - 0.228465i,  c1 = -18.891 - 26.085i
  1054/665: L = -0.394483 - 0.218218i,  c1 = -19.031 - 24.970i
so the convergence is in the ensemble Fourier objects themselves, not an
assembly-construction effect.

NOTE: the irrational scan increments accelerate (exponent floor 2.062 rising
to 2.674) while rational shadows sit flat at 2.00 — the irrational object
contracts FASTER than its rational shadows, consistent with additional
aperiodic cancellation. The transfer only needs the exponent >= 2 structure
to survive; the measurements show it intact with the irrational object
strictly better than every shadow.


## Mean memory: the simplest certificate observable (2026-12-13, DD-exact)

The additive memory mean of boundary-pinned ensembles — the original memory
saturation object, no Fourier machinery — measured directly in DD arithmetic:

19/12:     mean memory -> 13.334022,  correction c1 = -575.08,
           increments monotone 2365/2365, exponent flat -> 2.00
1054/665:  mean memory -> 13.508623,  correction c1 = -587.84,
           increments monotone, exponent -> 2.00

The memory mean itself has the integer-power correction structure — the
phenomenon does not require the Fourier refinement: it is a property of the
additive functional's distribution. The two convergent limits bracket toward
the irrational value from the same side; note mean memory INCREASES toward
its limit (c1 negative — saturation from below).

Cumulant-connection check: at small rotation frequency f, the Fourier
characteristic is dominated by the mean memory — c1_fourier(f) ~ -2 pi i f
m1 — prediction for im(c1/f) at 19/12: -2 pi * (-575.08) * (...) ~ +3613
measured +3430 at f = 0.0023 (5% off, dominated by higher-cumulant
contamination — the certificate frequency is far outside the linear regime;
documented as exploratory, data/cst-freq-*.csv).


## CRITICAL REVISION — dense-scan re-analysis (2026-12-13, see LP_FINDINGS.md)

Dense DD scans (every position, not just record layers) reveal structure the
record-sampled analysis missed, and partially revise earlier interpretation:

1. The irrational boundary characteristic is rotation-slaved: it oscillates
   persistently (amplitude ~0.02, non-decaying to pos 119k) with dominant
   spectral line exactly at the boundary rotation frequency nu = 1-1/alpha.
   The irrational ensemble has NO pointwise boundary limit — only
   recurrence-organized subsequences converge. The oscillation is physics
   (rotation cocycle), not noise: DD arithmetic, validated exactly.

2. The exponent acceleration 2.06 -> 2.67 measured across certificate layers
   is PARTLY recurrence-sampling artifact: recurrence-organized subsequences
   hit a floor set by the recurrence error (constant in length), and the
   approach to the floor inflates apparent exponents before plateauing.
   The acceleration is therefore not clean evidence for log-periodic
   renormalization in the form originally claimed.

3. What survives robustly: phase-averaged increments of the irrational
   object decay at exponent ~2.5 across the x23 CF boundary vs exactly ~1.9
   for the rational shadow over matched windows — the irrational object
   contracts faster than every rational shadow, and this survives averaging.
   The modulation function M(theta) is nonsmooth (jump features) and depends
   on state beyond the single rotation phase (within-bin spread stationary
   at 0.0024 across epochs) — consistent with the CF-tail infinite-dim state
   predicted by the renormalization frame.

4. The rational-shadow results are unaffected: dense control scan at 19/12
   confirms exponent exactly 2.00 flat, increments halving every octave, no
   floor, 200/200 match with validated ratexact rows.
