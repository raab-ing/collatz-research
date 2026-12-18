# Endpoint-Gap Limit Theorem on Strict Upper-Record Layers

This document proves the convergence of the terminal backward-gap distribution,
using the exact terminal-gap decomposition together with a published lattice
conditioned local limit theorem.  The harmonic-function values are not yet
explicit, but the existence and exact structural form of the fixed-sum limits
are rigorous consequences of that theorem.

## 1. Zero-drift lattice height walk

Let

\[
\alpha=\log_2 3,\qquad \rho=\frac1\alpha,\qquad q=1-\rho.
\]

For a binary parity word, define the coefficient height after \(t\) steps by

\[
S_t=\alpha W_t-t,
\]

where \(W_t\) is the number of ones among the first \(t\) bits.  Coefficient
positivity is exactly \(S_t\ge0\) for every positive \(t\); equality cannot
occur for \(t>0\) because \(2^t=3^w\) has no nonzero integer solutions.

Give the bits independent Bernoulli\((\rho)\) law.  The height increment is

\[
X=\begin{cases}
\alpha-1,&\text{with probability }\rho,\
-1,&\text{with probability }1-\rho.
\end{cases}
\]

Since \(\rho\alpha=1\),

\[
\mathbb E X=\rho(\alpha-1)-(1-\rho)=0.
\]

All moments are finite.  Moreover \(X\) is supported on the affine lattice
\(-1+\alpha\mathbb Z\), with minimal span \(\hbar=\alpha\).  After \(n\) steps
and exactly \(w\) ones,

\[
S_n=\alpha w-n\in -n+\alpha\mathbb Z.
\]

Thus the exact-weight coefficient-positive paths are precisely the fixed-height
positive meanders of a zero-drift lattice random walk.

## 2. External lattice fixed-endpoint theorem

Use the lattice conditioned local limit theorem of Grama and Xiao,
*Local limit theorems for conditioned random walks by the heat kernel
approximation* (arXiv:2509.14009), especially its fixed-endpoint consequence
for lattice walks: uniformly while the starting and endpoint heights remain
\(o(\sqrt n)\),

\[
\mathbb P(x+S_n=y,\tau_x>n-1)
\sim
\frac{2V(x)\check V(y)}{\sqrt{2\pi}\sigma^3n^{3/2}}
\]

up to the invariant lattice-span factor.  Here \(V\) and \(\check V\) are the
killed-walk harmonic functions for the walk and its reversed walk.  In the
present application \(x=0\), so all constants independent of \(y\) cancel in the
ratios below.  The affine span \(\alpha\) is harmless because the theorem is
stated for arbitrary \((\hbar,a)\)-lattice distributions.

For a positive integer \(m\) and weight \(w\), write

\[
P_m(y)=\mathbb P(\tau_0>m-1,S_m=y).
\]

## 3. Endpoint heights on shortened strict-record layers

Let \((k,d)\) run through strict upper-record layers and put

\[
\epsilon_k=k-d\alpha>0.
\]

Strict upper-record errors tend to zero along the continued-fraction record
subsequence.

The critical parent population \(F_k\) consists of positive words of length
\(n=k-1\) and weight \(d\).  Its endpoint height is

\[
y_{0,k}=\alpha d-(k-1)=1-\epsilon_k\longrightarrow1.
\]

For fixed \(s\ge3\), the shortened positive prefix counted in the terminal-gap
decomposition has length \(n-s=k-1-s\) and weight \(d-2\).  Its endpoint height
is

\[
y_{s,k}=\alpha(d-2)-(k-1-s)
=s+1-2\alpha-\epsilon_k
\longrightarrow y_s:=s+1-2\alpha.
\]

The minimum \(s=3\) already has positive limiting height \(3+1-2\alpha>0\).

## 4. Fixed-sum ratio limits

Under the Bernoulli\((\rho)\) measure, every word of length \(m\) and weight
\(w\) has probability \(\rho^w(1-\rho)^{m-w}\).  Therefore

\[
C^+_m(w)=\frac{P_m(\alpha w-m)}{\rho^w(1-\rho)^{m-w}}.
\]

Apply this to the numerator and denominator of

\[
R_k(s)=\frac{C^+_{k-1-s}(d-2)}{F_k}.
\]

The measure weights give

\[
R_k(s)
=
\rho^2(1-\rho)^{s-2}
\frac{P_{k-1-s}(y_{s,k})}{P_{k-1}(y_{0,k})}.
\]

The lattice conditioned local limit theorem, together with continuity and
uniformity in bounded endpoint heights, now gives the rigorous limit

\[
\boxed{
R(s):=\lim_{(k,d)}R_k(s)
=
\rho^2(1-\rho)^{s-2}
\frac{\check V(s+1-2\alpha)}{\check V(1)},
\qquad s\ge3.
}
\]

The normalization of \(\check V\) is irrelevant.  This is the exact structural
form of the terminal gap-sum asymptotic.

## 5. Uniform tail domination

It remains to control large \(s\) uniformly before summing over gap pairs.
Since positive words are a subset of all exact-weight words,

\[
C^+_{k-1-s}(d-2)\le \binom{k-1-s}{d-2}.
\]

On strict upper-record layers \(F_k=\binom{k}{d}/k\), so

\[
R_k(s)\le B_k(s)
:=k\frac{\binom{k-1-s}{d-2}}{\binom{k}{d}}.
\]

Binomial simplification gives

\[
\frac{B_k(s+1)}{B_k(s)}
=
\frac{k-d-s+1}{k-s-1}
<
\frac{k-d}{k}.
\]

Because \(d/k\to\rho\), there are constants \(r<1\) and \(K_0\) such that, for
all strict layers with \(k\ge K_0\) and all admissible \(s\),

\[
\frac{B_k(s+1)}{B_k(s)}\le r.
\]

For every fixed \(T\),

\[
B_k(T)\longrightarrow \rho^2(1-\rho)^{T-1}.
\]

Hence for \(k\ge K_0\) and \(s\ge T\),

\[
(s-1)R_k(s)\le (s-1)B_k(s)
\le (s-1)B_k(T)r^{s-T}.
\]

Choosing \(T\) large makes the right-hand tail uniformly small; the finitely
many smaller strict layers cause no difficulty.  Therefore the fixed-\(s\)
limits can be summed over \(s\).

## 6. Endpoint-gap convergence theorem

Recall that endpoint residues modulo \(27\) are

\[
z(g_1,g_2)\equiv
2^{-1}+3\,2^{-(g_1+1)}+9\,2^{-(g_1+g_2+1)}
\pmod{27}.
\]

By the exact terminal-gap decomposition,

\[
\Pr_k[z\equiv r]
=
\sum_{s\ge3}
R_k(s)\,
\#\{1\le g_1<s:z(g_1,s-g_1)\equiv r\pmod{27}\}.
\]

The fixed-\(s\) convergence of \(R_k(s)\) and the uniform geometric tail
bound imply

\[
\boxed{
\lim_{(k,d)}\Pr_k[z\equiv r]
=
\sum_{s\ge3}
R(s)\,
\#\{1\le g_1<s:z(g_1,s-g_1)\equiv r\pmod{27}\}.
}
\]

Thus the limiting endpoint-residue distribution modulo \(27\) exists along
strict upper-record layers.  The same proof applies modulo \(3^\ell\) after
replacing the modulus of the gap lattice by the corresponding multiplicative
order of \(2\).

## 7. Numerical confirmation

Exact large-layer computations already reflect convergence.  At \(k=2593\),

\[
R_{2593}(3)=0.134906206770,\quad
R_{2593}(4)=0.092293973544,\quad
R_{2593}(5)=0.049681740319.
\]

The endpoint proportions modulo \(27\) are stable to several digits from
\(k=485\) through \(k=2593\), and the endpoint first factor there is

\[
0.276627767264.
\]

These numerical values are evidence, not part of the proof.

## 8. Positivity status

The positivity problem raised here is now solved in
`ENDPOINT_RESONANCE_POSITIVITY.md`.  Explicit undershoot bounds for the
reversed harmonic function, combined with the six-periodic modulo-\(27\)
root-of-unity table, give the rigorous certified lower bound

\[
\left|\mathbb E\!\left[e^{2\pi iz/27}ight]ight|
\ge 0.09545164272079099>0.
\]

Thus the endpoint channel does not cancel.  The remaining power-of-three
resonance problem concerns the normalized memory factor and its correlation
with the endpoint gaps.
