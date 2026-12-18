# Exact Power-of-Three Resonance in Critical Inverse-Residue Spectra

## Exact affine identity

Let \(W\) be a binary parity word of length \(k\), odd weight \(w\), correction
\(q(W)\), inverse residue \(x=-q3^{-w}\pmod{2^k}\), and choose the integer lift
satisfying

\[
3^w x+q=2^k z.
\]

For any positive integer \(r<w\), put

\[
a_r=3^{w-r}.
\]

Then the exact rational identity

\[
\boxed{
\frac{a_r x}{2^k}=\frac{z}{3^r}-\frac{q}{3^r2^k}
}
\]

holds in \(\mathbb Q\), not merely modulo one.  Consequently the inverse-residue
character decomposes exactly as

\[
\boxed{
e^{2\pi i a_r x/2^k}
=
e^{2\pi i z/3^r}
e^{-2\pi i q/(3^r2^k)}.
}
\]

Thus frequencies that are powers of three convert modular inverse residues
back into endpoint congruences modulo \(3^r\), perturbed by the normalized
memory term \(q/2^k\).  These are intrinsic arithmetic frequencies of the
Collatz inverse tree, not random spectral locations.

## Validation at the strict layer \((27,17)\)

For the critical terminal-one population of length \(27\) and weight \(18\),
choosing \(r=3\) gives frequency

\[
a=3^{15},\qquad a/2^{27}\approx0.106907688.
\]

Exact brute-force validation gives:

- population \(F=312455\);
- termwise decomposition error at most \(1.49\times10^{-8}\), entirely due to
  floating evaluation of exact rational phases;
- population-normalized coefficient
  \[
  |G(a)|/F=0.304933171489;
  \]
- critical-normalized coefficient
  \[
  |G(a)|/\sqrt F=170.450551246;
  \]
- normalized memory width divided by \(27\): approximately \(0.3472\).

Artifact: `data/cst-power-three-resonance.json` (schema
`cst-power-three-resonance/v1`).

## Endpoint congruence bias

At length \(27\), endpoints modulo \(27\) are restricted to

\[
\{2,8,11,17,20,26\},
\]

all congruent to \(2\pmod3\).  Their population proportions are highly
nonuniform:

\[
\begin{array}{c|c}
z\bmod27&\text{proportion}\ \hline
2&0.18541\
8&0.07848\
11&0.02804\
17&0.34906\
20&0.22240\
26&0.13660
\end{array}
\]

Therefore the first factor \(e^{2\pi iz/27}\) does not cancel.  The memory
perturbation occupies width about \(0.347\) turns modulo one at the \(1/27\)
scale, so substantial constructive interference survives.

## Growth across strict layers

Direct corrected critical-population evaluations show the same resonance at
\(j=d-2\), where \(d\) is the parent crossing weight and the terminal critical
weight is \(d+1\):

\[
\begin{array}{c|c|c}
k&d&|G(3^{d-2})|/\sqrt F\ \hline
8&5&1.809\
27&17&170.451\
46&29&50648.455\
65&41&18183031.816\
149&94&7.6178\times10^{18}
\end{array}
\]

These normalized values are enormous because \(F\) itself is enormous.  The
more meaningful population-normalized coefficient at length \(27\) is about
\(0.305\): a positive fraction of the critical population is phase-aligned.
Thus critical inverse residues possess strong arithmetic coherence at
power-of-three frequencies.

## Consequences

1. Uniform square-root-scale cancellation is decisively false at
   power-of-three frequencies.  The critical spectrum is strongly arithmetic.
2. The exceptional spectral mass forced by Parseval is not anonymous noise:
   at least part of it is concentrated at frequencies \(3^{w-r}\).
3. The Fourier problem reduces at these key frequencies to the distribution of
   affine endpoints \(z\) modulo powers of three, together with the normalized
   memory spread \(q/2^k\).
4. Since \(3^w x+q=2^kz\) and \(w>r\),
   \[
   2^kz\equiv q\pmod{3^r}.
   \]
   Hence endpoint classes modulo \(3^r\) are determined by the correction
   \(q\), which in turn depends only on the terminal positions of the last
   \(r\) odd steps.  This gives a concrete combinatorial route to proving or
   disproving endpoint-residue bias.

## Corrected interpretation for mixing

The original random-cancellation model is false at arithmetic frequencies.
The correct transfer/mixing theory must treat power-of-three resonances as a
separate arithmetic channel.  Generic frequencies may cancel strongly, but
the dynamically important question is now:

\[
\boxed{
\text{How are affine endpoints of positive/critical words distributed modulo }3^r?
}
\]

Power-of-three frequencies are not an obstruction to all useful mixing; they
may instead be the exact mechanism by which inverse-residue structure can be
understood rigorously.

## Terminal-one endpoint congruence

Because \(w\ge r\), reduction of the affine identity modulo \(3^r\) gives

\[
2^kz\equiv q\pmod{3^r}.
\]

Only the last \(r\) odd steps contribute to \(q\bmod 3^r\).  In particular,
for a terminal-one word the final odd step contributes \(2^{k-1}\), so modulo
\(3\)

\[
2^kz\equiv2^{k-1}\pmod3.
\]

Since \(2\) is invertible modulo \(3\),

\[
\boxed{z\equiv2^{-1}\equiv2\pmod3.}
\]

Thus every terminal-one inverse-residue endpoint lies in the single class
\(2\bmod3\).  This exactly explains the observed restriction at length 27.

For \(r=3\), let \(p_2\) and \(p_3\) be the positions of the penultimate and
antepenultimate ones.  Then

\[
z\equiv 2^{-1}+3\,2^{p_2-k}+9\,2^{p_3-k}\pmod{27}.
\]

Equivalently, if \(g_1=k-1-p_2\) and \(g_2=p_2-p_3\) are the backward gaps,
then

\[
\boxed{
z\equiv 2^{-1}+3\,2^{-(g_1+1)}+9\,2^{-(g_1+g_2+1)}\pmod{27},
}
\]

with negative powers interpreted in the unit group modulo \(27\).  Since
\(\operatorname{ord}_{27}(2)=18\), the endpoint class depends only on the two
backward gaps modulo \(18\).  Endpoint distribution modulo \(3^r\) is therefore
a finite terminal-gap statistic of the parity word.

## Population-normalized resonance magnitudes

Corrected critical-population evaluations at strict upper-record layers give:

\[
\begin{array}{c|c|c|c}
k&d&r=3\ |G|/F&r=4\ |G|/F\ \hline
5&3&0.92388&0\
8&5&0.54589&0.19178\
27&17&0.30493&0.13234\
46&29&0.25970&0.11876\
65&41&0.23255&0.11304\
149&94&0.17703&0.10403
\end{array}
\]

The resonance fraction decays slowly, if at all.  At length \(149\), more than
\(17\%\) of the critical population remains coherently aligned at the \(r=3\)
power-of-three frequency.  This makes a positive limiting arithmetic-resonance
mass plausible, analogous to the proved positive critical mass \(F/C\).

## New precise theorem target

Determine the limiting joint distribution of:

1. endpoint residue \(z\bmod 3^r\), equivalently backward gaps of the last
   \(r\) odd steps; and
2. normalized memory \(q/2^k\)

on strict critical layers.  If this joint distribution has a nontrivial limit
with nonzero endpoint Fourier coefficient, then power-of-three resonance mass
persists asymptotically.  If the memory width diverges faster than \(3^r\),
the resonance washes out.  The finite data currently favor slow decay rather
than rapid washing out.

## Extended resonance persistence

The scan now extends through length \(485\):

\[
\begin{array}{c|c}
k&r=3\ |G|/F\ \hline
149&0.17703124928947886\
233&0.15627184141748846\
317&0.1459962353387063\
401&0.13995563647302173\
485&0.13598416744552042
\end{array}
\]

Decay is slow and may approach a positive limit.  Meanwhile the endpoint-only
first factor modulo \(27\), computed exactly by the backward-gap automaton, is:

\[
\begin{array}{c|c}
k&\left|\mathbb E[e^{2\pi iz/27}]\right|\ \hline
27&0.33362118957012954\
46&0.3073237713944346\
65&0.29756200867878196\
149&0.28509164199705717
\end{array}
\]

Thus endpoint-residue bias is persistent and strong.  The additional decay in
the actual resonance is attributable to normalized-memory blur.  The exact
joint endpoint/memory distribution is now the central unresolved object.

## Convergence of individual endpoint classes

The six endpoint classes modulo \(27\) show strong numerical convergence:

\[
\begin{array}{c|cccc}
z\bmod27&L=27&L=46&L=65&L=149\ \hline
2&0.185409&0.186678&0.187018&0.187357\
8&0.078482&0.085876&0.088587&0.092027\
11&0.028042&0.035219&0.038025&0.041721\
17&0.349065&0.338104&0.333881&0.328366\
20&0.222400&0.215074&0.212420&0.209083\
26&0.136602&0.139049&0.140069&0.141446
\end{array}
\]

Changes from length \(65\) to \(149\) are at most about \(0.0056\).  This is
strong evidence for a limiting endpoint-gap distribution.  Proving that limit
and its rate is now a concrete open theorem independent of the memory-blur
problem.

## Exact reduction to shortened positive-prefix counts

The backward-gap problem now has an exact combinatorial reduction.  See
`TERMINAL_GAP_DECOMPOSITION.md`.  For strict upper-record layers,

\[
N_k(g_1,g_2)=C^+_{k-1-(g_1+g_2)}(d-2).
\]

Hence endpoint distribution modulo \(27\) is determined exactly by the
one-dimensional counts \(C^+_{k-1-s}(d-2)\).  This replaces the finite
automaton computation by a proof-oriented enumeration identity and is exact
through length 485.

## Update: persistent joint endpoint-memory resonance evidence

The additive-memory reduction in `ADDITIVE_MEMORY.md` gives the exact form
\(q/2^k=2^{-\epsilon_k}Y\).  A joint finite automaton tracking terminal gaps
modulo \(18\) and the additive memory phase reproduces all independently
computed direct Fourier resonance values through length \(485\).  Extending
that validated recurrence gives

\[
|G(3^{d-2})|/F=0.123822777694098\quad(k=1539),
\qquad
0.121620021682825\quad(k=2593).
\]

Thus the arithmetic resonance remains large at the largest currently certified
strict layer.  Numerically, the endpoint-positive channel and memory channel
do not cancel; the sharp open problem is now a rigorous joint convergence and
nonzero-characteristic theorem for \((z\bmod27,Y)\).

## Terminal mixed-adic carry form

The endpoint/memory correlation is not arbitrary.  If \(U\) is the rational
memory contribution of the final three ones and \(s=g_1+g_2\), then

\[
U=\frac{2^s+3\,2^{g_2}+9}{2^{s+1}},
\qquad
2^{s+1}z\equiv 2^s+3\,2^{g_2}+9\pmod{27}.
\]

Hence for an integer carry \(m\),

\[
\frac{z-U}{27}=-\frac{m}{2^{s+1}}.
\]

The joint resonance phase therefore factors exactly into a dyadic terminal
carry phase and the remaining pre-terminal memory phase.  This identifies the
power-of-three resonance as a mixed-adic rounding/carry phenomenon rather than
merely independent endpoint and memory statistics.  Validation is in
`data/cst-terminal-mixed-adic.json` with zero failures.

## Extended large-layer numerical scan

Using the validated joint endpoint-memory recurrence with the natural limiting
additive-memory scaling \(Y\) (equivalently omitting the vanishing factor
\(2^{-\epsilon_k}\)), the shift-three resonance magnitudes are

\[
\begin{array}{c|c}
k & |G|/F\ \text{(natural additive-memory scaling)}\ \hline
1539 & 0.123682705212325\
2593 & 0.121487796631352\
3647 & 0.120571626483758\
4701 & 0.120069833085777
\end{array}
\]

The finite-length exact scaling differs only by \(2^{-\epsilon_k}-1\), about
\(-0.085\%\) at length \(4701\), so these values are also close approximations
to the exact finite resonance.  Successive drops after \(2593\) are
\(0.0009162\) and then \(0.0005018\).  A naive geometric extrapolation of only
those last two drops would suggest a positive plateau near \(0.11946\), but this
is strictly numerical speculation, not evidence of a proved limit.  Raw output:
`data/cst-joint-resonance-extended-raw.txt`.

## Stable endpoint-memory correlation factor

The complex joint/independent ratio is nearly converged:

\[
\mathcal C_{485}=0.915158-0.266823i,\qquad
\mathcal C_{2593}=0.914278-0.267048i.
\]

This is strong evidence for a nonzero limiting correlation correction rather
than asymptotic independence.  It also suggests that interior memory may
decorrelate from terminal gaps even when it contributes substantially to the
marginal memory distribution.
