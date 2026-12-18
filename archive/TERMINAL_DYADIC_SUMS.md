# Exact Ninth-Root Structure of Terminal Dyadic Carry Sums

This document proves the exact finite arithmetic structure of the terminal
carry sums arising in the power-of-three resonance decomposition.  Unlike the
probabilistic memory convergence problem, everything in this note is
elementary and self-contained.

## 1. Definition

For backward gaps \(g_1,g_2\ge1\), put \(s=g_1+g_2\), \(D=2^{s+1}\), and

\[
A=2^s+3\,2^{g_2}+9.
\]

The terminal mixed-adic carry phase is

\[
\exp\!\left(-2\pi i\,(A27^{-1}\bmod D)/D\right).
\]

Since ordered splits of \(s\) are uniform, define

\[
\Psi(s)=\frac1{s-1}\sum_{g_2=1}^{s-1}
\exp\!\left(-2\pi i\,(A27^{-1}\bmod D)/D\right).
\]

## 2. Reduction to inverses of \(3\) and \(9\)

Because \(27^{-1}\pmod D\) is odd,

\[
2^s27^{-1}\equiv2^s\pmod D.
\]

Also,

\[
3\cdot2^{g_2}27^{-1}\equiv2^{g_2}9^{-1}\pmod D,
\qquad
9\cdot27^{-1}\equiv3^{-1}\pmod D.
\]

Writing \(m=s+1-g_2\), the factor \(2^{g_2}\) merely shifts the modulus, so

\[
\boxed{
\Psi(s)=
-e^{-2\pi i\,(3^{-1}\bmod 2^{s+1})/2^{s+1}}
\frac1{s-1}
\sum_{m=2}^{s}
e^{-2\pi i\,(9^{-1}\bmod2^m)/2^m}.
}
\]

Thus the terminal carry sums depend only on dyadic modular inverses of \(3\)
and \(9\), not on the inverse of \(27\) or on inverse Collatz residues.

## 3. Exact quotient form of the inverse of \(9\)

Since \(\operatorname{ord}_9(2)=6\), define

\[
\kappa_m\equiv-2^{-m}\pmod9,\qquad 1\le\kappa_m\le8.
\]

Then \(1+\kappa_m2^m\) is divisible by \(9\), and

\[
\boxed{
9^{-1}\bmod2^m=\frac{1+\kappa_m2^m}{9}.
}
\]

Therefore

\[
\boxed{
\frac{9^{-1}\bmod2^m}{2^m}
=
\frac{\kappa_m}{9}+\frac1{9\cdot2^m}.
}
\]

The period-six residue table is

\[
\begin{array}{c|cccccc}
m\bmod6&0&1&2&3&4&5\ \hline
\kappa_m&8&4&2&1&5&7
\end{array}
\]

so \(\kappa_m\) runs through all six units modulo \(9\).  Consequently the
corresponding primitive ninth roots cancel over every complete period:

\[
\boxed{
\sum_{j=0}^{5}e^{-2\pi i\kappa_{m+j}/9}=0.
}
\]

## 4. Inverse of \(3\)

Similarly,

\[
\frac{3^{-1}\bmod2^n}{2^n}
=
\frac{\lambda_n}{3}+\frac1{3\cdot2^n},
\qquad
\lambda_n=
\begin{cases}
2,&n\ \mathrm{even},\
1,&n\ \mathrm{odd}.
\end{cases}
\]

This explains the alternating outer phase of \(\Psi(s)\).

## 5. Cancellation consequence

Write

\[
\eta_m=e^{-2\pi i\kappa_m/9}.
\]

Then

\[
\sum_{m=2}^s e^{-2\pi i(9^{-1}\bmod2^m)/2^m}
=
\sum_{m=2}^s\eta_m e^{-2\pi i/(9\cdot2^m)}.
\]

Complete periods of \(\eta_m\) sum to zero, while the correction factors
\(e^{-2\pi i/(9\cdot2^m)}\) converge exponentially to \(1\).  Hence the inner
sums remain bounded as \(s\to\infty\), with limiting values depending only on
\(s\bmod6\).  In particular,

\[
\boxed{
\Psi(s)=O(1/s)
}
\]

with explicitly computable constants.  This is the arithmetic reason that
large terminal gaps are strongly phase-cancelling: the exponent is dominated
by a complete set of primitive ninth roots.

## 6. Validation

`cst_terminal_dyadic_sums.py` verifies:

- the inverse quotient identities exactly through modulus length \(80\);
- the original and closed forms of \(\Psi(s)\) through \(s=60\);
- the zero sum of a complete ninth-root period.

Artifact `data/cst-terminal-dyadic-sums.json` has zero failures.

## 7. Role in the proof program

This theorem does not by itself prove joint resonance nonvanishing.  The
terminal-edge factor is

\[
\sum_{s\ge3}(s-1)R(s)\Psi(s),
\]

where \(R(s)\) is the limiting per-ordered-pair gap count ratio.  The large-\(s\)
dyadic cancellation is now explicit.  The remaining finite problem is to
control the small-\(s\) channels using rigorous values or bounds for \(R(s)\),
and then to combine the result with the pre-terminal memory characteristic.
