# SIZE-SEPARATION INDUCTION — **REFUTED** (postmortem below)

**Status: DEAD — fatal circularity + false height lemma.** The mechanism
(identity, separation inequality) is verified, but the induction cannot
bootstrap: it requires a strictly stronger bound at level `N−B ≈ N` than it
concludes at `N`, and the max-height premise `hmax = O(√B)` is **false** —
the true extreme height is `(1−γ)B`, linear. See "Postmortem" at the end.

## The mechanism

`SB(N,B) = #{x < 2^B : τ_PSC(x) ≥ N}`.  `min_r(N) > 2^B ⟺ SB(N,B) = 0`.

**Verified identity** (exact, cross-checked `SB(26,14)=248` two ways):

```
SB(N,B) = #{ p ∈ S_B : T^B(p) mod 2^{N-B} ∈ DefS_{N-B}(E_B(p), phase B) }
```

where `DefS_s(D,φ)` = residues mod `2^s` of length-`s` words surviving the
meander with height-offset `D` and Sturmian phase `φ`.  Its minimum element is
`min_r^{def,D,φ}(s)` — the least seed surviving `s` defective steps.

## The separation

For `N > 2B + θ·hmax(B)` (θ = log₂3 ≈ 1.585), every `T^B(p) < 2^{B+θ·hmax(B)}
< 2^{N-B}`, so `T^B(p) mod 2^{N-B} = T^B(p)` — an **integer**, not a residue.

- **Orbit values**: `T^B(p) ≤ 2^{B + θ·H_B(p)}·p` with `H_B(p) ≤ hmax(B)`.
  Measured `hmax(B) ≈ 1.8·√B` (hmax=9 at B=24; hmax=10 at τ=546).  Hence
  `max_p T^B(p) ≲ 2^{B + 2.85·√B}` — *sub-polynomial dilation of `2^B`*.
- **Defective floor**: `min DefS_{N-B} = min_r^{def}(N-B) ≳ 2^{c·√(N-B)}`,
  `c ≈ 1.44` — *super-polynomial*, same law as fresh `min_r` since
  `β_D = β` (defect penalty vanishes, `PROOF_BETA_D.md`).

**If `B + θ·hmax(B) < c·√(N-B)` then `T^B(p) < min DefS` for every `p`, so
`SB(N,B)=0` and `min_r(N) > 2^B`.**  No equidistribution needed — the orbit
values literally cannot reach the survivor floor.

## The induction

Strong induction on `N`.  Statement `P(N)`: `min_r(N) > 2^{B(N)}` where
`B(N)` = max `B` satisfying `B + θ·hmax(B) < c·√(N-B)` — numerically
`B(N) ≈ 1.1·√N` (see `chim_verify/crossover.py`).

`P(N)` needs `min_r^{def}(N-B) > 2^{B+θ·hmax(B)}`.  Since `N-B < N`, the
induction hypothesis at level `N-B` supplies `min_r(N-B) > 2^{B(N-B)}`; the
defective variants satisfy the same bound because:

- **Defect `D = E_B(p) ≤ hmax(B)+O(1) = O(√B) = O(N^{1/4})`** — a head start
  of `O(N^{1/4})` meander-steps shifts the effective length by `o(√N)` in the
  exponent, so `min_r^{def,D}(s) = 2^{c√s(1-o(1))}` uniformly in `D`.
- **Phase `φ = {γB}`** is an `O(1)` boundary shift — absorbed in the same
  `o(√N)` slack.  The family `{D ≤ C·s^{1/4}, φ ∈ circle}` is **closed under
  continuation** (`D' ≤ hmax(s') ≤ C·s'^{1/4}`), so a *mutual* induction over
  fresh + defective families is well-founded.

`B(N) ~ 1.1√N → ∞` gives `min_r` **super-polynomial** — (★) — and
`B(N) ≫ 14·log₂N` for `N ≳ 45000`, covering math/'s polynomial target
`min_r > N^{μ+1}` (`TAU_CHI_REDUCTION.md`) on the range beyond the `J*≈10^{22}`
shell certificate.

## Why this might actually work (vs every prior route)

Every previous attack needed orbit values `T^B(p)` to *equidistribute* into
`DefS` — the spectral-gap wall.  Here the sets are separated by **size alone**:
orbit values live below `2^{B+O(√B)}` (polynomial scale for `B~√N`), survivor
residues live above `2^{c√(N-B)}` (exponentially larger scale).  The only
analytic inputs are *one-sided* bounds — an upper bound on meander height
(`hmax = O(√B)`, a killed-walk estimate within SL-E/C8 machinery) and the
*lower* bound `min_r^{def} > 2^{α√s}` supplied by the induction itself.

## Remaining lemmas (the honest gaps)

1. **`hmax(B) = O(√B)`** — max meander height over `B`-survivors.  Empirical
   `≈1.8√B`.  Provable via killed-walk survival-to-height estimates
   (`P(H_t ≥ h, τ > t)` decay) — the same renewal/LLT machinery as
   `math/C8_*`.  *This is the only genuinely new analytic input.*
2. **Orbit-split `T^B(p) ≤ 2^{B+θ·H_B(p)}·p·(1+o(1))`** — verified to
   `maxratio = 0.000` at B=24 (`chim_verify/size_sep.c`); needs the `Q_B/2^B`
   correction bounded — routine.
3. **Uniform defective bound** — `min_r^{def,D,φ}(s) > 2^{α√s}` uniform in
   `D ≤ Cs^{1/4}`, `φ`; mutual induction, robust to `O(1)` shifts.
4. **Base cases `s < s_0 ≈ 700`** — need `min_r^{def}(s) > 2^{α√s}` verified.
   Current reach `N ≈ 550–650` (B=38 scan running) — *borderline feasible*;
   may need `s_0` lowered by sharpening constants (`c`, `hmax` coefficient).

## Numerical status

`chim_verify/crossover.py`: separation `B(N)+θ·hmax(B(N)) < c√(N-B(N))`
holds with `B(N)` growing `~1.1√N`; at `N=550` gives `B=20` (`min_r>2^20`),
at `N=10000` gives `B=112` (`min_r>2^112`).  `2^{1.1√N}` is *already*
super-polynomial — (★) needs no polynomial comparison.  For the stronger
math/ target `min_r > N^{μ+1}≈N^{14.3}`: `2^{B(N)} > N^{14.3}` iff
`B(N) > 14.3·log₂N`, which holds for `N ≳ 40000`; the range
`k ∈ [N_0, J*≈10^{22}]` is independently covered by the shell certificate,
so the two tracks overlap with room to spare.

## Relation to prior formulations

- `SB(N,B)=0 ⟺ min_r(N)>2^B` — the small-ball *is* the minimum.
- The triangular-bijection theorem (`FIBER_ORBIT.md` §26) says each prefix has
  ≤1 spill-0 extension — consistent: separation shows *zero* prefixes qualify.
- `β_D=β` (`PROOF_BETA_D.md`) is what makes the defective floor keep the
  `2^{c√s}` law rather than collapsing.

---

# POSTMORTEM — why the induction cannot close (rigorous)

Stress-testing (requested) found **two independent fatal flaws**. Both are
proved below; neither is a matter of sharpening constants.

## Flaw 1 — `hmax(B)` is linear, not `O(√B)`

The document claimed `hmax(B) ≈ 1.8√B` (max meander height over `B`-survivors).
**This measured the wrong observable.** The exact capped `(t,E,mx)` DP
(`chim_verify/hmax_check.c`) gives, for `B = 200,300,400`:

```
maxmx(B) = B - floor(gamma*B) = (1-gamma)·B + O(1)   exactly, ratio 0.3700
```

attained by the **all-ones parity word**: `E_t = t - floor(gamma t) ~ (1-γ)t`.
The `1.3√B` figure came from a DP that saturated at the *typical* height, not
the extreme max over all `N(B) ~ 2^{0.92B}` survivors.

Consequences:
- The orbit ceiling is `max_p T^B(p) <= 3^B = 2^{theta·B}` (theta=log2 3),
  since `B + theta·hmax(B) = B + theta(1-gamma)B = theta·B` exactly
  (`theta·gamma = 1`).  The "sub-polynomial dilation `2^{B+O(sqrt B)}`" claim
  is false — the true ceiling is the trivial exponential `3^B`.
- Direct separation `theta·B < c·sqrt(N-B)` then needs `B <~ 0.63·c·sqrt N`,
  i.e. it can only ever deliver `min_r > 2^{0.63·c·sqrt N}` *even if the floor
  were known* — a rate degraded by factor `theta`-related `1/1.585`.

## Flaw 2 — the induction bootstrap is circular (the killer)

To prove `min_r(N) > 2^B` the argument needs
`min DefS_{N-B} > 2^{B + theta·hmax(B)}`, i.e. a lower bound on `min_r` at
level `N-B`.  For the useful regime `B ~ sqrt N` the continuation level is
`N-B = N - O(sqrt N) ~ N` — **essentially the same level being proved**.

Formally, let `g(s)` be any nondecreasing proven lower bound
(`log2 min_r(s) >= g(s)`).  The step yields `min_r(N) > 2^B` provided
`g(N-B) > B + theta·hmax(B) = B + theta(1-gamma)B = theta·B` (using Flaw 1).
The best achievable `B` therefore satisfies

```
B <~ g(N-B)/theta <= g(N)/theta        (g nondecreasing, N-B < N)
```

so the *proven* bound obeys `g_new(N) <= g(N)/theta` — every induction step
**divides the exponent rate by theta = 1.585**.  Iterating the recursion
`g(N) = max{B : g(N-B) > theta·B}` (computed exactly in
`chim_verify/g_rec*.c`) gives a bound that collapses to `0` after
`O(sqrt(s0))` extension above any base `s0` — verified numerically for
`s0 = 700, 2000, 5000, 100000`: collapse at `N ~ s0 + O(sqrt s0)` every time.
The recursion has an absorbing zero state; it cannot climb.

Equivalently: proving rate `r` at level `N` requires rate `theta·r` at level
`N-B ~ N` — a strictly stronger hypothesis than the conclusion.  This is a
descending ladder `r, theta·r, theta^2·r, ...` with no top: the top rate is
the conjecture itself.  **No induction on `N` of this form can create the top
rate** — it can only propagate an externally supplied one, and none exists
(that is precisely the open problem).

## Does the tail bound rescue it? — No, same wall

Replacing the worst-case ceiling by the large-deviation tail
`#{p : maxH >= h} <= N(B)·exp(-kappa h^2/B)` with measured `kappa ~ 4.5-5.5`
(`chim_verify/htail.c`, clean `exp(-kappa h^2/B)` fit for `h = 14..110` at
`B=300`) changes the constant in the gap condition but not the structure:
the count `<1` requirement becomes `g(N-B) > B·(1 + delta)` for a fixed
`delta > 0` depending on `kappa`, i.e. again a strictly stronger IH at level
`~N`.  Same descending-ladder circularity.

## What survives (still useful, correct)

- **The identity** `SB(N,B) = #{p in S_B : T^B(p) in DefS_{N-B}}` — exact,
  verified.  And `SB(N,B)=0 iff min_r(N)>2^B`.
- **Direct separation is real**: for any `N` where `min_r(N-B)` is *known*
  (e.g. verified range), `theta·B < log2 min_r(N-B)` does force `SB=0`.  It
  just cannot be iterated — each use consumes a level-`~N` fact.
- **The max-height tail** `P(maxH >= h | survive B) ~ exp(-kappa h^2/B)`,
  `kappa ~ 4.5` — a genuine, citable killed-meander large-deviation estimate
  (the correct version of the `hmax` lemma; useful elsewhere, e.g. for
  `hmax`-type bounds one should use *fixed quantiles*, not the extreme max).
- **`hmax(B) = (1-gamma)B + O(1)` exactly** — the all-ones path saturates the
  trivial bound; a clean exact fact worth recording.

## Bottom line

Size-separation reduces (★) to a *pointwise* statement but the reduction is
**not iterable**: the floor at level `N-B ~ N` is the same unknown as the
conclusion.  This is the same wall in a new guise — every route (spectral,
Fourier, transfer-operator, size-separation) ends at "need a bound on
`min_r` at level ~N to prove it at level N."  The obstruction is now
formulated sharply enough to be a theorem about the method itself:
**continuation level `N-B` cannot be made `o(N)` while keeping
`B + theta·hmax(B)` sub-floor**, because `B ~ sqrt N` is forced by the
separation scale and `N - sqrt N ~ N`.
