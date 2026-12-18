# Critical Fourier phase audit — normalization reset

## Correct critical population

On a strict upper-record layer \((k,d)\), the critical odd-mode population is
not the set of positive length-\(k\) words of exact terminal weight \(d+1\).
That was an incorrect intermediate formulation.

The correct population is the set of coefficient-positive **parent** words of
length \(k-1\) and exact weight \(d\).  Appending a terminal one gives the
unpaired critical completion.  The appended one contributes a constant phase,
so magnitudes can be computed from the parent inverse residues lifted modulo
\(2^k\).  The corrected implementation is `cst_critical_fourier.py`, schema
`cst-critical-fourier/v2`, with exact brute-force validation at small strict
layers.

## Correct frequency normalization

Let \(\mathcal R\) be the critical inverse-residue set modulo \(M=2^k\), and

\[
G(a)=\sum_{x\in\mathcal R}e^{2\pi i a x/M}.
\]

Inverse residues of distinct length-\(k\) parity words are distinct modulo
\(2^k\).  Therefore Parseval gives exactly

\[
\sum_{a=0}^{M-1}|G(a)|^2=M\,F,
\qquad F=|\mathcal R|.
\]

Since \(G(0)=F\),

\[
\sum_{a=1}^{M-1}|G(a)|^2=F(M-F),
\]

and hence some nonzero frequency satisfies

\[
|G(a)|^2\ge \frac{F(M-F)}{M-1}.
\]

Because \(F/2^k\to0\), this implies

\[
\boxed{\max_{a\ne0}\frac{|G(a)|}{\sqrt F}\ge1-o(1).}
\]

Thus square-root-scale nonzero Fourier coefficients are unavoidable.  No
uniform \(o(\sqrt F)\) theorem over all nonzero frequencies is possible.
The strongest plausible uniform target is instead

\[
\boxed{|G(a)|\le C_0\sqrt F}
\]

with an explicit constant \(C_0\), possibly after quantifying exceptional
frequencies.

This reset also resolves the apparent contradiction caused by critical
saturation: a unit coefficient at \(F=1\) is compatible with square-root-scale
mixing.  The relevant question is not normalized decay to zero but a uniform
constant or power-saving bound relative to the critical population.

## Corrected frequency-one data

High-precision validation confirms the corrected frequency-one values:

\[
\begin{array}{c|c}
k&|G(1)|/\sqrt F\ \hline
149&0.0280745797401\
233&0.00622968611748\
485&0.00000545765047085
\end{array}
\]

These low-frequency values are far below square-root scale.  They are not
evidence against the Parseval constraint: they indicate that Fourier mass is
concentrated in other, usually higher or resonant, frequencies.

## Random odd-frequency sample

Artifact `data/cst-critical-spectrum-sample.json` samples odd frequencies
deterministically.  Median normalized magnitudes decrease in the sample:

\[
\begin{array}{c|c}
k&\mathrm{median}\ |G(a)|/\sqrt F\ \hline
27&0.356\
65&0.123\
149&0.024
\end{array}
\]

This is computational evidence only, but it suggests that generic odd modes
behave better than worst-case square-root scale.  Parseval then forces the
missing spectral energy into rarer resonant modes.  Identifying those modes is
now central.

## Revised open problem

Prove or refute a uniform finite bound of the form

\[
\boxed{
\max_{a\ne0}|G_k(a)|\le C_0\sqrt{F_k}
}
\]

on strict upper-record layers, or the corresponding estimate outside an
explicitly classified exceptional frequency set.  A power-saving improvement
over square-root scale at all frequencies is impossible by Parseval.

## Exact odd-frequency spectral energy

A stronger exact statement controls the mean odd-frequency energy.  Let
\(M=2^k\) and let \(\mathcal R\) be a critical inverse-residue set whose words
share the same terminal bit.  For odd \(a\), orthogonality gives

\[
\sum_{\substack{0\le a<M\a\ \mathrm{odd}}}
e^{2\pi i a(x-y)/M}
=
\begin{cases}
M/2,&x=y,\
-M/2,&x-y\equiv M/2\pmod M,\
0,&\text{otherwise}.
\end{cases}
\]

Because all critical words end in the same terminal one, two distinct critical
inverse residues cannot differ by \(M/2\): such residues agree modulo
\(2^{k-1}\), hence generate the same length-\((k-1)\) parity prefix, and the
shared terminal bit then makes the full words equal.  Therefore

\[
\boxed{
\sum_{a\ \mathrm{odd}}|G(a)|^2=\frac M2 F
}
\]

exactly.  Since there are \(M/2\) odd frequencies,

\[
\boxed{
\frac1{M/2}\sum_{a\ \mathrm{odd}}|G(a)|^2=F.
}
\]

Thus the root-mean-square odd-frequency coefficient is exactly \(\sqrt F\).
This is not a heuristic randomness benchmark; it is an exact orthogonality
theorem.  Small median coefficients therefore necessarily imply a heavy-tailed
odd spectrum with enough large coefficients to preserve unit mean square.

The same argument gives total even-frequency energy \(MF/2\), including the
frequency-zero contribution \(F^2\).  Exact small-modulus validation is in
`data/cst-critical-parseval.json`.

### Universality across conditional critical populations

The argument is not special to strict upper-record layers.  For any positive
prefix state, its unpaired critical completions all share the terminal one.
Their inverse residues are distinct and have no antipodal pairs, for the same
prefix-lifting reason.  Hence the identical law holds conditionally:

\[
oxed{
rac1{2^{L-1}}\sum_{a\ \mathrm{odd}}|S_L(r,w;a)|^2=F_L(r,w)
}
\]

whenever the critical population is nonzero.  This universal version is
validated for multiple small prefix cylinders in schema
`cst-critical-parseval/v2`.  It explains why empirical critical-normalized
statistics have order-one scale: the conditional root-mean-square is exactly
one by orthogonality.

### Consequence

The correct asymptotic questions are now sharper:

1. How is the unit mean-square odd spectral mass distributed?
2. Does the maximum normalized odd coefficient remain bounded, grow like a
   logarithm/power, or concentrate at classifiable resonances?
3. Can Fourier inversion use the exact mean-square control without requiring
   uniform cancellation at every frequency?

A uniform \(o(\sqrt F)\) odd-frequency theorem remains impossible, now with an
exact RMS proof rather than only the full Parseval lower bound.

## Exact power-of-three resonance mechanism

The full length-27 spectrum exposed a precise arithmetic resonance: the
largest odd coefficients occur at powers of three modulo \(2^k\).  The exact
mechanism is documented in `POWER_THREE_RESONANCE.md`.

If \(3^w x+q=2^kz\) and \(a=3^{w-r}\), then

\[
e^{2\pi i a x/2^k}
=e^{2\pi iz/3^r}e^{-2\pi iq/(3^r2^k)}.
\]

Thus power-of-three Fourier coefficients measure affine endpoint distribution
modulo \(3^r\), blurred by normalized correction memory.  At length \(27\) the
\(3^{15}\) coefficient has population-normalized magnitude \(0.3049\), so a
positive fraction of critical terms align.  This decisively refutes a uniform
random-cancellation model and explains part of the Parseval-forced spectral
mass.
