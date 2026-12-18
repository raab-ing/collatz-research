# Question for review: harmonic functions of half-line lattice convolution operators and the projective defect decay of a ratio-frame cocycle

## Background — the exact object

We study count transport on the half-line lattice of depths k = 0, 1, 2, ...
Two event types act on count vectors C = (C[k]):

- gap-1: C′[k] = C[k] + C[k+1] for all k ≥ 0 — exactly T₁ = I + S
- gap-2: C′[k] = C[k−1] + 2C[k] + C[k+1] (k ≥ 1), C′[0] = 2C[0] + C[1] —
  exactly T₂ = (I+S)(I+S⁻¹) with zero-extension at negative depth

where (Sx)[k] = x[k+1]. Both are polynomials in the shift, so they commute
exactly, and any block of n₁ gap-1 and n₂ gap-2 events has bulk transport

  P = (I+S)^a (I+S⁻¹)^b,   a = n₁+n₂, b = n₂

regardless of ordering — machine-verified exact integer arithmetic (row entries
are Pascal binomial coefficients).

The dynamical object is the ratio frame: after each event the profile is
renormalized by its depth-0 value, y[k] = C[k]/C[0]. The measured converged
invariant ratio profile is the principal positive eigenvector of P (power
iteration of the ratio map).

## What we have established

1. The geometric ansatz y[k] = r^k reduces the eigenvalue equation to the
   symbol φ(r) = (1+r)^a (1+r⁻¹)^b = Λ, a Laurent polynomial.
2. The symbol minimum over positive r sits at exactly r* = b/a — which is the
   gap-2 frequency of the mixture — with Λ* = (1+b/a)^a(1+a/b)^b. This is the
   critical point where φ(r) = Λ acquires a double positive root.
3. Control case verified exactly: pure gap-2 (a=b=1) gives r*=1 with the double
   root generating the linear generalized eigenvector y[k] = k+1 — matching the
   known exact invariant of that system.
4. Machine measurement of the converged mixture profile confirms the dominant
   structure y[k] ≈ (k+k₀)(b/a)^k: linear-enhancement fit residual 0.0035 vs
   0.46 for pure geometric. But there is small systematic sublinearity — the
   enhancement is not exactly linear — and truncated-matrix eigenvalues
   oscillate around the symbol minimum non-monotonically with boundary-condition
   sensitivity.

## Question 1 — the critical harmonic function

For the half-line convolution operator P = (I+S)^a(I+S⁻¹)^b on k ≥ 0 with the
accumulating boundary at depth 0:

(a) Is the exact infinite-volume principal positive eigenvector precisely the
    critical generalized harmonic function (k + k₀)(b/a)^k? Or does exactness
    fail — e.g. because the eigenvalue selected by the ratio dynamics is
    slightly off-critical, or because shallow-depth boundary terms admix other
    roots of the symbol equation?
(b) What determines k₀ exactly from the boundary conditions at depths 0..b−1?
(c) Is this a solved classical problem? We believe this is the harmonic-function
    / Martin-boundary theory of random walks or lattice convolution operators —
    possibly connected to large-deviation theory (the symbol minimum as critical
    eigenvalue), Karlin–McGregor-type representations, or the literature on
    positive harmonic functions of random walks on half-spaces (e.g. Ignatiouk,
    or Doob h-transform theory). Pointers to the exact theorem class would save
    months.

## Question 2 — the defect decay problem

The real target is not the invariant profile but the decay of defects. The
linearized ratio-frame defect operator linearized around the invariant profile
has, per event, the form

  dy′[k] = (T_g dy)[k]/D_g − (y′[k]/D_g)·dy[1]

— lattice convolution minus a rank-one nonlocal boundary feedback proportional
to the invariant profile. For pure gap-2 we proved the exact theorem: boundary
defects decay as exactly n^{−5/2} with explicit coefficients (exact resolvent
B(z) = 16(1−z)/(1+√(1−z))⁴ Σ r(z)^{j−1} f_j, singularity analysis at z=1,
everything machine-verified).

For the mixture, measurements give algebraic decay with exponents varying
continuously with the gap-frequency mixture: ~2.2 near the true parameters,
rising to 3+ for stronger drift.

(a) Does the Doob h-transform (conjugating the defect dynamics by the invariant
    geometric profile y[k] ~ (b/a)^k) turn the transport part into a classical
    reversible random walk with reversed drift? If so, what is the exact
    transformed operator?
(b) Is there a classical framework for the generating-function resolvent of the
    mixture defect dynamics — noting that the per-event linearized operators are
    time-dependent along the event sequence, but everything is built from
    commuting shift polynomials?
(c) Should the asymptotic decay exponent depend on the mixture frequencies, or
    is the measured variation a transient artifact? Physical intuition both ways
    welcome, but we most want the exact mathematical structure that decides it.

## Question 3 — literature check

Does this exact setting exist in the literature: projective/ratio-frame dynamics
of positive lattice convolution operators on the half-line, algebraic decay of
projective defects, infinite projective diameter? The closest we know:
Birkhoff–Bushell projective contraction (exponential when finite diameter —
inapplicable here), Dobrushin ergodicity coefficients (finite-dimensional),
Borichev–Tomilov polynomial semigroup decay (different spectral regime).

## Constraints on the answer

- Please distinguish clearly between what is classical theorem, what is
  derivation you are performing now, and what is conjecture.
- If the harmonic-function theory of Question 1 is classical, cite the exact
  theorem and its hypotheses — we will machine-verify applicability.
- The most valuable possible answer to Question 2 is a derivation of the exact
  resolvent or decay law for even the simplest nontrivial mixture (e.g. the
  periodic alternation of one gap-1 and one gap-2 event), or a proof that no
  time-independent exact resolvent exists and the problem must go through
  periodic-block operators.
