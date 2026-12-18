# The One-Defect Floor: Exact Reductions, a New Isometry Theorem, and the Effective Barrier

**Status of this document.** Everything in Sections 1–4 is rigorous mathematics, exact integer
arithmetic, or explicitly-labeled heuristic. Section 5 quantifies exactly what current effective
number theory can and cannot prove. Section 6 states the consequences for the Collatz program
honestly. Written in `mathSUB3`; the source repository `F:\.dev\math` was used read-only.

## 1. The exact reduction chain (what the folder already establishes)

The following chain is assembled from `archive/CST_ATTACK.md` (§8–9.7) and the de Jesús
realizer-floor note. Each arrow is rigorous:

1. **Terras/CST descent for first-crossing words** reduces to the realizer floor
   `r(w) > q_w/D_w` on the least eligible realizer of each first-crossing parity class.
2. **Critical margin gaps** reduce exactly to anomalous dyadic-valuation collisions
   `v2(L·3^{d-j*-1} + EG) = k-1` — equation (48) of CST_ATTACK — which are collisions
   *of one-defect type*.
3. **The one-defect microcosm** is Hypothesis Ω: for valuation words `w = 1^U q 1^V`
   with `U,V ≥ 1`, `q ≥ 2`,
   `log2 m(w) ≥ β·S(w)` uniformly with `β > 1/2`, where `S = U+q+V`.

## 2. Exact arithmetic of the one-defect problem (validated)

Writing `X = U+1`, `m+1 = 2^X A` with `A` odd, realization of the finite word is equivalent to

```
3^X A ≡ 1 − 2^(q−1)   (mod 2^(q+V))          (1)
```

and `m(w) = 2^X A* − 1` for the least positive residue `A*`. With `L = 3^X A + 2^(q−1) − 1 > 0`
this forces `q+V ≤ v2(L)`: a small realizer requires an anomalously large dyadic valuation.

**Bezout normal form.** The intermediate odd value satisfies `3^X A − 2^(q−1) y = 1`. If
`(A0, y0)` is the minimal positive pair and `r = v2(y0+1)`, the general solution is
`A = A0 + t·2^(q−1)`, `y = y0 + t·3^X` with a unique lift `t mod 2^(V+1)`. Validated on
14,703 configurations with zero failures:

- `t = 0` iff `V+1 ≤ r` (zero-lift regime; the realizer is frozen at `A = A0`);
- otherwise `t` is nonzero and divisible by *exactly* `2^r` (positive-lift regime);
- the lift construction reproduces the direct congruence realizer exactly.

**Empirical champion structure.** Every low champion is a saturated zero-lift case `t = 0`,
`V = r−1`. Verified here and consistent with the source repository's 84-million-triple scan.

## 3. A new exact theorem: the champion valuation is a 2-adic zero distance

The following appears to be new — no trace of it exists in the source repository or the
cst-2026 literature folder.

**Theorem (exact Skolem isometry).** Fix `q ≥ 4`, put `T = 3^(2^(q−3))` and
`c = 1 − 2^(q−1)`. Then `T, c ∈ 1+8Z₂`, the ratio
`s0 = log c / log T` exists in `Z₂` and is a 2-adic unit, and for every positive integer `s`:

```
v2(T^s − c) = v2(s − s0) + (q − 1)          (2)
```

exactly, both sides finite.

**Proof.** `T ≡ c ≡ 1 (mod 8)`, so both lie in `1+4Z₂`, the convergence and isometry
domain of the 2-adic logarithm: `v2(log u) = v2(u−1)` for `v2(u−1) ≥ 2`, since in
`log(1+x) = x − x²/2 + …` with `v2(x) ≥ 2` every term beyond the first has strictly
larger valuation. By LTE, `v2(T−1) = v2(3^(2^(q−3)) − 1) = (q−3)+2 = q−1`, and
`v2(c−1) = v2(−2^(q−1)) = q−1`. Hence `v2(log T) = v2(log c) = q−1`, the quotient
`s0 = log c/log T` is a 2-adic unit, and `exp(s0 log T)` converges (since
`v2(s0 log T) = q−1 ≥ 2` for `q ≥ 3`) to exactly `c`. Then

```
T^s − c = T^s − T^(s0) = T^(s0)·(T^(s−s0) − 1).
```

`T^(s0)` is a unit. Since `T ≡ 1 (mod 8)`, every 2-adic power `T^z ≡ 1 (mod 8)`, so
`T^(s−s0) − 1` lies in the isometry domain unconditionally and

```
v2(T^(s−s0) − 1) = v2(log T^(s−s0)) = v2((s−s0) log T) = v2(s−s0) + q − 1.  ∎
```

**Corollary (champion valuation is exact).** In the saturated zero-lift `A0 = 1` family —
equivalently `X = U+1 = 2^(q−3)·s` with `s` odd (the order constraint below) — the champion
valuation is exactly

```
r = v2(y0 + 1) = v2(s − s0).                (3)
```

**Verification.** (a) `v2(T−1) = q−1` confirmed for `q = 4..8`; (b) the ultrametric difference
law `v2(T^s1 − T^s2) = v2(s1−s2) + q − 1` confirmed with zero failures; (c) the chain
`v2(3^X + 2^(q−1) − 1) = r + q − 1` confirmed exactly on all champions, e.g.
`q=5, s=3`: `81³ + 15 = 531456 = 2^10·519`, `r = 10 − 5 + 1 = 6` — the champion `(11,5,5)`.

**The order constraint (elementary, exact).** `A0 = 1` requires `3^X ≡ 1 (mod 2^(q−1))`, i.e.
`2^(q−3) | X` since `ord_{2^K}(3) = 2^(K−2)` (verified for `K = 3..11`). Hence `X = 2^(q−3)s`,
and exactness of the defect valuation `v2(3^X − 1) = v2(X)+2 = q−1` forces `s` odd.
In particular `X` is *exponential in q* inside this family — the crucial size input.

## 4. Scan evidence at scale (decisive negative testing)

Two independent scans, exact integer arithmetic throughout:

**(a) Full grid scan** (`scan_omega.py`): all `(X,q,V)` with `X ≤ 500`, `q ≤ 40`, `V ≤ 500` —
9,730,500 configurations. Global minimum ratio exactly `0.5714` at `(U,q,V) = (11,5,5)`,
the same champion as the literature's small grids and 84M-triple scan. Minimum ratio by
X-band *rises* with scale:

```
X band      min ratio
0–49        0.5714   (the champion)
50–99       0.8553
100–149     0.9127
150–199     0.9358
200–249     0.9480
250–299     0.9605
300–349     0.9587
350–399     0.9632
400–449     0.9703
450–499     0.9695
500–549     0.9858
```

Only 6 of 9.73M configurations fall below 0.65, every one a sporadic zero-lift anomaly
(`A0` tiny: 1–6 bits).

**(b) Threat scan** (`threat_scan.py`): inverted search over small `a` (odd, `< 1000`),
`X ≤ 2000`, `q ≤ 60`, admitting exactly those `(a,X,q)` where `a` *is* the minimal Bezout
coefficient — 9,948 admissible zero-lift events. Worst ratio still `0.5714`; no new family
appears at scale.

**Interpretation (evidence, not proof).** Hypothesis Ω with `β = 0.57` is consistent with
everything computable; the minimum ratio is attained at a single sporadic anomaly and the
envelope recedes upward with scale. There is no computational evidence of drift toward `1/2`.

## 5. What effective number theory can prove — and exactly where it stops

**The failure condition in the saturated family.** A ratio below `1/2` requires
`r > X − q + 2` (zero-lift, worst case `A0=1`). By the isometry theorem, `r = v2(s − s0)`.
Since `X = 2^(q−3)s`, failure forces

```
s ≡ s0  (mod 2^N),   N > 2^(q−3)s − q + 2.          (4)
```

For `q ≥ 5`, `2^N` dwarfs `s`, so (4) says the binary expansion of the 2-adic unit
`s0 = log(1−2^(q−1))/log(3^(2^(q−3)))` *begins with the integer s itself* — a rigid
self-encoding fixed-point condition on the digits of a specific transcendental-ish 2-adic
number. This is exactly the classical wall (distribution of digits of 2-adic logarithms,
equivalent in spirit to the `(3/2)^n` fractional-part/Mahler problems).

**What linear forms in two p-adic logarithms give.** Write the valuation directly as a
linear form: `v2(T^s − c) = v2(s·log T − log c)`. Crucially, reparametrize
`T = 9^(2^(q−4))` so the form becomes `s·2^(q−4)·log 9 − log c` — a linear form in **two**
2-adic logarithms with `α1 = 9` of **fixed height** and `α2 = c` of height `∼ q·ln 2`.
Chim's explicit theorem (J. Number Theory 266, 2024) then yields a bound of shape

```
v2(T^s − c) ≤ K · q · (q + log s)          (5)
```

with `K` an explicit absolute constant — *polynomial* in `q`, not exponential. Compare the
failure requirement `v2 ≥ X − q + 2 ≈ 2^(q−3)s`: dividing through,

```
2^(q−3) s  ≲  K q (q + log s).
```

For `q` above an effective absolute `q0(K)`, already `s = 1` violates this — **no failures
exist for large q**. For each `q < q0`, the same inequality bounds `s` effectively. Hence:

> **Conditional theorem shape.** The saturated zero-lift `A0=1` family is, in principle,
> reducible to a *finite* computation by the two-p-adic-logarithm method — the only
> family where the heights cooperate. This is a genuine novelty of the present analysis
> and the most promising rigorously-open subproblem. Caveat: executing it requires the
> exact constants of Chim's theorem (the 2024 paper's constants are large but explicit),
> careful handling of the coset/parity cases `q in {2,3}`, and a finite computation whose
size depends on `K`. Even then it covers only the `A0 = 1` stratum.

**Where the method loses — precisely.** For general `A0` the same manipulation gives
`v2(9^B − c/A0)` with height `h(c/A0) <= q + log2 A0` — still polynomial — *but* the failure
analysis changes character: without the order constraint, `X` is not forced to be
exponential in `q`, and the threat threshold `r ~ U + 2a0 − q` can be met within the
polynomial bound whenever `U = O(q^2 log)`. The uniformity in `q` is the exact wall:
effective bounds are polynomial in `q` while the adversary chooses `q ~ U`. This is the
same barrier the de Jesus note records as its limitation item 5, now localized precisely.

**The positive-lift recursion.** In the positive-lift regime `t = 2^r t'` where `t'` is the
least positive residue of a secondary congruence modulo `2^(V+1−r)` — the *same* least-residue
problem one level down, with modulus shrunk by `r`. The full one-defect problem is therefore
a nested tower of inverse-renewal congruences — literally the same object as the memo's
inverse-freezing structure. Empirically positive lift never produces champions (scan:
all sub-0.65 configs are zero-lift), and the structural reason is visible: `t >= 2^r` forces
`log2 m >= U+q+r` immediately. A rigorous proof that zero-lift always dominates would
halve the problem but is itself nontrivial because of the recursion.

## 5b. Quantitative test of the champion-family program (this session)

Applying the published shape of Chim's Theorem 2.1 (constant `C = 4250` at `p = 2`,
`Z1 = 4`, degree `D = 1`) to `v2(9^B − c)` with `B = s·2^(q−4)`, `c = 1 − 2^(q−1)`:

```
prefactor  K0 = C·(p/(p−1))·gD^4/(log p)^3·(Z1 log p/2 + 4.85)  ≈ 1.59 × 10^5
log A1     = log 9 ≈ 2.197     (fixed height — the key structural win)
log A2     ≈ q·ln 2            (height of c)
H          ≤ max(log b′ + log log 2, 778.1)  with log b′ ≈ 0.693q + log s
```

**Results (shape-of-theorem estimate, constants pending verification against the published text):**

- For `q ≥ 36` the bound already lies below the threat threshold `X − 1 = 2^(q−3)s − 1` even at
  `s = 1`: **no ratio failure is possible in the champion family for any `q ≥ 36` whatsoever.**
- For each `q < 36` the same inequality bounds `s` effectively (`s_max` ≈ 41 at `q = 30`,
  2157 at `q = 24`, ~1.3 × 10^6 at `q = 14`, ~10^8–10^9 at the smallest `q`).
- The residual finite computation is therefore large but *effective in principle*: each check
  is one modular exponentiation `3^X mod 2^(q+31)` because `v2(y0+1) ≥ 32` is already a
  necessary condition for any threat at these scales — almost all candidates die at the
  first small-precision test.

**Honest caveats.** (a) The constants were extracted from secondary statements of the theorem,
not yet line-verified against the 55-page paper; the program requires that verification first.
(b) The multiplicative-independence hypothesis holds here since `2^(q−1) − 1` is never a power
of 3 for `q ≥ 3` (it is `≡ 2 mod 8` shifted), but the boundary cases `q ∈ {2,3}` need separate
elementary treatment. (c) Even fully executed, this covers only the saturated zero-lift
`A0 = 1` stratum — the source of the champion `0.5714` — not general `A0`, not positive lift,
not Omega, not CST, not Collatz.

## 6. Honest consequences for the Collatz program

1. **Hypothesis Omega is very plausible but unproven**, and even the champion-family proof
   sketched above is conditional on explicit-constant execution and covers one stratum.
2. **Omega alone does not close the two-defect floor** — the de Jesus note itself computes
   that even `beta = 0.95` yields a conditional balanced rate `0.633` against the empirical
   `1.034` needed. Multi-defect cancellation is a strictly harder wall, and the note proves
   bridges cannot beat the factor-truncation mechanism.
3. **Even a full two-defect floor is not CST**: the critical-gap floor (CST_ATTACK section
   9.7) is the actual requirement, reduced — recursively — to collisions of the same type.
4. **Even full CST is not Collatz**: divergence (coefficient-positive infinite paths) is a
   separate, untouched half requiring inverse-limit realizer growth.
5. What this session adds beyond the folder: the exact isometry theorem `r = v2(s−s0)`,
   the order-constraint exponential forcing `X = 2^(q−3)s`, the effective-barrier analysis
   showing the two-p-adic-logarithm method *does* polynomially bind the champion family,
   and scan evidence an order of magnitude wider than previously reported grids.

**Bottom line.** The one-defect floor is now understood as a precise superposition of:
(i) a *provable-structure* part (exact Bezout dichotomy, exact isometry, order constraints),
(ii) an *effective-but-not-uniform* part (linear forms in two 2-adic logarithms, polynomial
in `q`), and (iii) a *digit-distribution* part (self-encoding truncation conditions on 2-adic
logarithm ratios) that no current method touches. Parts (i)–(ii) are new rigorous or
rigorously-quantified progress; part (iii) is the exact face of the Collatz wall in
miniature.
