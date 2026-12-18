# Quasiperiodic toy-cocycle findings

Goal: test whether the s^1-cancellation mechanism (proved for the periodic
frequency family in S1_CANCELLATION_THEOREM.md) survives when the fixed
operator W is replaced by a cocycle A(theta) over the irrational rotation
nu = 1 - 1/log2(3) = 0.3690702464.

## What was built (qp_toy.py, qp_toy_spec.py)

- A(theta): 2x2 (later 3x3) positive matrix, smooth theta-dependence.
- Invariant section sigma(theta)>0 constructed EXPLICITLY by choosing
  sigma first and solving A(theta)sigma(theta+nu)=sigma(theta) row-by-row
  (2 eqs / 4 unknowns -> positive solutions exist; verified to 3e-15).
  This is the quasiperiodic analog of WY0=Y0 (eigenvalue-1 critical section).
- Skew-product transfer operator T on the orbit window:
  (TF)(n,j) = sum_j' A(theta_n)_{j,j'} F(n+1 mod N, j').

## Findings

1. **Critical structure exists quasiperiodically.** An exact invariant
   section sigma(theta) with A(theta)sigma(theta+nu)=sigma(theta) can be
   built; T sigma ~ sigma with eigenvalue -> 1 as N->inf (finite-window
   boundary error only). So the algebraic prerequisite for the mechanism
   (a critical eigenfunction) is NOT obstructed by quasiperiodicity.

2. **The s^1-cancellation algebra generalizes formally.** For ANY operator
   T, (I-T)G(s)=source - s^2 T G(s) forces the s^1 coefficient of G into
   ker(I-T). If T has a 1-dim critical eigenspace = span{sigma}, then
   [s^1]G ~ sigma automatically. No periodicity used. (But see 4.)

3. **BUT the spectrum is circle-like, not interval-band.** For every cocycle
   tested (J=2 constructed-critical, J=2 anisotropic, J=3 generic-expanding),
   the eigenvalues near the spectral edge lie on a CIRCLE |w|=r at angles
   k*(2*pi/N) -- the Fourier modes of the base rotation. Spectral radius r
   = top exponent (0.9996 critical-contracted, 1.0006 expanding, 3.06 for a
   strongly expanding J=3). This is robust: it is the signature of a
   weighted-shift/skew-product over a rotation, NOT an artifact of near-
   scalar A or small fiber.

4. **Consequence: the "defect decay exponent" does NOT directly translate.**
   The periodic n^{-5/2} came from a real-interval band edge -> Puiseux
   (1-z)^{3/2} -> transfer. A circle spectrum gives a different resolvent
   singularity structure; quasiperiodic correlation/decay is governed by
   spectral-measure regularity (Holder -> polynomial rates), the
   Last-Simon / Avila-Jitomirskaya / Dinaburg-Sinai circle-map theory --
   a DIFFERENT mechanism than the kernel/Puiseux machinery.

5. **Caveat (finite-fiber artifact possible).** My toy truncates depth to
   J=2,3 states. The real Collatz cocycle has infinite depth (half-line);
   its spectrum = depth bands x rotation -> plausibly Cantor/band-Cantor,
   richer than a clean circle. The QUALITATIVE conclusion (rotation-
   dominated, non-interval spectrum -> different decay theory) is probably
   robust, but the details need the real depth-structured cocycle.

## Honest assessment

- The ALGEBRAIC heart of s^1-cancellation (coefficient forced into
  ker(I-T)=span{section}) is confirmed to be mechanism-level general --
  it is just the eigenfunction equation and needs no periodicity.
- The QUANTITATIVE content (the exponent 5/2, the defect observable B(z),
  the feedback identity V^T W^p Y0 = -1) is periodic-specific: there is no
  "return amplitude" quasiperiodically (theta never recurs), so the defect
  observable must be reformulated (correlation/spectral observable), and
  the feedback identity needs a cocycle analog.
- Net: the universal-exponent theorem is a PERIODIC theorem. Extending to
  the actual Collatz (irrational rotation) is NOT a translation -- it is
  the genuinely hard P1/quasiperiodic-spectral problem the review flagged.
  The toy both confirms feasibility of the critical section and maps why
  the exponent theory must change.

---

# REAL-COCYCLE DIAGNOSTIC (event_cocycle.py, K=80..300, exact event-accelerated)

The toy above truncated depth to J=2,3.  This section uses the REAL ensemble
cocycle `event_cocycle.py`: complex-weight walk on the depth/lane lattice,
counts Cc and mass Mc evolving as INDEPENDENT linear recursions (counts are
rotation-free; mass carries the phase twist R=exp(iA), |R|=1).  Observable
z[k]=Mc[k]/Cc[k] (boundary z[0]=Mc[0]/Cc[0] is the M-curve).  Scripts:
qp_profile.py, qp_contract.py, qp_depth.py, qp_raw_growth.py.

## Result 1 -- unique attracting section EXISTS (projectively)

Two orbits, one converged on-section and one with an added mass perturbation
(EPS=1e-8), driven by the SAME irrational-rotation phase sequence:
  * mass-profile overlap |<pA,pB>| -> 1.000000  (profiles IDENTICAL)
  * but z[0] differed by ~1e22  -> the difference is a single overall complex
    amplitude, i.e. the section is unique UP TO SCALE.
This is the direct analog of the periodic Perron eigenfunction being defined
only up to scalar multiple.  NOT a new obstruction.

## Result 2 -- genuine spectral gap: exponential transverse contraction

Projective (unit-norm) mass profiles, transverse perturbation projected
orthogonal to the section:
  * transient growth to ~0.12 (excites expanding transverse modes), then
  * CLEAN exponential decay  d ~ exp(-rate*n):
        K=80 : rate 2.11e-4/event  (to machine zero by ~18k events)
        K=150: rate 2.45e-4/event
        K=300: rate 1.23e-4/event (still converging; deeper tail modes)
Rate is K-robust for the dominant (shallow) modes; K=300 only adds slower
deep-lane tail modes that carry negligible boundary weight (mass centroid
depth ~3, verified qp_depth.py: |z[k]|~0.4-0.5 bounded, clean decay profile).
=> There IS a positive contraction rate transverse to the section.
This is the spectral-gap analog the periodic theory relied on.

## Result 3 -- neutral amplitude direction (gauge, not instability)

The earlier "perturbation grew to 1e21" was NOT instability: |R|=1 forces mass
to grow at exactly the count rate (lMc-lCc ~ const, measured).  The mass/count
AMplitude ratio is a NEUTRAL direction (perturbation grows to a fixed multiple
then saturates -- lMB-lMA -> const ~50.6).  So z=Mc/Cc retains an IC-dependent
overall scale.  For defect-decay this means "the amplitude" needs a canonical
normalization (as the periodic case fixed it via the GF definition of b_p).

## Interpretation for the bridge

* The REAL cocycle is far better behaved than the J=2,3 toy suggested:
  it has a unique attracting section AND exponential transverse contraction.
  The circle-spectrum obstruction was a finite-fiber toy artifact, NOT the
  real depth-structured dynamics.
* The contraction mechanism (spectral gap -> defect decay) is PRESENT
  quasiperiodically.  What does NOT automatically transfer is the EXPONENT:
  the decay LAW for the observable requires the section's quasiperiodic
  regularity (Holder/Fourier), i.e. genuine spectral-measure theory -- the
  hard open part, but now a well-posed one (unique section + known gap).
* Net: invariant-section/convergence structure is NOT periodic-only.
  n^{-5/2}/B(z) as a *return-amplitude* is periodic-specific, but the
  underlying contraction+section structure has a real quasiperiodic analog.

## Result 4 -- the invariant section is DISCONTINUOUS (low regularity)

Measured z(x)=Mc[0]/Cc[0] on the phase circle (data/section-k600.npz, 200k
samples, uniform coverage):
  * Fourier coefficients decay |Z_k| ~ k^{-0.97} ~ 1/k  -> jump signature
    (a smooth/Hölder section would decay much faster).
  * Verified TRUE discontinuities (not steep gradients): max adjacent-bin
    |dz| stays constant (0.0226, 0.0182) as binning refines 720->11520;
    raw unbinned samples show a clean two-branch jump at x~0.415
    (z: -0.395-0.212j -> -0.388-0.234j) and x~0.83.  Jumps likely inherited
    from the moving Beatty boundary mw(n)=floor(n/alpha)+1 jumping at
    discrete phases.
  * Section is piecewise-smooth with jump discontinuities -> BV with jumps,
    NOT Holder-continuous across the jumps, NOT smoothly conjugate to const.

## Net assessment (real cocycle)

GOOD (framework mechanism present):
  * unique attracting section (projectively), exponential transverse
    contraction ~2e-4/event (spectral gap), K-robust.
BAD (clean-exponent obstruction):
  * section is DISCONTINUOUS -> Fourier ~1/k -> rough spectral measure ->
    correlation/defect decay is at best slow algebraic and irregular, NOT a
    clean power law.  No smooth conjugacy => no Puiseux/algebraic analog.
So n^{-5/2} does NOT have a clean quasiperiodic power-law analog; the
periodic exponent came from an algebraic resolvent singularity that has no
counterpart when the section is fractal/discontinuous.  The contraction+gap
is real, but converting it to a decay LAW requires singular-spectral
machinery (Last-Simon/Avila-Jitomirskaya type), and even then the exponent
(if any) is unlikely to be a clean rational like 5/2.
