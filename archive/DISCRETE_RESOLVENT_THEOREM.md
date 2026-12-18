# The Discrete Resolvent Theorem — exact algebraic decay law of the pure gap-2 lattice defect

Status: **derivation complete and machine-verified** (resolvent identity exact to 1e-16;
two-term asymptotic verified to 0.1% at n=2500 with vanishing residual; cancellation
theorem confirmed). This document is the full deliverable for Assignment B.

---

## 1. Theorem statement

Let A be the linear operator on sequences x = (x_k), k ≥ 1, with x₀ = 0 fixed:

```
(Ax)_k = (x_{k−1} + 2x_k + x_{k+1})/4 − ((k+1)/4)·x₁,    k ≥ 1
```

**THEOREM.** For finitely supported initial data f = (f_j), the boundary defect
satisfies the exact two-term asymptotic

```
(A^n f)₁ = −(24/√π)·M₁(f)·n^{−5/2} + (20/√π)·M₂(f)·n^{−7/2} + O(n^{−9/2})
```

with moment functionals

```
M₁(f) = Σ_{j≥1} (j+1) f_j
M₂(f) = Σ_{j≥1} (j+1)(2j²+4j+9) f_j
```

In particular:

- if M₁(f) ≠ 0, the decay is exactly Θ(n^{−5/2}) with explicit coefficient;
- if M₁(f) = 0 but M₂(f) ≠ 0 (possible only for sign-changing data),
  the decay is Θ(n^{−7/2}) — one full power faster;
- for positive nonzero data, M₁(f) > 0 and the eventual sign of the defect
  is NEGATIVE (the observed sign flip is a theorem, not a curiosity).

## 2. The exact resolvent identity

**THEOREM (resolvent).** The generating function B(z) = Σ_{n≥0} (Aⁿf)₁ zⁿ
is exactly

```
B(z) = 16(1−z)/(1+√(1−z))⁴ · Σ_{j≥1} r(z)^{j−1} f_j
```

where, with s = √(1−z),

```
r(z) = (1−s)/(1+s)
```

is the decaying root of the lattice-diffusion characteristic equation
r² − (4/z − 2)r + 1 = 0 (the identity r+r⁻¹ = 4/z − 2 is exact algebra).

Equivalently, term by term for a unit impulse at depth j:

```
B_{e_j}(z) = 16 s² (1−s)^{j−1} / (1+s)^{j+3}
```

— an exact algebraic function of s, hence of z.

## 3. Derivation

**Step 1 — half-line lattice Green's function.** The resolvent (I−zL)⁻¹ of the
free lattice diffusion (Lx)_k = (x_{k−1}+2x_k+x_{k+1})/4 on k ≥ 1 with Dirichlet
boundary x₀ = 0 is, by the method of images and the exact Wronskian identity
1 − (z/2)(1+r) = s (which follows from r+r⁻¹ = 4/z−2 and z = 1−s²):

```
G_D(k,m;z) = (1/s)(r^{|k−m|} − r^{k+m}),    k,m ≥ 1
```

Machine-verified: (I−zL)G_D(·,m) = e_m with max residual 1.1e-16 at z=0.7,
several depths, and the boundary condition G_D(0,m) = 0 exactly.

At the observation point k=1 the kernel factorizes exactly:

```
G_D(1,m) = (1/s) r^{m−1} (1−r²) = [4/(1+s)²] r^{m−1}
```

using 1−r = 2s/(1+s) and 1+r = 2/(1+s).

**Step 2 — rank-one resolvent identity (Sherman–Morrison).** Writing
A = L − (1/4)v e₁ᵀ with v_k = k+1, the second resolvent identity gives, with
F(z) = [(I−zL)⁻¹f]₁ and J(z) = [(I−zL)⁻¹v]₁:

```
B(z) = F(z) / (1 + (z/4) J(z))
```

**Step 3 — exact evaluation of the feedback sums.** Using the factorized kernel:

```
F(z) = [4/(1+s)²] Σ_m r^{m−1} f_m
J(z) = [4/(1+s)²] Σ_{m≥1} (m+1) r^{m−1} = [4/(1+s)²]·(2−r)/(1−r)² = (1+3s)/(s²(1+s))
```

The denominator then collapses exactly — this is the algebraic heart of the
theorem:

```
1 + (z/4)J(z) = 1 + (1−s)(1+3s)/(4s²) = (s²+2s+1)/(4s²) = (1+s)²/(4s²)
```

using z = 1−s² = (1−s)(1+s). Substituting yields the resolvent identity.

## 4. Singular expansion and coefficient extraction

Everything is a function of s = √(1−z); even powers of s are analytic in z at
z=1 and contribute nothing to the algebraic tail; odd powers are nonanalytic.
The exact expansions (symbolic algebra, coefficients polynomial in j):

```
B_{e_j} = 16 s² − 32(j+1) s³ + 32(j²+2j+2) s⁴ − (32/3)(j+1)(2j²+4j+9) s⁵ + O(s⁶)
```

The transfer theorem [zⁿ](1−z)^β ~ n^{−β−1}/Γ(−β) (Flajolet–Odlyzko) with
Γ(−3/2) = 4√π/3 and Γ(−5/2) = −8√π/15 gives:

```
s³ = (1−z)^{3/2}:   −32(j+1) · 3/(4√π)       = −(24/√π)(j+1)          × n^{−5/2}
s⁵ = (1−z)^{5/2}:   −(32/3)(...)·(−15/(8√π)) = +(20/√π)(j+1)(2j²+4j+9) × n^{−7/2}
```

Linearity extends this to finite support. Since the only singularity of B(z)
in |z| < 2 is the branch point z=1 (the apparent poles at s=−1 lie on the
wrong sheet; B is a convergent power series at z=0 and is absolutely bounded
on |z|=1 by the n^{−5/2} coefficient decay), the singularity analysis is the
complete asymptotic — no other singularity contributes at any order.

## 5. Hypotheses on initial data

- **Finitely supported f**: theorem holds as stated, no further hypotheses.
- The correct general class: initial data whose moment generating sum
  F(s) = Σ f_j r^{j−1} is analytic in s at s=0 through the required order —
  in practice exponential decay of f_j suffices. Polynomially decaying data
  inject their own singularities into F(s) and the asymptotics change —
  they must be analyzed case by case.
- The cancellation regime M₁(f)=0 requires sign-changing data and exact
  rational balance; it is measure-zero but exactly testable.

## 6. Machine verification record

All tests run against the current artifact (F:\.dev\math), python unittest
suite green at 338/338 throughout.

1. Root identity r=(1−s)/(1+s) vs quadratic root: diff ≤ 3.9e-16 at z ∈ {0.1,...,0.99}.
2. Green's function residual (I−zL)G−I: max 1.1e-16; boundary exact 0.
3. Kernel factorization G_D(1,m) = [4/(1+s)²]r^{m−1}: ratio exactly 1.0000000000.
4. Resolvent identity vs direct iteration: relative diff ≤ 5.2e-16 across z ∈
   {0.3,...,0.95}, five initial data including sign-changing {2:1, 5:−0.4}.
5. Two-term asymptotic vs exact iteration (N=9000, T=3000): ratio measured/
   predicted 1.002 at n=1000 decreasing to 1.0008 at n=2500 (residual consistent
   with the n^{−9/2} next term), across depths j=1,3,5.
6. Cancellation test f = e₁ − ½e₃ (M₁=0): n^{2.5}-scaled amplitude decays
   (−1.04 → −0.53 → −0.27, halving per doubling — the extra power of n),
   while n^{3.5}-scaled amplitude converges to the predicted M₂ coefficient
   (−536 at n=2000 vs predicted −541.6 and closing).
7. Control sign-changing data without the moment cancellation retains the
   n^{−5/2} law.

## 7. Relation to the continuum result

The continuum Laplace derivation gave coefficient −(24/√π)∫(y+min(1,y))f(y)dy.
For integer-depth impulses this is −(24/√π)(j+1) — IDENTICAL to the exact
lattice result. The sub-percent deviations in the earlier lattice/continuum
comparison were residual transients, not lattice corrections: **the lattice
and continuum coefficients agree exactly**. The continuum is not an
approximation here — the lattice operator's algebraic tail IS the continuum
tail, a nontrivial exactness phenomenon worth understanding (the lattice
corrections live entirely in the analytic even powers of s).

## 8. Remaining gaps

1. The transfer theorem application is standard but should be written out as a
   formal proof (Hankel contour / Flajolet–Odlyzko hypotheses — all satisfied
   for algebraic singularities).
2. Infinite-support initial data: sharp decay hypothesis open (exponential
   suffices; the exact threshold is a moment-existence question).
3. **The mixture problem is untouched**: gap-1 events introduce drift; the
   resolvent is no longer time-independent along the orbit. This is the next
   theorem needed — whether the exponent depends on p asymptotically or the
   measured frequency surface is transient.
4. The operator-norm/space justification (which sequence space A acts on) is
   implicit here — the generating function method is purely algebraic and does
   not need it, but the projective-dynamics interpretation does.
5. Extension of the exact asymptotic to observations at depths k > 1 (the full
   defect profile, not just the boundary) — the same machinery applies,
   kernels G_D(k,m) no longer factorize but are explicit.
