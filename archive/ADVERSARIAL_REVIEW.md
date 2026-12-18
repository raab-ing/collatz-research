# Adversarial mathematical review

This document separates proved finite statements from evidence and identifies
the remaining routes by which the current argument could fail.

## Proved finite or exact statements

1. **Weight-state Fourier phase theorem.**  For positive prefixes \(p,q\) of
   equal length and weight, their conditional Fourier sums differ by an exact
   unit-modulus phase.  Validated by exact cyclotomic arithmetic in
   `data/cst-weight-state-exact-cyclotomic-v2.json`.

2. **Final-bit odd pairing.**  Completions differing only in the final bit
   cancel exactly at odd frequencies.  The surviving odd population is the
   critical terminal-one population.

3. **Critical/first-crossing terminal-bit bijection.**  At critical length,
   terminal-zero first crossings and terminal-one unpaired positive
   completions differ by one terminal bit and a constant inverse-residue
   shift.

4. **Concatenation correction law.**
   \[
   q_{PB}=3^{w_B}q_P+2^{|P|}q_B.
   \]
   Formally proved in `lean_cst/LeanCST/Correction.lean`.

5. **Affine descent-margin identity.**
   \[
   2^k(y-x)=q-(2^k-3^d)x.
   \]
   Formally proved in `lean_cst/LeanCST/Affine.lean`.

6. **Positive-path inverse-limit dichotomy.**  A counterexample either has a
   first coefficient crossing with the usual minimum-realizer obstruction or
   is coefficient-positive forever.  An ordinary positive integer realizing a
   coefficient-positive infinite parity word is divergent.

7. **Exponential completion-population lower bound.**  Every positive state
   admits all suffixes built from independent `11z` blocks, hence
   \[
   C_{r+n}(r,w)\ge2^{\lfloor n/3\rfloor}.
   \]
   The finite power arithmetic is Lean-verified; exact validation is in
   `data/cst-completion-lower-bound-110.json`.

8. **Ultimately periodic exclusion.**  No divergent positive Collatz
   trajectory has an ultimately periodic parity word.  Moreover, no positive
   integer realizes a coefficient-positive ultimately periodic infinite
   parity word.  Artifact: `data/cst-periodic-inverse-limit.json`.

9. **2-adic separatedness nucleus.**  Ordinary integers compatible modulo
   every power of two are equal.  Formally proved in
   `lean_cst/LeanCST/TwoAdic.lean`.

## Statements supported only by computation

1. Length-149 conditional Fourier mass weighting is anomalous, but no theorem
   connects it to rational-Dyck rigidity.

2. Low-frequency and density-scale Fourier coefficients show no blowup in the
   scanned range.  This is not a uniform mixing theorem.

3. Mechanical-boundary inverse-lift digits have density about \(0.536\) and
   longest zero run \(13\) through length \(512\).  This does not imply any
   asymptotic zero-run or realizer-floor theorem.

4. The boundary inverse limit is nonperiodic at observed precision.  This is
   expected but irrelevant unless an infinite theorem is proved.

## Active counterexample routes not yet excluded

1. **Aperiodic coefficient-positive branches.**  The mechanical boundary word
   is an explicit infinite survivor.  Its inverse limit may still be a
   positive integer; no proved result excludes it.

2. **Long finite zero-lift windows.**  Such windows correspond to unusually
   small ordinary realizers.  No theorem currently bounds their length or
   frequency.

3. **Critical-population degeneracy.**  The exponential `11z` completion
   bound does not apply to the exact-weight critical population \(F\), which
   can even vanish at some lengths.

4. **High-frequency resonances.**  Density-scale scans are scale-matched but
   not a covering theorem for all frequencies modulo \(2^L\).

5. **Nonuniform constants.**  Any asymptotic exponential-sum estimate with
   constants depending on cylinder state, weight excess, or layer arithmetic
   would be insufficient unless dependencies are explicit.

6. **Fourier/renewal logical gap.**  Fourier cancellation has not yet been
   proved to constrain the least inverse realizer.  The two frameworks share
   the same congruence lattice but no combined obstruction theorem exists.

## Invalid proof shortcuts to avoid

- Do not discard low-mass cylinders without a theorem forcing divergent
  trajectories to avoid them.
- Do not treat square-root-size Fourier coefficients as evidence of clustering;
  that is ordinary random scale.
- Do not treat inverse-renewal concatenation as chronological continuation
  after a coefficient crossing.
- Do not infer positivity of a suffix lattice path from positivity of the
  concatenated total path.
- Do not treat exact-record/rational-Dyck layers as Fourier-dangerous without
  a separate theorem; length 233 does not repeat the length-149 statistics.
- Do not claim Lean verification beyond the modules listed in
  `../LEAN_VERIFICATION.md`.

## Sharpest current open theorem

Prove that along every coefficient-positive infinite branch the inverse-lift
digits cannot eventually vanish.  Equivalently, prove that the least inverse
realizers do not stabilize.  The mechanical boundary branch is the canonical
test case.  Even unboundedness of its inverse realizers would suffice;
exponential growth is a stronger quantitative target.

## Additional proved adversarial obstruction: critical rigidity

The naive strongest cylinder-uniform odd-mixing statement is false.  All-one
prefixes at lengths \(r\) produce critical population exactly one at final
length \(K+1\), where \(2^K<3^r<2^{K+1}\).  The renewal depth grows linearly,
yet every odd conditional Fourier coefficient is a single unit-modulus phase.
See `data/cst-critical-rigidity.json` and `TRANSFER_OPERATOR_ANALYSIS.md`.

This does not refute all mixing approaches.  It forces any future theorem to
state whether it is mass-weighted, restricted to non-rigid states, or pathwise
along a fixed adversarial branch.  Low-mass dismissal remains insufficient
without a proof that divergent inverse-realizer paths avoid such cylinders.

## Universal critical-saturation rigidity

The critical rigidity obstruction is stronger than initially recorded: it is
not specific to all-one prefixes.  Every positive state \((r,w)\) has exactly
one critical completion at the length \(s+1\) determined by
\(2^s<3^w<2^{s+1}\).  Thus critical-normalized odd coefficients cannot
cylinder-uniformly decay to zero.  However, this does not refute weaker
bounds, length-averaged bounds, mass-weighted bounds, or bounds merely
controlled rather than contracting.  Those distinctions must remain explicit.

### Interpretation correction

The universal saturation theorem must not be overclaimed.  It refutes
critical-normalized decay, but because full completion populations grow at
least exponentially in renewal depth, the unit saturation coefficient is
exponentially small relative to the full population.  It therefore does not
refute population-normalized mixing.  The correct open question is which
normalization is actually required by the inverse-realizer obstruction.

## Critical-ratio asymptotic remains open

Exact strict-record ratios in `data/cst-critical-ratio-upper-records.json` do
not support a naive \(1/\sqrt k\) law.  The ratio \(F/C\) decreases through
the certified layers, but the \(\sqrt k\)-scaled ratio increases.  No decay
theorem has been proved.  Consequently population-normalized odd mixing cannot
yet be reduced to the trivial bound \(|S|\le F\), though that remains an
important potential route.

### Extended finite evidence favors no fast critical-mass decay

Through length \(2593\), \(F/C\) is still about \(0.14971\). Inverse-square-root
behavior is incompatible with the certified rows, and even logarithmic decay is
uncertain. A positive lower limit is a serious alternative. Therefore the
program must not assume that population-normalized odd mixing follows from
critical-population rarity; Fourier phase cancellation may be unavoidable.

## Critical-mass question resolved adversely to trivial mixing

`CRITICAL_MASS_ASYMPTOTIC.md` now gives a rigorous proof, using Doney's
published negative-drift first-passage asymptotic, that \(F/C\) converges to a
positive constant on strict upper-record layers.  The exact finite slow decay
was therefore not merely finite noise.  The combinatorial rarity route to odd
mixing is closed; phase cancellation is necessary.  This is still not a
negative theorem about Fourier coefficients themselves.

## Critical-mass question resolved adversely to trivial mixing

`CRITICAL_MASS_ASYMPTOTIC.md` now gives a rigorous proof, using Doney's
published negative-drift first-passage asymptotic, that \(F/C\) converges to a
positive constant on strict upper-record layers. The exact finite slow decay
was therefore not merely finite noise. The combinatorial rarity route to odd
mixing is closed; phase cancellation is necessary. This is still not a
negative theorem about Fourier coefficients themselves.

## Critical Fourier formulation corrected

An intermediate critical Fourier calculation used exact terminal weight rather
than the correct critical parent population.  That formulation has been
corrected in `CRITICAL_FOURIER_PHASE_AUDIT.md` and schema
`cst-critical-fourier/v2`.

Parseval imposes an exact lower bound: some nonzero critical Fourier
coefficient must be at least approximately \(\sqrt F\).  Thus square-root
normalized decay to zero is impossible, independently of arithmetic details.
The viable target is a constant-times-square-root upper bound or a precise
exceptional-frequency classification.

## Exact odd-spectrum energy prevents another overstatement

The odd-frequency root-mean-square critical Fourier coefficient is exactly
\(\sqrt F\).  Thus observations of very small median or low-frequency
coefficients cannot be interpreted as general mixing.  They force compensating
large coefficients elsewhere in the odd spectrum.  Any claimed cancellation
theorem must address spectral distribution, not just selected frequencies.


## Universal conditional odd-spectrum law

The exact critical odd-energy theorem is universal across prefix states: for
every nonzero conditional critical population, the mean squared odd-frequency
coefficient is exactly that population.  Thus critical-normalized RMS is one
by orthogonality.  See `CRITICAL_FOURIER_PHASE_AUDIT.md` and schema
`cst-critical-parseval/v2`.

## Power-of-three coherence falsifies random cancellation

Exact validation shows a population-normalized critical Fourier magnitude
\(0.3049\) at frequency \(3^{15}\) on the length-27 layer, and \(0.1770\) at
the corresponding \(r=3\) frequency on length 149.  This is not a failure of
Fourier analysis; it is a precise arithmetic endpoint-congruence channel.
However it conclusively rules out generic random-phase cancellation as a
uniform explanation.  Future claims must separate arithmetic resonance
frequencies from generic frequencies.
