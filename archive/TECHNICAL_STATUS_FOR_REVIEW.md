# Technical Status Report: Machine-Verifiable Collatz Program
## Prepared for external review — suggestions requested

---

## 0. What this document is

This is a status briefing on an ongoing research program attacking the Collatz
conjecture through a lattice-path cocycle reformulation, with all computational
objects reduced to exact arithmetic. We are NOT claiming a proof. We have:
(a) one computationally complete but not-yet-transcribed theorem (the shadow
theorem), (b) a fully exact algebraic reduction of the core dynamical objects,
and (c) a precisely formulated spectral problem whose solution would yield the
contraction theorem at the heart of the main arc. We want suggestions on the
specific open problems in sections 5–7, especially the nonlocal diffusion
spectral problem (section 6), which we believe is a classical object someone
may recognize.

---

## 0.5 UPDATE — several section-6 questions are now RESOLVED (exact)

Since this briefing was drafted, the spectral program in sections 5–6 has
produced machine-verified exact results. Status of the section-6 questions:

- **(a) Decay exponent of u(1,t): RESOLVED — exactly 5/2**, with explicit
  two-term asymptotic and moment functionals. See
  `DISCRETE_RESOLVENT_THEOREM.md` (pure gap-2 case, fully derived).
- **(c) Exact lattice solution: RESOLVED** — closed-form resolvent via
  half-line lattice Green's function + rank-one Sherman–Morrison; the
  denominator collapses exactly. Same document.
- **(e) Frequency dependence: RESOLVED in structure** — the exponent is
  UNIVERSAL 5/2 across all tested compositions (pure gap-2, alternating,
  [T2,T2,T1], [T2,T1,T1]); frequency enters through the contraction RATE
  rate(f) = (1+f)^{1+f}/f^f and the amplitude, not the exponent. The
  apparent steep frequency surface in section 4 was transient/pre-asymptotic.
  See `FREQUENCY_FAMILY.md`.
- **(d) Bessel connection:** partially answered — the w = dy/y transform
  structure was used implicitly; the exact exponent now comes from the
  algebraic singularity analysis, not Bessel tails.

New exact objects since this briefing:

- Complete exact theory of the alternating gap-1/gap-2 mixture:
  invariant orbit, monodromy, resolvent, decay law with exact amplitude,
  exact moment theorem w(j) = -sqrt(3)[5j + 35/9 - (5/36)(-1/8)^j],
  exact rational cancellation q* = 304/2579 buying a full power (7/2).
  See `ALTERNATING_ORBIT_THEOREM.md`.
- Exact invariant orbits for period-3 compositions [T2,T2,T1] (coefficients
  in Q(rho), rho a cubic root) and [T2,T1,T1] (fully rational:
  y_i[k] = (1+B_i k)3^{-k}, B = (1,2,4/3)).
- Universal exponent lemma: for the family symbol phi(r) = (1+r)^{n1+2n2}/r^{n2},
  phi'(r*) = 0 at r* = f for EVERY composition — the critical point is always
  a double root, forcing the square-root spectral edge behind n^{-5/2}.
- Reusable exact-computation pipeline: stage_a/b/c.py + extract_exact.py +
  period3_exact.py — memory-light rational/algebraic arithmetic, no sympy.

Still open: the exact resolvent for general period-m compositions (kernel
degree grows; skip-free factorization needs per-case verification), the
moment-projection universality step, composition-order effects on exact
orbits, and the R3/R4 transfer to actual Collatz dynamics.

---

## 1. The reformulation: Collatz orbits as lattice paths

Instead of tracking the integer trajectory of n under the Collatz map, we track
the orbit as a path on a 2D lattice. The key coordinates:

- POSITION coordinate: tracks the value doublings/halvings. Each odd step
  (3n+1 then divide by 2^v) decomposes into micro-steps that double the angle
  (position steps) or divide by 3 (wraparound steps, depth-ward).
- DEPTH coordinate: the number of times the orbit has passed through the
  "wraparound" lattice direction — measuring how much the value has been
  compressed toward 1.
- The parity/gap sequence of the Collatz orbit is equivalent to the irrational
  rotation orbit of a phase; gap-1 vs gap-2 events are the two event types of
  the accelerated Collatz map. Measured gap frequencies: gap-1 fraction
  0.41504, gap-2 0.58496, mean depth drift −0.2075 lanes/event.

The orbit is thus a cocycle over irrational rotation: at each step, one of two
operators is applied depending on the rotation position (a Sturmian-type word).

### Two cocycles:

**COUNT cocycle** (exact, integer arithmetic): tracks how much mass (number of
lattice paths) sits at each depth. EXACT STRUCTURE:

- gap-1 event: input depth j feeds output depths j−1, j with weights 1, 1
  (matrix A1)
- gap-2 event: input depth j feeds output depths j−1, j, j+1 with binomial
  weights 1, 2, 1 (matrix A2)
- These are universal nonnegative integer matrices, completely
  orbit-independent. The count cocycle is literally a product of two integer
  matrices in a Sturmian word.

**MASS cocycle**: the count skeleton dressed with angular/positional weights.
Also exactly reduced: single events are scaled copies x(theta)^c · L_g^(c) of
universal rational matrices; composition is exact matrix multiplication in a
formal series ring (residuals 1e-17); the universal operators have exact
rational banded structure, e.g. gap-1 first-order operator diagonal
(3/2)·3^{−k}, gap-2 diagonal (9/4)·3^{−k} plus subdiagonal (5/4)·3^{−k}.
There is no numerical approximation anywhere in the objects.

---

## 2. The proof architecture (four pillars)

- **R1. CONTRACTION**: the cocycle contracts defects algebraically. Currently
  unified with the discontinuity size law (sections 4–6) — they are the SAME
  phenomenon.
- **R2. RENORMALIZATION FIXED POINT**: the cocycle structure at scale is a
  fixed point of a finite-dimensional algebraic map (kappa coefficients).
  Exact algebra ready; the fixed object is still undefined — the deep crux.
- **R3. SECTION EXISTENCE**: existence of an invariant section of the cocycle,
  via positive-cocycle methods (Birkhoff/Hennion-type arguments). Looks more
  classical than feared — the count side is a step cocycle.
- **R4. TRANSFER PRINCIPLE**: existence + contraction + discontinuity structure
  imply all orbits descend. LEAST developed. CRITICAL CONSTRAINT: must use
  orbit-resolved information, not spectral averaging — see the cautionary tale
  in section 8.

---

## 3. The shadow theorem — guaranteed partial result (computationally complete)

A weaker but rigorous theorem whose computational content is finished: a
machine-verifiable certificate covering an explicit infinite family of inputs
("shadow" orbits) with exact arithmetic. Status: computation complete,
338/338 tests green, needs only transcription of proof steps PP2a/PP2b/PP3
into formal prose/Lean. Bounded work with a guaranteed end.

---

## 4. The discontinuity size law and its unification with contraction

EMPIRICAL FACT (machine-measured, not yet proven): sizes of discontinuities in
the lattice section decay algebraically with the age of the discontinuity,
roughly as 1/(k+k0)^alpha with alpha drifting 2.2–2.5 and k0 ≈ 12.

KEY MECHANISM DISCOVERY (measured, not yet derived):

- Count profiles are themselves discontinuous; count jumps are LARGER than mass
  jumps; mass is slaved to count at ratio ~0.4 roughly constant across
  depths/ages.
- Count defects decay algebraically. THEREFORE the discontinuity size law IS
  the algebraic contraction law of the positive count cocycle. R1 and the size
  law unified into ONE problem: the projective defect decay law of products of
  A1, A2 in a Sturmian word.

CONTROL EXPERIMENTS (decisive, measured):

- Periodic-17 block with same gap frequencies reproduces true-orbit decay
  within ~10% at every age. QUASIPERIODICITY IS IRRELEVANT to the contraction
  mechanism — the continued-fraction structure decorates but does not create
  the contraction. This legitimizes Bloch/Fourier finite-block analysis and
  suggests a frequency-uniform theorem.
- The exponent is a continuously tunable function of the gap-frequency mixture:
  p(gap-1) = 0.20 → 1.8, 0.25 → 2.0, 1/3 → 2.2, 0.40 → 2.2, 0.50 → 3.4,
  0.60 → 6.5, 2/3 → 10+, 0.75 → superexponential crossover. Any theory must
  reproduce this surface. OPEN QUESTION: how much of the frequency dependence
  is transient vs asymptotic?

---

## 5. Exact reduction of the contraction problem (current frontier)

For pure gap-2 dynamics the analysis is fully explicit:

EXACT INVARIANT PROFILE: y[k] = k+1 (linear growth — the marginal zero-drift
critical case). Analytically verified: recurrence y[k+1] = (D−2)y[k] − y[k−1]
closes self-consistently with D = 2 + y[1] = 4.

EXACT LINEARIZED PROJECTIVE OPERATOR (ratio frame, defect dy):

```
dy'[k] = (dy[k−1] + 2 dy[k] + dy[k+1])/4 − ((k+1)/4) dy[1]
```

i.e. lattice diffusion MINUS a rank-one nonlocal feedback proportional to
(k+1)·dy[1]. The feedback is the projective normalization: positive defect flux
through depth 1 increases the normalizer and rescales all ratios down.

VALIDATED EXACTLY against nonlinear two-trajectory measurements: identical
amplitudes and sign flips at all ages. The nonlinear defect problem IS
iteration of this operator.

STRUCTURAL FACT: depth-1 defects SIGN-FLIP — positive at first arrival,
negative after ~age 20–32 as the feedback overshoots. All measured decay
exponents are of |amplitude|.

SPECTRAL STRUCTURE (numerically precise):

- spectral gap of the N-truncation closes as EXACTLY N^{−2} (ratio per doubling
  → 4.00; N²·gap → 12.08). Continuous diffusive edge: dispersion
  1−λ(q) ~ q².
- Asymptotic depth-1 decay exponent in exact large-N iteration drifts
  1.36 (age 64) → 1.98 (128) → 2.25 (256) → 2.38 (512) → 2.41 (700),
  consistent with convergence toward 5/2.
- Bulk defect peak amplitude decays as t^{−1/2} EXACTLY (classical diffusion).
- Width grows as sqrt(t) (diffusive spreading confirmed).
- Center of mass migrates DEEPER (shallow mass preferentially absorbed by the
  feedback).

SPECTRAL-MEASURE INTERPRETATION: decay ~ ∫ρ(q) e^{−c q² t} dq.
Exponent 5/2 implies ρ(q) ~ q⁴ at the edge — the rank-one feedback CANCELS
the coupling of the boundary observable to slow modes through order q³. This
cancellation is the mechanism of the accelerated decay: bulk diffusion gives
t^{−1/2}; the boundary feedback deepens it to t^{−5/2}.

NEGATIVE RESULT: simple self-similar scaling u = t^{−a} f(x/√t) FAILS —
no collapse at any exponent. The defect is not a spreading Gaussian packet; the
deep structure is profile-proportional feedback erosion.

---

## 6. THE SPECIFIC PROBLEM WE WANT HELP WITH

The continuum limit of the linearized operator is the nonlocal diffusion
problem on the half-line x ≥ 0:

```
∂u/∂t = (1/4) u_xx − ((x+1)/4) u(1,t)
u(0,t) = 0    (depth 0 pinned: ratio y[0] = 1 exactly, no defect)
```

with compactly supported initial data.

QUESTIONS:

(a) What is the exact algebraic decay exponent of u(1,t)? Numerics strongly
    suggest 5/2. Can this be proved by Laplace transform in t? The problem is
    scale-invariant and nonlocal — the nonlocal term depends linearly on x,
    which is unusual.
(b) What is the spectral measure density at the edge — is ρ(q) ~ q⁴ exact?
(c) The discrete version is a lattice analog — exact lattice diffusion with a
    rank-one sink whose strength is set by the boundary value. Does this exact
    lattice problem have a known exact solution (generating functions, lattice
    Green's functions, method of images generalized to nonlocal feedback)?
(d) The transformation w = dy/y (defect relative to the linearly growing
    invariant profile) gives a reversible diffusion with invariant measure
    growing linearly — the discrete analog of a Bessel process of effective
    dimension 3. Bessel-type hitting/return tail exponents are classical. Is
    the answer in the Bessel/Lamperti literature? Note the feedback makes it
    NOT a pure Bessel process.
(e) For the MIXTURE (true orbit: frequency p of gap-1, 1−p of gap-2), the same
    structure holds with drift. Does the asymptotic exponent depend on p, or is
    the measured frequency dependence a transient? The measured surface
    (section 4) must be explained.
(f) Is there literature on diffusion with nonlocal self-consistent feedback,
    or on the projective/ratio-frame action of positive lattice operators?
    Decay of projective defects is contraction in the Hilbert projective
    metric — classical (Birkhoff), but Birkhoff contraction is EXPONENTIAL for
    positive operators with finite projective diameter, while we measure
    ALGEBRAIC. Resolution: our lattice is infinite and the projective diameter
    of the image is infinite, so exponential Birkhoff contraction fails and
    algebraic rates emerge from the infinite-dimensional geometry. Is this
    exact setting — algebraic projective contraction of lattice operators with
    infinite diameter — in the literature?

---

## 7. Secondary open problems (suggestions welcome)

**R2 — THE RENORMALIZATION FIXED POINT**: the mass cocycle's interference
coefficients (kappa, eps²-order terms) transform under composition by a
finite-dimensional exact algebraic map. Objects are exact rational matrices.
What is the right framework for defining/finding the fixed object?
Computer-assisted-proof machinery (Lanford/EKW-type) applies and interval
arithmetic on rational matrix products is elementary — feasibility HIGH. But
the conceptual definition of the fixed point is missing.

**R3 — SECTION EXISTENCE**: positive cocycle over irrational rotation; need
existence/regularity of the invariant section. Birkhoff/Hennion route
identified. Frequency-independence of contraction (if true) would give uniform
results stronger than Diophantine-dependent approaches.

**R4 — TRANSFER**: how does algebraic contraction of the count cocycle plus the
discontinuity structure force all orbits to descend? This is where the actual
Collatz content lives. Must be orbit-resolved (see section 8).

---

## 8. A critical cautionary tale (shapes our requirements)

A 2024 GitHub project (m4cd4r4/collatz-conjecture-spectral-gap) proved a REAL
theorem — uniform spectral gap for the mod-2^k transfer operator — and claimed
it eliminates nontrivial cycles. They retracted: the 3x−1 map has known
nontrivial cycles, yet its transfer operator passes the IDENTICAL spectral
certificate even more strongly. Spectral averaging over 2^k lifts destroys
orbit-resolved information. NO purely spectral-averaged method can prove
Collatz — any correct proof must distinguish 3x+1 from 3x−1, hence must use
orbit-resolved structure. Our lattice weights track positions rather than
residue classes, which is precisely the needed refinement — but this raises
the bar for R4.

QUESTION FOR REVIEWER: are there other known Collatz-attack frameworks we
should compare against — especially any using lattice/path-counting cocycles,
projective metrics, or renormalization of the parity sequence? And are there
flaws you can identify in the architecture above?

---

## 9. Verification status

- Structural claims about the exact algebra are machine-verified to float
  exactness (residuals 1e-15 to 1e-17) and many are exact rational arithmetic.
- The count transport matrices are extracted in exact integer arithmetic.
- Decay exponents/spectral data are numerical measurements (float64), validated
  for linear response, but NOT certified — noise-floor issues at late times,
  truncation effects possible.
- 338/338 unit tests green throughout.
- Nothing in sections 4–6 is a theorem yet — it is precisely measured structure
  awaiting derivation.
