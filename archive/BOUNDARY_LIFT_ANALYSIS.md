# Mechanical-boundary inverse-lift analysis

This document isolates the exact arithmetic of the canonical aperiodic
coefficient-positive branch.  It is a proof-oriented audit: numerical values
are validation only.

## 1. Boundary word and exact state variables

Put

\[
\rho=\log_3 2=\frac{1}{\log_2 3},\qquad 3^\rho=2.
\]

The mechanical boundary word has cumulative weight

\[
w_t=\lceil \rho t\rceil .
\]

Because \(\rho\) is irrational, \(3^{w_t}>2^t\) for every \(t>0\).  Write
\(b_t=w_{t+1}-w_t\) for the bit appended at zero-based position \(t\), and let
\(q_t\) be the usual correction.  The least nonnegative inverse residue
\(x_t\) and endpoint \(v_t\) satisfy

\[
\boxed{3^{w_t}x_t+q_t=2^t v_t,\qquad 0\le x_t<2^t.}
\]

## 2. Exact inverse-lift carry recurrence

If \(c_t\) is the lift digit defined by

\[
x_{t+1}=x_t+c_t2^t,\qquad c_t\in\{0,1\},
\]

then

\[
\boxed{c_t=b_t\oplus(v_t\bmod2).}
\]

The endpoint recurrence is exact and integer-valued:

\[
b_t=0:\qquad
v_{t+1}=\frac{v_t+c_t3^{w_t}}2,
\]

\[
b_t=1:\qquad
v_{t+1}=\frac{3v_t+1+c_t3^{w_t+1}}2.
\]

After the bit update,

\[
q_{t+1}=3^{b_t}q_t+b_t2^t,\qquad w_{t+1}=w_t+b_t.
\]

These equations contain no approximation.  They are implemented in
`cst_boundary_carry.py` and validated against direct inverse-residue
computation through length \(512\), with zero failures in
`data/cst-boundary-carry.json`.

A positive integer inverse limit is exactly eventual vanishing of \(c_t\).
Indeed, if \(c_t=0\) for all large \(t\), then \(x_t\) stabilizes at one
positive integer; conversely a positive inverse integer has finite binary
expansion and therefore eventual zero lift digits.

## 3. Exact memory-summand rotation form

At a one position \(t\), its normalized-memory contribution is

\[
u_t=\frac{2^t}{3^{w_{t+1}}}.
\]

Define the post-bit slack

\[
\delta_t=w_{t+1}-\rho(t+1).
\]

Since \(2^{t+1}=3^{\rho(t+1)}\),

\[
\boxed{u_t=\frac12\,3^{-\delta_t}.}
\]

At one positions the fractional part \(\{\rho(t+1)\}\) lies in \([0,\rho)\),
with the initial position giving the endpoint case.  Hence

\[
1-\rho\le \delta_t<1.
\]

Because \(3^\rho=2\), this gives the exact sharp bounds

\[
\boxed{\frac16<u_t\le\frac13.}
\]

Consequently normalized memory grows linearly on the boundary branch:

\[
\frac{w_t}{6}<M_t\le\frac{w_t}{3},
\qquad M_t=\frac{q_t}{3^{w_t}}.
\]

The earlier hope that memory growth alone might force a contradiction is
therefore definitively dead: memory growth is not anomalous but structurally
linear.

## 4. Exact limiting memory constant

The post-bit fractional parts at one positions are the hitting times of an
irrational rotation in the interval \([0,\rho)\).  By equidistribution of
irrational rotation, their limiting distribution is uniform on that interval.
Therefore

\[
u_t=\frac16\,3^{\{\rho(t+1)\}}
\]

has Cesàro mean

\[
\frac1\rho\int_0^\rho \frac16\,3^y\,dy
=
\frac{3^\rho-1}{6\rho\log 3}
=
\boxed{\frac{1}{6\log 2}}.
\]

Thus, rigorously,

\[
\boxed{\lim_{t\to\infty}\frac{M_t}{w_t}=\frac1{6\log2}
      \approx0.2404491735.}
\]

Finite values agree: at length \(512\), \(M_t/w_t\approx0.2406049\).

## 5. Why magnitude growth cannot exclude a positive inverse integer

Suppose hypothetically that the inverse limit were a positive integer \(N\).
Eventually \(x_t=N\).  Write the pre-step coefficient slack

\[
\epsilon_t=w_t-\rho t,
\qquad A_t=\frac{3^{w_t}}{2^t}=3^{\epsilon_t}.
\]

Then

\[
v_t=A_t(N+M_t).
\]

Since \(A_t\in(1,3)\) and \(M_t\) is asymptotically linear, any such orbit is
forced to grow only linearly, up to bounded oscillation.  One might hope that
the additive Collatz correction is inconsistent with such slow growth.  It is
not; the memory constant is exactly the critical self-consistent rate.

To see the exact relation, at a one position \(t\),

\[
\delta_t=\epsilon_t+1-\rho.
\]

Using \(3^{1-\rho}=3/2\),

\[
\boxed{3^{-\epsilon_t}=3u_t.}
\]

Thus the reciprocal correction appearing in the forward logarithmic orbit is

\[
\frac1{3v_t}
\approx
\frac1{3\,3^{\epsilon_t}M_t}
=
\frac1{9u_tM_t}.
\]

The Cesàro mean of \(3u_t\) is \(3\mu\), where \(\mu=1/(6\log2)\).  When the
density \(\rho\) of one positions is included, the resulting logarithmic
growth exponent is exactly \(1\), matching the linear growth forced by affine
memory.  Hence the magnitude asymptotic is self-consistent rather than
contradictory.

This is an important negative result:

\[
\boxed{\text{Linear memory growth and critical additive feedback do not rule
out a positive boundary inverse integer.}}
\]

The remaining obstruction must come from fine arithmetic—parity/carry
structure, modular constraints, inverse renewal, or Diophantine
approximation—not from growth-rate magnitude.

## 6. Current precise missing lemma

The exact open statement is:

\[
\boxed{c_t\text{ cannot eventually vanish on the mechanical boundary branch}.}
\]

Equivalently, there is no \(T\) such that for all \(t\ge T\)

\[
v_t\bmod2=b_t.
\]

If such a \(T\) existed, the endpoint parity sequence would eventually equal
the explicit low-complexity mechanical word while the affine endpoint state
continued to satisfy the exact carry recurrence.  The problem is therefore a
parity-stabilization problem in a deterministic arithmetic carry system.

Finite audit through length \(512\) shows lift-digit density \(0.5362035\) and
longest zero run \(13\), but these are not asymptotic evidence in a proof.

**Update (see `CT_NONVANISHING_ANALYSIS.md`).**  The lemma is now reduced to a
single explicit 2-adic statement: with \(X=\sum c_t2^t\in\mathbb Z_2\) the
inverse limit,

\[
X=-\sum_{j\ge0}\frac{2^{\lfloor j\log_2 3\rfloor}}{3^{j+1}}
\quad\text{must not be a nonnegative integer.}
\]

Equivalently, no positive integer Collatz orbit has parity sequence equal to
the mechanical word \(b\).  Deep audit to length \(300\,000\): lift digits are
statistically coin-flip (density \(\to 1/2\), longest zero run \(19\));
2-adic rational reconstruction finds no low-height rational.

**Update 2 (see `CT_NONVANISHING_CLOSURE.md`).**  **CLOSED.**  The word \(b\)
is Sturmian of slope \(\beta=\log_3 2\) (factor complexity exactly \(L+1\),
verified), and Weaver's Research Station paper 84 Theorem 1 gives the uniform
bound \(|\Phi(s)-y|_2\ge2^{-14}y^{-2}\) for every Sturmian slope-\(\beta\)
word and every positive integer \(y\); every length-\(N\) prefix then forces
source \(\ge2^{N/2-7}\), so no positive integer realizes \(b\).  Hence
\(X\notin\mathbb Z_{\ge0}\) and \(c_t\) cannot eventually vanish — modulo
independent verification of Weaver's draft (its argument is elementary:
state-counting + Knight's published balanced-cycle exclusion + a finite
square argument).
