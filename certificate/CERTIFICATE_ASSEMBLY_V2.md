# Certificate assembly v2 — the post-Tarasov roadmap (2026-12-21)

The certificate for the stochastic model (cocycle marginals, NOT deterministic
Collatz) after round-4 verification and the Tarasov literature hit. This
supersedes the older uniformity framing: the problem is now a finite list of
bounded tasks, each with an identified source or proof shape. Nothing here is
a proof yet — but every gap is now narrow, named, and checkable.

## The object (unchanged)

Certificate consumes `ET_L = Z_L/C_L` at record lengths L = k-1-s, pinned
endpoints at O(1) clearance, position-local phase twist a(v) = exp(-i(pi/18)
3^{-v}), and needs effective convergence |ET_L - e0| <= K/L summed over the
geometrically-sparse record tail (increment exponent must exceed 1; measured
2.0 floored at 2.0 under C8).

## The four layers and their status

### Layer 1 — untwisted pinned kernel expansion: SOURCE FOUND
Tarasov arXiv:2610.33612 Thm 1 (verified real, exact regime):
pinned killed-kernel expansion in powers U_j(x,y)/n^{j+1/2}, leading term
factorized `2 V(x) V*(y) / (sigma^3 sqrt(2pi))`, uniform in x,y near the
boundary, remainder `O((1+min(x,y))(x+y)^{r+2} n^{-(r+4)/2} log^? n)`.
  - relative corrections integer powers 1/n — matches our numerics exactly
    (rms 1e-9 integer fits vs 50-100x worse half-power fits)
  - Bernoulli increments have all moments -> expansion to arbitrary order
  - truncating after the 1/n term: relative remainder O(n^{-3/2} log^2 n),
    FASTER than the 1/n the certificate needs. PRECISION GAP CLOSED IN
    PRINCIPLE.
  VERIFIED NUMERICALLY independent of the paper: rank-1 factorization exact,
  V- linear for skip-free-descending walks, V+ nonlinear — consistent with
  Tarasov's harmonic-function normalization V(x) = -E[S_tau].
  REMAINING (task T1): extract EFFECTIVE constants for the Bernoulli case.
  The method is Petrov-Edgeworth conversion — effective-in-principle;
  constant extraction is bounded labor, not research.

### Layer 2 — uniformity in the slope family: BOUNDED PROBLEM
The centered Bernoulli walk in normalized coordinates has increments bounded
by 1, lattice spacing exactly 1 (not 1/k — GPT's key observation, verified),
variance bounded away from 0 for p in compact sets. All constants enter
through moments, uniformly bounded in the family. The ONLY k-dependence is
the lattice offset frac(-nq/k) relative to the boundary — pure arithmetic,
no analysis. REMAINING (task T2): a bounded verification that Tarasov's
constants are uniform in the family — no new mathematics expected. NOTE:
Tarasov's Remark 5 flags the shifted-lattice case as involving "an
oscillation" requiring separate treatment — that oscillation is exactly our
arithmetic factor, controlled by Layer 3.

### Layer 3 — the arithmetic (lattice-offset oscillation): MECHANISM VERIFIED
Record-locking: along certificate lengths frac(L rho) converges (verified,
both families, limit matches theory); the oscillation factor converges
instead of oscillating; residual variation absorbed into the 1/n term.
CONTROL EXPERIMENT verified: at non-record lengths of the same size the
pinned kernel value jumps 1.33-1.41x — the oscillation is real and large
off-record, absent on-record. REMAINING (task T3): write the rigorous
argument coupling the boundary-lattice positions to the expansion — the
finite boundary agreement at records (Lemma BC) + perturbation for the
probability/altitude shifts (GPT section 4 gives the elementary estimates:
pathwise displacement <= L|p_k - gamma|, twist-product Lipschitz bounds).
Bounded careful writing, some real delicacy in the reverse-direction windows.

### Layer 4 — the twist: STRUCTURE VERIFIED, analysis remaining
Numerically verified (certificate/verify_twist.py): the twisted/untwisted ratio
converges with integer-power 1/n corrections (int fits beat half-power 8-13x),
exactly the certificate structure. The Duhamel/Khasminskii architecture
(GPT round-4 Q2) gives the proof shape: position-local summable insertions
controlled term by term, boundary-layer factorization. REMAINING (task T4):
the effective insertion bounds using the now-effective untwisted kernel —
needs Layer 1 constants first.

## What is NOT needed (definitively)
  - irrationality measure of log2/log3 — nowhere in the chain
  - uniform-over-all-lengths statements — only record-locked lengths sampled
  - kernel-method singularity analysis — bypassed entirely (the co-dominant
    singularity obstruction is circumvented, confirmed correct by GPT)
  - closed forms for pinned counts — only effective asymptotics consumed

## Critical path
T1 (effective constants from Tarasov's chain) is the bottleneck everything
else waits on. Then T2 verification, T3 careful writing, T4 insertion bounds.
Estimated character: weeks of careful extraction/proof-writing for an expert,
not years. No research-level obstruction identified — but constant extraction
in Edgeworth-type chains is notoriously fiddly and the honest risk is that
T1's labor is heavy, not that it's impossible.

## Honest status of the certificate even if completed
It certifies the stochastic model — frequency-family marginals of the cocycle
process — NOT deterministic Collatz orbits. The wall (positive integer
realizers / divergent trajectories) is untouched and now certified-hard.
