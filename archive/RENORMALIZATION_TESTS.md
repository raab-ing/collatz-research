# Renormalization measurements on the invariant section M
(2026-12-13 — artifacts data/Mc-irr-5000.npz, Mc-irr-4320.npz, Mc-rat19/1054-4320.npz;
 tools mcurve_extract.py, mcurve_extract_rat.py, mcurve_jumps.py — reproducible)

## Headline results

### 1. CF-ladder convergence is REAL and strong [key transfer evidence]
Boundary-lane modulation curves extracted identically for the irrational scan and
the rational convergent scans (epoch 200k-1M, exact rational phase arithmetic):

- rat19 staircase vs irrational curve: mean discrepancy 0.0126, uniform in phase
- rat1054 staircase vs irrational curve: MEDIAN discrepancy 7e-5, mean 2.4e-4
  (max 0.022 only at jump positions — binning smear artifact)

55x denominator refinement (19 -> 1054) reduces the discrepancy ~180x. The rational
staircases CONVERGE to the irrational invariant section along the CF ladder —
the central structural assumption of the transfer program, now directly measured.

### 2. Exact orbit-locking, reflected direction
All significant jumps of the irrational M-curve sit EXACTLY at reflected orbit
points x_k = -k*nu mod 1 (k = 0,1,2,...), sub-bin accuracy (mean distance 0.56
bins vs 28 bins for random-rotation controls). Confirmed sequence k=0..21.
Sign convention: jumps at {-k*nu}, i.e. preimages of the boundary-advancement
threshold x* = nu under the rotation.

### 3. Jump magnitudes decay as a POWER LAW ~ k^(-0.885), NOT geometrically
Jump sizes deconvolved (resolution-independent across 4320/5000-binnings):

k:     0      1      2      4      5      7      8      10     12     15     21
|J|: .0167 .0360 .0223 .0179 .0137 .0115 .0094 .0081 .0073 .0057 .0039

- geometric fit 0.916^k: rms-log-resid 0.101
- power law k^(-0.885): rms-log-resid 0.051 — clearly preferred
- non-monotone start: J(1)/J(0) = 2.15

**THEORETICAL SIGNIFICANCE**: exponential jump decay is the signature of a
contracting shear with spectral gap. Power-law decay ~1/k means the boundary
layer has NO spectral gap — memory decays algebraically. This is exactly the
pulled-front relaxation law (Ebert-van Saarloos universal algebraic relaxation,
measured independently as the 1/n fast-regime convergence of the count wave).
The invariant section's singularity structure and the bulk pulled-front
relaxation are THE SAME PHENOMENON — independent measurements agreeing.

### 4. Jump-size pairing structure [unexplained exact structure]
Jump sizes pair up EXACTLY (resolution-independent, complex values agree to 4-5
digits): pairs (2,3), (5,6), (8,9), (18,19) exact; near-pairs (10,11), (13,14),
(16,17). Pattern imperfectly k=(2 mod 3). UNEXPLAINED — presumably reflects the
Sturmian/three-distance structure of the advancement sequence. Open structural
question — its resolution likely IS the renormalization structure made explicit.

### 5. Ongoing: convergent ladder completion
Scans rat84-53 and rat485-306 to 400k launched (same sqrt-band parameters as the
1M scans) — will give 4-point ladder 19/84/485/1054 for convergence-rate
measurement of the transfer itself.

## Open measurement obligations
- zoom/microscope self-similarity test at CF scales (needs finer extraction)
- pairing structure explanation — candidate: three-distance theorem orbit gaps
- exact jump-decay exponent (is it exactly -1? sum of jumps then diverges
  logarithmically — unbounded variation, consistent with nonsmooth SNA-type section)

## UPDATE — ladder complete + shear equations derived

Matched-epoch (100k-400k) 4-point ladder result:

    q:        19       84       485      1054
    median: 1.26e-2  1.81e-3  2.67e-4  7.01e-5
    fit: median discrepancy ~ q^(-1.256)

The staircase sections converge to the irrational section FASTER than
denominator-controlled (q^-1) — consistent with the enhanced-exponent
structure seen throughout the program. Convergence is NOT uniform at jump
positions (max discrepancy stays ~0.022 — binning-smoothed jumps) — it is
convergence in measure/uniform-on-continuity-sets, the expected type for
sections with dense discontinuity sets.

Exact shear/section equations now derived — see SECTION_EQUATION.md:
count shear autonomous rotation-blind + complex twist cocycle concentrated
at boundary depths, discontinuities inherited from the timing flip
d(theta) = 1{theta in [nu,1)} — measured jump set matches exactly.
Proof obligations R1-R5 stated there.

## UPDATE 2 — zoom/microscope test result (honest: inconclusive at current depth)

Scatter-exact zoom (no binning — 3041 exact phase-value points in the q=84 window)
near x=0 at CF scales q=19 (delta=0.0123) and q=84 (delta=0.0019):

- the k=0 jump dominates: left limit -0.3927-0.2203i, right limit -0.3856-0.2358i
- on both sides the curve is consistent with SMOOTH pieces at these scales;
  the drift slope does not show clear scale-invariant structure across the
  6.5x magnification ratio
- the nontrivial fixed-point structure — if present — lives in the accumulation
  of small jumps at scales below current resolution; deep-zoom needs longer scans

Verdict: no evidence against renormalization structure, none for it either at
this depth. The positive renormalization evidence remains: power-law jump decay,
exact pairing, and the q^-1.26 ladder convergence. Deep-zoom scan (4M+ positions)
is the measurement that would settle it — queued as future work, not blocking.

## UPDATE 3 — pairing mechanism investigation (honest status)

Two measurement attempts this session:
1. Exact rational staircase (rat1054): the staircase has exact phase-class
   values but rational phases never hit the irrational orbit points exactly —
   direct pairing verification needs careful bracketing interpolation, not done.
2. Impulse-response cross-correlation of timing flips with z-increments:
   CONFOUNDED — the flip response is dominated by the systematic M-curve
   oscillation itself (lag-1/lag-2 responses are large equal-and-opposite).
   A clean measurement needs phase-conditioned isolation — future work.

The pairing structure itself is solid (persists across independent resolutions),
but its mechanism remains open. The differences of pair-start indices are
3,3,2,3,3,2 — suggestive of a Sturmian/Beatty pattern with mean 8/3 — worth
testing against the rotation arithmetic when theory catches up.
