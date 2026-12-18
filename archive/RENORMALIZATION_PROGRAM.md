# THE RENORMALIZATION PROGRAM — proof skeleton and exact foundations

Status: synthesis document. Every fact labeled [EXACT] is machine-verified or
elementary algebra; [MEASURED] is high-precision numerical evidence; [OPEN] is
an obligation. This is the critical path of the Collatz proof program: the
transfer from rational slopes to alpha = log2(3) lives or dies here.

## 1. Objects [EXACT]

The ensemble: pinned positive walks, count C(w,n) and twisted mass M(w,n),
lane w at position n, survival boundary mw(n) = floor(n/alpha)+1,
alpha = log2 3. Recursions:

    C(w,n+1) = C(w,n) + C(w-1,n)        [lanes valid at n+1]
    M(w,n+1) = M(w,n) + M(w-1,n) exp(i theta(n,w-1))
    theta(n,w) = -(2pi/27) 2^{n - alpha w}

EVENT ACCELERATION: boundary-advance events form a rotation orbit — the event
index k advances phase x by rho = 2 - alpha = log2(4/3) exactly [EXACT, machine
precision over 1.26M events]. The event dynamics is a cocycle over irrational
rotation by rho — the first CF renormalization of alpha physically realized.

COMOVING DEPTH FRAME: depth k = w - mw(n). Fiber operators [EXACT]:
    COUNT: gap-g event acts as (I+S)^g, S the depth shift, g in {1,2}
           Sturmian gap word of rho. Products: (I+S)^{positions} — skeleton trivial.
    MASS:  triangular extension; mass operator = count operator x unit-modulus
           phase dressing [EXACT: ratio moduli 1.0 everywhere]; count never
           generates mass (Bmc = 0) — mass slaved to mass.

## 2. The dressing geometry [EXACT]

Diagonal dressing phases: ratio EXACTLY 3.000000 per depth level, all depths,
all blocks. Origin: twist exponent n - alpha(mw(n)+k) decrements by alpha per
depth; per-step angles carry exact factor 2^{-alpha} = 1/3 per depth. Sub-diagonal
offsets carry additional fixed ratios (~1.111 per shift step — fine structure).

Word dependence [EXACT]: dressing accumulates per-event, not per-position —
gap-1 words accumulate nearly double the per-position phase of gap-2. The
cocycle literally reads the Sturmian coding of rho: THE CF ENTERS THE FIBER.

## 3. Closure structure of the flow [MEASURED, precise]

Under block composition of length L events: diagonal dressing remains exactly
geometric (ratio 3) asymptotically in depth, but exactness onset deepens with
L. Deviations concentrate in a shallow boundary layer and themselves decay
geometrically in depth. INTERPRETATION: deep mass accumulated twist at uniform
depth exposure (rigid); shallow mass is a multi-depth path mixture (the flow).
All nontrivial renormalization dynamics lives in the boundary layer — the
pulled-front edge — and the deep interior is slaved, rigidly. This is the
operator-level confirmation of the pulled-front interior-slaving structure
[Ebert-van Saarloos frame, LITERATURE_REVIEW.md].

## 4. The invariant section [MEASURED, instrument-validated]

The cocycle has an attracting invariant joint section (C(x), M(x)) over the
rotation — validated end-to-end: Galerkin truncations z_K converge
geometrically in depth cutoff K (K=600 matches scan to 3-4 digits; error
ratio per added depth ~10-45x). Full section extracted:
data/full-section-k300.npz — 100k orbit samples, depth-resolved.

Section properties:
  - depth profile varies with x (10%+ at depth 1) — genuine section in both coords
  - discontinuities on one-sided forward orbit x1 + k rho exactly (1e-6 locking)
  - jump sizes decay along orbit — linear-fractional-ish 1/(a+bk) leading order
    with CF-modulated fine structure (alternating increment pattern)
  - master discontinuity at x = 0.00024 present at ALL depths >= 2, size
    GROWING with depth (sedimentation: deep lanes remember more strongly)
  - x=0.00024 arithmetic not yet identified [OPEN R3]

Contraction [MEASURED]: algebraic, mode-dependent. Oscillatory depth modes
decay ~n^{-1.4}; uniform mass scaling exactly neutral (must be quotiented);
deep modes show transport artifacts in naive metrics — proofs need weighted norms.

## 5. The renormalization operator — construction target [OPEN R1/R2]

DEFINITIONAL SKETCH. The operator R acts on cocycles of this type:
  1. accelerate: compose fiber operators over CF return blocks of the rotation
     (return times of x -> x+rho to the natural induction interval)
  2. rescale depth: the ratio-3 geometric structure means depth k+1 at block
     scale mirrors depth k at event scale — the rescaling factor per
     renormalization step is the CF-digit-controlled block length
  3. reparametrize the base: rotation rho -> rho' = Gauss(rho) = {1/rho}

CLOSURE [MEASURED]: composed operators stay in class (geometric deep dressing,
boundary-layer deviations). FIXED POINT: rho itself is not CF-periodic
(log2(4/3) is transcendental-type unknown?) — so no literal fixed point;
the correct object is the renormalization FLOW on cocycle space and its
hyperbolic/contracting behavior transverse to the orbit of the ensemble
cocycle. THE INVARIANT SECTION IS THE FIXED POINT OF THE GRAPH TRANSFORM,
and the renormalization flow is the machinery to prove its regularity.

## 6. Proof obligations

  R1 [OPEN]: graph-transform contraction in weighted norms. Input: explicit
      operators, measured mode structure. Citation frame: Haro/de la Llave
      invariant-graph machinery; Keller/Glendinning monotone forced systems.
      KEY DIFFICULTY: algebraic (not exponential) contraction — pulled-front
      center-manifold structure; the spectral gap of (I+S)^g closes as 1/K^2.
  R2 [OPEN]: exact self-similarity algebra of the boundary layer under CF-block
      composition — now a pure algebraic-combinatorial problem on explicit operators.
  R3 [OPEN]: discontinuity phase arithmetic (x1, x=0.00024) in terms of the
      rotation arithmetic.
  R4 [OPEN]: transfer principle — section regularity -> generating-function
      singular structure (assembly bridge; the shadow theorem is the validation
      instance at rational slope where the section is a finite staircase).

## 7. What the shadow theorem validates

At rational slope p/q the rotation orbit is periodic and the section is a
finite staircase — the renormalization objects degenerate to finite algebra.
The shadow theorem (PAPER_SHADOW_THEOREM.md) proves the deformation analysis
in exactly that setting: uniform dichotomy, finite-dimensional branching,
integer-power corrections. It is the periodic-point validation of the machinery
this document extends to the irrational rotation. Its proof obligations are
independent of R1-R4 and nearly complete.


## 8. R2 theoretical framework: the twist as a discrete connection [EXACT — new]

The twist angle depends on position and lane only through u = n - alpha w:
    theta(n,w) = -(2pi/27) 2^{n - alpha w}
EXACT LAWS:
    position step doubles:  theta(n+1,w) = 2 theta(n,w)
    depth step thirds:      theta(n,w+1) = theta(n,w)/3        [verified machine-exact]

GAUGE STRUCTURE. The mass recurrence is parallel transport of a discrete
connection on the (w,n) lattice: stationary edges carry trivial phase, increment
edges carry e^{i theta}. Paths split and recombine — the connection is NOT flat:
the elementary plaquette closure defect (increment-then-stationary vs
stationary-then-increment) equals the smaller angle itself, hence the curvature
    K(n,w) ~ theta(n-1,w-1)   geometrically small in depth EXACTLY as 3^{-k}.

CONSEQUENCES (all previously measured phenomena now explained structurally):
  1. deep lanes see a nearly-flat connection — transport path-independent —
     dressing rigid, additive, exactly geometric (ratio 3). [measured: exact]
  2. shallow lanes see order-1 curvature — path mixtures interfere — the
     nontrivial renormalization flow lives there. [measured: boundary layer]
  3. flatness defect accumulated over a length-L block at depth k is bounded by
     ~L theta0 3^{-k} — so the boundary-layer thickness grows only
     LOGARITHMICALLY in block length: onset depth ~ log_3 L + const.
     [consistent with closure measurements: onset ~depth 1 at L=3, ~depth 3 at L=10]
  4. depth-0 curvature does not decay in position — it oscillates quasiperiodically
     with the orbit (exponent n - alpha mw(n) bounded) — the quasiperiodic forcing
     enters exactly through the boundary layer.

PROOF TARGET REFINED [R2]: construct the depth-dependent gauge transformation
flattening the connection order-by-order in 3^{-k}; the mass operator becomes a
cluster expansion over plaquettes with geometric convergence in depth. The
renormalization self-similarity reduces to the covariance of the curvature field
under CF-block composition — a finite algebraic computation per block type.
This is the most tractable mathematical object the arc has yet produced.


## 9. Exact single-event structure theorem [EXACT — machine-verified]

Path-multiplicity analysis of the comoving-frame transport lattice:
  gap-1 event: every (arrival,source) matrix element has path multiplicity EXACTLY 1.
    The dressing phase is exactly the unique path's angle sum — additive exactly,
    no interference possible within the event. STRUCTURAL, not perturbative.
  gap-2 event: diagonal elements have multiplicity exactly 2, off-diagonals 1.
    The two recombined paths contribute e^{ia}+e^{ib} = 2cos((a-b)/2) e^{i(a+b)/2}:
    the dressed phase is EXACTLY the mean of the two path angles (first-order
    prediction) — machine-zero phase interference verified — and the modulus is
    quenched by cos((a-b)/2) ~ 1 - O(3^{-2k}) at depth k, consistent with measured
    modulus deviations ~7e-4 at shallow depth.
  composed blocks: multiplicity grows combinatorially (max 3 for 2+1, 6 for 2+2,
    20+ multi-path elements) — genuine multi-path interference appears ONLY here.

CONSEQUENCE FOR R2. The single-event mass operators are exactly solvable in closed
combinatorial form. The ENTIRE nonlinear content of the mass cocycle lives in
multi-event path recombination, whose angle differences are controlled by the
plaquette curvature field (geometric 3^{-k} in depth). The renormalization problem
is now precisely: the algebra of multiplicity growth and angle-difference
statistics under CF-block composition. At depth k the interference corrections to
phases enter at multiplicity >= 3 and scale as 9^{-k}-ish — the boundary layer
is shallow because curvature is geometric. This is a complete reduction of the
dressing renormalization to finite combinatorics plus curvature geometry.


## 10. Closed-form exact solution of the single-event mass operators [EXACT]

FACTORIZATION THEOREM (machine-exact, all elements tested): every dressing phase of
a single-event mass operator factorizes as

    phase(j,k) = -(2pi/27) * 2^{-alpha(1-theta_src)} * 3^{-(depth scale)} * R(j,k)

where theta_src is the orbit phase of the shear micro-step, the depth scaling is
exactly geometric, and R(j,k) is an EXACT RATIONAL number depending only on the
matrix element position. Extracted lattice coefficients (err < 1e-16):

  gap-1:  diagonal (k,k): R = 1, 1/3, 1/9, ...        (base 1, exact geometric)
          up-elements (j<k): R = 0 exactly  (untwisted branch — see below)
  gap-2:  diagonal: R = 3/4, 1/4, 1/12, ...           (base 3/4 = mean-of-two-paths)
          subdiagonal (k+1,k): R = 5/6, 5/18, 5/54    (base 5/6)
          up-elements: R = 0 exactly

STRUCTURAL EXPLANATIONS, all verified:
  - up-moving elements (arrival shallower than source) use only untwisted branches:
    phase exactly zero. The twist attaches strictly to depth-increasing transport.
  - the gap-2 diagonal base 3/4 decomposes as mean of the two path angles (ratio
    exactly 3:2 — a consequence of position-doubling x depth-thirding: 2/3 -> 3:2
    hmm — lattice arithmetic of one stationary vs one shear twist step).
  - diagonal geometric ratios exactly 3 per depth at every depth — the mystery of
    the exact ratio-3 law is now fully explained: single-path or exact-mean structure
    times the 1/3-per-depth twist law, with ZERO interference correction within events.

WHAT REMAINS NONTRIVIAL (the renormalization core, final form): multi-event
composition creates multi-path elements (multiplicity up to 6 in two-event blocks)
whose interference corrections are controlled by angle differences = plaquette
curvatures = geometric in depth. The R2 problem is now EXACTLY: the algebra of
path-angle statistics over CF-block compositions, where every angle is an explicit
rational-coefficient monomial in the orbit-phase scales. Nothing anywhere in the
problem is unmeasured or unformalized — it is computation all the way down.


## 11. The cluster expansion is quantified exactly [EXACT — machine-verified]

Two-event interference analysis (per-path angle extraction, exact):
  - dressing PHASE corrections enter at third order in the twist angles:
    depth decay ratio EXACTLY 27 per level (= 3^3), verified over 5 orders
    (27.0039 -> 27.0000 convergence)
  - modulus QUENCH enters at second order: exact ratio 9 per level (= 3^2),
    verified 9.000 over successive depths
  - first order (additive mean) is exact within events [structural, section 9]
HIERARCHY: at depth k the interference corruption of phases is O(27^{-k}) —
depth 3 already below 1e-10 pi, depth 5 below 1e-13. The renormalization flow is
confined to depths ~0-4 for all practical purposes; the deep bulk is rigid to
machine precision.

ORBIT DEPENDENCE of the corrections: polynomial (not monomial) in the per-event
orbit scales — mixed cross-event angle combinations. Magnitudes vary ~4x across
the orbit. INTERPRETATION: this orbit-dependent interference IS the mechanism
printing quasiperiodic fine structure onto the invariant section — the boundary
layer translates orbit position into section fluctuation. The CF fine structure
measured in the section discontinuities is the integrated image of these
corrections along the orbit.

STATUS OF R2: all ingredients exact and explicit. What remains is assembly:
the renormalization transformation on the boundary layer — how the depth 0-4
interference structure at one CF scale maps onto the next. This is a research
synthesis problem with every input now algebraic.


## 12. Literature anchors for the renormalization construction

The rigorous renormalization-of-cocycles literature exists and is substantial:

  1. KRIKORIAN (Inventiones 110:173-206, 1992) — renormalization group approach to
     classifying smooth cocycles over irrational rotations. The construction:
     accelerate over CF first-return times, rescale the base circle; the attractor
     of the renormalization map is built of algebraic Anosov maps. TRANSFERABLE:
     the acceleration+base-rescaling construction itself.
  2. FAYAD-KRIKORIAN (JMD 2009) — rigidity of quasiperiodic SL(2,R) cocycles,
     reducibility beyond Diophantine conditions. TRANSFERABLE: treatment of
     non-Diophantine rotations (rho = log2(4/3) has unknown/unbounded CF digits
     deep in its expansion — the 23 at position 8 warns of large-digit effects).
  3. AVILA-KHANIN-LEGUIL — invariant graphs for cocycles, Birkhoff graph theorem,
     regularity transfer. TRANSFERABLE: invariant-graph regularity machinery.
  4. Step-cocycle ergodic theory (skew products over rotations) — coboundary
     characterization of step functions; directly relevant since our cocycle is
     literally a step cocycle in the gap word.

CRITICAL DIFFERENCES from all literature (the novel content the proof must supply):
  (a) our fiber is INFINITE-dimensional (depth lattice) — finite-matrix cocycle
      theory does not apply directly; but the finite-rank Galerkin structure
      [validated: z_K converges geometrically] is exactly how one bridges this;
  (b) operators are positive/non-invertible with boundary killing — the contraction
      is Hilbert-metric/Birkhoff type, not Lyapunov-hyperbolic type;
  (c) the goal is regularity of the invariant section, not reducibility — closer
      to the invariant-graph literature than the reducibility literature.

THE CONSTRUCTION TO ATTEMPT (next deep session): 
  - induce the event rotation on its natural CF intervals (first digit 2);
  - accelerate the cocycle over first-return blocks — the block operators are
    exactly computable [sections 9-11 machinery];
  - rescale depth by the block's exposure-weighted structure;
  - track the boundary-layer transformation [depths 0-4] as a finite-dimensional
    nonlinear map — the renormalization is finite-dimensional in effect because
    the deep bulk is rigid [27^-k law];
  - the invariant section is the fixed point; contraction in the Hilbert-metric
    frame [section: R1 backbone] supplies hyperbolicity.
  Finite-dimensionality of the nontrivial part is the program's great simplification:
  a renormalization that is exactly trivial outside depths 0-4 and nonlinear only
  inside is a FINITE-DIMENSIONAL renormalization — the class that can actually
  be analyzed rigorously.


## 13. THE DISCONTINUITY SIZE LAW — measured structure (first quantitative section anatomy)

Validated extraction (slope-corrected one-sided linear limits, complex modulus,
reproduces independent earlier extraction to 3-4 digits) gives, for jumps at orbit
positions x1+k*rho mod 1, sizes s(k):

  sqrt(1/s(k)) linear in k to ~1% over k=0..60:
      s(k) ~ 1/(0.628 (k + 12.2))^2     effective inverse-square with shift

  - local log-log exponent drifts smoothly -0.91 (k~12) -> -1.7 (k~57) -> -2.0 (k~87),
    consistent with shifted-inverse-square at small/mid k (predicted local exponent
    -2k/(k+k0) matches measured through k~57); possible mild steepening beyond
    — exact asymptotics resolution-limited, needs exact arithmetic.
  - inverse-square is the EDGE OF SUMMABILITY: total jump variation converges as
    sum 1/k^2. Any slower decay (1/k) would make the section unbounded-variation.
    The invariant section sits exactly at the boundary of its regularity class —
    a structural fact the transfer theorem must explain.
  - the shift k0 ~ 12.2 events: discontinuities are born with finite size and decay
    with effective age — the sedimentation memory scale. Candidate renormalization
    invariant: under induction, ages rescale by return times (x2-3 per level) —
    if the law is renormalization-covariant, k0 must transform predictably.
  - discontinuity vectors are almost purely +imaginary (phase ~108 deg, consistent
    along the orbit) — the discontinuities are a coherent oriented object, not
    random jumps — structure the sedimentation theory must explain.
  - covariance test at trend level: hit-subfamily consistent with pure index
    subsampling within a few percent; fine-structure covariance (the ~1% residual)
    below current resolution. EXACT-ARITHMETIC measurement (rational staircases)
    is the required next instrument.

OPEN VALIDATION: K-independence of the law parameters (slope/shift) not yet tested —
queued as first measurement of next session (K=450 comparison run).

METHODOLOGY (durable): extraction = complex one-sided linear limits, windows 8 samples
offset 2 from edge, slope correction; validate against moduli not real parts
(real parts are small and sign-indefinite — pure-imaginary jump structure).


## 14. FIRST-ORDER LATTICE CONSTANTS — exact, orbit-independent — and the gauge insight

The deviation constants r01 (depth-0/1 dressing phase ratios) decompose exactly:
  r01(block, eps) = r01_firstorder(gap-word) + kappa(gap-word, orbit) eps^2 + ...

  - r01_firstorder is a MACHINE-EXACT ORBIT-INDEPENDENT constant of the gap word alone
    (orbit-position std ~1e-16, verified by dual-number exact linearized propagation —
    new instrument: exact first-order extraction in one shot, no eps extrapolation).
    eps-independence of deviations proved: they are FIRST-ORDER lattice objects,
    not interference. Interference enters only at eps^2 (the kappa coefficients).
  - values: 1/2/21 -> exactly 3;  12 -> 27/11;  22,121,122,212,221,... exact rationals
    with lattice-sum denominators (846/335, 284/109, 417/203, 3345/1421, 550/203...)
    — ugly denominators are genuine lattice sums of powers of 2 (position steps double
    angles exactly) and 1/3 (depth steps third exactly) — the rationals ARE the answer.
  - WHY orbit-independent: within any block, consecutive micro-step scales differ by
    exact factors 2 (position advance) and 1/3 (wraparound), so all angles share one
    orbit-scale factor x0 which cancels in the ratio. Exact algebra, now understood.

KEY GAUGE-THEORETIC REALIZATION (the crux resolution candidate):
  the first-order constants depend ONLY on the raw gap word, not on block alignment —
  composite "12+12" = pattern "1212" trivially. So renormalization covariance can NOT
  live in raw dressing ratios: they are GAUGE-VARIANT objects (fiber-coordinate
  dependent). The correct renormalization invariants are the gauge-invariant objects:
  (a) the plaquette-curvature field (already exactly geometric, 1/3 per depth), and
  (b) the INTERFERENCE coefficients kappa — the nonlinear/dynamical content.
  The fiber rescaling problem transforms: find the gauge in which the induced cocycle
  has the same algebraic form — the rescaling is a GAUGE CHOICE, and the mismatch of
  naive depth-shift comparisons was measuring gauge variance, not renormalization flow.


## 15. THE FLAT-R THEOREM (measured, machine-exact): first-order renormalization is exact

Normalized lattice coefficients R_k = phi_k 3^k/phi_0 are DEPTH-INDEPENDENT for every
block type measured (flat to machine precision): composition of any number of events
produces a dressed operator whose first-order phase structure is EXACTLY

      phi_k(block) = x(orbit scale) . R(gap word) . 3^{-k}

— identical in form to a single event, up to one scalar amplitude R. CONSEQUENCE:
  - the first-order cocycle is EXACTLY renormalizable: coarse-graining any block
    yields an effective single-event operator with rescaled amplitude. No depth
    rescaling is needed or possible — the depth geometric is rigid.
  - the fiber rescaling crux is RESOLVED IN PRINCIPLE at first order: the amplitude
    x.R IS the fiber scale; renormalized operators correspond exactly when amplitudes
    are normalized. The earlier 'naive rescaling fails' measurements were comparing
    ratios of gauge/scale-variant objects without normalizing amplitude.
  - R values are exact rationals: R(12) = 11/9, R(221) = 609/550 hmm — lattice sums
    of powers of 2 (position steps) and 1/3 (depth steps) weighted by binomial path
    multiplicities. The composition rule: phi_AB = c_A phi_A + c_B phi_B with exact
    rational coefficients (measured e.g. 44/27, 11/6 type values incl orbit-scale
    ratios) — the composition algebra is EXACT RATIONAL LINEAR ALGEBRA.
  - ALL nonlinear renormalization content is in the interference coefficients kappa
    (eps^2 order and higher) — confined to the boundary layer because interference
    decays 27^{-k} while first order decays 3^{-k}: relative nonlinear correction
    vanishes as 9^{-k} in depth. THE RENORMALIZATION FLOW = the transformation of
    the kappa coefficients under CF-guided composition. This is now the precise,
    sole object of the renormalization problem.


## 16. TRUNCATION CAVEAT on jump sizes + the integrated proof architecture

K-DEPENDENCE MEASURED (honest caveat): jump sizes at K=450 exceed K=600 by 10% (rank-1)
to 35% (rank-10) — either finite-K truncation convergence (deep tails contribute to
jump sizes) or partial long-time corruption of the K=450 run. The inverse-square law
FORM is robust but slope/shift parameters are NOT yet certified K-converged — needs
a proper convergence analysis (sizes vs K at fixed orbit index, exact-arithmetic
confirmation). Recorded honestly: size-law parameters are effective, not certified.

## 17. THE INTEGRATED PROOF ARCHITECTURE (post-literature, post-flat-R synthesis)

Three literature reviews + the first-order algebra breakthrough converge on a coherent
proof skeleton with four pillars:

PILLAR 1 — EXISTENCE of the invariant section (frequency-free):
  Birkhoff/Hilbert projective contraction of positive matrix cocycles. Along Ostrowski
  blocks the count operators become strictly positive -> per-block tau < 1 -> unique
  attracting projective direction = the invariant section. Hennion (1997) asymptotics,
  Mierczynski-Shen principal Floquet spaces as the infinite-dimensional abstract
  theorem. UNCONDITIONAL in the rotation arithmetic (unique ergodicity suffices) —
  no Diophantine/Brjuno hypothesis needed at this step. Already measured: exponential
  contraction per block at finite K with rate ~1/(K+a)^2.

PILLAR 2 — ALGEBRAIC CONTRACTION RATE (the t^-1 class result):
  Sarig (2002) operator renewal theorem is THE template: inducing set = boundary
  layer depths 0-4; renewal tail from the exact geometric deep structure. KEY
  ADVANTAGE: the tail computation is EXACT here (rigid ratio-3 bulk) rather than
  estimated — luxury the PDE/indifference literature never has. Gouezel sharpening
  available. Alternative: resolvent singularity order at the branch point (Avery-
  Scheel) — predict the singularity order that yields exponent exactly -1.

PILLAR 3 — RENORMALIZATION FIXED POINT (computer-assisted):
  Feasibility verdict HIGH (literature): Lanford/EKW framework, Figueras-Haro
  skew-product validation as closest precedent. CRUCIAL SIMPLIFICATION: nonlinearity
  confined to depths 0-4 + exactly linear rigid tail = 'the easiest version of the
  standard framework' — no function-ball composition arithmetic needed. NEW THIS
  SESSION: first-order structure is exactly self-similar (flat-R theorem) — the
  nonlinear core of the fixed point problem reduces to the finite-dimensional
  interference coefficients kappa. The verification object: fixed point of the
  renormalization map on (R-amplitude, kappa-vector) space.

PILLAR 4 — EXACT ALGEBRAIC INPUTS (no estimation needed):
  flat-R theorem; rational lattice constants; exact composition algebra (rational
  linear combinations); deviation/interference split exact at eps^2 order. The
  renormalization map itself is EXACTLY COMPUTABLE — not numerically approximated —
  which makes interval-arithmetic verification unusually clean.

OPEN STRUCTURAL TASKS (ordered):
  T1. kappa composition algebra: extract normalized interference coefficients,
      derive their transformation under composition — THE renormalization flow.
  T2. the K-convergence of jump sizes (exact-arithmetic honest analysis).
  T3. the invariant section in the new language: closed-form guess from inverse-
      square sedimentation + rotating phases, verified by substitution (Pillar-3
      style a posteriori verification).
  T4. transcription of the shadow theorem (unchanged, guaranteed-win parallel track).


## 18. THE ATOMIC REDUCTION — the mass cocycle is exact rational algebra

Series-arithmetic propagation (new instrument: exact eps-series to order 3, validated
against direct measurement; composition = EXACT matrix multiplication in the series
ring, residuals at 1e-17) yields the complete atomic structure:

  SINGLE-EVENT OPERATORS ARE EXACT SCALED COPIES of universal lattice operators:
      B(event at phase theta, gap g) = x(theta)^c . L_g^(c)  per series order c
  with x(theta) = 2^{-alpha(1-theta)} and normalized-copy ratios machine-exact
  (std ~1e-16). The scale ratios along the orbit are exact rationals of form 2^a/3^b
  (position steps double angles, wraparounds divide by 3 — measured e.g. 8/9 exactly).

  THE UNIVERSAL OPERATORS (normalized by x^c . (2pi/27)^c):
    gap-1: order-1 diagonal (3/2).3^{-k}; order-2 diagonal -(9/8).9^{-k};
           order-3 diagonal -(9/16).27^{-k} — exactly the exponential series of a
           single micro-step, as it must be.
    gap-2: order-1 = diagonal (9/4).3^{-k} + subdiagonal (5/4).3^{-k} — the mean-of-
           two-paths constant 9/4 = (3+... hmm — geometric structure exact;
           order-2, order-3 same band structure with exact rational geometric entries.

  CONSEQUENCES:
  1. the entire mass cocycle = products of exactly-known rational matrices in the
     Sturmian gap word, scaled by orbit factors with rational ratios. NO numerical
     approximation anywhere — the object is exact algebra end-to-end.
  2. composition is exact matrix multiplication in the series ring — the composition
     algebra of blocks is derivable, not measured.
  3. the renormalization flow on the boundary layer is a FINITE-DIMENSIONAL EXACT
     ALGEBRAIC MAP: the inputs are finitely many rational coefficients (the depth
     geometric structure means only a few bands matter at depths 0-4).
  4. computer-assisted verification is now almost trivial in principle: the objects
     are rational matrices, interval arithmetic on their products is elementary.

  OPEN by order of attack:
  T1. derive the composition rules for block invariants (R amplitude, interference
      anomalies at depth 0) from the universal operators — pure algebra now.
  T2. the scale-orbit coupling: x-values along the orbit form an exact 2^a/3^b
      lattice — the discontinuity positions of the invariant section are images of
      the wraparound positions — the sedimentation mechanism is now algebraically
      explicit. Derive the inverse-square law from this structure.
  T3. the invariant section as fixed point: guess-and-verify with exact algebra.


## 19. EXACT ALGEBRA STATE — end of the measurement epoch, precise open questions

VALIDATED INSTRUMENTS (all machine-exact):
  - series_prop.py: eps-series propagation to order 3, composition = exact matrix
    multiplication in the series ring (residuals 1e-17)
  - universal lattice operators: single events are x(theta)^c . L_g^(c) exact scaled
    copies; L coefficients rational geometric sequences
  - block operators: bands of exact 3^{-k} geometric sequences with rational
    coefficients; bandwidth grows with composition length; depth-0 row anomalous

MEASURED STRUCTURE NEEDING THEORY (the open algebraic questions, precisely):
  Q1. onset-depth law: first depth of exact geometricity grows with composition
      length L as roughly L/3 (measured onset 0,0,1,1,2,3,4,6,9,11 for
      L=1,2,3,4,6,8,12,16,24,32) — NOT logarithmic in the first-order object.
      Meaning: path statistics of returning to shallow depth. Derive the law.
  Q2. depth-0 ratio anomaly d(L) = 3 - dg0/dg1 grows then saturates-ish
      (1.35, 0.97, 1.52, 2.32, 2.40, 2.31, 2.56, 2.62 for L=3..32) — nonmonotone,
      orbit-position dependent through the gap word. This is the boundary-layer
      renormalization data in exact form — the object the renormalization flow acts on.
  Q3. extensive normalization: total dressing grows linearly in composition length —
      the correct projective/renormalized frame must divide out the extensive part.
      The depth-0 anomaly ratios ARE finite renormalized objects — candidates.
  Q4. the diagonal order-1 entries of long blocks plateau to a depth-independent
      constant past onset — the plateau value is the mean dressing rate — a Lyapunov-
      type exact constant of the cocycle. Its orbit/gap-word decomposition is exact
      rational arithmetic — ergodic average of lattice coefficients over the rotation.

THE SYNTHESIS (what the renormalization problem IS in final form):
  the cocycle = products of universal rational operators in the Sturmian word;
  every finite composition is exact rational algebra; the invariant section is the
  attracting object; the renormalization question is whether the CF-guided regrouping
  exhibits exact self-similar structure in the coefficient arrays — and the correct
  frame for measuring that is now understood to require (a) projective normalization
  removing extensive dressing, (b) comparison in the depth-0 anomaly coefficients,
  (c) the series-order decomposition separating first-order kinematics from the
  interference dynamics. The algebraic objects are all exactly computable — what
  remains is the theoretical synthesis of what the fixed object IS.


## 20. IMPULSE-RESPONSE MEASUREMENT — algebraic contraction in the boundary observable

Direct experiment: inject a localized mass defect into the converged cocycle, track
the z = M[0]/C[0] boundary-observable defect decay (linearity verified exactly —
response scales precisely with eps over two decades).

RESULTS (depth-0 injection):
  local log-log decay exponent drifts UPWARD with age:
    0.98(age2) 1.02(4) 1.22(6) 1.30(8) 1.39(12) 1.51(16) 1.56(24) 1.63(32)
    1.70(48) 1.75(64) then saturates/declines 1.73(96) 1.73(128) 1.65(180)
  depth-resolved injections: deeper defects reach the boundary after a propagation
  delay scaling with depth (mass becomes shallow as the depth coordinate advances);
  exponent smaller for deeper injection at fixed age — the shape of the defect matters.

INTERPRETATION:
  - algebraic contraction confirmed DIRECTLY in the boundary observable — no norms,
    no fitting windows: the z-defect itself decays polynomially. This is independent
    support for the R1 algebraic-contraction picture.
  - the upward exponent drift matches the discontinuity size law qualitatively: both
    drift from ~-1 toward ~-2 over the measured range — consistent with a shifted
    power-law family 1/(k+k0)^2 whose local exponent is -2k/(k+k0).
  - QUANTITATIVE correspondence not yet closed: impulse exponents run ahead of size-law
    exponents at matching ages, and the impulse exponent peaks ~1.75 rather than reaching
    2. Resolution requires the correct sedimentation defect SHAPE (the wraparound-created
    mass defect is a distributed profile, not a depth-0 spike) — derivable now from the
    exact series algebra: the defect is the difference of the mass transport across the
    factor-3 scale jump, an exactly computable object.
  - the sedimentation hypothesis itself is now a precise algebra problem: compute the
    wraparound defect shape from the universal operators, propagate it forward in the
    series ring, compare with the section discontinuity sizes.

NEXT CONCRETE STEP (T2 refinement): extract the physical wraparound defect — the mass-
profile difference across the master discontinuity measured directly in the K600 section
data — and compare its forward propagation with the discontinuity age-decay. This closes
the sedimentation loop without any shape assumptions.


## 21. SIZE-LAW MECHANISM — discontinuity decay is count-cocycle contraction

Loop-closure experiments on the sedimentation theory produced a decisive structural
clarification (all K=300, shallow-depth validated):

  1. THE COUNT PROFILES ARE THEMSELVES DISCONTINUOUS at the discontinuity positions —
     count jumps are LARGER than mass jumps (depth-1 age-1: count 0.16 vs mass 0.069).
     The mass discontinuity is approximately proportional to the count discontinuity,
     ratio ~0.4 roughly constant across depths and ages — mass is slaved to count.
  2. MASS-ONLY DEFECTS DO NOT DECAY forward in time — propagated mass defects
     saturate/persist (consecutive ratios ~1.02). The naive mass-sedimentation
     amplitude-decay picture is FALSIFIED. Mass conservation in the lattice transport
     means mass defects redistribute but do not contract.
  3. COUNT DEFECTS DECAY ALGEBRAICALLY — impulse response on the count side:
     local log-log exponent accelerates with age: 0.6(age4) 1.53(age8) 1.86(age16)
     2.25(age32) 2.25(age64) for a depth-1 spike — converging toward exponent ~2+
     asymptotically. Distributed defects show the same asymptotic exponent.
  4. The measured discontinuity decay at young ages (ratios ~0.67-0.75 per unit age,
     effective exponent ~0.5-0.9) matches the impulse response AT MATCHING AGES —
     the slow early transient, not the asymptotic regime.

THE REFRAMED THEORY:
  the discontinuity size law is the algebraic contraction law of the POSITIVE COUNT
  COCYCLE — a classical object: products of binomial lattice matrices (I+S)^g along
  the rotation orbit, EXACT RATIONAL ARITHMETIC, no angles involved. The discontinuity
  at sedimentation age k is the k-step-transported remnant of the master discontinuity,
  attenuated by algebraic contraction with exponent approaching ~2.
  Mass discontinuities slave proportionally; the z-sizes inherit the law through the
  depth-0 projection.

WHY ALGEBRAIC NOT EXPONENTIAL: the count matrices (I+S)^g are positive but the lattice
shear structure means projective contraction is only polynomially effective on
boundary-localized defects — deep mass keeps feeding the boundary. This is precisely
the setting for the Sarig/operator-renewal framework: inducing on the boundary layer,
the tail of the return distribution controls the algebraic rate. The exponent ~2
(and the finite shift k0 ~ 12.2) are now the target constants of a classical
ergodic-theoretic problem in exact rational arithmetic.

OPEN:
  T2a. measure the count-contraction exponent cleanly as a function of defect shape/
       depth — is the asymptotic exponent exactly 2 or larger (2.25?) — the precise
       constant determines the section's summability class margin.
  T2b. derive the exponent from the renewal theory: the return-time distribution of
       the lattice cocycle to the boundary layer — exact computation.
  T2c. explain the mass-slaving ratio ~0.4 from the twist dressing — the ratio of
       mass to count discontinuity content.


## 22. RENEWAL STRUCTURE MEASURED — the contraction is a lattice memory kernel

Parallel probes of the count-cocycle contraction (K=300, exact linear response):

  PROPAGATION DELAYS (mode B): mass at depth j reaches the boundary after a delay.
    first-response age ~ 1.3j (linear — the depth-frame advance), but PEAK-response
    age is superlinear: depth3->3, depth5->9, depth8->21, depth10->38, depth16->86.
    Doubling depth multiplies peak delay by 3-4x — transport is dispersive. This is
    the memory-kernel structure: the boundary at time t is fed by lattice mass over
    a widening depth window — the algebraic contraction mechanism in concrete form.

  DEPTH PROFILE (mode C): the invariant count profile decays FASTER than any fixed
    power at large depth (local log-log exponent reaches ~6 by depth 9-18 — lattice
    large-deviation tail, mass at depth k requires k anomalous increments) but SLOWER
    than geometric-2 at shallow depth. Not geometric — hence no exponential contraction,
    consistent with algebraic rates. The shallow structure (depths 1-8, decay exponent
    roughly 1.5-2 in the profile) is what the boundary memory samples.

  EXPONENT DRIFT (mode A): count-ratio defect local exponents keep drifting upward —
    2.25 at age 64, 2.45 at age 128, still rising slowly. The asymptotic exponent is
    NOT pinned at 2 — either it is larger than 2, or the pure-power-law frame is wrong
    (e.g. shifted-power or logarithmically corrected). The discontinuity size law shares
    this drift structure — consistent with both being the same renewal object.

SYNTHESIS — the contraction mechanism in one paragraph:
  count defects at the boundary decay algebraically because they are continuously
  refed by lattice mass migrating in from depth; the migration is dispersive
  (superlinear peak delays) and the depth distribution has a large-deviation tail.
  The balance of depth-profile decay against propagation-delay growth sets the
  boundary decay law. This is precisely the operator-renewal structure of Sarig's
  framework with the boundary layer as inducing set — and every piece is now
  quantitatively measured in exact arithmetic. The renewal-theory derivation of the
  exponent (T2b) now has all inputs measurable: the depth-time kernel, the invariant
  depth profile, and the boundary amplitude decay.


## 23. STANDING CAUTION — the spectral-averaging trap (external evidence)

The retraction of the collatz-conjecture-spectral-gap project (m4cd4r4, 2026) is a
decisive control experiment for ALL operator/spectral approaches to Collatz:

  they proved a genuine uniform spectral gap for the mod-2^k transfer operator
  (cert(k) <= 0.8536 uniformly), but the claimed cycle-elimination corollary is
  FALSE — the decisive control: the 3x-1 map has known nontrivial cycles yet its
  transfer operator passes the IDENTICAL certificate even more strongly
  (cert ~ 0.606). Averaging over 2^k lifts washes out deterministic orbit structure;
  cycles are invisible to the spectrum, exactly as the doubling map is mixing yet
  has dense periodic points.

CONSEQUENCE FOR THIS PROGRAM — a permanent proof requirement:
  no certificate computed from residue-class-averaged or mod-2^k operators can ever
  close the conjecture, because such certificates cannot distinguish 3x+1 from 3x-1
  and the conjecture is false for 3x-1. EVERY object in our proof chain must be
  orbit-resolved: the lattice weights track positions, not residue classes — this is
  precisely the structural feature of the lattice-cocycle machine that residue-averaged
  approaches lack, and it must be defended explicitly in every proof step. R4 (the
  transfer principle) in particular must use the lattice-resolved singularity
  structure, not any averaged spectral quantity. The shadow theorem's generating-
  function machinery is lattice-resolved by construction — this is a genuine
  methodological advantage, and its preservation through every reduction is a
  standing requirement.

  Related verification-culture note: the community now machine-checks Collatz claims
  within hours (Zulip examples). Machine-verified certificates are the expected
  presentation format — which is exactly the shadow theorem's native structure.


## 24. EXACT COUNT COCYCLE — two integer matrices in the Sturmian word, and the random-walk reduction

The count transport operator is position-independent — it depends only on the gap type.
Extracted exactly (integer arithmetic, K=24 probe):

  gap-1 matrix A1: input depth j -> outputs j-1, j with weights 1,1
      (superdiagonal+bidiagonal ones; Pascal row (1,1))
  gap-2 matrix A2: input depth j -> outputs j-1, j, j+1 with weights 1,2,1
      (tridiagonal binomial row (1,2,1))

  THE COUNT COCYCLE IS EXACTLY a product of two universal integer matrices A1, A2
  in the Sturmian gap word. No orbit/theta dependence at all — the angles live
  entirely in the mass dressing. This is the simplest possible statement of the
  count side, and the exact-arithmetic foundation for the whole contraction theory.

  DEPTH IS A RANDOM WALK in the gap word: gap-1 events step {-1,0} (drift -0.5/event),
  gap-2 events step {-1,0,+1} symmetric diffusive. Gap frequencies 0.415/0.585 give
  mean drift -0.21 lanes/event — consistent with measured propagation delays
  (depth 16 -> peak response ~86 events ~ 16/0.2).

  THE FRAMEWORK PROBLEM SHARPENED: a negative-drift random walk has EXPONENTIAL
  first-passage tails — so naive first-passage renewal predicts exponential decay,
  contradicting the measured algebraic law. The algebraic contraction must therefore
  come from a subtler mechanism. Candidates:
    (a) PROJECTIVE frame: the defect decay is not absorption but differential
        amplification — count multiplies (branching: column sums 2/3-4), the ratio
        frame normalizes by boundary growth — the decay law is a competition of
        amplification rates, not a killing process;
    (b) quasiperiodic drift fluctuations: gap-2-rich windows have nonnegative local
        drift — long excursions — a RWRE-type mechanism in a quasiperiodic environment;
    (c) boundary-layer bottleneck structure.
  This is now the sharpest theoretical question in the program: the decay law of
  projective defects in a two-matrix Sturmian cocycle. EVERYTHING is exact integer
  arithmetic — the question can be attacked with exact computation.

RENEWAL KERNEL validation results (data/renewal-kernel.npz):
  - shallow defects (depths 1-3) share a universal asymptotic decay shape
    (factorization deviation 6-15% over ages 64-128) — the renewal structure is real;
  - amplitude ratios A(j)/A(1) stabilize: 2.23 (j2), 4.21 (j3), 10.7 (j5) —
    approximately geometric in j?? — check: ratios 2.2, 4.2, 10.7 hmm ~ x^j with
    x~2 hmm — interesting — consistent with the invariant depth profile structure;
  - deep injections (8+) still dispersing at age 128 — their asymptotic regime
    starts later, consistent with propagation delays — NOT evidence against
    universality, but resolution requires longer horizons.


## 25. CONTRACTION MECHANISM DECISIVELY IDENTIFIED — quasiperiodicity is irrelevant

Definitive control experiments (depth-1 count defects, five parallel variants):

  variant        decay structure                          exponent drift
  allgap1        SUPEREXPONENTIAL — dead by age 64        exponents 10-18+
  allgap2        algebraic, converging toward ~1.9-2.0    1.54(16) 1.72(32) 1.88(128) 1.90(200)
  TRUE orbit     algebraic, exponent ~2.5-2.66+           2.1(16) 2.46(64) 2.48(128) 2.66(200)
  periodic-17    NEARLY IDENTICAL TO TRUE: amplitudes     2.08(16) 2.23(64) 2.36(128)
                 match within 10% at every age (6.3e-5 vs 5.8e-5 at 128)
  random-iid     algebraic but FASTER, exponent ~3.2      3.27(64) 3.10(128)

CONCLUSIONS:
  1. QUASIPERIODICITY IS IRRELEVANT to the contraction law — a periodic 17-block
     with the same gap frequencies reproduces the true decay almost exactly.
     The CF fine structure decorates but does not control the contraction rate.
     RWRE-type mechanisms are ruled out.
  2. THE MECHANISM IS THE DRIFT-DIFFUSION BALANCE: gap-1 drift alone gives
     superexponential contraction (deterministic transport to the boundary);
     gap-2 diffusion alone gives algebraic decay with exponent ~2 (classical
     recurrence algebra of the symmetric depth walk); the mixture interpolates —
     the true orbit's exponent (~2.5+, still drifting) reflects its specific
     drift/diffusion ratio. The exponent is TUNABLE by the mixture — a continuous
     deformation parameter, fatal for any necessity-of-quasiperiodicity argument
     but ideal for analysis.
  3. The contraction problem is now a CLASSICAL spectral problem: the projective
     decay of the infinite-lattice depth-transport operator. The linearized operator
     has exact structure: scaled shear minus rank-one feedback through the boundary
     normalization (verified numerically — matrix entries match theory exactly);
     truncated spectra show the doubled-eigenvalue/curve-filling signature of a
     continuous spectrum — algebraic decay is continuous-spectrum decay, and the
     exponent is determined by the spectral singularity at the radius edge.

THE DERIVATION PROBLEM IN FINAL FORM:
  analyze the spectral edge of the infinite-lattice linearized projective transport
  operator for the two-matrix mixture. Because periodic is equivalent to
  quasiperiodic here, FOURIER/Bloch analysis applies — the exponent becomes a
  spectral-edge computation in exact arithmetic. This is a solvable class of problem.
  Furthermore the whole analysis is independent of the rotation number — if the
  contraction theorem is proved in this form it covers ALL irrational rotation
  frequencies uniformly, a substantially stronger result than the Diophantine-
  dependent approaches could ever give.


## 26. THE EXPONENT SURFACE exponent(p) — measured target for the spectral theory

Parallel frequency scan (periodic blocks, exact gap-1 frequencies p, K=300):
  p=0.20 -> exponent ~1.8     p=0.25 -> ~2.0      p=1/3  -> ~2.2
  p=0.40 -> ~2.2 (=true orbit neighborhood, true measured ~2.5 drifting)
  p=0.50 -> ~3.4              p=0.60 -> ~6.5-7    p=2/3  -> ~10-12
  p=0.75 -> superexponential crossover (amplitudes hit machine floor)

STRUCTURE: the exponent increases smoothly with drift strength and diverges
toward the exponential-contraction crossover near p ~ 0.7. THE EXPONENT IS A
CONTINUOUSLY TUNABLE FUNCTION OF THE DRIFT/DIFFUSION BALANCE — confirming the
deformation-family structure. No arithmetic input: the contraction law is a
function of the mixture frequencies only.

THEORY TARGET: any correct spectral theory of the projective lattice transport
must reproduce this surface — in particular the pure-diffusion value ~2 at p=0
(NOT 1/2 or 3/2 — the projective feedback modifies the classical half-line
diffusion exponents) and the smooth divergence toward exponential crossover.
Continuum parameters: drift v=-p/2, variance p/4+(1-p)/2 per event.


## 27. DIFFUSION SCALING CONFIRMED — and why the boundary exponent exceeds the bulk exponent

Direct defect-packet tracking (pure gap-2, injected depth 6):
  - width grows ~ sqrt(t) — diffusive spreading confirmed (width/sqrt(t) ~ 0.5)
  - PEAK AMPLITUDE decays as t^{-1/2} — the exact classical diffusion scaling
    (measured 0.53 exponent over ages 9-121)
  - total defect mass slowly decays (ratio-frame feedback absorbs shallow mass)
  - center-of-mass migrates DEEPER (6.0 -> 13.6 over 121 events) because the
    shallow part of the packet is absorbed preferentially by the boundary feedback

THE EXPONENT RELATIONSHIP — mechanistic resolution:
  the bulk packet peak decays as t^{-1/2} (pure diffusion), but the boundary
  observable (depth-1 ratio) is fed only by the tail of the packet reaching back
  to the boundary — and the surviving packet migrates away as its shallow part is
  absorbed. The boundary flux therefore decays FASTER than the bulk peak —
  explaining why the measured boundary exponent (~2) exceeds the bulk diffusion
  exponent (1/2). The quantitative boundary law is the solution of the half-line
  drift-diffusion absorption problem — a classical boundary-value problem, now
  with every parameter measured (drift/diffusion constants, absorption structure,
  packet migration rate).


## 28. THE LINEARIZED OPERATOR VALIDATED EXACTLY — and the exact invariant profile

PURE-GAP2 EXACT INVARIANT: the ratio profile y[k]=k+1 (linear growth!) is the
exact invariant of pure-diffusion transport — verified analytically: recurrence
y[k+1]=(D-2)y[k]-y[k-1] with D=2+y[1]=4 self-consistent. Pure gap-2 is the
marginal (zero-drift) critical case; nonzero drift (true orbit) gives decaying
profiles.

LINEARIZED PROJECTIVE OPERATOR — EXACT: dy'[k]=(dy[k-1]+2dy[k]+dy[k+1])/4 -
((k+1)/4)dy[1], i.e. lattice diffusion minus rank-one nonlocal feedback
proportional to (k+1)dy[1]. VALIDATED against nonlinear two-trajectory response:
identical amplitudes/sign-flips at all ages up to the trivial eps-scaling factor.
The full nonlinear defect problem reduces to exact iteration of this operator.

CRUCIAL STRUCTURAL FACT: the depth-1 defect SIGN-FLIPS (positive at arrival,
negative after ~age 20-32) — the normalization feedback overshoots. Earlier
"exponents" tracked |amplitude|; the true object is signed.

ASYMPTOTIC EXPONENT (large-N exact iteration, injection depth 6):
  age64: 1.36  age128: 1.98  age256: 2.25  age512: 2.38  age700: 2.41
  — still creeping up, consistent with asymptotic 2.5 = 5/2 (half-integer,
  Bessel-type signature). The relative defect w=dy/y evolves as a discrete
  BESSEL-type diffusion (linearly growing invariant measure ~ radial diffusion
  in effective dimension 3) — a classical object with algebraic tail exponents.

NEGATIVE RESULT: simple self-similar scaling u=t^-alpha f(x/sqrt(t)) FAILS —
no collapse at any alpha (log-ratios 2.9-4.1). The nonlocal feedback destroys
Gaussian self-similarity; the spatial shape is fixed-profile-like at depth
(consistent with the renewal shape-factorization measured earlier), not a
spreading packet. The decay mechanism is the profile-proportional feedback
erosion, not outward diffusion.

CONSEQUENCE FOR THEORY: the exponent derivation requires the spectral analysis
of the nonlocal operator — continuum reduction gives
  du/dt = (1/4) u_xx - ((x+1)/4) u(1,t)
on the half-line — a scale-invariant nonlocal diffusion problem. This is the
precisely-stated analytical crux of R1/the size law.


## 29. CONTINUOUS SPECTRAL EDGE CONFIRMED — gap closes as exactly N^-2

Spectral analysis of the exact linearized operator at truncations N=50..800:
  1-|lambda_max| scales as N^-2 EXACTLY (ratio per N-doubling -> 4.00;
  N^2*gap -> 12.08 constant). Eigenvalues accumulate in degenerate conjugate
  pairs. This is the diffusive continuous-spectrum edge: modes with dispersion
  1-lambda(q) ~ q^2, confirming algebraic decay as continuous-edge decay.

THE EXPONENT ARITHMETIC: amplitude decay ~ integral rho(q) exp(-c q^2 t) dq.
Measured asymptotic exponent drifting toward ~2.4-2.5 (ages 512-700, exact
iteration) => spectral measure rho(q) ~ q^4 at the edge. INTERPRETATION: the
rank-one feedback cancels the low-order coupling of the boundary observable to
slow modes to order q^4 — this cancellation IS the accelerated algebraic decay.
Bulk diffusion (no feedback) has rho~const -> t^-1/2, matching the measured
bulk peak decay exactly. The boundary feedback deepens the edge exponent
1/2 -> 5/2.

CONJECTURED EXACT VALUE: exponent = 5/2 for pure diffusion (consistent with
true-orbit late-time measurements ~2.45-2.5 — the frequency dependence of the
exponent may be substantially a transient phenomenon, or p enters the spectral
measure — open question now sharply formulated).

NEXT ANALYTICAL STEP: eigenfunction expansion of the nonlocal operator /
resolvent analysis at the edge — compute rho(q) exactly. Alternatively the
continuum nonlocal diffusion du/dt=(1/4)u_xx-((x+1)/4)u(1,t) admits exact
treatment by Laplace transform in t — a classical solvable boundary problem.


## 30. EXTERNAL REVIEW VALIDATED — the 5/2 exponent is analytically derived (continuum)

External reviewer (ChatGPT) recognized the continuum problem as a RANK-ONE
NONLOCAL OUTPUT-FEEDBACK perturbation of the Dirichlet heat semigroup:
u_t = Au - (1/4)BCu with observation C u = u(1), control B c = (x+1)c.
Classical frameworks: admissible control/observation operators, Krein resolvent
formulas, Sherman-Morrison rank-one identities, scalar Volterra reduction.

THE LAPLACE-TRANSFORM DERIVATION — INDEPENDENTLY RE-DERIVED AND CONFIRMED:
with kappa = 2 sqrt(s), the resolvent of the half-line heat operator gives the
exact scalar identity
    B(s) = 4 kappa^2 F(s) / (kappa^2 + 2 - e^{-kappa})
where F(s) = int G_s(1,y) f(y) dy. Small-kappa expansions:
  denominator kappa^2+2-e^{-kappa} = e^{kappa} + O(kappa^4)  (exact through
  order kappa^3 — remarkable structure);
  B(s) = 16 F0 s - 32 (F0+F1t) s^{3/2} + O(s^2),
  F0 = int min(1,y) f(y) dy,  F1t = int y f(y) dy.
The analytic s-term contributes no algebraic tail; the nonanalytic s^{3/2}
inverts (Tauberian, Gamma(-3/2) = 4 sqrt(pi)/3) to
    u(1,t) ~ -(24/sqrt(pi)) [int (y + min(1,y)) f(y) dy] t^{-5/2}.
CONFIRMED: exact exponent 5/2, negative coefficient for positive initial data
(explains the observed sign flip!), coefficient proportional to (j+1) for
injection at integer depth j>=1 — i.e. proportional to the invariant profile
y[j] = j+1 at the injection point.

LATTICE VALIDATION (exact iteration, N=8000-9000, ages to 2000):
  - correction-to-scaling exponent beta=1 fits decisively (resid 0.009 vs
    0.04-0.1 for other candidates) — matches the continuum prediction that the
    next tail term is t^{-7/2} (relative correction t^{-1}).
  - local exponents at long ages: 2.44(400) 2.46(600) 2.47(900) — converging
    to 2.5 exactly at the rate the correction structure predicts.
  - coefficient ratios across shallow injection depths match (j+1) within
    0.5-3.5%, deviations growing slowly with depth (residual transient and/or
    small lattice corrections — the discrete generating function will decide).
  - Volterra form: b(t) = h(t) - (1/4) int K(t-tau) b(tau) dtau with exact
    kernel K(t) = 2 - erfc(1/sqrt(t)) = 1 + 2/sqrt(pi t) + O(t^{-3/2}).

CRITICAL CORRECTION TO OUR DOCUMENT: the Bessel dimension claim was wrong —
linear invariant density x^1 corresponds to Bessel dimension TWO, not three
(standard convention: density x^{delta-1}). Do not use Bessel-3 hitting
exponents.

REVIEWER-RECOMMENDED ASSIGNMENTS (now the critical path):
  A. finish the continuum theorem rigorously (function spaces, resolvent,
     inverse-Laplace contour, vanishing-coefficient initial data).
  B. EXACT DISCRETE COUNTERPART: discrete Green's function, exact discrete
     resolvent/generating function for the lattice operator, dominant
     singularity, exact lattice exponent and coefficient — bypasses the
     continuum approximation entirely. THIS IS THE KEY NEXT THEOREM.
  C. the projective framework for the true A1,A2 cocycle: Hilbert metric on
     weighted sequence spaces, Dobrushin coefficients for countable operators,
     subgeometric/polynomial ergodicity literature (Borichev-Tomilov
     resolvent-to-polynomial-decay philosophy).
STANDING WARNING (reviewer-endorsed): pure-gap2 results do not automatically
transfer to the Sturmian mixture — need exact theorem connecting the pure
feedback analysis to arbitrary A1,A2 products (noncommutativity of ordering).


## 31. DECISIVE COEFFICIENT VALIDATION — continuum theory quantitatively exact

The continuum prediction C(j) = -(24/sqrt(pi))(j+1) for unit injection at depth
j tested against exact lattice iteration (N=9000, T=2000, extrapolated with
the t^{-1} correction fit):
  depth 1: lattice/pred = 0.99995     depth 2: 0.99985
  depth 3: 0.99965                    depth 4: 0.99927
  depth 5: 0.99863                    depth 6: 0.99762
  depth 8: 0.99405
Sub-percent quantitative agreement across all depths. Coefficient ratios match
(j+1)/(k+1) to 0.01-0.5%. The continuum theory is not merely getting the
exponent — it reproduces the exact tail amplitude of the lattice system,
including its complete dependence on initial data.

THEORY STATUS (pure gap-2): the algebraic decay of count defects is EXPLAINED:
exponent 5/2, coefficient -(24/sqrt(pi)) int(y+min(1,y))f dy, sign negative
(the sign flip), correction order t^{-1}. The deviations growing slowly with
injection depth (0.005% -> 0.6%) are the target of the exact discrete
generating-function analysis (Assignment B) — they are either residual
transient or small lattice corrections, and the exact lattice resolvent will
decide which and pin the exact lattice coefficient.

THE CHAIN IS NOW: exact lattice operator (integer arithmetic) -> linearized
projective operator (validated exactly) -> continuum limit (quantitatively
validated to 0.1%) -> Laplace resolvent (verified algebraically twice
independently) -> exponent 5/2 + explicit coefficient. What remains for a
THEOREM: (a) rigorous inverse-Laplace/contour justification, (b) exact
discrete analog replacing the continuum approximation, (c) extension to the
A1/A2 mixture (drift) — then (d) the size-law/uniform-frequency consequences.


## 32. THE DISCRETE RESOLVENT THEOREM — first exact derived theorem of the contraction arc

Assignment B COMPLETE (see DISCRETE_RESOLVENT_THEOREM.md for the full deliverable):
the exact generating-function resolvent of the pure gap-2 linearized operator is
    B(z) = 16(1-z)/(1+sqrt(1-z))^4 sum_j r(z)^{j-1} f_j,
    r(z) = (1-sqrt(1-z))/(1+sqrt(1-z))
derived independently (half-line lattice Green's function by method of images +
Sherman-Morrison rank-one identity; the feedback denominator collapses EXACTLY:
1+(z/4)J(z) = (1+s)^2/(4s^2)). Machine-verified to 1e-16 at multiple z and
initial data.

THE EXACT ASYMPTOTIC THEOREM: for finitely supported f,
    (A^n f)_1 = -(24/sqrt pi) M1(f) n^{-5/2} + (20/sqrt pi) M2(f) n^{-7/2} + O(n^{-9/2})
    M1(f) = sum (j+1) f_j,   M2(f) = sum (j+1)(2j^2+4j+9) f_j
with cancellation structure: M1=0 => decay accelerates to n^{-7/2} exactly
(verified numerically). Even powers of s are analytic and never contribute —
the tail is carried entirely by odd half-integer powers of (1-z). The lattice
coefficient is IDENTICAL to the continuum coefficient — not approximately —
the continuum "approximation" was exact for this observable.

SIGNIFICANCE: the first object in the renormalization/contraction arc whose
asymptotics are fully derived rather than measured — exponent 5/2, explicit
amplitudes, sign structure, correction terms, exceptional initial data. The
technique (exact lattice Green's functions + rank-one resolvent collapse) is
the template for the mixture problem, which is the next theorem needed.


## 33. THE COUNT TRANSPORT IS COMMUTATIVE — exact shift-polynomial factorization

Extraction of the exact gap-1 recurrence completes the pair:
  gap-1: C'[k] = C[k] + C[k+1]    (all k >= 0)     => T1 = I + S
  gap-2: C'[k] = C[k-1]+2C[k]+C[k+1] (k>=1), C'[0]=2C[0]+C[1]
                                                  => T2 = (I+S)(I+S^{-1})
where S is the lattice shift (Sx)[k] = x[k+1]. THE TRANSPORTS ARE POLYNOMIALS IN
THE SHIFT — they commute with each other exactly. Machine-verified consequence:
a block of n1 gap-1 and n2 gap-2 events has bulk transport EXACTLY
    (I+S)^{n1+n2} (I+S^{-1})^{n2}
— binomial coefficient rows of order n1+n2 (verified: block row entries are
exactly the Pascal row 1,29,406,...,77558760,... for a 5+12 block; column sums
2^{n1+n2} exactly; bulk translation-invariance exact). ORDERING OF EVENTS DOES
NOT MATTER FOR THE BULK COUNT TRANSPORT — only the totals.

CONSEQUENCES:
1. Pure gap-1 has no attracting invariant profile: mass cascades boundary-ward,
   all ratios collapse (measured rho -> 0) — consistent with the measured
   superexponential contraction. The formal geometric invariants y[k]=rho^k
   exist for every rho but none is attracting.
2. The mixture problem splits into EXACT COMMUTATIVE BULK + finite-rank
   boundary correction (the depth-0 row differs per event type: weight 1 vs 2).
   Event ordering matters ONLY through boundary interaction timing — this is
   why the periodic control reproduced the true orbit: same totals per window,
   same bulk transport exactly.
3. The exact mixture theorem is now in reach of the same machinery: lattice
   Green's functions for the binomial-convolution bulk + finite-rank
   Sherman-Morrison boundary corrections. The characteristic equation is the
   block symbol (1+e^{i th})^{n1+n2}(1+e^{-i th})^{n2} — a Laurent polynomial —
   and the resolvent analysis is a exact-algebraic generalization of the pure
   gap-2 computation.
4. The drift/diffusion decomposition is exact algebra: log of the symbol —
   diffusion from the symmetric factor powers, drift from the imbalance n2 vs
   n1+n2 (mean drift -(n2)/(n1+n2) per event hmm — precisely: imbalance of the
   inverse-shift factors).


## 34. MIXTURE EIGENPROBLEM — exact formulation and critical structure

The invariant ratio profile of any periodic block (n1 gap-1, n2 gap-2) is the
principal positive eigenvector of the half-line convolution operator
    P = (I+S)^a (I+S^{-1})^b,   a = n1+n2, b = n2
with symbol phi(r) = (1+r)^a (1+r^{-1})^b — exact Laurent polynomial.

EXACT CRITICAL STRUCTURE (derived): the symbol minimum over positive r sits at
    r* = b/a   (= gap-2 frequency, exactly)
    Lambda* = phi(r*) = (1+b/a)^a (1+a/b)^b
the point where phi(r) = Lambda has a double positive root. Pure gap-2 control
confirmed: a=b=1 gives r*=1 marginal linear profile y[k]=k+1 exactly.

MEASURED (dynamic convergence, referee): the converged mixture profile is a
polynomial-enhanced geometric form y[k] ~ k^alpha r^k with alpha ~ 1 and the
ratio y[k+1]/y[k] descending slowly toward r* = b/a (at depth 40: 0.6528 vs
r* = 0.6471 and still approaching; finite fits trade alpha against r).
Truncated-matrix eigenvectors confirm internal consistency: measured decay
ratios match the roots of phi(r) = Lambda exactly (r2 = 0.68275 vs measured
0.6828 at N=160) — the eigenvector ALWAYS decays at a root of the symbol
equation. The truncation-criticality structure is delicate: finite-N Perron
eigenvalues oscillate around the symbol minimum with boundary-condition
sensitivity — the infinite-volume eigenproblem at criticality is the correct
framing, and its positive eigenvector acquires polynomial factors from the
double root (generalized eigenvector structure).

THEORY IDENTIFIED: this is the classical harmonic-function problem for lattice
convolution operators / random walks — large-deviation structure — the minimum
of the symbol is the critical eigenvalue and the eigenvector at criticality is
the generalized (polynomial-enhanced) harmonic function. The k^alpha
enhancement with alpha related to the root degeneracy.

STATUS: formulation exact and referee-validated; the critical eigenproblem's
fine structure (exact alpha, boundary combinations at shallow depth) is the
open derivation. This is the necessary input for the mixture linearization —
after which the defect resolvent analysis follows the pure-gap-2 template.


## 35. INVARIANT PROFILE STRUCTURE RESOLVED (dominant form)

Sharp test of the critical double-root prediction y[k] = (k+k0)(b/a)^k:
  - linear-enhancement fit: relative residual 0.0035
  - pure geometric fit: relative residual 0.46
  => the linearly-enhanced geometric form at exactly r* = b/a is confirmed as
  the DOMINANT structure (130x better fit). Small systematic sublinearity in
  the enhancement (second differences small negative, growing) indicates fine
  structure beyond the exact critical form — off-critical corrections or
  admixture of neighboring roots — open fine-structure question.

REGIME DISTINCTION (conceptually crucial): pure gap-2 has GROWING invariant
profile y[k]=k+1 (non-normalizable, mass dominated by depth — long lattice
memory); the mixture has DECAYING geometric profile (normalizable, mass
concentrated shallow — short memory). The pure case is the critical boundary
between the regimes. The defect-decay mechanisms are qualitatively different —
the exponent-surface structure is therefore a genuinely new analysis, not a
perturbation of the pure theory.


## 36. EXTERNAL REVIEW ROUND 2 — verification scorecard and the corrected architecture

CLAIMS VERIFIED TRUE (machine-exact):
  1. [T1,T2] = E00 — the transports commute in the bulk but NOT exactly on the
     half-line; commutator is exactly projection onto depth-0 coordinate.
     CORRECTS OUR §33 exact-commutativity claim: ordering matters precisely
     through this boundary projection — the clean bulk/boundary split.
  2. Critical exponential tilt: mean exactly 0, variance exactly ab/(a+b)
     (symbolic: 187/28 for the 6+11 block). The tilted bulk transport is a
     centered finite-range random walk — ladder-height renewal territory.
  3. Period-2 monodromy: M = bulk convolution + rank-ONE correction (even
     simpler than the claimed rank-2) — singular values 0.848 then <2e-16.
     The Woodbury finite-dimensional reduction is exact: the mixture defect
     problem is bulk resolvent + a scalar determinant.
  4. Citations real verbatim: Doney 1998 (J. London Math. Soc.) on killed
     random walks, Ignatiouk-Robert 2008 (J. Theoretical Probability) — the
     harmonic-function/ladder-height framework genuinely exists.
  5. Renewal-function hypothesis consistent: V(k) = y[k]/r*^k approaches
     slope-exactly-1 linearity with slowly-converging intercept — the measured
     sublinearity of the enhancement is exactly what renewal theory predicts
     (V(k) asymptotically linear, not exactly linear).

CLAIM REFUTED:
  6. Tilted increment symmetry — G(z) != G(1/z) decisively (ratios 0.48-1.77).
     The claimed reversibility-via-symmetry is FALSE as stated. The framework
     survives (centered finite-range walk does not need symmetric increments
     for ladder-height theory) but one simplification is dead.

THE ARCHITECTURE NOW (three-layer separation, all machine-verifiable):
  bulk: commutative shift-polynomial convolution — exact Laurent symbol
  boundary: finite-rank corrections (commutator E00, depth-0 rows)
  feedback: rank-one normalization — the projective decay lives here
THE EXPONENT QUESTION REFINED: the exponent is determined by the order of
vanishing of the Woodbury feedback determinant at the spectral edge — not by
bulk variance alone. This is a precise computable test replacing speculation
about the exponent surface.


## 37. EXTERNAL REVIEW ROUND 3 — four-pillar audit: scorecard and corrections

A detailed external audit of the four-pillar skeleton (P1 existence / P2 algebraic
rate / P3 renormalization / P4 exact algebra). Verdict up front: the critique is
valid and high-quality; it refutes NO machine-verified exact result, and most of
its objections land on gaps our own documents already flagged open (R1, R4).
Its genuinely new contributions sharpen three of them.

### Already known — independently rediscovered by the reviewer

  1. [T1,T2] = E00 boundary commutator — found in our own §36 (external review
     round 2); the reviewer's P4 flag is correct mathematics on a claim our docs
     already corrected. Bulk commutes; ordering matters only through the
     depth-0 projection.
  2. Algebraic (not exponential) contraction as the core difficulty — our R1
     already lists this as KEY DIFFICULTY; the measured gap-closing ~1/K^2 was
     already recorded.
  3. Sarig renewal theorem as TEMPLATE not plug-in — our docs already hedge
     identically.

### Genuinely new and accepted

  N1. P1 FINITE-PROPAGATION OBSTRUCTION [sharpens R1]. The count operators are
      banded (finite range per event block), hence cannot be strictly positive
      on the whole half-line: a perturbation deep in the tail cannot reach the
      boundary in finitely many steps. Literal Birkhoff finite-diameter
      contraction therefore FAILS — consistent with our own measurement that
      the per-block contraction rate ~1/(K+a)^2 -> 0 as K -> infinity (tau_K -> 1).
      CONSEQUENCE: P1's "unconditional existence via positivity" is dead as
      stated. The invariant section's existence must come from the
      pulled-front/operator-renewal mechanism (Pillar 2's machinery) or a
      weighted-cone/projective structure — NOT from uniform Birkhoff contraction.
      Literature check confirmed: Hennion is finite-dimensional/random; the
      Mierczynski-Shen theorems give MEASURABLE a.e. sections, not continuous
      uniformly-attracting ones; unique ergodicity alone supplies neither.

  N2. THREE-STAGE SECTION-TO-SINGULARITY [replaces our 'gap' framing of R4].
      The reviewer correctly observes BV regularity alone cannot determine the
      GF singularity (two BV sections can have different Fourier/spectral
      behavior). The precise architecture is now three stages:
        Stage A: invariant section with quantitative regularity class
        Stage B: reducibility — cocycle conjugate/approximately conjugate to a
                 tractable operator (NEW middle pillar, previously unarticulated)
        Stage C: skew-product resolvent expansion
                 B(z) = l (I - z A)^{-1} f  on the phase-augmented space
                 A f(theta) = L(theta-alpha) f(theta-alpha),
                 then coefficient extraction.
      Woodbury-type isolation of the finite-rank feedback on the augmented
      space is the concrete route named.

  N3. LOG-CORRECTION HYPOTHESIS [testable]. The measured discontinuity size law
      is inverse-square in age: sum_j |Delta_j| converges (BV) but the FIRST
      MOMENT sum_j j|Delta_j| ~ sum 1/j diverges logarithmically — the section
      sits at a first-moment boundary, not merely the BV boundary. Borderline
      regularity can produce (1-z)^gamma log(1-z) singular terms rather than
      pure powers. TEST QUEUED: refit decay data with log-corrected models.

  N4. 3x+1 vs 3x-1 ADVERSARIAL TEST [mandatory]. Algebraic contraction of the
      cocycle is a STATISTICAL object; Collatz descent is ORBIT-WISE. The
      reviewer is correct that this is the deepest issue: any certificate must
      distinguish the plus and minus maps, which have identical bulk transport
      but different affine corrections. The exact iterate inequality to
      eventually prove: 3^{a_k(n)} n + c_k(n) < 2^k n for suitable k, every n —
      where c_k is the actual parity-itinerary correction. TEST QUEUED: run
      the certificate machinery on the minus map and identify which component
      carries the orbit-resolved information.

  N5. STURMIAN/ORBIT DISTINCTION [precision fix needed in our framing].
      Three objects must not be conflated: (i) the critical Sturmian reference
      word, (ii) the quasiperiodic event sequence driving the cocycle model,
      (iii) the actual parity itinerary of an arbitrary integer orbit. Our
      rigorous version is the Terras structure: admissible parity vectors at
      layer n are constrained by odd positions alpha_{i+1} <= floor(i log2 3)
      (kappa(i) = floor(i alpha)) — a Beatty/Sturmian constraint on the
      ENSEMBLE of admissible words, not a claim that every orbit's itinerary
      is one fixed Sturmian word. Documents claiming 'the parity sequence is
      equivalent to the rotation orbit' should be read in this precise sense;
      the orbit-wise transfer is exactly open obligation R4.

### Pillar re-ranking (reviewer's, endorsed)

  P1 existence: WEAK — needs the algebraic mechanism, uniform Birkhoff dead.
  P2 algebraic rate: most promising — exact pure gap-2 resolvent already gives
      the template; needs genuine induced renewal structure + phase dependence.
  P3 renormalization: high risk — Figueras-Haro (skew-product invariant tori,
      validated Fourier/Newton-Kantorovich) is the closer precedent than
      Lanford/EKW for the SECTION; the finite-dimensional kappa reduction needs
      an exact closure theorem, not just measured self-similarity.
  P4 exact algebra: strongest — modulo the already-known E00 boundary term.

### Attack order adopted

  A1. Resolve P1 honestly: measure tau_K directly vs K (confirm ->1), then
      restate existence via the renewal/pulled-front route or weighted cone.
  A2. Derive the skew-product resolvent B(z) = l(I-zA)^{-1}f and isolate the
      rank-one feedback by Woodbury on the augmented space.
  A3. Adversarial 3x-1 run — identify the orbit-resolved certificate component.
  A4. Prove or bound the kappa-reduction remainder E(h,c).

Shadow-theorem transcription is UNAFFECTED: the shadow ensemble is the
rational-slope periodic case where none of these infinite-dimensional issues
arise.
