# Positive Endpoint Resonance Modulo 27

This document proves that the limiting endpoint-residue distribution on strict
upper-record layers has a nonzero first Fourier coefficient modulo \(27\).  The
argument uses:

1. the exact terminal-gap decomposition;
2. the endpoint-gap convergence theorem in `ENDPOINT_GAP_LIMIT.md`, which is
   based on the lattice conditioned local limit theorem of Grama--Xiao;
3. explicit harmonic-function undershoot bounds; and
4. a finite modulo-\(27\) root-of-unity computation, certified by interval
   arithmetic.

The conclusion is therefore rigorous conditional on the cited lattice
conditioned local limit theorem.  It is not merely numerical evidence.

## 1. Notation

Let

\[
\alpha=\log_2 3,\qquad \rho=\frac1\alpha,\qquad q=1-\rho,\qquad
\beta=\alpha-1.
\]

For a critical terminal-one word, let \(g_1,g_2\) be the two backward gaps
between the last three one-positions and put \(s=g_1+g_2\).  The exact
terminal-gap decomposition gives limiting ordered-split masses

\[
R(s)=\lim_{(k,d)}
\frac{C^+_{k-1-s}(d-2)}{F_k},
\qquad s\ge3,
\]

along strict upper-record layers.  Since every ordered split of \(s\) has the
same mass,

\[
\sum_{s\ge3}(s-1)R(s)=1.
\]

As proved in `ENDPOINT_GAP_LIMIT.md`,

\[
R(s)=
\rho^2q^{s-2}
\frac{\check V(s+1-2\alpha)}{\check V(1)},
\]

where \(\check V\) is the positive harmonic function for the reversed
zero-drift height walk killed below zero.

## 2. Explicit harmonic undershoot bounds

The forward height increments are \(\beta=\alpha-1\) and \(-1\).  Hence the
reversed walk has increments \(+1\) and \(-\beta\).  Let \(\check\tau_y\) be the
first time the reversed walk started at \(y\ge0\) becomes negative.  The
standard harmonic function can be written as

\[
\check V(y)=\lim_{n\to\infty}
\mathbb E\!\left[y+\check S_n;\check\tau_y>n\right].
\]

Since \(\check S_n\) is a zero-mean martingale and \(\check\tau_y\) is almost
surely finite, optional stopping gives

\[
\check V(y)
=
y+\mathbb E\!\left[-\check S_{\check\tau_y}\right].
\]

The downward jump magnitude is bounded by \(\beta\), so the undershoot
satisfies

\[
0<-\check S_{\check\tau_y}\le\beta.
\]

Consequently

\[
\boxed{y\le\check V(y)\le y+\beta.}
\]

In particular, since \(1+\beta=\alpha\),

\[
\frac{\check V(y)}{\check V(1)}
\le y+\beta,
\qquad
\frac{\check V(y)}{\check V(1)}
\ge \frac{y}{\alpha}.
\]

For \(y_s=s+1-2\alpha\), note that

\[
y_s+\beta=s-\alpha.
\]

Thus, for every \(s\ge3\),

\[
\boxed{
\rho^2q^{s-2}\frac{s+1-2\alpha}{\alpha}
\le R(s)\le
\rho^2q^{s-2}(s-\alpha).
}
\]

These inequalities are crude but sufficient for non-cancellation.

## 3. Six-periodicity of the endpoint root sum

Put \(\zeta=e^{2\pi i/27}\).  The endpoint residue is

\[
z(g_1,s)\equiv
2^{-1}+3\,2^{-(g_1+1)}+9\,2^{-(s+1)}
\pmod{27}.
\]

Because \(2^{-1}\equiv14=2+3\cdot4\pmod{27}\), write \(z=2+3u\), where

\[
u\equiv4+2^{-(g_1+1)}+3\,2^{-(s+1)}
\pmod9.
\]

Define the unnormalized ordered-split vector

\[
A(s)=\sum_{g=1}^{s-1}\zeta^{z(g,s-g)}.
\]

As \(g\) runs through six consecutive integers, \(2^{-(g+1)}\) runs through all
units modulo \(9\).  The additive term \(4+3\,2^{-(s+1)}\) is congruent to
\(1\pmod3\).  Therefore the six resulting \(u\)-values form the two complete
cosets \(0,3,6\) and \(2,5,8\) modulo \(9\).  Each such coset has zero sum of
ninth roots of unity.  Hence every block of six consecutive values of \(g\)
contributes zero, so

\[
\boxed{A(s+6)=A(s).}
\]

A direct finite evaluation of the six residue classes gives the interval-certified
sign table

\[
\begin{array}{c|c}
s\bmod6 & \operatorname{Im}A(s)\ \hline
0 & >0\
1 & =0\
2 & <0\
3 & <0\
4 & <0\
5 & <0
\end{array}
\]

The exact representative values are recorded in
`data/cst-endpoint-positivity-certificate.json`.  In particular,

\[
-\operatorname{Im}A(3)
=
-\sin\frac{34\pi}{27}-\sin\frac{40\pi}{27}
=
\sin\frac{7\pi}{27}+\sin\frac{13\pi}{27}
\in
[1.7256817998443167,\,1.7256817998443168],
\]

and

\[
0<\operatorname{Im}A(6)<1.
\]

## 4. Positive channel upper bound

The only positive imaginary contribution comes from \(s\equiv0\pmod6\).  Using
the harmonic upper bound,

\[
R(s)\le\rho^2q^{s-2}(s-\alpha).
\]

Therefore, writing \(s=6+6j\),

\[
\begin{aligned}
U_+
&:=\sum_{j\ge0}R(6+6j)\
&\le
\rho^2q^4
\sum_{j\ge0}q^{6j}(6+6j-\alpha)\
&=
\rho^2q^4
\left(
\frac{6-\alpha}{1-q^6}
+
\frac{6q^6}{(1-q^6)^2}
\right).
\end{aligned}
\]

## 5. Negative channel lower bound

The negative imaginary channels occur for \(s\bmod6\in\{2,3,4,5\}\).  Keeping
only the first term \(s=3\) gives a lower bound, since the omitted negative
terms have the same sign:

\[
-\operatorname{Im}\mathbb E[\zeta^z]
\ge
-\operatorname{Im}A(3)\,R(3)
-
\sum_{j\ge0}R(6+6j).
\]

The harmonic lower bound gives

\[
R(3)\ge
L_3:=\rho^2q\,\frac{4-2\alpha}{\alpha}.
\]

Hence

\[
-\operatorname{Im}\mathbb E[\zeta^z]
\ge
-\operatorname{Im}A(3)\,L_3-U_+.
\]

## 6. Certified positive margin

Exact integer comparisons

\[
3^{50}>2^{79},
\qquad
2^{159}>3^{100}
\]

give the rigorous enclosure

\[
1.58=\frac{79}{50}<\alpha<\frac{159}{100}=1.59.
\]

Outward-rounded interval arithmetic then certifies

\[
L_3\in
[0.07488475030664093,\;0.07902471031894718],
\]

\[
U_+\in
[0.03185949942744790,\;0.03377560796926539],
\]

and therefore

\[
-\operatorname{Im}A(3)\,L_3-U_+
\in
[0.09545164272079099,\;0.10451200490792863].
\]

The lower endpoint is positive.  Thus

\[
\boxed{
-\operatorname{Im}\mathbb E[\zeta^z]
\ge
0.09545164272079099>0.
}
\]

Consequently the limiting endpoint first Fourier coefficient is nonzero and
indeed satisfies the explicit but conservative lower bound

\[
\boxed{
\left|\mathbb E\!\left[e^{2\pi iz/27}\right]\right|
\ge
0.09545164272079099>0.
}
\]

For comparison, the exact large-layer numerical value at \(k=2593\) is
approximately \(0.276627767264\); the rigorous bound is deliberately loose
because it keeps only the first negative channel and uses crude harmonic
bounds.

## 7. Conclusion

The endpoint-residue channel does **not** cancel modulo \(27\).  The limiting
terminal backward-gap distribution has a positive-size arithmetic Fourier
coefficient.  Therefore persistence or decay of the power-of-three critical
Fourier resonance is controlled primarily by the normalized memory factor

\[
e^{-2\pi iq/(27\,2^k)}
\]

and its correlation with the endpoint gaps.  The endpoint distribution is no
longer a possible source of exact cancellation.

Certificate files:

- `cst_endpoint_positivity_certificate.py`
- `data/cst-endpoint-positivity-certificate.json`

The certificate validates both the six-periodic root-of-unity sign table and
the positive interval-arithmetic margin.
