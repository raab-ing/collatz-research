# Exact Additive Form of Power-of-Three Memory

This document isolates the memory factor in the power-of-three inverse-residue
resonance.  It contains one exact theorem and one large-scale numerical
convergence phenomenon.  The numerical phenomenon is not yet a proof.

## 1. Exact correction-memory identity

Let a critical terminal-one word have length \(k\), full weight \(d+1\), and
parent weight \(d\).  Write its one-positions in increasing order as
\(\alpha_j\), where \(j=0,\ldots,d\).  Its correction is

\[
q=\sum_{j=0}^{d}3^{d-j}2^{\alpha_j}.
\]

Dividing by \(3^d\) gives

\[
\boxed{
\frac q{3^d}
=
\sum_{j=0}^{d}\frac{2^{\alpha_j}}{3^j}.
}
\]

If \(W_t\) denotes the number of ones strictly before position \(t\), then
\(W_{\alpha_j}=j\).  Therefore this can be written as the additive height
functional

\[
\boxed{
Y:=\frac q{3^d}
=
\sum_{t:\,b_t=1}\frac{2^t}{3^{W_t}}
=
\sum_{t:\,b_t=1}2^{-H_t},
}
\]

where

\[
H_t=\alpha W_t-t,\qquad \alpha=\log_2 3,
\]

is the coefficient height immediately before position \(t\).

Thus memory is not an anonymous exponential sum.  It is exactly the sum of
\(2^{-H_t}\) over upward (odd) steps of the coefficient-height walk.

## 2. Exact relation to the resonance memory

Let

\[
\epsilon_k=k-d\alpha>0
\]

be the strict upper-record error.  Then

\[
\boxed{
\frac q{2^k}
=
\frac{3^d}{2^k}\,\frac q{3^d}
=
2^{-\epsilon_k}Y.
}
\]

Consequently the \(r=3\) resonance phase has the exact form

\[
\boxed{
e^{2\pi i a x/2^k}
=
e^{2\pi iz/27}
e^{-2\pi i\,2^{-\epsilon_k}Y/27},
\qquad a=3^{d+1-3}.
}
\]

Since \(\epsilon_k\to0\) along strict upper-record layers, the finite-length
memory factor converges exactly to the natural additive variable \(Y\).  No
approximation or heuristic scaling is involved in this reduction.

## 3. Dynamic-programming validation

`cst_memory_additive_scan.py` computes the marginal distribution moments and
characteristic value

\[
\Phi_k=\mathbb E_k[e^{-2\pi iY/27}]
\]

by dynamic programming over coefficient-positive parent paths.  It validates
at length \(27\) against direct brute-force enumeration and simultaneously
reproduces the independently certified exact critical ratios \(F/C\) through
length \(2593\).

Artifact:

- `data/cst-additive-memory-scan.json`

Validation status: zero failures.

## 4. Numerical persistence of memory

The marginal memory characteristic on strict upper-record layers is:

\[
\begin{array}{c|c|c|c}
k & |\Phi_k| & \mathbb EY & \operatorname{Var}Y\ \hline
27 & 0.9361960983 & 6.8829829090 & 2.4251104070\
149 & 0.6427522877 & 11.2649348117 & 17.3381262988\
485 & 0.5110596257 & 12.9260302012 & 30.8885146989\
1539 & 0.4688236634 & 13.6234566657 & 38.8191238790\
2593 & 0.4611009994 & 13.7679835536 & 40.6841145567
\end{array}
\]

The decay slows dramatically.  Dense central-weight probes, which do not use
strict-record criticality and are included only as evidence, give values
oscillating around \(0.45\) at much larger lengths:

\[
\begin{array}{c|c}
k & |\Phi_k|\ \hline
2593 & 0.461101\
5593 & 0.456289\
10593 & 0.451786\
15593 & 0.450129\
19593 & 0.450841
\end{array}
\]

Thus the memory factor does **not** numerically wash out.  It appears to have
a tight limiting distribution with nonzero characteristic function at
frequency \(1/27\).  The slow growth of the first two moments does not refute
that: the limiting additive functional can be finite almost surely while
having heavy-tailed moments.

## 5. Marginal memory explains most attenuation

Using exact endpoint factors and the measured strict-layer resonance, the
ratio of actual attenuation to the marginal memory characteristic is close to
one:

\[
\begin{array}{c|c|c|c}
k & \text{actual attenuation} & |\Phi_k| & \text{ratio}\ \hline
27 & 0.914010204 & 0.936196098 & 0.9763\
149 & 0.620962607 & 0.642752288 & 0.9661\
485 & 0.487708087 & 0.511059626 & 0.9543
\end{array}
\]

Hence endpoint-memory correlation is real but appears to be a bounded
correction, not the main cancellation mechanism.  The dominant attenuation is
the additive memory distribution itself.

## 6. Joint endpoint-memory dynamic program

The resonance identity eliminates the need for large inverse-residue modular
arithmetic.  A finite automaton can track:

1. the last two backward gaps modulo \(18\), determining \(z\bmod27\);
2. the additive memory phase through increments \(2^{-H_t}\).

A Python prototype of this joint recurrence reproduces the independently
computed exact power-of-three resonance magnitudes through length \(401\),
including

\[
\begin{array}{c|c}
k & |G(3^{d-2})|/F\ \hline
27 & 0.304933171489058\
149 & 0.177031249289482\
401 & 0.139955636473026
\end{array}
\]

to floating-point precision.  This validates both the resonance identity and
the joint automaton.

## 7. Precise open theorem

The sharp unresolved statement is now:

\[
\boxed{
\text{Prove joint convergence of }(z\bmod27,Y)
\text{ on strict critical layers.}
}
\]

If the limiting joint characteristic at the resonance point is nonzero, then
the power-of-three arithmetic resonance channel persists with positive
asymptotic mass.  The endpoint marginal is already proved nonzero modulo the
lattice conditioned local limit theorem; the memory marginal is numerically
nonzero and apparently tight.  The remaining mathematical work is to prove
tightness/convergence of the additive height functional under the conditioned
meander bridge and to control its correlation with terminal gaps.

## 8. Large-layer joint resonance computation

The validated joint endpoint-memory recurrence has now been run with exact
finite-length memory scaling through the large strict layers.  The shift-three
population-normalized resonance is

\[
\begin{array}{c|c}
k & |G(3^{d-2})|/F\ \hline
485 & 0.135984167445529\
1539 & 0.123822777694098\
2593 & 0.121620021682825
\end{array}
\]

The decrease from \(1539\) to \(2593\) is small, and the value remains of order
\(10^{-1}\).  This is strong numerical evidence for a positive limiting
arithmetic resonance mass, though not yet a proof.

Reproducible implementation and artifact:

- `cst_joint_endpoint_memory_fast.cpp`
- `cst_joint_resonance_scan.py`
- `data/cst-joint-resonance-scan.json`

The artifact validates the joint recurrence against independent direct Fourier
values through length \(485\), with zero failures.

## 9. Exact terminal mixed-adic identity

A further exact decomposition connects the endpoint residue and memory tail.
Let \(p_3<p_2<p_1=k-1\) be the last three one-positions and define
\(g_1=p_1-p_2\), \(g_2=p_2-p_3\), \(s=g_1+g_2\).  For the exactly scaled memory
\(\mu=q/2^k\), the contributions of those last three ones are deterministic:

\[
\frac12,\qquad \frac12\,\frac3{2^{g_1}},\qquad
\frac12\,\frac9{2^{g_1+g_2}}.
\]

Their sum is the rational terminal tail

\[
\boxed{
U=\frac12\left(1+\frac3{2^{g_1}}+\frac9{2^{s}}\right)
=\frac{2^s+3\,2^{g_2}+9}{2^{s+1}}.
}
\]

Meanwhile the endpoint congruence multiplies to

\[
\boxed{
2^{s+1}z\equiv 2^s+3\,2^{g_2}+9\pmod{27}.
}
\]

Thus the endpoint residue is the modulo-\(27\) shadow of exactly the same
numerator whose real quotient is the memory tail.  Consequently there is an
integer \(m\) such that

\[
2^s+3\,2^{g_2}+9-2^{s+1}z=27m
\]

and therefore the exact real identity

\[
\boxed{
\frac{z-U}{27}=-\frac{m}{2^{s+1}}.
}
\]

If \(\mu_{\mathrm{pre}}\) denotes the scaled memory contribution of all ones
before the antepenultimate one, then the complete joint resonance phase is

\[
\boxed{
e^{2\pi i(z-\mu)/27}
=
e^{-2\pi i m/2^{s+1}}
e^{-2\pi i\mu_{\mathrm{pre}}/27}.
}
\]

So the terminal endpoint-memory correlation is exactly a dyadic carry phase.
This is a direct bridge between the power-of-three resonance mechanism and
the inverse-lift carry/rounding structure.

Validation:

- `cst_terminal_mixed_adic.py`
- `data/cst-terminal-mixed-adic.json`

The artifact checks the rational/dyadic identity for every ordered gap pair
with \(3\le s\le40\) and validates the terminal-memory decomposition by brute
force on strict critical words at lengths \(5\) and \(8\), with zero failures.

## 10. Exploratory edge-profile evidence and the remaining difficulty

A forward-backward enumeration of exact critical parent paths gives the mean
memory contribution at each position.  At length \(2593\), the total scaled
mean including the terminal contribution is \(13.7551\).  Contributions far
from both edges remain significant in aggregate: excluding the first and last
\(80\) positions leaves mean middle contribution \(3.8863\), while excluding
the first and last \(640\) leaves \(0.9008\).

Exact-path sampling using backward completion weights gives stable-looking
quantiles but a slowly growing mean:

\[
\begin{array}{c|c|c|c}
k & \text{median memory} & 95\%\text{ quantile} & \text{mean}\ \hline
485 & 11.84 & 23.32 & 12.91\
1539 & 12.17 & 25.45 & 13.61\
2593 & 12.27 & 25.90 & 13.76
\end{array}
\]

These are Monte Carlo quantiles from exact uniform path sampling, not exact
quantile certificates.  Nevertheless they indicate the correct qualitative
problem: memory is probably tight in distribution, but its mean is heavy-tailed
and slowly growing because rare macroscopic low-height returns contribute
substantially.  Consequently a simple finite-edge truncation argument is not
sufficient.  The proof must control low-height occupation/local-time
fluctuations across the entire positive bridge, not merely near its endpoints.

Exploratory implementation: `cst_memory_profile_probe.py`.

## 11. Extended joint resonance plateau evidence

The joint endpoint-memory recurrence has also been run through strict length
\(4701\) using the natural limiting additive variable \(Y\) rather than the
finite correction \(2^{-\epsilon_k}Y\).  The resulting magnitudes are

\[
0.121487796631352\ (2593),\qquad
0.120571626483758\ (3647),\qquad
0.120069833085777\ (4701).
\]

The finite-length correction is below \(0.09\%\) at these lengths and vanishes
asymptotically.  Successive drops are rapidly decreasing, strengthening the
numerical plateau hypothesis, but this remains computational evidence rather
than a convergence proof.

## 12. Stable complex correlation factor

Define the finite-length correlation ratio

\[
\mathcal C_k=
\frac{\mathbb E_k[e^{2\pi i(z-\mu)/27}]}
{\mathbb E_k[e^{2\pi iz/27}]\,\mathbb E_k[e^{-2\pi i\mu/27}]},
\]

using the exactly scaled finite memory \(\mu=q/2^k\).  Numerically,

\[
\begin{array}{c|c|c}
k & \mathcal C_k & |\mathcal C_k|\ \hline
485 & 0.9151580490-0.2668231056i & 0.953262201\
2593 & 0.9142781619-0.2670479003i & 0.952480519
\end{array}
\]

The factor is already nearly constant.  This suggests that endpoint-memory
dependence may be a convergent finite-terminal-edge effect, even though the
memory mean receives heavy-tailed contributions from the bridge interior.
Those interior contributions can affect the marginal memory law while being
asymptotically independent of the terminal gaps.  Thus the proof need not show
that memory is finitely supported at the edges; it must show decorrelation
between the interior additive functional and the terminal edge.

## 13. Dyadic terminal-carry exponential sums

The mixed-adic identity can be written without explicitly referencing the
endpoint residue.  Put \(D=2^{s+1}\) and let \(27^{-1}\) denote the inverse of
\(27\) modulo \(D\).  Since

\[
A=2^s+3\,2^{g_2}+9,\qquad A-2^{s+1}z=27m,
\]

the carry phase depends only on the residue \(A27^{-1}\pmod D\):

\[
e^{-2\pi i m/D}
=
e^{-2\pi i\,(A27^{-1}\bmod D)/D}.
\]

For fixed gap-sum \(s\), every ordered split \(s=g_1+g_2\) is equally likely.
Therefore the exact terminal-edge factor at fixed \(s\) is the finite dyadic
exponential sum

\[
\boxed{
\Psi(s)=
\frac1{s-1}
\sum_{g_2=1}^{s-1}
\exp\!\left(
-2\pi i\,
\frac{(2^s+3\,2^{g_2}+9)\,27^{-1}\bmod 2^{s+1}}
     {2^{s+1}}
\right).
}
\]

Thus the joint resonance problem reduces to the interaction of these explicit
dyadic terminal sums with the pre-terminal additive-memory characteristic.
This is currently the cleanest finite arithmetic formulation of the
non-cancellation problem.

## 14. Numerical structure of the dyadic terminal sums

Direct computation of \(\Psi(s)\) shows strong structure.  The first value is
large,

\[
|\Psi(3)|=0.923879533,
\]

while later magnitudes are smaller and display an almost periodic pattern in
\(s\bmod6\).  For example,

\[
\begin{array}{c|c|c}
s & |\Psi(s)| & \arg\Psi(s)/\pi\ \hline
3&0.923879533&-0.750000\
4&0.447348687&-0.239141\
5&0.086080358&-0.863808\
6&0.161125094&+0.445658\
7&0.032621800&+0.739802\
8&0.147370283&-0.173910\
9&0.229225198&-0.700644
\end{array}
\]

and the phase classes repeat increasingly accurately modulo \(6\) through at
least \(s=30\).  This suggests a proof strategy analogous to the endpoint
positivity argument: isolate the dominant small-\(s\) channels, use the proved
geometric decay of the gap-sum weights \(R(s)\), and control the tail
analytically.  The terminal sums are explicit finite objects, so this part does
not require inverse-residue arithmetic.

## 15. Exact ninth-root theorem for terminal dyadic sums

The terminal dyadic sums now have a proof-quality closed form:

\[
\Psi(s)=
-e^{-2\pi i(3^{-1}\bmod2^{s+1})/2^{s+1}}
\frac1{s-1}\sum_{m=2}^s
e^{-2\pi i(9^{-1}\bmod2^m)/2^m}.
\]

Moreover,

\[
\frac{9^{-1}\bmod2^m}{2^m}
=
\frac{\kappa_m}{9}+\frac1{9\cdot2^m},
\]

where \(\kappa_m\) has period six and runs through all units modulo \(9\).
Hence complete periods of the corresponding primitive ninth roots sum exactly
to zero, proving \(\Psi(s)=O(1/s)\) with computable constants.  This is now a
self-contained theorem, documented in `TERMINAL_DYADIC_SUMS.md` and validated
in `data/cst-terminal-dyadic-sums.json` with zero failures.

## 16. Conditional terminal-edge nonvanishing theorem

The terminal-edge factor

\[
B_\infty=\sum_{s\ge3}(s-1)R(s)\Psi(s)
\]

is now certified nonzero modulo the same lattice conditioned local limit
theorem used for endpoint-gap convergence.  Interval arithmetic gives

\[
|B_\infty|\ge 0.0892324171100883.
\]

This is not yet the full joint resonance theorem because the pre-terminal
memory factor is not included.  The full statement and scope are documented in
`TERMINAL_EDGE_POSITIVITY.md`; the machine certificate is
`data/cst-terminal-edge-certificate.json`.

## 17. Large-scale marginal memory-family evidence

The exact prefix factorization reduces the resonance problem to a family of
marginal memory characteristics \(\Phi_{k,s}\).  A validated numerical scan
through strict length \(15241\) shows rapidly summable fixed-\(s\) increments
and stable nonzero magnitudes; for example
\(|\Phi_{15241,3}|\approx0.451026\).  This is strong evidence for a limiting
one-parameter family but not a proof.  See `MEMORY_FAMILY_SCAN.md`.
