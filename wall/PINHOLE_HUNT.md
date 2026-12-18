# Pinhole Hunt — micro-structure of realizers and champions (2026-12-19)

Status: exhaustive statistical/structural probe of the wall's *empirical* objects.
Bottom line up front: genuine new rigid structure found, but it is **circular**
(self-certifying) — it does not crack the wall. Documented so the structure is
banked and the circularity is understood, not re-discovered as false hope.

## 1. Super-uniformity / low-discrepancy of realizers (REAL, new)

For cone words of length N, the nonzero realizers (distinct seeds mod 2^N realizing
each word) are **strongly over-uniform** — they repel each other rather than
clustering randomly.

- chi-squared uniformity in 32 bins: chi2 ~ 4-5 vs ~32 for random (df~31).
  Massively *below* the random expectation = over-uniform, not clustered.
- KS discrepancy ~0.008 at N=14 vs ~0.037 random. ~5x lower discrepancy.
- spacing coefficient-of-variation ~0.7 (lattice=0, Poisson/random=1): partial
  structure, scale-invariant, NOT a rigid lattice.
- realizers are pairwise distinct (trivial: a realizer determines its own word,
  so distinct words give distinct realizers — injectivity is automatic).

## 2. The mechanism — and why it is CIRCULAR (the crux)

Verified exactly: for any length-N realizer r and any k<N,

    r mod 2^k  is itself a length-k survivor residue class.

(fraction 1.000 across all length-14 realizers reduced mod 2^8; the reductions
hit all 19 available length-8 survivor classes). This is WHY realizers repel:
their low bits are forced into the already-spread survivor classes. But this is
exactly the cone structure restated recursively — the survivor classes ARE the
realizer sets at smaller length. So the uniformity is **equivalent to** the
absence of clustering, which is equivalent to the absence of a persistent small
champion. It cannot certify itself. Using it to bound min_r is circular:
low discrepancy near zero holds IFF no small champion exists, which is the claim.

Corollary worth keeping: the champions are exactly the near-zero points where the
bulk repulsion breaks down. The wall lives entirely in the near-zero cluster, not
the bulk. The bulk is provably-ish uniform; the bulk is irrelevant to the wall.

## 3. Champion structure (REAL, new)

min_r is always one of 25 champions. Probing their arithmetic:

- **No 2-adic coherence**: consecutive champions differ by low powers of 2
  (v2 of difference mostly 2-3, occasionally 7). They are INDEPENDENT records,
  NOT nested refinements of a single converging 2-adic survivor. So there is no
  evidence of a coherent integer-approximating path to a divergent point in the
  champion sequence itself.
- mod 8: almost all champions are 7 mod 8 (a few 3 mod 8) — forced by the long
  initial odd run needed to survive (7 mod 8 => first two steps odd). Known, not new.
- mod 3: many champions divisible by 3. NOT settled as causal; likely a selection
  artifact (large survivors skew to specific residues). Weak single congruence —
  not exploitable even if real.

## 4. The frontier, reframed precisely

The inverse limit of the survivor sets is a nonempty Cantor-like set D in Z_2
(compactness; survivor set at level k has ~lambda^k classes, lambda~1.93).
**The wall is exactly the statement  D ∩ Z_+ = ∅**  (no positive integer is in the
2-adic divergent set). This is the integrality gap made concrete:

- D is measure-zero / dimension log(lambda)/log 2 < 1 in Z_2 — but a single point
  is dimension 0 too, so dimension cannot exclude integers.
- integers are dense in Z_2, so no measure/topology argument can exclude them.
- the ONLY thing that can exclude integers from D is a constraint that uses actual
  integer magnitude/integrality essentially — which no existing tool does (banked
  in EXPLOIT_LEDGER.md).

This is the sharpest known formulation of exactly what must be proved.

## 5. Honest verdict

No pinhole crack found. Every empirical object (uniformity, champion congruences,
2-adic tree) either is circular (self-certifying) or is a selection artifact. The
uniformity result is genuine new micro-structure and is banked here, but it is a
restatement of the wall, not a lever on it. The problem reduces to a single clean
target — show the 2-adic divergent set D contains no positive integer — which is
precisely as hard as the conjecture and requires a theorem that does not yet exist.
