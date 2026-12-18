# Certificate k-uniformity — the record-locking mechanism and the precise proof target

2026-12-21. Consolidation of the certificate attack after the round-3 review.
This document records a NEW mechanism discovery (record-locking) that explains
the empirically-observed clean expansions, and states the exact remaining proof
obligation in its sharpest form.

## 1. The object, restated exactly

At record (k,d) the certificate consumes `ET_L = Z_L/C_L` at `L = k−1−s`,
`w0 = d−2`, over pinned paths `0 -> w0` with steps {0,+1} staying
`w_t ≥ ⌊td/k⌋+1`. By Lemma BC, `⌊td/k⌋ = ⌊tγ⌋` for all `t ≤ k` — so the
boundary the paths actually see IS the irrational boundary. The object is
exactly the irrational-boundary pinned count at (L, w0); the record structure
enters only through the linkage of (L, w0) to the convergent (k, d).

## 2. Why there is no arithmetic oscillation — the record-locking mechanism (NEW)

The pinned LLT for an irrational-slope boundary generically carries an
almost-periodic modulation `A(frac(L·rho))` (the sawtooth of the boundary
lattice positions; verified in `archive/scratch/gf_route/oscillation_decay.py` —
±2% at constant amplitude, corr +0.88 with frac(L rho)). This is the
"arithmetic term" that blocked effective singularity analysis and forced the
Diophantine detour (alternating CF series, `mu(log2/log3) < 3`).

DISCOVERY: along the certificate length sequence `L = k−1−s` with k running
through the fractional-part records, `frac(L·rho)` CONVERGES to a constant.
Verified numerically:

    s=3: lower records (theta_k -> 0+): frac(L rho) -> 0.47628 from above
         upper records (theta_k -> 1-): frac(L rho) -> 0.47628 from below
         limit = frac(-(s+1) rho) exactly as predicted (frac(k rho) -> 0 mod 1)

Mechanism: `frac(L rho) = frac(frac(k rho) - (s+1) rho)`; along records
`frac(k rho) -> 0` (mod 1), so `frac(L rho) -> frac(-(s+1) rho)`, a constant
depending only on s. Hence the oscillation factor `A(frac(L rho))` converges
to a constant — it does not oscillate along the certificate sequence at all.
The residual variation is `O(theta_k)` which is polynomially small in k
(`theta_k ~ k^{-B+1}` worst case), i.e. it is ABSORBED into the `a1/L`
correction rather than constituting a separate uncontrollable term.

This explains rigorously-shaped why the integer-power expansion
(q15 = a0 + a1/L + a2/L^2, rms 5e-10) exists: the certificate sequence never
sees the oscillation because it is locked to the convergent lattice.

## 3. The exact enumeration anchor (round-3 theorem)

At exact record length the counts are exactly rational Catalan
(`EXACT_RECORD_ENUMERATION.md`): `(1/k)C(k,q)` with effective all-orders
Stirling expansions and no Diophantine input. The certificate lengths
`L = k−1−s` sit slightly off the anchor, so the anchor does not close the
problem by itself — but it demonstrates the per-record objects are exactly
algebraic-combinatorial.

## 4. THE precise remaining proof obligation (sharpest form)

Prove an effective pinned local limit theorem for the irrational-slope
killed walk in which the arithmetic dependence is EXPLICIT:

    q_L(0, x_L) = L^{-3/2} · A(frac(L rho)) · (a0 + a1/L + O(L^{-2}))
    (and the same for the twisted z_L),

where `A` is an effectively-computable bounded factor and all constants are
effective. Record-locking then does the rest: along the certificate sequence
`A(frac(L rho)) -> A_s` with error `O(theta_k) = O(L^{-1})`-or-better,
absorbed into the a1 term. Alternative formulation: uniform-in-k effective
asymptotics of the rational-slope meander kernel along the convergent slope
sequence — equivalent by Lemma BC.

Either form is a bounded research problem in fluctuation theory / lattice-path
asymptotics. The twist is position-local and summable (`|a(v)-1| = O(3^{-v})`),
a perturbation problem over the untwisted ensemble.

## 5. What is NOT needed

  - `mu(log2/log3) < 3` strict — NOT needed. The Diophantine condition was
    only ever needed to control the oscillation uniformly over ALL lengths;
    the certificate never samples all lengths, only the record-locked ones.
  - Exact closed forms for the off-anchor pinned counts — verified absent
    (no simple ballot-type ratio; archive/scratch/ballot_probe.py) — but also not
    needed, since only effective asymptotics are consumed.

## 6. Open questions suitable for external review (round-4 candidates)

  (a) Literature: effective LLTs for lattice meanders below irrational lines
      with EXPLICIT almost-periodic factors — does anything in
      Banderier-Wallner / Denisov-Wachtel / lattice-paths-below-rational-slope
      work come uniform in the slope denominator? Bizley-type exact formulas?
  (b) Uniformity of the kernel-method singularity analysis in k for the
      rational record family: the k subdominant singularities sit on one
      circle (kernel coalescence u^k = const); do their amplitudes decay
      fast enough? Any known estimates?
  (c) Effective perturbation theory for diagonal position-local twists of
      killed-walk transfer operators (the Z_L object).


## 7. Direct numerical confirmation: the control experiment (2026-12-21, same day)

The numba DP (`archive/scratch/big_record_probe.py`) reproduces the record-locked
values exactly and exposes the arithmetic factor directly:

    certificate lengths (proper records):
      k=485:   q15=1.54688  frac(L rho)=0.47721   [matches gf memo 1.5469]
      k=1054:  q15=1.54836  frac(L rho)=0.47624
      k=2593:  q15=1.55026  frac(L rho)=0.47713
      k=24727: q15=1.55027  frac(L rho)=0.47630   [limit 0.476281 to 5 digits]

    CONTROL � same DP at NON-record lengths of similar size:
      k=4117:  q15=2.06722  frac(L rho)=0.01408   frac(k rho)=0.538 � NOT a record
      k=15391: q15=2.18446  frac(L rho)=0.11612   frac(k rho)=0.640 � NOT a record

The non-record values are 1.33x-1.41x the record values: the arithmetic factor
A(frac(L rho)) has amplitude at least +/-35% in q15 (not merely +/-2% as in
the free-count oscillation), and the record-locked sequence sits at ONE point
of that oscillation, converging cleanly. This is the strongest possible
empirical confirmation of the record-locking mechanism: the oscillation is
real, large, and entirely absent along the certificate sequence.

Numerics caveat: DP corruption beyond length ~30000 (AGENTS.md) means the
k=301994 extension requires cross-validated arithmetic before use; lengths
through k=24727 are within the validated range.
