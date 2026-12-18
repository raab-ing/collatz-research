# Cycle-Lemma / Rational-Slope Investigation — C(L,w0) at certificate records

**Date:** investigation for Route A bypass attempt.
**Question:** does the pinned positive-path count `C(L,w0)` (equivalently the
killed-walk bridge survival `C(L,w0)/binom(L,w0)`) admit an EXACT or
near-exact formula at the certificate records via rational-slope / cycle-lemma /
Dvoretzky–Motzkin / rational-Catalan / determinant machinery — bypassing the
fluctuation-theory survival bounds (R1–R3)?

**ANSWER: NO — decisively, both numerically and structurally.**  The naive
cycle-lemma guess is off by ~30–60×; the general "exactly S positive cyclic
shifts" claim is *false* for our step multisets; every classical exact
enumeration that exists (rational Catalan, Bizley/Grossman, kernel-method GF,
quasi-polynomial) either applies only to a *different* endpoint regime or is
itself a complicated sum, not a closed form.  The count is a genuine
meander/quasi-polynomial whose asymptotics require singularity analysis —
i.e. the fluctuation theory Route A already uses.  Details below.

---

## 1. Exact setup (verified)

Record `(k,d)`: `k=ceil(d·alpha)`, `d/k` best rational approx to `rho=1/alpha`
from below, `gcd(d,k)=1`.  Gap `s`: `L=k-1-s`, `w0=d-2`.

`C(L,w0)` = # sequences of `L` steps {stay `w→w`, up `w→w+1`} from `w_0=0`
with `w_t·alpha>t` for `t=1..L` and `w_L=w0`.  At records Lemma BC makes the
irrational boundary coincide with the rational one `k·w_t>d·t`.

**T-coordinates** `T_t=k·w_t-t·d`: steps `{stay:-d, up:+(k-d)}`, killed at
`T<=0`, endpoint `T_L=d(s+1)-2k>0` (`~0.5k` for `s=3`).  Every path to `w0`
has `w0` up-steps, so `#sequences = binom(L,w0)` and
`C(L,w0)` = # arrangements of the multiset `{+(k-d)×w0, -d×(L-w0)}` with all
partial sums `>0`, total sum `T_L`.

**(a,b)-coordinates** `(a,b)=(#stays,#ups)`: `C(L,w0)` = # NE-paths
(steps `(1,0),(0,1)`) from `(0,0)` to `(A,B)=(q-s+1,p-2)` staying strictly
above the line `q·b=p·a`, where `p=d, q=k-d` (coprime).  Verified
bit-for-bit against the w-coordinate DP for `(149,94),s=3` and `(27,17)`.

Exact integer DP (`scratch/cycle_lemma/exact_dp.py`, `ab_coords.py`) was
validated against brute-force enumeration for `k=27` (`s=3,4,5`) — exact match.

## 2. The naive cycle-lemma formula — REFUTED

**Candidate:** `C(L,w0) = (T_L/L)·binom(L,w0)`, i.e. survival `= T_L/L`.

| record | s | L | T_L | survival (exact) | surv·L | T_L/L | surv/(T_L/L) |
|--------|---|---|-----|------------------|--------|-------|--------------|
| (27,17) | 3 | 23 | 14 | 1.041e-01 | 2.394 | 0.609 | 0.171 |
| (149,94) | 3 | 145 | 78 | 1.704e-02 | 2.470 | 0.538 | 0.032 |
| (233,147) | 3 | 229 | 122 | 1.081e-02 | 2.475 | 0.533 | 0.020 |
| (233,147) | 8 | 224 | 857 | 5.868e-02 | 13.144 | 3.826 | 0.015 |

The actual survival is `~U_s/L` (`U_3≈2.47`, matching the doc's measured
values) — the naive formula overestimates by a factor that *grows* with `k`
(ratio `surv/(T_L/L)` shrinks `0.17→0.02→0.015`).  `T_L/L` is `O(1)` while the
true survival is `O(1/L)`.  **The formula is not even asymptotically right.**

## 3. Why the cycle lemma cannot apply (theory)

The hoped-for mechanism was: "multiset of integer steps summing to `T_L>0` ⇒
exactly `T_L` of `L` cyclic shifts are positive ⇒ `C=(T_L/L)·binom`."

**This is false for general integer multisets.**  Raney's lemma gives
"sum `=1` ⇒ exactly `1` positive cyclic shift"; the "sum `=S` ⇒ `S` shifts"
generalization is *not* a theorem.  Explicit counterexample
(`scratch/cycle_lemma/cycle_counterexample.py`):

- Multiset `{+2,+2,-1,-1}`: `n=4, S=2, N=6`.  Positive arrangements `=2`,
  but `(S/n)·N = 3`.  Per-arrangement positive cyclic shifts are `1` or `2`
  (not constantly `S`), so no constant fraction works.
- Our *exact* step type `{+2×u, -3×v}`: `{+2×4,-3×2}` gives `S=2,n=6,N=15`,
  positive arrangements `=3`, `(S/n)N=5`.  Mismatches whenever `S>=2`.
- Matches occur only for `S=1` (Raney) or `S=0` or coincidences.

The number of positive cyclic shifts of a sequence equals the number of
*strict minima* of its lifted walk — which varies arrangement by arrangement.
Only for special step sets (e.g. `{0,+1}` ballot/`{-1,+1}`) is it constant.

**Even the nicest case fails:** for the skip-free-downward Łukasiewicz-type
walk `{-1,+q}` (`p=1`), tabulated meander counts (`luk_test.py`) give
`K/U` ratios `0.125–1.0` with no clean pattern — no fraction-of-binom form.

## 4. What the literature says (all consistent with the negative)

- **Rational Catalan `Cat(p,q)=(1/(p+q))binom(p+q,p)`** counts *excursions*
  of the `{-p,+q}` walk returning to `0` staying `>=0` — verified exactly
  (`images.py`: `p=2,q=3→2; 3,4→5; 2,5→3; 3,5→7; 4,5→14; 5,7→66` all match).
  Our endpoint `T_L=d(s+1)-2k>0` is *off* the boundary — not an excursion.
  `Cat(17,10)=312455 ≠ C(23,15)=51033` for record `(27,17),s=3`.
- **Bizley/Grossman formula** counts paths `(0,0)→(an,bn)` staying weakly
  above `y=(a/b)x` — endpoints *on* the line.  Ours is off-line by `T_L>0`,
  and even the on-line formula is a sum over integer partitions (exp-many
  terms), not a closed form.
- **Kernel method (Banderier–Wallner, Banderier–Flajolet):** for paths above
  a rational slope the bivariate GF is *algebraic*; counts are coefficients
  extracted via kernel roots — a finite but `~p+q~k`-term sum requiring
  singularity analysis = fluctuation theory.  No shortcut.
- **Quasi-polynomial (Ehrhart):** `count_above(A,B)` for fixed slope is a
  piecewise quasi-polynomial in `(A,B)` — verified numerically (e.g. slope
  `2/3`, `B=6`: `48,95,161,227,293,293` — polynomial then saturation).
  Not a single closed form.
- **Determinant / Karlin–McGregor / LGV:** requires a Weyl-invariant step set
  or a lattice-preserving reflection.  The T-walk steps `{-p,+q}` are
  asymmetric (`-p→+p`, `+q→-q` under `T→-T`), and reflection across the
  rational line `qb=pa` does *not* preserve `Z^2` (needs `(p^2+q^2)|2(pa-qb)(p,-q)`).
  The only lattice-preserving affine maps are translations by `(q,p)` —
  abelian, no alternating formula.  The affine-Weyl image series
  `Σ_j(-1)^j U(0→h+jM)` was tested for periods `M∈{p,q,p+q,2(p+q),…}` — no
  match (`image_search.py`); terms grow, series diverges.

## 5. Structural facts worth recording

- **strict = weak for record endpoints.**  On-line lattice points are
  multiples of `(q,p)`; our endpoint `(A,B)=(q-s+1,p-2)` has `A<q`, `B<p`, so
  the only reachable on-line vertex is the origin (start).  Hence
  `T_t>=1 ∀t>=1` ⟺ `T_t>=0` — strict and weak meander counts coincide
  *exactly* for every record and every `s>=3` (verified `s=3..10`, `k<=65`).
  This connects the problem to the *weak* rational-Dyck literature but does
  not produce a formula.
- **Endpoint is one period minus `(s-1,2)`:** `(A,B)=(q,p)-(s-1,2)`, i.e.
  near the first on-line lattice point `(q,p)`, at lattice-distance `s+1`.
  The "distance" `T_L~0.5k` is large, so no bounded-width decomposition.
- The count depends only on `(A,B,p,q)` — **not** on whether `(k,d)` is a
  record.  Record-ness only enforces irrational=rational boundary (Lemma BC).

## 6. Conclusion for Route A

There is **no exact or near-exact closed form** for `C(L,w0)` at the records
via cycle-lemma / rational-Catalan / Raney / Dvoretzky–Motzkin / determinant
machinery.  The object is a genuine rational-slope meander (equivalently a
`{-p,+q}` integer walk bridge staying positive) whose count is a
quasi-polynomial / algebraic-GF coefficient; its `~U_s/L` survival law is
exactly the fluctuation-theory content Route A's R1–R3 program is designed to
prove.  **The bypass does not exist** — the fluctuation bounds are necessary,
not an artifact of a missing trick.

The only "exact" characterizations available are themselves non-elementary:
(a) the algebraic kernel-method GF (coefficient = finite but `~k`-term sum,
still needing singularity analysis); (b) the quasi-polynomial/Ehrhart
representation; (c) the Spitzer/Wiener–Hopf GF factorization already in the
Lean development (convolution, not closed form).  None yields the uniform
`O(k^{-γ})` certificate bound more cheaply than the fluctuation approach.

### Reproduce
Run from `F:/.dev/math`:
```
python scratch/cycle_lemma/exact_dp.py        # DP + brute-force validation
python scratch/cycle_lemma/test_cycle.py      # naive formula refutation table
python scratch/cycle_lemma/ab_coords.py       # (a,b)-coordinate equivalence
python scratch/cycle_lemma/cycle_counterexample.py  # cycle-lemma counterexamples
python scratch/cycle_lemma/images.py          # rational Catalan excursions
python scratch/cycle_lemma/luk_test.py        # p=1 meander counts (no closed form)
python scratch/cycle_lemma/image_search.py    # affine image-series search (fails)
python scratch/cycle_lemma/final_table.py     # survival vs candidates
python scratch/cycle_lemma/qp_check.py        # strict=weak + quasi-polynomial
```
