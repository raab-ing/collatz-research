# Marginal Memory-Family Scan

## 1. Object

Following `PREFIX_MEMORY_FACTORIZATION.md`, the exact resonance factorization
requires the marginal prefix memory characteristics

\[
\Phi_{k,s}=\mathbb E_{P\sim C^+_{k-1-s}(d-2)}
\left[e^{-2\pi iY(P)/27}\right]
\]

in the natural limiting scaling.  The endpoint height of these prefixes tends to

\[
y_s=s+1-2\alpha,
\]

so the limiting family is expected to depend on the fixed gap-sum parameter
\(s\).

## 2. Numerical scan

`cst_memory_family_scan.py` drives `cst_memory_family_scan.cpp` through the
strict layers ending at

\[
(k,d)=(15241,9616).
\]

The scan uses exact small-range positivity validation and independent
Python/C++ validation at lengths \(149\) and \(485\), but the large dynamic
program is floating-point numerical evidence, not an interval certificate.

Artifact:

- `data/cst-memory-family-scan.json`
- `data/cst-memory-family-scan.csv`

Validation failures: zero.

## 3. Fixed-\(s\) behavior

At length \(15241\), representative values are:

\[
\begin{array}{c|c|c}
s &amp; |\Phi_{k,s}| &amp; \arg\Phi_{k,s}/\pi\ \hline
3&amp;0.451025948&amp;-0.8434502\
4&amp;0.455116789&amp;-0.8181959\
5&amp;0.466202860&amp;-0.7772920\
6&amp;0.479626874&amp;-0.7393393\
10&amp;0.536376462&amp;-0.6378399\
15&amp;0.579394658&amp;-0.5887325\
20&amp;0.603244567&amp;-0.5678535\
30&amp;0.628433942&amp;-0.5492933
\end{array}
\]

The strict layers after \(485\) are arithmetic with increment
\((\Delta k,\Delta d)=(1054,665)\).  Successive fixed-\(s\) increments decay
faster than \(1/k\) and locally closer to a \(1/k^2\) scale, so the sequence is
numerically Cauchy along the strict layers.  A rough nonrigorous extrapolation
for the dominant channels gives

\[
|\Phi_{\infty,3}|\approx0.44916,\qquad
|\Phi_{\infty,4}|\approx0.45323.
\]

The phase drifts are also numerically summable.  This supports existence of a
limiting one-parameter family \(\Phi_\infty(s)\), but does not prove it.

## 4. Weighted-resonance consistency check

Using crude harmonic lower/upper endpoint weights and the extrapolated memory
family gives a weighted resonance magnitude approximately between

\[
0.110\quad\text{and}\quad0.181,
\]

consistent with the observed exact resonance plateau near \(0.12\).  This is a
consistency check only; it is not a proof estimate.

## 5. Newly identified mathematical analogue

The memory functional is a discrete exponential additive functional of a
conditioned positive walk.  A directly relevant continuous/probability
literature exists:

- Grégoire Véchambre, *Exponential functionals of spectrally one-sided Lévy
  processes conditioned to stay positive*, arXiv:1507.02949;
- Wenming Hong and Mingyang Sun, *Scaling limit of the local time of random
  walks conditioned to stay positive*, Journal of Applied Probability 61(3),
  2024.

Véchambre proves finiteness and strong moment control for
\(\int e^{-X^\uparrow(t)}dt\) under the infinite conditioned process.  That is
closely analogous to the edge portions of our memory functional.  The missing
theorem is the finite-bridge lattice version controlling rare low-height
excursions throughout the interior.

## 6. Remaining precise problem

Prove uniform tightness/convergence of

\[
\sum_{t:b_t=1}2^{-H_t}
\]

under coefficient-positive lattice bridges ending at bounded height
\(y_s\), together with nonvanishing of the weighted sum

\[
\sum_{s\ge3}(s-1)R(s)\Psi(s)\Phi_\infty(s).
\]

Because exact prefix factorization has removed endpoint-memory correlation,
this is now the essential remaining analytic obstruction for the power-of-three
resonance theorem.
