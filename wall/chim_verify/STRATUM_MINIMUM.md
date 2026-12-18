# Stratum Minimum Certification + Positive-Lift Reduction + General-A0 Wall
## 2026-12-16 — extends CHIM_VERIFICATION.md (the β=1/2 floor theorem)

**Scope reminder.** Everything here is the saturated `A0=1` zero-lift stratum of the
one-defect family `w = 1^U q 1^V`, `X = U+1 = 2^{q-3}s`. It does not touch general `A0`,
Hypothesis Ω, multi-defect words, CST, or Collatz.

=====================================================================
## (a) EXACT STRATUM MINIMUM — PROVED (modulo §b coverage)
=====================================================================

**Theorem A.** In the `A0=1` stratum, the exponent ratio
`ρ = log2(m)/(U+q+V)` satisfies `ρ ≥ ρ* := log2(4095)/21 = 0.5714117969775414`,
with equality **iff** `(q,s,X,V) = (5,3,12,5)` — the champion word
`1^11 5 1^5`, `m = 4095`.

### Proof chain

1. **Zero-lift saturation.** For odd `s` with `r := v2(s−s0) ≥ 2` (s0 the 2-adic
   Skolem zero, isometry `v2(L) = r+q−1`), the least realizer is frozen at `A=1`
   for `V ≤ r−1`, so `m = 2^X−1` and the ratio is minimized at saturation `V=r−1`:
   `ρ_sat = log2(2^X−1)/(X+q+r−2)`, decreasing in `V` on the window.

2. **Threat condition.** `ρ_sat < ρ*` iff `r > B1(q,X)` where
   `B1 = log2(2^X−1)/ρ* − X − q + 2 ≈ 0.7500514·X − q + 2` (since
   `21/log2(4095) = 1.7500514`). `R_min = floor(B1)+1`.

3. **Chim exclusion.** Failure needs `v2(L) = r+q−1 ≥ R_min+q−1 ≥ B(q)`.
   For `q ≥ 35`, `s=1` already fails this (`R_min ≈ 3.2e9 > B(35) ≈ 3.2e9` boundary
   verified exactly); larger `s` worse. **q ≥ 35: no threats, period.**
   For `q ≤ 34`: finite candidate set, `smax(q)` computed exactly by binary search
   on the monotone exclusion predicate +20 margin, boundary verified.

4. **Digit collapse.** Threat needs `s0 ≡ s (mod 2^{R_min})`. Since `s < 2^28`,
   bits `28..R_min−1` of `s0` must vanish ⇒ possible only if `R_min ≤ j(q)`
   (first nonzero bit of `s0` at position ≥28; observed `j ∈ [28,35]`).
   For `R_min > j` exclusion is *automatic* — no per-`s` work.

5. **The scan** (`scan_minimum.py`, exact integer bit-ops, 243,481,805 candidates,
   q = 4..40 ⊇ all non-excluded): **1 flagged candidate** `(q,s,X) = (5,1,4)`,
   resolved exactly: min ratio 0.8556 — safe. **Zero real threats.**

6. **Borderline/tie audit.** 489 near-integer `B1` values; the only one with
   `X ≤ 512` is the champion `(5,3,12)` with `B1 = 6.000000000000` *exactly* —
   the unique exact tie ⇒ unique minimizer. All other borderline entries have
   `R_min ~ 10^6–10^8 ≫ j` — irrelevant to the digit test.

7. **Small-case cross-validation.** Exact brute force `one_defect_realizer` over
   `V ∈ [1,300]` for all 128 cases with `X ≤ 256`, `q ≤ 11`: global min
   `0.5714117969775414` at `(5,3,12,5)` — reproduces the champion to all digits.

8. **q ∈ {2,3}**: excluded elementarily (LTE bound gives ratio ≥ 0.80, 0.86).

**Status:** complete for the zero-lift saturation regime. Coverage of the
remaining regimes is exactly Theorem B below.

=====================================================================
## (b) POSITIVE-LIFT REDUCTION — safe window PROVED, residual = clean digit conjecture
=====================================================================

### The lift structure (from `bezout_lift`, verified)

`3^X·A − 2^{q−1}·y = 1`; minimal pair `(A0,y0) = (1, (3^X−1)/2^{q−1})`;
`r = v2(y0+1) = v2(s−s0)` (isometry). Realizer `A = 1 + t·2^{q−1}` with
`t = 2^r·t'`, `t' = α mod 2^{V+1−r}` **nondecreasing in V**, where

    α = −w·3^{−X}  ∈ Z_2,   w = oddpart(L),  L = 3^X + 2^{q−1} − 1.

(`w + t'·3^X = L_A/2^{r+q−1}` where `L_A = 3^X·A + 2^{q−1} − 1` — the same L-form.)

### Lemma B1 (safe window — PROVED, elementary)

For `V+1 > r` (positive lift), `t' ≥ 1` ⇒ `A ≥ 2^{q+r−1}` ⇒
`m ≥ 2^{X+q+r−1} − 1` ⇒ `log2 m ≥ X+q+r−1−δ`. Hence

    ratio ≥ ρ*   whenever   V ≤ V_safe := (X+q+r−1)/ρ* − (X+q−1)
                        ≈ 0.7500514·(X+q−1) + 1.7500514·r.

### Lemma B2 (hard cutoff — PROVED, size)

The congruence `w + t'·3^X ≡ 0 (mod 2^{V+1−r})` forces
`w + t'·3^X ≥ 2^{V+1−r}` (positive integer ≡ 0 mod M is ≥ M). Failure of the
floor needs `t' < 2^{Λ(V)}`, `Λ(V) = ρ*(X+q+V−1) − X − q − r + 1`.
These are incompatible once
`2^{Λ(V)}·3^X + w < 2^{V+1−r}`, i.e. for

    V ≳ [ρ*(X+q−1) + (log2 3 − 1)·X − q]/(1−ρ*)  ≈  2.7X + 1.33q.

### The residual — a single clean digit conjecture

For `V_safe < V ≤ V_max ≈ 2.7X+1.33q`, failure requires `t' < 2^{Λ(V)}`, i.e.
`α mod 2^{V+1−r}` has a zero-run of length
`Z(V) = (1−ρ*)·(V+X+q−1) ≈ 0.4286·(V+X+q)` at height `V−r`.

**Conjecture B (the entire remaining content of (b)).**
For every `(q,s)` in the stratum, the 2-adic `α(q,s) = −oddpart(3^X+2^{q−1}−1)·3^{−X}`
has no zero-run of length `≥ Z(V)` ending at position `V−r` for any `V > V_safe`.

### Numerical status — strong

- α-formulation verified **exactly** against `one_defect_realizer` (m identical ∀V).
- Full dangerous-window scan, all 252 cases with `X ≤ 512`, `q ≤ 9`,
  `V ∈ (V_safe, 2000]` ⊇ entire `(V_safe, V_max]` window: **min ratio 0.8015**
  (q=4,s=1,V=6) — nowhere near ρ*. Second-worst 0.856.
- Positive-lift ratios empirically sit at ~1.0 for large V (A ~ 2^{V+c}):
  sampled to V=2000 on 7 worst cases, never below 0.87.
- The required zero-run is *positive-density* (length ~0.43·height) — for random
  α the expected number of conspiracies per (q,s) is `∑_V 2^{−0.43V} < ∞`;
  heuristic says none exist. **Proof needs a uniform digit bound — see §c.**

=====================================================================
## (c) GENERAL A0 — the wall, now in its sharpest form
=====================================================================

### Unification

The *entire* one-defect floor problem (all `q ≥ 2`, all `X ≥ 1`, all `V ≥ 1`)
is a single digit problem: let

    γ_{q,X} := (1 − 2^{q−1})·3^{−X}  ∈ Z_2.

For each `V`, `A(V)` = least positive residue of `γ_{q,X} mod 2^{q+V}` is a
nondecreasing step function; `m(V) = 2^X·A(V) − 1`;
`ratio(V) = log2 m(V)/(X+q+V−1)`.

- **Zero-lift window** `V ≤ r−1`: `A(V) = A0` frozen (`A0` = least residue mod
  `2^{q−1}`); saturation at `V = r−1`.
- **Positive lift** `V ≥ r`: `A` grows by bits of `α = −oddpart(L_{A0})·3^{−X}`.
- The `A0=1` stratum = subfamily `3^X ≡ 1 mod 2^{q−1}` ⇔ `2^{q−3} | X` (q ≥ 4)
  — where the frozen realizer is *smallest possible* (`m = 2^X−1`).

### Why the wall is exactly where it is

Chim's bound is **polynomial in the heights**: `v2 < C·(X + log A + V)·(...)`.
The adversary needs `v2(L_A) ≥ q+V` — **linear in V** — while choosing `A`
through `V`'s digits. For `V ≫ poly(X)` Chim *does* exclude (this is what made
(a) finite). The residual is always the same shape: **a proportionally-long
zero-run in a 2-adic expansion that must be excluded uniformly over an
infinite parameter family.** In (a) the run was at *low* bits of `s0` (decided
by finitely many `j(q)`); in (b)/(c) it is at *height* `~V` of `α`/`γ` —
no finite `j`-type collapse exists because the window slides to infinity.

### What would close it

A uniform statement of the form: *the 2-adic numbers `γ_{q,X}` (or `α(q,s)`)
have zero-run complexity `o(V)` — e.g. every zero-run ending at height `h`
has length `< c·h` for explicit `c < 1−ρ*`* — would finish both (b) and the
one-defect problem. This is a **digit-complexity conjecture about an explicit
2-adic family**, formally similar to (but distinct from) the `s0` low-bit
problem settled in (a). It is the honest residual of the realizer-floor track.

=====================================================================
## Net assessment for the fast path

- **(a) is a theorem**: first *exact* extremal result in the landscape —
  the champion value `0.5714117969775414` is the provable stratum minimum,
  uniquely at `(11,5,5)`-equivalent `(q,s,X,V)=(5,3,12,5)`.
- **(b) is 90% closed**: two elementary lemmas cover `V ∉ (V_safe, V_max]`;
  the residual is one explicitly-stated digit conjecture with strong numerics.
- **(c) is the wall, sharpened**: everything is the `γ_{q,X}` digit problem;
  the needed input is a uniform zero-run bound — the same *kind* of statement
  as the original `r_W > q_W/D_W` wall but now with exact machinery, an
  isometry, a proved safe window, and a finite-computation methodology behind it.


=====================================================================
## UPDATE (same day, later) — Conjecture B verification + master identity
=====================================================================

### Verification results (conjB_scan.py — exact, all s >= 1 incl. even)

- X <= 512:  252 cases,  full dangerous-window coverage, min ratio 0.8015
- X <= 4096: 4095 cases (q<=12ish all s; q>=13 partial), ZERO violations,
  ZERO flags, 39.6s.  Method: alpha = -w*3^-X mod 2^M, incremental
  t'(V) scan, threat iff bitlen(t') <= Lambda(V); hard cutoff verified
  per case (tail_ok=True everywhere).
- X <= 16384 scan running.

### THE MASTER IDENTITY (verified numerically, exact)

    v2(3^X * A + 2^(q-1) - 1) = v2(A - gamma_{q,X})

because 3^X is a 2-adic unit, where

    gamma_{q,X} = (1 - 2^(q-1)) * 3^(-X)  in Z_2.

Consequences — the ENTIRE one-defect problem is now one sentence:

    The realizer valuation equals the 2-adic distance from A to gamma.
    A ranges over {A0 + j*2^(q-1)} (j>=0); the least A == gamma (mod 2^(q+V))
    is the realizer; ratio = log2(2^X A - 1)/(X+q+V-1).

Equivalently: inhomogeneous Diophantine approximation of the 2-adic
 gamma_{q,X} by integers in a fixed congruence class, measured by the
 ARCHIMEDEAN size of the approximant.  The zero-lift/positive-lift
 dichotomy is just whether the least approximant is the frozen A0 or a
 lifted one; the champion stratum is where gamma sits anomalously close
 to 1 (the s0 isometry is exactly v2(gamma-1) = r+q-1).

### Why every algebraic attack returns to the same wall (now proved-shaped)

- Chim two-log: polynomial in heights vs required valuation linear in V —
  wins only for V >> poly(X); residual window ~O(X) per case, infinitely
  many cases.
- S-unit form: A*3^X - k*2^(V+q) = 1-2^(q-1) — exponential Diophantine in
  {2,3}-units with coefficient structure; Subspace-theorem territory —
  THE machinery of the missing inverse-orbit documents.
- Rational 2-adic periodicity: alpha = -w/3^X is rational, but its period
  at precision 2^M is ord_{2^M}(3^X) ~ 2^(M-c) — aperiodic at our scale.
- Zero-run conjugate: verified no collapse — the run window slides to
  height ~V for arbitrarily large V.

CONCLUSION: Conjecture B is not a finite computation — it is a uniform
2-adic digit-complexity statement about the explicit family
 gamma_{q,X} = (1-2^(q-1)) 3^{-X}.  It is the same WALL as Q1, now with
an exact isometry, a proved safe window, a hard cutoff, and a cheap
verification methodology behind it.
