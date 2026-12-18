# Exact Prefix-Memory Factorization of Power-of-Three Resonance

This document gives an exact finite-length factorization of the critical
power-of-three resonance.  It removes endpoint-memory correlation as a
separate probabilistic assumption.

## 1. Terminal concatenation decomposition

Let \((k,d)\) be a strict upper-record layer.  Critical terminal-one words have
length \(k\) and weight \(d+1\).  Write the last three one-positions as

\[
p_3<p_2<p_1=k-1,
\qquad
g_1=p_1-p_2,\quad g_2=p_2-p_3,\quad s=g_1+g_2.
\]

Every such word decomposes uniquely as

\[
\boxed{
W=P\,1\,0^{g_2-1}\,1\,0^{g_1-1}\,1,
}
\]

where \(P\) is a coefficient-positive prefix of length

\[
L=k-1-s
\]

and weight

\[
w_0=d-2.
\]

The number of such prefixes is \(C^+_{k-1-s}(d-2)\), independently of how the
sum \(s\) is split into \(g_1,g_2\).  For fixed \(s\), all \(s-1\) ordered
splits are therefore equally likely.

## 2. Exact phase factorization

Write the exactly scaled memory as \(\mu=q/2^k\), and let \(\mu_{\rm pre}\) be
its contribution from positions inside \(P\).  The last three ones contribute
the deterministic rational terminal tail \(U\) of
`ADDITIVE_MEMORY.md`.  The mixed-adic theorem gives

\[
e^{2\pi i(z-\mu)/27}
=
e^{-2\pi i m/2^{s+1}}
e^{-2\pi i\mu_{\rm pre}/27}
\]

for the integer terminal carry \(m\).  Averaging over ordered splits gives the
terminal dyadic sum \(\Psi(s)\).  Consequently the population-normalized
resonance has the exact finite form

\[
\boxed{
\frac{G(3^{d-2})}{F_k}
=
\sum_{s\ge3}
(s-1)\frac{C^+_{k-1-s}(d-2)}{F_k}\,
\Psi(s)\,
\Phi_{k,s},
}
\]

where

\[
\boxed{
\Phi_{k,s}
=
\frac1{C^+_{k-1-s}(d-2)}
\sum_P
\exp\!\left(
-\frac{2\pi i}{27}\,
2^{-\epsilon_k}
\sum_{t<P\text{ one}}2^t3^{-W_t}
\right),
\qquad
\epsilon_k=k-d\alpha.
}
\]

Thus the joint resonance is exactly a gap-weighted sum of **marginal memory
characteristics of shorter positive prefixes** multiplied by explicit dyadic
terminal factors.

## 3. Why this is important

No asymptotic endpoint-memory independence hypothesis is used.  The
factorization is exact for every strict layer.  Therefore the full resonance
problem is reduced to:

1. the terminal dyadic sums \(\Psi(s)\), whose ninth-root structure is proved;
2. the gap ratios \(C^+_{k-1-s}(d-2)/F_k\), whose limiting form is controlled
   by the conditioned local limit theorem;
3. the one-parameter family of marginal additive-memory characteristics
   \(\Phi_{k,s}\).

The endpoint-memory correlation problem has been eliminated algebraically.

## 4. Validation

`cst_prefix_memory_factorization.py` computes the factorization independently
of the joint endpoint-memory automaton.  Through length \(485\):

- magnitudes agree with the independent direct Fourier scan;
- complex values agree with the phase-corrected joint automaton to about
  \(10^{-15}\);
- validation failures: zero.

Artifact:

- `data/cst-prefix-memory-factorization.json`

## 5. Asymptotic consequence

Let

\[
R(s)=\lim C^+_{k-1-s}(d-2)/F_k
\]

be the limiting per-ordered-pair gap ratio.  If the marginal memory
characteristics converge sufficiently uniformly to a family \(\Phi_\infty(s)\),
then

\[
\boxed{
\lim \frac{G(3^{d-2})}{F_k}
=
\sum_{s\ge3}(s-1)R(s)\Psi(s)\Phi_\infty(s).
}
\]

The endpoint height of the prefix is asymptotic to

\[
y_s=s+1-2\alpha,
\]

so in general \(\Phi_\infty(s)\) should be expected to depend on \(s\).  The
remaining analytic problem is therefore a one-parameter marginal memory
problem—not a joint endpoint-memory correlation problem.
