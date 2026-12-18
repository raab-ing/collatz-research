# STEP 3 — THE DEFORMED EXPANSION [rigorous draft — session 3 working text]

## Proposition 3.1 (the deformed singular expansion).

Let Z_omega(z) be the deformed pinned-count generating function of section 4.1,
with deformation parameter omega = exp(-2 pi i /27) per unit memory and memory
increment 2^{-H/12} per up-step at height H. Then in a neighborhood of the
dominant singularity z0 of the undeformed problem,

    Z_omega(z) = A0(omega) + A1(omega) (z0-z)^{1/2} + A2(omega) (z0-z) + ...

analytic in sqrt(z0-z), with A1(omega) nonzero, and z0 the SAME dominant
singularity as the undeformed problem: the deformation moves neither the
location nor the square-root nature of the dominant singularity, only the
coefficients.

## Proof structure

The proof has four steps. Step 3.1 constructs the height recurrence and its
companion formulation. Step 3.2 establishes the uniform exponential dichotomy
and the analyticity of the decaying solution manifold in z through z0. Step 3.3
isolates the unique nonanalytic ingredient — the internal branching of the
coalescing pair within the decaying bundle — as finite exact algebra. Step 3.4
performs the boundary matching and verifies nonvanishing of the leading
half-power coefficient by a finite computation.

### Step 3.1 — the height recurrence [construction, exact]

[Text: define g(H;z) the generating function of weighted positive paths ending
at height H; derive the recurrence z g(H+12) = g(H) - z a(H-7) g(H-7) - s(H)
with source s supported at low heights and a(H) = omega^{2^{-H/12}} the twist;
the companion formulation X(H+1) = M_H(z) X(H) + S(H) in C^19; the limiting
matrix M(z) whose characteristic polynomial is the kernel-reciprocal: its
eigenvalues are exactly lambda = 1/w for the kernel roots w. MACHINE-VERIFIED:
pp_companion_test.py matches eigenvalues to 4e-15.]

### Step 3.2 — uniform dichotomy through z0 [citation + bootstrap]

[Spectral separation data — the measured margins, machine-verified in section
PP1/PP2a/PP2b: growing modes 11, decaying 8, coalescing pair strictly inside
at modulus bounded in [0.93,0.99] on a neighborhood. Apply Barreira-Valls
analytic robustness to the tail recurrence beyond m0 chosen so the perturbation
is small; finite head exact. Conclude: the decaying solution manifold is an
analytic-in-z 8-dimensional vector bundle on a full neighborhood of z0,
uniformly controlled.]

### Step 3.3 — the branching is internal and finite [exact algebra]

[The only degeneracy: lambda_1(z), lambda_2(z) coalesce at z0 inside the disk.
Eigenlines branch as sqrt(z0-z) — finite-dimensional algebraic fact, exact
kernel algebra. Everything else analytic. Hence solution components in the
eigenbasis are algebraic functions of z with at worst sqrt branching;
coefficients exactly computable.]

### Step 3.4 — boundary matching and nonvanishing [finite computation]

[The pinned series is a finite linear combination of boundary values;
coefficients algebraic in the branching data; nonvanishing of the leading
half-power coefficient is a finite computation. Numerical/exact-count status:
confirmed — Phi_inf modulus 0.462.]

## REMAINING WRITE-OUT TASKS [tracked]:
  W1. DONE [session 3 late]: recurrence verified EXACTLY — machine check
      verify_height_recurrence.py: G_n(H) = a(H) G_{n-1}(H-7) + G_{n-1}(H+12)
      residual 0.0 over 185 checks. CRITICAL CORRECTION to draft convention:
      the twist applies at ARRIVAL height H of the up-step, not departure
      (convention-B residual 6.4e4 — decisively wrong). The companion
      formulation must use a(H) at arrival: M_H(z) entries with twist at
      the height INDEX of the recurrence row being updated. Also verified:
      at fixed length, reachable heights are exactly spaced 19 apart
      (H = 9+19k at n=23) — the mod-19 lattice structure; the height-9
      lane is the unique terminal lane at lengths 4+19t as required.
      Impact on doc section 4.2: twist factor attached to arrival state —
      the operator formulation already validated end-to-end (ratio 1.0)
      used this convention implicitly; now it is machine-checked directly.
  W2. DONE — quantitative input computed [session 3 late]: perturbation
      decays EXACTLY as 2^(-H/12) asymptotically (ratios 0.5000x measured);
      |a(H)-1| = 9.1e-4 at H=96, 3.6e-5 at H=192. Even crude worst-case
      contraction estimate using inverse-gap 1/0.0067 ~ 150 gives
      0.0009*150 = 0.135 < 1 at cutoff m0=96 — the tail contraction is
      quantitative, not merely structural. For the proof text: self-contained
      Neumann-series/fixed-point argument with these explicit constants is
      PREFERABLE to citing published smallness constants (which are never
      explicit); Barreira-Valls remains the citation for the analytic-in-z
      dependence of the construction.
  W3. METHOD SETTLED: the nonvanishing coefficient is NOT algebraic in
      the strict sense (the deformation involves 2^(-H/12) phases), so the
      correct frame is rigorous interval numerics with certified error
      bounds, not exact algebra. Ingredients all in hand: recurrence verified
      exactly (W1), tail contraction explicit (W2) — the coefficient is a
      finite linear combination of boundary values plus a certified-small
      tail, so certified error bounds are mechanical. Alternative structural
      argument documented in 4.3a: continuity in deformation strength +
      nonzero at zero deformation. Both routes recorded; execution is a
      bounded programming task.
  W4. NOTE — carries over with one adaptation: the periodicity structure
      (19 conjugate singularities z0*zeta_19^j) is a property of the lattice
      period, NOT of the twist. The deformed counts at lengths 4+19t receive
      contributions only from singularities with matching phase — the amplitude
      factor 19 already verified in the chain. The adaptation needed in text:
      confirm the twist a(H) respects the mod-19 height-lattice structure
      (verified in W1 — heights at fixed length spaced exactly 19 apart), so
      the singularity substitution analysis of Step 2 applies verbatim to each
      conjugate singularity. Citation-level from there.
