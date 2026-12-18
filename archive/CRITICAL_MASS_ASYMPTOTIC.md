# Positive critical mass on strict upper-record layers

## Statement

Let \((k,d)\) range through the strict upper-record layers for
\(\alpha=\log_2 3\).  Thus \(2^k>3^d\) and the positive upper error
\(k-d\alpha\) is smaller than every earlier positive upper error.  Write

- \(F_k\) for the number of coefficient-positive parents of length \(k-1\) and
  weight \(d\), equivalently the number of unpaired critical terminal-one
  completions at length \(k\);
- \(C_{k-1}\) for the total number of coefficient-positive binary words of
  length \(k-1\).

Then

\[
\boxed{\liminf_{(k,d)\ \mathrm{strict\ upper\ record}}\frac{F_k}{C_{k-1}}>0.}
\]

In fact the proof below gives convergence to a positive finite constant along
the strict upper-record sequence, with the constant depending on the constant
in Doney's first-passage asymptotic.

This is a rigorously proved reduction using a standard first-passage theorem
from the random-walk literature.  It is not merely numerical evidence.

## 1. Positive words as a negative-drift random-walk meander

Let

\[
\rho=\frac1\alpha=\frac1{\log_2 3}.
\]

For a binary word prefix of length \(t\) and weight \(w\), coefficient
positivity is

\[
3^w\ge2^t.
\]

For positive integer \(t\), equality is impossible, since \(2^t\ne3^w\).
Taking base-two logarithms, positivity is therefore equivalent to

\[
S_t:=\alpha w-t>0.
\]

Under the uniform measure on binary words, the increment of \(S_t\) is

\[
X=
\begin{cases}
\alpha-1,&\text{for a one bit},\
-1,&\text{for a zero bit},
\end{cases}
\]

each with probability \(1/2\).  Since \(1<\alpha<2\),

\[
\mathbb E X=\frac{\alpha-2}{2}<0.
\]

Hence the number \(C_n\) of coefficient-positive length-\(n\) words is exactly

\[
C_n=2^n\,\mathbb P(T>n),
\]

where \(T=\inf\{j\ge1:S_j<0\}\).  Equality at height zero cannot occur, so the
strict/nonstrict boundary distinction is irrelevant here.

## 2. Exponential tilting rate

Define the moment generating function

\[
M(h)=\mathbb E e^{hX}
=\frac{e^{h(\alpha-1)}+e^{-h}}2.
\]

Its derivative vanishes when

\[
(\alpha-1)e^{h(\alpha-1)}=e^{-h},
\]

or

\[
e^{h\alpha}=\frac1{\alpha-1}.
\]

There is therefore a unique positive solution \(h_0\).  Let

\[
H_e(\rho)=-\rho\log\rho-(1-\rho)\log(1-\rho)
\]

be the natural entropy of \(\rho\), and \(H_2(\rho)=H_e(\rho)/\log2\).

A direct calculation gives

\[
2M(h_0)=e^{H_e(\rho)}=2^{H_2(\rho)}.
\]

Indeed, the zero-mean exponentially tilted increment distribution assigns one
bits probability \(\rho\).  Equivalently, using
\(e^{h_0\alpha}=1/(\alpha-1)\),

\[
2M(h_0)
=\frac{\alpha}{(\alpha-1)^{(\alpha-1)/\alpha}}
=\rho^{-\rho}(1-\rho)^{-(1-\rho)}.
\]

## 3. Doney's first-passage asymptotic

Use the following theorem of Doney (R. A. Doney, “On the asymptotic behaviour
of first passage times for transient random walk,” *Probability Theory and
Related Fields* **81** (1989), no. 2, 239–246): for a negative-drift random
walk satisfying the one-sided Cramér hypothesis, if
\((d/dh)\mathbb E e^{hX}=0\) has a positive solution \(h_0\), then

\[
\mathbb P(T>n)\sim c\,\mu^{-n}n^{-3/2},
\qquad
\mu=\frac1{M(h_0)},
\]

for a positive finite constant \(c\) depending on the increment distribution.
The formulation is quoted explicitly in, for example, Wachtel's discussion of
transition phenomena for ladder epochs.

Our increment distribution is two-point and bounded, so every exponential
moment exists.  The negative-drift and positive-\(h_0\) hypotheses were verified
above.  Consequently

\[
\mathbb P(T>n)\sim c\,M(h_0)^n n^{-3/2},
\]

and therefore

\[
\boxed{
C_n\sim c\,\bigl(2M(h_0)\bigr)^n n^{-3/2}
=c\,e^{nH_e(\rho)}n^{-3/2}.
}
\]

Only the exponential and polynomial orders are needed here; the exact value of
\(c\) is irrelevant.

## 4. Rational-Dyck asymptotic for the critical population

On a strict upper-record layer \((k,d)\), write

\[
\epsilon=k-d\alpha>0.
\]

Then

\[
d=\rho k-\rho\epsilon,
\qquad
\frac dk=\rho-\frac{\rho\epsilon}{k}.
\]

Strict upper-record errors tend to zero, so \(d/k\to\rho\) and, more
strongly, the entropy expansion gives

\[
kH_e(d/k)=kH_e(\rho)+o(1).
\]

Every strict upper-record pair is coprime.  On these layers the coefficient
positivity strip coincides with chord positivity, and the rational cycle lemma
gives the exact first-crossing count

\[
F_k=\frac1k\binom{k}{d}.
\]

The identification with critical parents is exact: a first-crossing word of
length \(k\) and weight \(d\) must end in zero; deleting that zero gives a
positive parent of length \(k-1\) and weight \(d\).  Replacing the terminal
zero by one instead gives the unique corresponding unpaired critical
terminal-one completion.  Hence the same count \(F_k\) is the critical
population used in the odd-mode Fourier reduction.

Stirling's formula now yields

\[
\binom{k}{d}
\sim
\frac{e^{kH_e(\rho)}}{\sqrt{2\pi k\rho(1-\rho)}},
\]

so

\[
\boxed{
F_k\sim
\frac{e^{kH_e(\rho)}}
{\sqrt{2\pi\rho(1-\rho)}\;k^{3/2}}.
}
\]

## 5. Positive ratio

Applying the completion asymptotic at \(n=k-1\),

\[
C_{k-1}\sim c\,e^{(k-1)H_e(\rho)}(k-1)^{-3/2}.
\]

Therefore

\[
\frac{F_k}{C_{k-1}}
\longrightarrow
\frac{e^{H_e(\rho)}}{c\sqrt{2\pi\rho(1-\rho)}}>0
\]

along strict upper-record layers.  In particular,

\[
\boxed{\liminf F_k/C_{k-1}>0.}
\]

The exact positive constant is not needed for the proof-program consequence.

## 6. Consequence for odd Fourier mixing

For an odd frequency, final-bit pairing gives the trivial bound

\[
|S|\le F.
\]

Because \(F/C\) has a positive lower limit on strict upper-record layers, this
trivial bound cannot establish population-normalized odd-mode mixing.  It does
**not** prove that Fourier coefficients are large: phase cancellation may still
occur.  What is now ruled out is the elementary hope that rarity of the
critical population alone would supply population-normalized odd mixing.

Thus any successful Fourier argument must either:

1. prove genuine phase cancellation inside the critical population;
2. exploit additional inverse-residue or rotation structure;
3. use a weighted/nonuniform formulation in which strict-record critical mass
   is controlled separately.

## 7. Agreement with exact finite data

The theorem explains the slow decay in
`data/cst-critical-ratio-upper-records.json`.  For example:

\[
F/C(485)=0.15943936513923265,\qquad
F/C(1539)=0.15129638233975043,\qquad
F/C(2593)=0.1497096327144365.
\]

These finite values are consistent with convergence to a positive constant.
They are not the proof; the proof is the exact asymptotic comparison above.

## 8. Dependency status

The external mathematical dependency is Doney's published first-passage
asymptotic.  The Collatz-specific reductions, entropy calculation,
strict-record rational-Dyck formula, and critical-parent identification are
exact and elementary.  No unverified archived realizer literature is used.
