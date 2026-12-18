# Weight-state transfer-operator analysis — first closed scope

## Exact object

Fix target length \(L\), frequency \(a\), and a positive prefix state \((r,w)\). For a suffix position \(j=r+t\) and current odd weight \(u\), define the complex transition factor
\[
\Theta_{L,a}(j,u)=
\exp\!\left(-2\pi i\,\frac{a\,2^{j-1}3^{-u}}{2^L}\right),
\]
where \(3^{-u}\) is inverse modulo \(2^{L-j+1}\) (equivalently modulo \(2^L\)). The exact transfer operator at position \(j\) is the sparse weight-state matrix
\[
(T_{j,a})_{u,u'}=
\begin{cases}
1,&u'=u,\ 3^u\ge2^j,\
\Theta_{L,a}(j,u+1),&u'=u+1,\ 3^{u+1}\ge2^j,\
0,&\text{otherwise}.
\end{cases}
\]
The conditional Fourier sum is the corresponding product of these matrices applied to the initial weight state and summed over terminal weights. For odd frequencies, final-bit pairing changes the terminal functional to the critical-weight functional.

This is an exact finite matrix-cocycle formulation. No probabilistic or stationary approximation has been introduced.

## Immediate rigorous limitations

### 1. Frequency zero is maximally coherent

At \(a=0\), every transition factor is one and
\[
S_L(r,w;0)=C_L(r,w).
\]
Hence no uniform bound can omit frequency restrictions.

### 2. Small populations impose trivial square-root-scale floors

For nonzero modes the best unconditional bound presently proved is only
\[
|S_L(r,w;a)|\le C_L(r,w),
\]
and, for odd \(a\),
\[
|S_L(r,w;a)|\le F_L(r,w).
\]
Consequently \(|S|/\sqrt C\le\sqrt C\) and \(|S|/\sqrt F\le\sqrt F\). These are trivial but important: a uniform nontrivial square-root theorem cannot be stated independently of population size.

### 3. Fixed low frequencies cannot resolve fine inverse-residue scale

The contribution of a one at position \(j\) is divisible by \(2^{j-1}\) as a residue modulo \(2^L\). Therefore its frequency-\(a\) phase is determined only modulo resolution \(2^{L-j+1}/a\). Contributions from positions far before the end are nearly constant at fixed frequency. In particular, a frequency independent of \(L\) probes only a bounded terminal window of the inverse word and cannot establish initial-interval uniformity at exponentially small scale.

A meaningful theorem must therefore allow the frequency magnitude or \(2\)-adic valuation to grow with \(L\), or use another small-scale discrepancy mechanism. The density-scale scan was an attempt to probe the conditional mean spacing, but its frequency choices are not canonical or exhaustive.

### 4. Mass weighting cannot save the Collatz reduction

Large normalized coefficients in low-mass cylinders cannot be discarded. A measure-zero or density-zero exceptional set does not prove the Collatz conjecture. Any mass restriction used in a mixing theorem must be accompanied by an independent proof that a hypothetical divergent trajectory eventually lies in the permitted cylinders.

## What the finite scans establish—and what they do not

The scans establish exact finite values of the transfer product at selected lengths and frequencies. They show no exponential blowup at tested nonzero frequencies. They do not establish:

- an operator-norm contraction;
- a joint-spectral-radius bound;
- a Lyapunov exponent;
- frequency-uniform cancellation;
- cylinder-uniform cancellation;
- asymptotic mixing;
- a bound covering resonant untested frequencies.

Indeed ordinary length \(64\) produced a density-scale odd coefficient \(3.925\sqrt F\) in a cylinder of mass about \(0.22\). This is not a disproof of mixing, but it is a direct warning that finite maxima can be dominated by finite-population and boundary effects.

## Minimal hypotheses required for a useful theorem

A useful theorem must explicitly state quantities \(Q\) such that, for example,
\[
|S_L(r,w;a)|
\le
Q(L,r,w,a)\,C_L(r,w)
\]
or, after odd-mode reduction,
\[
|S_L(r,w;a)|
\le
Q(L,r,w,a)\,F_L(r,w),
\]
with \(Q\) quantitatively small in the regime relevant to initial intervals. The statement must specify:

1. the allowed frequency set and its \(2\)-adic valuation;
2. the prefix depth \(r/L\);
3. the lattice excess \(w-r/\log_2 3\);
4. lower bounds on \(C_L(r,w)\) or \(F_L(r,w)\);
5. whether the bound is uniform in all admissible cylinders or only in a proved dynamically unavoidable subset.

## Candidate mathematical routes

The following routes remain untested as proofs:

- exact matrix-cocycle contraction using the two-branch sparse structure;
- Weyl differencing in suffix time;
- van der Corput inequalities adapted to position-dependent modular phases;
- second-moment correlations of pairs of lattice paths;
- renormalization of paired or short blocks of bits;
- renewal/ladder-height decomposition of the critical meander;
- rational-Dyck height simplification on strict upper-record layers;
- discrepancy theory relative to the exact nonuniform completion measure.

No spectral-gap, contraction, joint-spectral-radius, or Lyapunov-exponent statement is presently proved.

## Current negative conclusion

The strongest rigorously proved uniform Fourier bounds are still the exact zero/population bounds above. There is currently **no proved uniform mixing theorem**. The first necessary correction to the research program is therefore not more scans but a precisely quantified target theorem with frequency growth, population hypotheses, and cylinder scope made explicit.

## Exact positive-completion entropy lower bound

A potentially confusing small-population obstruction can now be ruled out.
For every coefficient-positive state \((r,w)\), every suffix assembled from
independent blocks of the form

```text
11z,   z∈{0,1},
```

is coefficient-positive.  Indeed, within one block the three positions require

\[
3^{w+1}\ge 2^{r+1},\qquad
3^{w+2}\ge 2^{r+2},\qquad
3^{w+2}\ge 2^{r+3}.
\]

The first two follow immediately from \(3^w\ge2^r\); the third follows by
multiplying that inequality by \(9>8\).  Repeating the argument block by block
proves the claim even when all free bits \(z\) are zero; setting any free bit
to one only strengthens positivity.

Consequently, for depth \(n\),

\[
C_{r+n}(r,w)\ge 2^{\lfloor n/3\rfloor}.
\]

Thus admissible cylinders cannot have unique, polynomial, or subexponential
completion populations at large renewal depth.  Small-population triviality is
therefore not a counterexample to even-mode cylinder-uniform mixing.  This is
only a population lower bound: it supplies no phase cancellation by itself.

Computational validation:

```text
data/cst-completion-lower-bound-110.json
```

with zero failures.  The finite power-arithmetic core is also formally proved
in `lean_cst/LeanCST/Completion.lean`.

This theorem does not imply a corresponding lower bound for the critical
subpopulation \(F\), because critical completions must hit one exact terminal
weight rather than merely remain positive.

## Exact obstruction: rigid critical cylinders

The naive strongest form of cylinder-uniform odd-mode mixing is false.  The
counterexample is exact, not numerical.

For any positive integer \(r\), let \(K\) be the unique integer satisfying

\[
2^K<3^r<2^{K+1},
\]

and put \(L=K+1\).  Consider the all-one prefix of length \(r\), hence of
weight \(r\).  Since \(3^r>2^K\), the all-zero continuation through the parent
length \(K\) is coefficient-positive.  Since \(3^r<2^{K+1}=2^L\), appending a
terminal zero at length \(L\) crosses the coefficient boundary, while
appending a terminal one gives weight \(r+1\) and remains positive because

\[
3^{r+1}>3\cdot 2^K>2^{K+1}=2^L.
\]

The critical weight at length \(L\) is exactly \(r+1\).  Therefore a critical
parent of length \(K\) must have weight \(r\).  Starting from weight \(r\),
this forces every suffix bit before the terminal one to be zero.  Thus the
conditional critical population is exactly

\[
\boxed{F_L(r,r)=1.}
\]

The renewal depth is linear in \(r\):

\[
L-r=\lfloor r\log_2 3\rfloor+1-r\sim(\log_2 3-1)r.
\]

After final-bit pairing, every nonzero odd conditional Fourier coefficient in
this cylinder is a **single unit-modulus phase**.  Hence

\[
\boxed{|S_L(r,r;a)|=1=\sqrt{F_L(r,r)}
\quad\text{for every odd }a.}
\]

In particular there can be no theorem asserting cylinder-uniform decay of
odd critical-normalized Fourier coefficients over all admissible cylinders.
Exact validation through \(r=48\) is in
`data/cst-critical-rigidity.json`; small cases directly confirm unit magnitude
at odd frequencies.

### Consequence for the proof program

Uniform mixing is still possible only in a restricted form, for example:

1. outside rigid/high-weight cylinders;
2. in mass-weighted rather than cylinder-uniform form;
3. along prefixes of a fixed nonperiodic adversarial branch;
4. after separating rigid critical populations algebraically.

The mere fact that these cylinders are low mass is not yet a proof-theoretic
reason to discard them.  However, they are not necessarily relevant to a fixed
infinite branch: a fixed branch has only one finite initial run of ones, unless
it is the ultimately periodic all-one branch, which the periodic inverse-limit
theorem already excludes.  Sliding-window versions of the same obstruction
remain a serious adversarial issue.

## Universal critical-saturation rigidity

The rigidity phenomenon is not limited to all-one prefixes.  It occurs for
**every** coefficient-positive weight state.

Let \((r,w)\) be any positive state, and let \(s\) be the unique integer with

\[
2^s<3^w<2^{s+1}.
\]

Put \(L=s+1\).  Then the critical weight at \(L\) is exactly \(w+1\):
weight \(w\) is insufficient since \(3^w<2^L\), while weight \(w+1\) is
sufficient since \(3^{w+1}>3\cdot2^s>2^{s+1}=2^L\).  Hence a critical parent
at length \(s\) must have weight exactly \(w\).

Starting from weight \(w\), the only way to remain at weight \(w\) is to
append only zeros.  That all-zero continuation is coefficient-positive through
length \(s\), precisely because \(3^w>2^s\).  The terminal zero at \(L\)
crosses, while the terminal one is positive.  Therefore

\[
\boxed{F_L(r,w)=1.}
\]

This is universal critical-saturation rigidity.  Exact DP validation over all
positive states through prefix length \(24\) is in
`data/cst-critical-saturation.json` with zero failures.

### Exact consequence for odd Fourier modes

At the saturation length of any positive state, final-bit pairing leaves one
critical completion.  Therefore, for every odd frequency \(a\),

\[
\boxed{|S_L(r,w;a)|=1=\sqrt{F_L(r,w)}.}
\]

Thus no unrestricted cylinder-uniform theorem can assert that odd
critical-normalized coefficients tend to zero with depth.  Every positive
state has such a saturation length.

### Important interpretation boundary

This theorem does **not** prove large Fourier coefficients or refute every
cancellation estimate.  In particular:

- a bound \(|S|\le C\sqrt F\) is not refuted by the \(F=1\) case;
- pathwise or length-restricted mixing may still hold;
- mass-weighted mixing may still hold;
- useful cancellation may be uniform in a weaker exponent or averaged over
  lengths.

What is refuted is the naive strongest target of cylinder-uniform decay to
zero for critical-normalized odd modes.  Any future theorem must explicitly
account for saturation lengths or use a weaker/averaged normalization.

### Normalization correction and a positive saturation bound

Critical-saturation rigidity must be interpreted relative to the chosen
normalization.  It refutes decay normalized by \(\sqrt F\), because \(F=1\).
It does **not** refute mixing normalized by the full completion population
\(C\).  Indeed the independent `11z` completion theorem gives

\[
C_L(r,w)\ge 2^{\lfloor (L-r)/3\rfloor}.
\]

At a saturation length, \(|S_L(r,w;a)|=1\) for odd \(a\), hence

\[
\boxed{
\frac{|S_L(r,w;a)|}{C_L(r,w)}
\le
2^{-\lfloor (L-r)/3\rfloor}
}
\]

for every odd frequency.  Thus saturation lengths are actually harmless for
population-normalized uniform-distribution estimates.  The correct conclusion
is narrower and more useful:

- critical-normalized decay-to-zero is impossible;
- population-normalized mixing is not refuted;
- future theorems must explicitly say which normalization is mathematically
  needed for the inverse-realizer obstruction.

## Critical/completion ratios on strict upper-record layers

Nonzero global critical populations are concentrated on coefficient-critical
lengths.  On the strict upper-record lengths currently certified,
the critical population is exactly the rational-Dyck chord count:

\[
F_k=\frac1k\binom{k}{d}.
\]

This equality is exact in `data/cst-critical-ratio-upper-records.json` for

\[
(k,d)=(2,1),(5,3),(8,5),(27,17),(46,29),(65,41),(149,94),(233,147),(317,200).
\]

The ratio \(F/C\) to the total positive completion population decreases along
these rows, but slowly:

\[
\begin{array}{c|c|c}
k & F/C & \sqrt{k}\,F/C\ \hline
27&0.301198&1.565\
46&0.247003&1.675\
65&0.221965&1.790\
149&0.183454&2.239\
233&0.171388&2.616\
317&0.165412&2.945
\end{array}
\]

Thus the simple guess \(F/C=O(k^{-1/2})\) is **not supported** on the current
strict-record sequence.  The correct asymptotic exponent or logarithmic
correction is unknown.  This is now a precise open theorem target:

\[
\boxed{
\text{Determine the asymptotic rate of }F_k/C_k
\text{ on strict upper-record layers.}
}
\]

If \(F_k/C_k\to0\), then population-normalized odd-mode mixing follows
trivially on those layers because \(|S|\le F\), without any phase-cancellation
argument.  If the ratio tends to a positive constant or decays too slowly to
be useful, phase analysis remains essential.  The finite data are evidence
only, not a theorem.

This question is also directly relevant to length \(149\): at that layer the
critical population is exactly the rational-Dyck count, so its relative mass
is an intrinsic arithmetic-combinatorial quantity rather than a Fourier
artifact.

### Extended record computation changes the picture

The critical-ratio audit now extends through \((2593,1636)\) in
`data/cst-critical-ratio-upper-records.json`:

\[
\begin{array}{c|c|c}
k&F/C&\sqrt{k}F/C\ \hline
485&0.159439365&3.5113\
1539&0.151296382&5.9354\
2593&0.149709633&7.6234
\end{array}
\]

This decisively rejects a simple inverse-square-root law as an asymptotic
description of the available data. Even an inverse-logarithmic law is not
supported cleanly: \(F/C\) decreases much more slowly over the large jump from
\(485\) to \(2593\).

There is a structural reason to take the positive-limit alternative seriously.
Counting positive completions is a large-deviation problem because the neutral
binary slope \(1/2\) lies below the coefficient-critical slope
\(1/\log_2 3\). Exponential tilting makes boundary-following paths typical,
but converting tilted probabilities back to uniform path counts reweights
terminal heights downward exponentially. Consequently the dominant meanders
may have bounded excess above the coefficient boundary rather than the
\(\sqrt n\) excess familiar from zero-drift conditioned random walks. In that
regime the lowest critical layer can retain a positive asymptotic fraction of
all completions.

Thus the two principal alternatives are now explicit:

1. **Positive critical-mass limit.** \(F_k/C_k\) converges to a positive
   constant (possibly along arithmetic subsequences). Then the trivial bound
   \(|S|\le F\) gives no population-normalized mixing, and Fourier phase
   cancellation is essential.
2. **Slow decay.** \(F_k/C_k\to0\) only logarithmically or with a very small
   power. Then some trivial mixing follows but may be quantitatively too weak.

No asymptotic theorem is proved. The large finite values make the first
alternative a serious possibility, not a numerical artifact.

## Resolution of the critical-mass asymptotic question

The positive-limit alternative is now established in
`CRITICAL_MASS_ASYMPTOTIC.md`.  Doney's negative-drift first-passage
asymptotic gives

\[
C_n\sim c\,e^{nH_e(\rho)}n^{-3/2},
\]

while Stirling's formula applied to the exact rational-Dyck critical count
gives

\[
F_k\sim
\frac{e^{kH_e(\rho)}}{\sqrt{2\pi\rho(1-\rho)}k^{3/2}}.
\]

Hence \(F_k/C_{k-1}\) converges to a positive constant on strict upper-record
layers.  Consequently rarity of critical populations cannot supply
population-normalized odd mixing.  Genuine phase cancellation inside the
critical population is necessary for any Fourier mixing proof.

## Fourier normalization reset for critical inverse residues

See `CRITICAL_FOURIER_PHASE_AUDIT.md`.  Two corrections are essential:

1. Critical populations are positive parent words of length \(k-1\) and weight
   \(d\), not all positive terminal-weight-\((d+1)\) words.
2. Uniform \(o(\sqrt F)\) decay over all nonzero frequencies is impossible.
   Parseval forces some nonzero coefficient to have at least square-root scale
   because inverse residues are distinct.

The correct target is therefore a uniform constant-times-square-root bound,
or an explicit classification of exceptional resonant frequencies.  Positive
critical mass does not obstruct that target; it only rules out the trivial
population-rarity proof.

## Exact critical odd-spectrum energy

For critical inverse residues on strict-record layers,

\[
\frac1{2^{k-1}}\sum_{a\ \mathrm{odd}}|G(a)|^2=F.
\]

Equivalently, the odd-frequency root-mean-square coefficient is exactly
\(\sqrt F\).  This is an exact orthogonality theorem, validated in
`data/cst-critical-parseval.json`.  Consequently random-scale \(\sqrt F\) is
not merely a heuristic benchmark.  The main question is the distribution of
this exact spectral energy: median, maximum, resonant frequencies, and weighted
moments.


## Universal conditional odd-spectrum law

The exact critical odd-energy theorem is universal across prefix states: for
every nonzero conditional critical population, the mean squared odd-frequency
coefficient is exactly that population.  Thus critical-normalized RMS is one
by orthogonality.  See `CRITICAL_FOURIER_PHASE_AUDIT.md` and schema
`cst-critical-parseval/v2`.

## Arithmetic resonance channel

Power-of-three frequencies form a persistent arithmetic channel.  The exact
identity in `POWER_THREE_RESONANCE.md` reduces these coefficients to endpoint
distribution modulo \(3^r\) plus normalized memory.  At strict layers through
149 the \(r=3\) population-normalized resonance remains above \(0.177\).  Any
transfer-operator analysis that treats inverse residues as pseudorandom is
therefore structurally incomplete; endpoint congruence statistics are an
essential nonzero channel.
