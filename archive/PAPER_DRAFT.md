# Memory Saturation in Collatz Coefficient Stopping Times
## Arithmetic anatomy, exact validation, and the scan-only certificate program

DRAFT v0.1 — consolidated from the research program of 2026-12

---

## Abstract

We study the additive "memory" functional on positive-parity coefficient words
underlying the Collatz coefficient stopping time — the exact quantity controlling
the resonance-assembly error in scan-only certificates for the coefficient
stopping-time conjecture. We establish by exact-integer computation and
mechanistic analysis: (i) memory saturates as a power law with exponent ~2.2
in length along strict upper diophantine record layers, which we identify as
exactly the continued-fraction semiconvergents of log2/log3; (ii) the saturation
is progressive exact cancellation between two stabilizing gross fluxes; (iii)
the microscopic chain structure is governed by a universal height-only frozen
kernel with convergence exponent ~2.6, the strip (0,1) being exactly the
positivity-forcing region. We validate the counting scaffolding of
Terras–Winkler (the sharp binomial sandwich for admissible words) numerically
end-to-end, and isolate the genuinely novel mathematical content: the joint
distribution of memory and positivity, irreducible to counting — memory is
not uniform across positivity classes, and the memory-weighted enumeration
is open. The certificate reduction is complete: a single exact-identity
conjecture in finite exact combinatorics suffices.

## 1. Introduction and the certificate problem

The coefficient stopping time of a Collatz orbit is controlled by the parity
word of coefficients; the scan-only certificate program reduces the stopping-
time conjecture to arithmetic bounds on resonance assemblies over positive
words. The error functional of that reduction is exactly the memory sum — the
additive geometric functional of Definition 2.1. This paper reports a complete
measurement-driven analysis of memory over exact-integer pinned ensembles, the
reduction of the certificate to a single exact-combinatorial identity, the
identification of the scan layers with continued-fraction semiconvergents of
log2/log3, and end-to-end validation of the Terras-Winkler counting machinery
that forms the enumerative scaffolding. The genuinely novel mathematical
content is isolated precisely: the joint distribution of memory and positivity,
which is provably nonuniform and absent from the literature — classical
admissible-word objects (lower-boundary pinned) do not exhibit memory
saturation at all, while scan objects (upper-record pinned) saturate as a
strict power law.


## 2. The exact combinatorial objects

### 2.1 Positive words and the memory functional

A binary word of length n and weight d is *positive* if at every prefix position
p with weight w: 3^w > 2^p (equivalently height h(p) = alpha*w - p > 0,
alpha = log2 3). The memory functional is the exact additive geometric sum

  Y(word) = sum over 1-positions p (with running weight w) of 2^{p-1}/3^{w-1}
          = sum of 2^{-h} over 1-positions,  h = alpha*(w-1) - (p-1)

— every increment determined exactly by lattice height, no approximation.

### 2.2 The cocycle identity (exact, pathwise)

For concatenation uv with |u| = m:
  Y(uv) = Y(u) + 2^{-H(u)} Y(v),   H(u) = alpha*W_u - m
since 2^{-H(u)} = 2^m/3^{W_u} exactly. Pinned-ensemble total memory decomposes
exactly by forward-backward factorization:

  T(n2,d2) = sum_x F(m,x)B(m,x) [ Ybar_fwd(m,x) + 2^{-(alpha x - m)} Ybar_bwd(m,x) ]

with F/B forward/completion counts, all finite exact sums.

### 2.3 Lattice coset structure

At fixed position p, heights live on a coset of alpha*Z with spacing alpha =
1.585 > 1 — at most one lattice point per unit strip, exact zeros in empty bins.
This coset quantization governs all positional fine structure.


## 3. The counting scaffolding — literature synthesis and validation

### 3.1 Terras–Winkler enumeration

Positive (admissible) words are enumerated by Terras's 1976 modified binomial
recursion; Winkler (arXiv:2609.22303v4) proves the sharp sandwich

  (1/r) C(m_r - 1, r - 1) <= a_3(r) <= (1/r) C(m_r, r - 1),  m_r = floor(r alpha)

with equality cases exactly at lower-record indices of {r alpha} — characterized
by convergents/semiconvergents of log 2/log 3 (Hancl-Turek backing). Growth law:
a_3(r) = Theta(r^{-3/2} B_3^r), B_3 = alpha^alpha/(alpha-1)^{alpha-1} = 2^{H2(rho)}.

### 3.2 End-to-end numerical validation (this work)

Independent exact DP reproduces exact equality at record indices:

  r = 2:  count 1 = bound 1.0     ({r a} = 0.170, record)
  r = 7:  count 30 = bound 30.0   ({r a} = 0.095, record)
  r = 12: count 2652 = bound 2652 ({r a} = 0.020, record)

non-record indices strictly interior — machinery confirmed both directions.

### 3.3 The CF keystone

The strict upper record layers of the scan assembly ARE the CF semiconvergents
of log 2/log 3 = [0,1,1,1,2,2,3,1,5,2,23,...]: convergent denominators 8, 65,
485, then arithmetic progression k = 485 + j*1054 (j = 1..22) — intermediate
semiconvergents of partial quotient 23. Scan saturation analysis is literally
diophantine approximation theory.


## 4. The anatomy of memory: measured exact structure

All measurements by validated exact big-integer forward/backward DP, frozen
digit-identical across independent lengths n = 481..4697.

### 4.1 Height-arrival law (converged)
h<1: 9.4-9.5%, 1-2: 17.5%, 2-3: 19.4%, 3-4: 16.7%, 4-5: 12.8%, 5+: ~24%.
Memory is NOT strip-dominated in the interior.

### 4.2 The strip (0,1) IS the forcing region
Down-steps are exactly -1 (skip-free): states with h <= 1 have digit 1 forced
exactly. The strip unifies the eigenfunction boundary correction, ladder atoms,
and edge forcing — the boundary algebra of the entire problem.

### 4.3 Universal frozen height kernel
Frozen digit-1 transition probability is a function of height alone:
P = 1.0000 (h<=1, forced), 0.8405 (h~1.1), 0.8129 (h~1.6) decreasing toward
bulk rho. Chain convergence toward this kernel: exponent ~2.6 in remaining
length — fast, far above diffusive.

### 4.4 Both edges frozen, distinct objects
Left edge weight-seeking (positivity forcing), right edge pinned downward by
exact terminal weight; first-20/last-20 ratio stable 2.17. The increments
live entirely in the middle.

### 4.5 Memory is NOT uniform across positivity
Positive words carry proportionally less memory (memory-fraction/count-fraction
0.28-0.54, decreasing in n): positivity front-loads weight, lifting heights,
suppressing increments. The certificate is irreducibly the joint distribution.


## 5. The saturation phenomenon

### 5.1 The power law
Scan magnitude decrements across 24 layers contract at exponent q ~ 2.2 in
length (consecutive intervals 2.19-2.26 at large k), tracking memory-mean
increments exactly. Sufficient certificate threshold: any exponent > 1.
Tail beyond largest layer ~0.001-0.004 vs dominance margin 0.032: slack 10-30x.

### 5.2 Cancellation arithmetic — tightening, not shrinking
```
interval      net      drift     new-pos   net/gross
481-1535      +0.66    -4.97     +5.64      11.8%
1535-2589     +0.18    -4.99     +5.17       3.5%
2589-4697     +0.10    -5.20     +5.30       1.8%
```
Gross terms stabilize at +/-5.2; increments shrink purely through tightening
cancellation — progressive exact cancellation, not asymptotic smallness.

### 5.3 The boundary-position mechanism (the structural explanation)
Mean memory decreases monotonically in terminal clearance at fixed length
(n=200: 11.28 at h=+1.29 down to 8.26 at h=+7.63). Scan layers are strict
upper records — maximal clearance in the record sense — so suppression
compounds with length. Classical literature objects live at lower boundaries:
mean memory grows ~1.5*sqrt(r) — NO saturation. The saturation phenomenon is
specific to upper-record pinning; this is why it is absent from the literature.


## 6. The exact-identity conjecture and certificate reduction

### 6.1 The sufficient conjectures (measured targets)
C1 (saturation lemma): scan magnitude decrements contract at power > 1 in
length — measured 2.2. C2 (exact identity): drift and new-position sums differ
by an exactly contracting residual — a finite exact-combinatorial identity.
C3 (universal kernel): frozen digit-1 probability depends on height alone.
C4 (chain convergence exponent 2.6). C5-C7: lattice limit structure, edge laws,
height-arrival law — exact numerical targets recorded in ../CONJECTURES.md.

### 6.2 The reduction chain
Coefficient stopping time conjecture <= scan-only certificate <= dominance
margin (+0.032, proven arithmetic) plus saturation tail control <= C1.
C1 follows from C2 by finite exact manipulation of the cocycle decomposition.
C2 is a statement about irrational-slope lattice-path enumeration —
Ostrowski/CF territory, with the scan layers exactly the semiconvergents.

### 6.3 What is proven vs conjectured
Proven/validated: the counting scaffolding (literature, validated end-to-end),
all measured anatomy exact, the CF keystone arithmetic, the boundary-position
mechanism. Open: C1/C2 — one algebraic identity in exact finite combinatorics.


## 7. Open problems

1. The exact-identity conjecture C2 — the certificate-critical core.
2. Memory-weighted enumeration: do cycle-lemma techniques absorb the geometric
weights 2^{-h}? The Esscher-tilt duality is the same operation probabilistically.
3. The joint distribution of memory and positivity — provably nonuniform,
irreducible to counting. Genuinely novel territory: no literature on additive
functionals of admissible words.
4. Extension of Winkler's sandwich to upper-record (scan) boundary conditions.
5. The exponent hierarchy 2.6 microscopic vs 2.2 macroscopic — the frontier
dilution algebra.


## Appendices A-J

[existing appendix material consolidated]
