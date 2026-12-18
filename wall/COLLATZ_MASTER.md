# COLLATZ_MASTER.md — consolidated state of the mathSUB3 proof program

**Status legend:** [P] proved (elementary or citable effective input) ·
[V] verified by exhaustive exact computation · [E] empirical/evidence ·
[O] open.

This document consolidates every result of the `mathSUB3` track into one
self-contained statement. Source documents: `REDUCTION.md`,
`MEANDER_BOUND.md`, `MEANDER_STRUCTURE.md`, `DENSITY_BOUND.md`,
`DESCENT_MAP.md`, `NEW_IDEAS.md`, `chim_verify/STRATUM_MINIMUM.md`,
`chim_verify/CHIM_VERIFICATION.md`, `omega/ONE_DEFECT_ANALYSIS.md`,
`INVENTORY.md`, `LANDSCAPE.md`.

---

## 1. Formalism

`T(m) = m/2` (m even), `(3m+1)/2` (m odd) — accelerated Collatz map on
`Z_{≥1}`. Collatz ⟺ every orbit reaches 1.

**Parity word.** For `n ≥ 1`, `w_i(n) = T^{i−1}(n) mod 2`; `s_i` = # odd
terms among first `i`. **Affine form** [P, exact induction]:

```
T^i(n) = (3^{s_i}·n + K_i)/2^i,   K_i = Σ_{p≤i, w_p=1} 3^{s_i−s_p}·2^{p−1} ≥ 0.
```

**Expanding/contracting prefix.** Prefix `i` expanding iff `3^{s_i} ≥ 2^i`
iff `s_i/i ≥ ρ := log_3 2 = 0.6309297535714574`. Contracting otherwise.
`E(n)` = length of longest initial run of expanding prefixes
(`E(n) = i₁−1`, `i₁` = first contracting position; `E(n)=∞` if none).

**Realizer.** A word `w` of length `L` is realized by `n` iff `n`'s first
`L` parities equal `w`. The least positive realizer `r_w ∈ [1,2^L)` is
unique (parity-vector bijection `Z/2^L ≅ {0,1}^L`, Terras). Explicitly
`r_w ≡ −K_L·3^{−s_L} (mod 2^L)`.

## 2. Proved lemmas

**Lemma 1 (exact descent criterion)** [P]. At a contracting prefix `i`,

```
T^i(n) < n  ⟺  n > τ_i := K_i/(2^i − 3^{s_i}).
```

`τ_i` depends only on the word; descent is monotone in `n` — the least
realizer is always the hardest case. [V: 6.76M contracting prefixes, j≤18,
zero failures; max τ = 572.5]

**Lemma 2a** [P]. First contracting prefix occurs at even `i`, with
`2^{i−1} ≤ 3^{s_i} < 2^i`.

**Lemma 2b** [P]. At the first contracting prefix,
`K_i < (i/2)·3^{s_i} < i·2^{i−1}`, hence `τ_i < i·2^{i−1}`.

**Lemma 3 (Baker upgrade)** [P modulo citable constants]. At the first
contracting prefix `i₁`, `τ_{i₁} ≤ P(i₁) := 2i₁·exp(C·log²i₁)` —
quasi-polynomial, uniform in the word. Proof: `K_{i₁} ≤ (i₁/4)·3^{s_{i₁}}`
(convergent sum since all proper prefixes expand) and
`2^{i₁}−3^{s_{i₁}} = 3^{s_{i₁}}(e^δ−1)`, `δ = i₁ln2 − s_{i₁}ln3 > 0`,
Baker–Wüstholz `δ ≥ exp(−C log²i₁)`.

**Corollary (reduction)** [P]. If `n` never descends, then `E(n) ≥ L(n)`
where `L(n) ≈ exp(c₁√{log n})` — the first `L(n)` parity bits are all
expanding. (Else first contracting prefix `i₁ < L(n)` gives
`τ_{i₁} ≤ P(i₁) < n`, forcing `T^{i₁}(n) < n`.)

## 3. The main reduction — Collatz ⟸ one lemma

**Lemma C** [P]. `E(n) ≥ L ⟹ n ≥ m(L)` where

```
m(L) := min{ r_w : w expanding parity word of length L }
      = min{ n : E(n) ≥ L }.
```

**Theorem (conditional)** [P]. *If `m(L) ≥ 2^{c√L}` for some `c>0` and all
large `L`, then Collatz holds.* Proof: non-descender `n` has `E(n) ≥ L(n)`,
so `n ≥ m(L(n)) ≥ 2^{c√{L(n)}}`; but `L(n) ≈ exp(c₁√{log n})` makes
`log₂n ≥ c·exp((c₁/2)√{log n})` fail for large `n`. Infinite descent then
gives `T^j(n) = 1`.

**Weaker sufficient form** [P]. Any `m(L) ≥ 2^{g(L)}` with
`g(L) = ω(log²L)` suffices — least realizers of expanding words growing
faster than every polynomial in `L`. Equivalently: `E(n) = o(exp(c√log n))`,
or a stopping-time bound `σ(n) = exp(o(√log n))` (since `E(n) ≤ σ(n)`).

**Required vs empirical.** Need `m(L) ≥ 2^{C(log L)²}` (quasi-polynomial,
`C` = Baker constant). Empirical `m(L) ≈ 2^{1.53√L}` — margin `√L` vs
`log²L`, enormous.

## 4. The empirical law [E]

`firsthit[L] = m(L)` computed exactly (`chim_verify/e_scan3.c`, 56 threads,
`__int128` orbit arithmetic, `n ≤ 10^{12}`, 468s; 238M survivors `E≥100`
catalogued in `big_records_*.txt`):

```
log₂ m(L) ≈ 1.53·√L     (fit over L ∈ [200,549], residual ±4)
```

Record-holders (22 distinct `n` cover all `L ≤ 549`):
`27(E58) 703(E80) 10087(E104) 35655(E134) 270271(E163) 362343(E164)
381727(E172) 626331(E175) 1027431(E182) 1126015(E223) 8088063(E245)
13421671(E286) 20638335(E291) 26716671(E297) 56924955(E307)
63728127(E375) 217740015(E394) 1200991791(E397) 1827397567(E432)
2788008987(E446) 12235060455(E546) 898696369947(E549)`

Records are **independent lineages** (no orbit intersections; all descend
to `{1,2}`). `E(n)/log₂n ≈ 9–14` and grows like `log n`.

## 5. Structure of record words [E, partial P]

Verified on all 22 records (`MEANDER_STRUCTURE.md`, `skeleton_analysis.json`):

- **F1** Leading 1-run of parity word `= v₂(n+1)` exactly. `n ≡ −1 (mod 2^a)`
  forces `a` initial odd steps; costs `n ≥ 2^a` (records keep `a ≤ 9`).
- **F2** Bubble recursion (exact): `n = 2^a m − 1` ⟹ `T^a(n) = 3^a m − 1`
  realizes the skeleton tail `u`. Verified 6/6+.
- **F3** Density pinned at critical: `s_L/L ≈ 0.632` vs `ρ = 0.630930`;
  min meander margin `min_i(s_i − iρ)` shrinks to `0.036` at records.
- **F4** Skeletons are NOT mechanical/Sturmian (32–42% Hamming mismatch ≈
  random) — genuine one-sided meander survivors.
- **F5 (exponent-walk form)** Parity `1 0^{a₁−1} 1 0^{a₂−1}…` bijects to
  exponent word `(a_j = v₂(3U^{j−1}n+1))`; expanding ⟺ cumulative exponent
  sum `S_j < j·θ`, `θ = log₂3 ≈ 1.5849625`. Record walks achieve
  `max_j S_j/(jθ) → 0.9999` — deepest large-deviation survivors of the
  killed walk with step law `P(a=k)=2^{−k}` (mean 2 > θ).

## 5b. Residue distribution [E — residue_dist.c, tail_dist2.c]

All expanding words enumerated for `L ≤ 32` (≤ 41.3M words), every
`r_w = (−K_L·3^{−s_L}) mod 2^L` computed exactly:

- **Bulk residues are uniform**: `#{r_w < 2^t} = cnt·2^{t−L}(1±0.001)`
  for `t ≥ ~L/2`; `E[log2 r] = L − 1/ln2` (log-of-uniform) exactly.
- **Minimum = sparse record floor**, not depleted tail: count function
  transitions from "few records" to uniform density near `t ≈ 15–20`.
- **Crossover at `L ≈ 930`**: record-floor `2^{1.53√L}` meets uniform-min
  `2^{0.0501L}`. Below it, observed min exceeds uniform prediction
  (depletion `~2^{11}` at L=549); above it, even uniform residues give
  `m(L) ≥ 2^{ω(log²L)}` automatically. Lemma fails only if residues
  concentrate near 0 — ruled out at `L ≤ 32`.
- **Conclusion**: realizer problem = extreme lower tail = large-
  deviation property of the orbit's own parity sequence, not word
  combinatorics. See `MEANDER_STRUCTURE.md` addendum.

## 6. Independent theorem — density bound [P]

**Theorem** (`DENSITY_BOUND.md`). For `D = {n : T^i(n) ≥ n ∀i}` (contains
`1` and all cycle elements; `D={1}` ⟺ Collatz):

```
|D ∩ [1,N]| = O(N^{0.953}·polylog N)   unconditionally, every step elementary.
```

Upgrade to `O_ε(N^ε)` modulo effective Baker constants (LMN 1995). Proof:
expanding-word count `E_L ≤ 1.93163^L` (Chernoff at `ρ`, tight to 3e-4;
exact DP `μ ≈ 1.9313`) + residue-class count via `n mod 2^Λ ↔ parity
word`. Verified: `D ∩ [3,200000] = ∅`.

## 7. Supporting proved results (one-defect stratum)

`chim_verify/STRATUM_MINIMUM.md`, `omega/ONE_DEFECT_ANALYSIS.md`:

- **Theorem A** [P]: in the saturated `A0=1` zero-lift stratum of
  one-defect valuation words `1^U q 1^V`, exponent ratio
  `log₂m/(U+q+V) ≥ 0.5714117969775414`, equality iff `(q,s,X,V)=(5,3,12,5)`
  (champion `m=4095`). Proved via Skolem isometry + threat scan
  (243,481,805 candidates, 1 flagged, resolved).
- **Skolem isometry** [P]: `v₂(T^s − c) = v₂(s − s₀) + (q−1)` exactly, for
  `T = 3^{2^{q−3}}`, `c = 1−2^{q−1}`, `s₀ = log c/log T ∈ Z₂`.
- **Effective barrier** [P-conditional]: two 2-adic logarithm linear
  forms (Chim 2024) bound the `A0=1` stratum polynomially in `q` —
  `q ≥ 36` no failures possible; `q < 36` reduces to finite computation.
  Covers one stratum only — not general `A0`, not Ω, not Collatz.

## 8. Equivalent formulations of the open lemma [O]

`m(L) ≥ 2^{C(log L)²}` is equivalent-in-difficulty to:

1. `E(n) = O(log²n)` — first meander at most quadratic-log.
2. No expanding word of length `L` has realizer `< 2^{C(log L)²}`.
3. 2-adic form: `ξ_w = −Σ_{odd p} 2^{p−1}/3^{s_p}` never has an
   `~L`-length zero-run at height `~√L` — **same zero-run wall as
   Conjecture B / B2** (realizer-floor track), weaker demand.
4. Valuation form: `v₂(K_L + r·3^{s_L}) < L` for all `r < 2^{C(log L)²}`,
   all expanding `w` — inhomogeneous `{2,3}`-approximation.
5. Stopping-time form: `σ(n) = exp(o(√log n))` suffices (`E ≤ σ`).
6. **Floor-domination form** [NEW, `EXPONENT_DICTIONARY.md`]:
   `m(L) ≥ S(L) := min{n : σ(n) > L}` — an `L`-meander's orbit stays
   `≥ n` for `L` semi-steps ⟹ `σ_raw(n) > L`. Empirically
   `S(L) ~ 2^{0.9√L}` vs `m(L) ~ 2^{1.53√L}` (meander premium ~0.6 in
   exponent). `S(L) ≥ 2^{C(log L)²}` ⟺ `σ(n) = O(log²n)` — the
   record-stopping-time extremal problem; same difficulty, different
   attack surface (Terras statistics, inverse-tree depth).

## 9. Prior-art status (exhaustive check, 2026-12-16)

- **Proved floors exist ONLY for exact critical Sturmian-β words**:
  Weaver rStation 84 `|Φ(s)−y|₂ ≥ 2^{−14}y^{−2}` ⟹ realizer `≥ 2^{N/2−7}`;
  paper 85 ineffective `11/6+η`; paper 140 ineffective `3/2+η` (source
  exponent `2/3`). Slope-general version covers Sturmian `γ ∈ (β,1/β)`
  supercritical — but Sturmian only.
- **Same class, explicitly open**: De Jesús EOC "pointwise realizer
  problem" / "moving-anchor" irregular words (Zenodo 22286744, 22906673,
  24426773); Karadzhov low-surplus chains (`2^{K_j} < 3^j` prefix
  condition = expanding; no quantitative realizer bound for
  non-periodic chains).
- **Periodic expanding families have exponential realizers**: de Jesús
  Prop 12, `(110)^h` ⟹ `r = 8^h − 5 ~ 2^L` — the `m(L)` minimum lives in
  irregular words.
- **Weaver Cor 6** (paper 84): Hamming-stability — words within
  `o(√N)` of critical Sturmian get bounds; meanders can be far.
- **rStation 139**: division-minimality for balanced exponent words
  `α ≤ θ − 1.3e-11` + critical slope to 114G letters (finite cert) —
  different property (ancestor uniqueness), one-sided family `U` is the
  closest framework.
- **math/ sibling track**: `c_t` lemma CLOSED via Weaver 84/85;
  `REALIZER_FLOOR_B2_ANALYSIS.md` — B2 = "every orbit descends at first
  coefficient crossing" = complementary half of this reduction (their
  `q_W/D_W` = our `τ_i`); Subspace Theorem provably inapplicable.
- **VERDICT: `m(L) ≥ 2^{C(log L)²}` for one-sided supercritical meander
  words is unpublished and open in every formulation found.**

## 9a. NEW: exponent-word dictionary (EXPONENT_DICTIONARY.md, verified)

Semi-parity word ↔ exponent word is an **exact bijection**: letter `a_i`
encodes block `"1"+"0"^{a_i−1}"`; position `i` = weight `W`, odd-count
`s_i` = letter-count `r`; expanding ⟺ **every prefix slope `W_r < rθ`**
(`θ=log₂3`). Verified: first slope-violation predicts `Le` exactly
(4/4 records). So `m(L)` = least realizer of a *prefix-subcritical*
exponent word of total weight `L`; bubbles = exponent-1 runs; `D`-
defective words have slopes `≤ θ + O(1/√L)` — **above** critical, inside
Weaver's known failing-band territory (first band ≈ slope 1.629). This
is the first exact translation of our problem into the formalism where
the strongest published machinery (division-minimality, gates,
certificates) lives — and it pinpoints *where* `c(D)` must degrade.

## 9b. Impossibility landscape — three independent obstruction theorems

Results (2026) that *prove* whole classes of approaches cannot work:

- **Dimension** (Zenodo 23885956, Lean-verified parts): the 2-adic set of
  points with infinite expanding coefficient (`3^{a_j}/2^j ≥ 1` ∀j —
  exactly our meander set) has `dim_H = H₂(log₃2) ≈ 0.949955` — almost
  full dimension. Measure/entropy/equidistribution methods provably
  cannot exclude it. Also `log₂N_k = k·H₂(log₃2)+o(k)` — matches our
  `E_L ~ 1.9313^L` DP to 4 digits (`2^{0.949955} = 1.9317`).
- **Spectral/modular** (arXiv 2603.11066, self-documented LLM effort,
  ~630 claimed results — treat proofs as unverified BUT the obstruction
  statements are elementary and checkable): for every modulus `2^M`,
  `M ≤ 14` tested, there exist residue-class cycles with average gain
  *exactly* `log₂3` — fake non-descenders at every finite depth. "No
  finite modular resolution can rule out non-descending behavior: the
  obstruction is genuinely infinite-depth." Uniform spectral gap in `M`
  ⟺ Collatz (Kontorovich–Miller programme).
- **Ergodic** (same paper, Prop C.48 route): spectral gap ⟹ unique
  non-atomic invariant measure = Haar on `Z₂^×`; but `μ_Haar(ℕ) = 0` —
  every positive integer is a measure-zero anomaly the a.e. theory
  cannot touch. Their "distributional-to-pointwise barrier" = our
  Meander Realizer Lemma.

**Synthesis.** Soft analysis (measure, dimension, entropy, spectral,
ergodic) is provably insufficient on three independent axes. The only
viable routes are pointwise arithmetic: realizer floors (this track),
2-adic/Skolem interpolation on structured families (one-defect),
Baker-type Diophantine bounds, or the defective-word recursion.

## 10. The precise open problem

> **Meander Realizer Lemma.** There exists `C > 0` such that every
> expanding parity word `w` of length `L` has least realizer
> `r_w ≥ 2^{C(log L)²}`.

Sufficient for Collatz (Theorem §3). Empirically `r_w ≥ ~2^{1.53√L}`.

**Attack routes (ranked by leverage):**

0. **Bubble-decomposition induction** [`INDUCTION_ROUTE.md` — LEAD]:
   exact margin transport gives recursion
   `M(L,0) ≥ min 2^k(2/3)^A·M(L−A−k, 0.369A)` on the 2-parameter family
   `M(L,D)` = min realizer with margin-dip ≤ D. Gaps reduced (2026-12-16):
   (G1) `skel ≡ c(a) mod 3^A` PROVED — skeleton pinned to one residue
   class by bubble prefix alone; `log₂n = k+A−defect(a)`; defect_max
   empirically `= log₂#compositions + O(1)` certified to A=56 (62.9M comps)
   via the **3-adic digit process** (`G1_3ADIC.md`). FINAL FORM: `U`-channel
   — `U_{[x]+comp} = ⌊U_comp/3^x⌋ + 2^{−(m+2+x+Σ)}` exact shift-radix on ℤ₃
   [300/300]; `defect_bits ≈ log₂(3^{a₀}/w₀)`, `w₀ = U_suf mod 3^{a₀}`;
   `U mod 3^M` uniform (chi²≈df, M≤6, 28,656 comps + A~40 samples);
   `P(defect>D) ≈ 2^{−D}` exact. Remaining: spectral gap of the channel
   uniform in M (decorrelation of `2^{−q_j}` along q-walk; 2 is primitive
   root mod 3^M). Suffices: `defect ≤ (1−ε)A` — much weaker.
   (G2) `c(D)` measured `γ_eff≈0.51–0.56` stable for `D≥0.37√L` (margin_scan
   10^10 + delta_scan40 to L~690) vs `γ≤~1.2` tolerated — needs killed-walk
   perturbation bound. Minimax over full (A,k) grid: worst √L-coefficient
   **0.83–0.89 stable L=200→1000** at (β≈1.05,κ≈0.15).
1. **Bubble recursion → defective-word hierarchy** [superseded by 0]: every
   expanding word `= 1^a·rest` gives `n ≈ 2(2/3)^a·vp` where `vp`
   realizes a `δ_a`-defective tail (`δ_a = 0.369a`). Recursion
   `m_0(L) ≥ min_a 2(2/3)^a·m_{δ_a}(L−a−1)` on the 2-parameter family
   `m_δ(L)` = least realizer of `δ`-defective expanding words. Verified
   12/12 records. Closes iff `m_δ(L) ≥ 2^{g(L)}` uniformly for the
   reachable `(L,δ)` range. Sharpest structural lead.
2. **Exponent-walk + certificate hybrid** [`COUNTING_ROUTE.md` —
   sharpened]: `w ↔ r_w` is a bijection words↔residues mod `2^L`, so the
   lemma = "no expanding word has residue `< 2^{C(log L)²}`". Count side
   Cramér-verified: `N(L) ~ 2^{0.95L}` ⟹ equidistributed min would be
   `2^{0.05L}` (exponential); empirical record floor `2^{1.53√L}` crosses
   it at **`L* ≈ 935` ≈ observed residue crossover ~930** — the √L law is
   a record-floor regime; BOTH regimes satisfy the target bound. Only
   obstruction: surviving residues conspiring below `2^{C(log L)²}`
   (quenched discrepancy — the wall, now with exponential margin).
   SL-E (mathSUB2) could rigorously certify `N(L)` (annealed side).
3. **Weaver-method adaptation**: his drift/state-counting proof for
   Sturmian-β uses neutral drift `r=1`; expanding words have `r>1`
   (supercritical) — a modified counting may yield a floor. Requires
   reading paper 84's proof technique in full. Skeletons verified
   NON-mechanical (32–42% mismatch) — method transfer unclear.
4. **Chim/isometry on structured subfamilies**: ONE_DEFECT §5 shows the
   method bites where heights cooperate (`A0=1`, `X` exponential in `q`);
   identify word families where `K_L` collapses to product form.
5. **Fiber/geometric-progression machinery** — **NOW EXACT**
   [`FIBER_ORBIT.md`]: letter-series realizer
   `r_w = −Σ_r 2^{W_{r−1}}·3^{−r} mod 2^L` proved (2998/2998);
   `r_w ≡ −B'/3` with `B' = 1+Σ_{r≥2}2^{W_{r−1}}/3^{r−1}` a bounded-digit
   rational series (PSC terms <1). Every fixed-weight letter-fiber is a
   doubling orbit `C₀+C₁·2^d` (2400/2400) — but PSC fibers are SHORT
   (median d-range 1). Realizer Fourier DP (`chat_rdpy.py`, exact,
   L≤80, N~10^24): `|S(t)|≲3√N` generic; structured modes `t=2^{L−m}`
   show low-bit confinement — realizers mod `2^m` occupy `~2^{0.88m}`
   classes (sparse image, `~2^{−0.44m}` coherence) — the 2-adic analog
   of `Ĉ`'s 3-adic confinement. **Renewal decomposition proved
   (739/739)**: `r_w ≡ −Head_j + 2^{W_j}3^{−j}r_q`; `r_w<2^B` ⟺ prefix
   `r_{pre}<2^B` AND suffix hits exact class `3^j(H_j+r_{pre})/2^{W_j}`
   — Markov renewal on `(W_j,j,r_{pre})`, the exact analog of G1's
   defect renewal. **G1 and the realizer lemma are now the same
   theorem type on dual digit processes**; both need the spectral gap
   of a constrained digit-process transfer operator (SL-E territory).
   **Shadow self-similarity PROVED** (13982/13982): `r_w mod 2^m =
   r_{τ_m(w)} mod 2^m`, `τ_m` = prefix clipped to weight `m`; image =
   PSC residues exactly (`#{residues}=N(m)`). Renormalization
   `F(L,B)=Σ_{v:wt m,r_v<2^B} O_{L−m}(c_v)` with **defect ~1.00**
   measured to L=44/83G words (`F(L,B)≈N(L)·2^{B−L}` slope −0.10 exact).
   **Spill decorrelation CERTIFIED** (`chat_spill.c`, m=20–36, 528M
   words): spill = bits `[m,L)` of `−S_v mod 2^L` uniform given
   `r_v<2^B` — all 3 projections, fixed+relative B, χ²≈df; spill
   Fourier max ~1.2–2.4× random-max, no structured modes. Exact
   spill renewal `spill_v = spill(Head_j)+spill(Tail_j)+ε_j` (ε=carry
   bit) — decorrelation is a *convolution* phenomenon (short pieces
   biased, long piece uniform, sum always uniform). **Window-sum
   Fourier DP** (`chat_gfourier.c`, m≤80+, no enumeration): spill bits
   `[c,s)` = `−G+O(log k)` where `G=Σ_r bits[t_r+c,t_r+s)(β^r)` is a
   local window-sum; `T(u)=Σ_paths e^{2πiuG/2^{s−c}}` is a
   **complex-weighted meander partition function** — `|T(u)|=O(√N)`
   measured (max/√N fluctuates 1.3–60, `|T|/N~10⁻⁸`, conjugate-pair
   modes only, bulk-driven). **SL-E UNIFICATION**: spill
   decorrelation, G2's `c(D)` bound, and dually G1's U-channel are
   all complex-weighted meander partition functions — one analytic
   framework (spectral gap of the tilted `(W,r)` transfer operator).
   Remaining: prove `|T(u)|=o(N)` uniformly — the `mod 2^m`/`div 2^m`
   nonlinearity blocks finite-state Fourier on `S` itself, but the
   window-sum `G` IS finite-state (per-`(W,r)` local weights).
   **Occupancy certificate** (inverse-DFT, s=20/M2=15): `G` uniform on
   Z/2^15, chi2/df~0.85, C→1.009, Parseval bound→0.05% at m=40/6.4G
   words — spill decorrelation certified by DP far beyond enumeration.
   Sharpest proof skeleton: bounded occupancy ⟸ **L² spectral gap of
   the pair-difference meander operator** (`Σc_g²=(1/M)Σ|T(u)|²`,
   pair transform = `|T(u)|²` factorizes).
   **PROOF SKELETON (non-circular, FIBER_ORBIT.md)**: coupled
   induction on weight `L`. IH = digit-independence of `R_w mod 2^M`
   (all splits). Renewal `S_v=Head_j+2^{W_j}3^{−j}Ŝ_suf` and
   `spill_v=HeadSpill+RotSpill+ε` verified EXACT (RotSpill = suffix's
   natural spill of unit-rotated `3^{−j}R_q`, 3000/3000). Rotation is
   harmless: conditioned on tail class `c`, RotSpill = `u·h+κ(c,u)`
   with `h` uniform by IH ⟹ uniform. Both head (wt `W_j`) and tail
   (wt `m−W_j`) are `<L` — induction closes. Remaining: quasi-uniformity
   lemmas L1–L4 (carry `O(log k)`, window/unit closure, base cases
   m≤40 certified, small-s boundary).
   **MASTER RECURSION (verified 3000/3000)**: `R_w ≡ R_head +
   2^{W_j}(3^{−j}R_q mod 2^{M−W_j})` — head (wt `W_j`) ⊕ unit-rotated
   tail (wt `L−W_j`). Tail conditioned on `(W_j,j)` is a meander with
   boundary offset `d=jθ−W_j` — **the D-defective family of G2**;
   head⊥tail given `(W_j,j)` is the Markov property of the `(W,r)`
   walk (definitional). **2-PARAMETER INDUCTION `(L,D)`**: for all
   meanders weight `≤L` at depth `≥−D`: (a) digit-independence of
   `R_w mod 2^M` all splits; (b) Poisson occupancy; (c) floor
   `≥2^{c(D)√L}`, `c(D)≥c₀−γD/√L`. Renewal preserves the family —
   **G1, G2, and the realizer lemma are ONE induction** (G1 = 3-adic
   dual). Remaining: quasi-uniformity lemmas only.

## 11. What would constitute completion

- **Weakest path**: prove the Meander Realizer Lemma with any effective
  `C` (even huge) + effective `L(n)` + finite check `n ≤ n₀`. Collatz.
- **Alternative**: prove B2 (descent at first crossing, math/ track) +
  coverage (every orbit crosses — the divergence half).
- **Publishable partial**: §3 reduction + §4 empirical law + §6 density
  bound + §7 stratum theorem, honestly labeled.

## CROSS-PROGRAM SYNTHESIS (2026-12-17) — the two attacks share ONE wall

`math/` (read-only, SPINE.md inventory) reduces Collatz to **(★)
`min_r(N)` super-polynomial** — least `N`-step non-crossing seed =
min realizer over surviving words — "realizers never cluster below
any polynomial mod `2^N`". Empirical `min_r ~ 2^{N/16}`.

**This IS the mathSUB3 Meander Realizer Lemma in minimal form.** The
prediction matches: `N(L)~2^{0.95L}` words + equidistribution
(`P(r_w<2^B)~2^{B−L}`) ⟹ expected count `N(L)2^{B−L}~1` at
`B≈0.05L` ⟹ `min r_w ~ 2^{0.05L}` — vs math/'s measured `2^{0.0625N}`
(same exponential rate; the `2^{0.88m}` low-bit confinement plausibly
accounts for the `0.05→0.0625` shift). Two independent programs, same
floor, consistent exponent.

**Proof-status map**: mathSUB3 has the cleaner combinatorial
formulation (PSC words, letter series `r_w=−Σ2^{W}3^{−r}`, spill
renewal, shadow self-similarity, 2-param `(L,D)` induction skeleton).
math/ has more proved infrastructure (Route A′ certificate A1–A9,
C8 rate modulo SL-E pinned LLT, 81-run theorem, `c_t` nonvanishing)
but its audit states "no document derives descent/CST from the
assembly nonvanishing" — B3 pointwise bridge = the same
equidistribution wall. **The realizer small-ball is THE shared
critical path**: prove it (via the `(L,D)` induction + quasi-uniformity
lemmas, or the L² pair-difference spectral gap) and BOTH programs'
central gaps collapse to coverage/technical residue.

## UPDATE — min-realizer identified EXACTLY (cross-program)

`min_w r_w` over PSC words = **least integer with PSC parity prefix**
= math/'s `min_r(N)` verbatim (r_w verified = orbit-start residue,
PSC = Beatty-staircase survival). Measured curve (x<4.2M): plateaus
27→703→10087→35655→270271→1126015 for m≤200, rate ~2^{0.07m} vs
math/'s 0.0614 — same object, consistent exponent. The earlier
"bounded min=27" was just 27's own orbit parity word (survives 59
PSC steps). (★) is now: prove `log min_r(m)/m → c > 0` — a
large-deviation rate for parity-walk survival; subadditivity +
Cramér framing identified as attack route.

## ROUTE 5 UPDATE — count side now RIGOROUS (2026-12-17)

**Proved this session:**
- `r_w ≡ x (mod 2^L)` — letter-series realizer IS the orbit-start
  residue (2000/2000). `min_w r_w` over PSC words = `min_r(m)` =
  least integer with PSC parity prefix = math/'s (★) verbatim.
- `N(m) ≤ 2^{0.9501m}` — Chernoff on the endpoint ones-count
  (`k > m·log_3 2` is forced by the last letter check). Essentially
  tight vs measured β→0.945. ⇒ ≤2^{0.95m} residue classes mod 2^m
  are PSC-realizers — exponential rarity of surviving seeds, PROVED.
- `P(surv≥m) = N(m)/2^m ~ 2^{−0.05m}` for m≤24 (every class
  represented below 16M) — survival decay = word-density decay.

**The entire residual of (★)/Collatz-via-this-route**: anti-
concentration — `#{w : r_w < 2^{cm}} = 0` for some `c>0`
(equiv. `min_r(m) ≥ 2^{cm}`, `τ_PSC(x) ≤ C log x`). One-sided
small-ball for the letter series; L² spectral machinery measured
(occupancy C→1.009, pair-gap ~90% random) but rare modes ~60√N
block the emptiness conclusion via Parseval. Same wall as G1
U-channel and G2 c(D) — all three are pointwise/sup-norm spectral
bounds on killed-walk partition functions.

## ROUTE 5 UPDATE 2 — EXACT meander recursion; β≈0.949 has a mechanism (2026-12-17)

**New proved/verified structure (all exact):**

1. **Letter-count recursion.** With `A(m,k)` = #PSC-m words of `k`
   letters: `A(m,k) = A(m-1,k)+A(m-1,k-1) − [k=k*(m)]·A(m-1,k*)`,
   `N(m) = 2N(m-1) − A(m-1,k*(m))`, where `k*(m)` = unique integer in
   `((m-1)/θ, m/θ]` (Beatty/Sturmian, density `1/θ=0.631`). Verified
   51/51 exact; O(M²) DP (`kdist_all.c`) confirms to m=3000.
   Single-shot DP `F[W][r]=[W<rθ]·P[r-1]` gives all m at once.

2. **Letter-count profile is rigid**: `k = γm + O(1)`, `sd≈2.6`
   saturating, hard left edge at `γm−4`, exponential right tail.
   `k*` pinned at z≈−1.5 → defect `d_m` samples profile edge,
   oscillates 0.075–0.15 quasiperiodically, mean `d*≈0.108`.
   ⇒ `β = 1 − 1/θ + (1/θ)·log2(2−d*) ≈ 0.949` — **β<1 now has a
   mechanism** (bounded fluctuations + moving resonance), not just
   a measured exponent. Remaining: prove profile convergence +
   compute `d*` from the stationary profile (transfer-operator
   eigenproblem — SL-E territory).

3. **Top-bit symmetry of survivor set.** `x→x+2^{m−1}` flips last
   word bit (`T^{m−1}(x')=T^{m−1}(x)+3^o`) hence `r_w`'s top bit.
   `S_m` symmetric under `+2^{m−1}` iff no resonant word — zeros of
   `T(odd u)` at m=14,22,28,30,36,38,44 match `m−1∉Beatty(⌊jθ⌋)`
   PERFECTLY. Word involution verified (letter count ±1).

4. **Residue Fourier DP** (`chat_resfourier.c`, verified vs brute
   force): `T(u)=Σ_w e^{2πiur_w/2^m}` factorizes per letter —
   `|T|~√N`, no large modes, `|T|/N~1e-3..1e-5`. Per-letter-count
   slices (`resfourier_k.c`) equidistribute at `√N_k`.
   Quantified obstruction: Fourier small-ball closes only for
   `B>0.525m`; reaching `B=cm` needs sub-√N gap on `~2^{m−B}` modes.

**Honest status**: count side essentially solved (exact recursion →
β≈0.949 via profile constant). Residue anti-concentration remains
the wall — now with a verified Fourier tool, per-slice equidistribution
evidence, and the rigid-profile structure to exploit. The
letter-count recursion may extend to joint (k, residue) statistics —
the residue's low bits are prefix-local, high bits window-sums.

## ROUTE 5 UPDATE 3 — profile pinned, beta=0.948437, record form (2026-12-17)

- Stationary letter profile `phi(d)` extracted (converged ~1% by
  m=2000): hard edge, peak d=+2, geometric-ish tail. It IS the
  meander endpoint-height QSD; `k*` samples left edge -> d*~0.108.
- `beta_emp=beta_recursion=0.948437` (6 digits, m<=3000).
- Prefix-closure theorem proved: every bit-prefix of PSC word is
  PSC -> survival nested -> conjecture = `tau_PSC(x)<=C log x`.
- Nesting `S_m cap [0,2^{m-j}) subseteq S_{m-j}` verified all j.
- Continuation rate = `1-beta` TAUTOLOGICALLY (count ratio) —
  measured per-bit 0.945->0.955 -> asymptote 0.965=2^{-0.051}.
- PSC orbits strictly expand (`T^t(x)>x` whenever meander holds);
  record-survival is a strict relaxation (x=7 counterexample).
- Residual wall unchanged: `|S_m cap [0,2^{cm})|` small-ball =
  spill=0 count = residue anti-concentration. All count-side
  structure now exact; residue side has verified Fourier DP
  (`chat_resfourier.c`, per-k slices equidistribute).

## SESSION 2026-12-17 (cont.) — defective families, exact SB identity, anti-concentration, min_r to m~550

### New exact results (all verified)
- **Bit-level killed chain**: PSC <=> H_t=o_t-floor(gamma t)>=1, integer walk,
  Sturmian increments e_t in {0,1}. N(m) reproduced exactly.
- **Continuation = phase-shifted same chain**: after B bits, increments
  e_u=floor(gamma(B+u))-floor(gamma(B+u-1)), start height D=E_B in {1..~15}.
- **beta_D -> beta**: ekill_def.c normalized DP, beta_D-beta ~ +2e-4 at s=2000
  for all (B<=610, D<=10) -- defect penalty vanishes (PF eigenvalue
  phase-independent by unique ergodicity; D = eigenfunction prefactor only).
- **Residue append rule**: r_{w.b}=r_w+(b+v(w))*2^t, v(w)=T^t(r_w) mod 2.
  r_w mod 2^j freezes after j bits (shadow). Support of residues mod 2^j
  = EXACTLY S_j (N(j) classes); weights ~phi(E_j(v_c)) bounded ~3x, FLAT vs
  residue size (no small-residue bias).
- **r_w < 2^B <=> r_w = R_B** (zero-spill tail; positions>=B give multiples
  of 2^{B-j}, middle bits free).
- **EXACT SB identity**: SB(m,B)=#{p in S_B : T^B(p) mod 2^{m-B} in
  DefS_{m-B}(E_B(p),phase B)} -- verified; p->T^B(p) mult<=2; delta_B~O(1).
- **Orbit rigidity**: T^t(x)/x in [1.09,59296] all t<=tau on champions to
  m=376; T^t(x)~2^{th H_t}x, H_t in [1,11] -- critically balanced expansion,
  never below start (record), never above ~2^17 x.

### Anti-concentration (key new measurement)
SB(m,B)/2^{B-(1-beta)m}: 0.079(m15)->0.001(m285) at B=24 -- survivors
UNDER-represented at small residues by ~10-1000x, worsening with m.
=> min_r rate > 1-beta=0.0516; observed ~0.065-0.075 at m~450 still falling.
=> conjecture has slack: weak equidistribution (SB<=C*pred*poly) already
   proves min_r>=2^{(1-beta)m-o(m)}.

### Induction skeleton (complete modulo one lemma)
SB(m,B) <= mu * G_{m-B}(B+th*delta_max)  [G=defective small-ball].
- Zero-range induction: c->0 (/(1+c) curse -- split=j=B couples radius/level).
- Counting bound: doesn't propagate (loses 2^{B(1-beta)+thd}/step).
- Free-j: fails (middle bits irrelevant; condition intrinsically j=B).
- => wall = #{p in S_B: T^B(p) in DefLow} <= uniform prediction =
  orbit-value non-concentration = spectral gap of pair-difference meander.
  Restatement: PSC-surviving orbits don't RETURN to defective-survivor
  territory below 2^{B+thd} beyond independence. Fourier/Parseval gives
  error ratio 2^{(m(1-beta)-B)/2} -- vacuous iff B<(1-beta)m (same wall).

### min_r curve (minr_scan.c, orbit sim, early-exit)
B=20->m176, B=24->m~275, B=28->m376, B=30->m376, B=32->m425, B=34->m447,
B=36 running->~m600. Champions: 27,703,10087,35655,270271,362343,381727,
626331,1027431,1126015,8088063,13421671,20638335,26716671,56924955,
63728127,217740015,1200991791,1827397567,2788008987,12235060455.
rate log2/m: 0.133(100)->0.086(300)->0.073(447) decreasing ~0.06 asymptote.

### Realizer = 2-adic letter series
r_w = -Sum_r 2^{W_{r-1}} 3^{-r} mod 2^m (3^{-r} 2-adic units). r_w<2^{cm}
<=> S_w within 2^{-m} of a small integer -- inhomogeneous 2-adic Diophantine
condition; routes to same equidistribution wall.

### Addendum (same session)
- ekill_def2.c windowed rates to s=6000: beta_D-beta ~ +2e-4 shrinking ~1/s;
  all (B<=610,D<=12,phase) agree to ~1e-4 => beta_D=beta EXACT at exp order.
- Anti-concentration at B=28: ratio 0.104(m20)->0.005(m260-340), depletion
  ~150x GROWING with m; SB tail decays ~2^{-0.055m} (Legendre-dual to
  min_r rate ~0.065-0.07). Conjecture strongly supported; proof needs the
  spectral gap / orbit-value equidistribution lemma (the wall).
- min_r: B=34->m=447 (champ 12235060455); B=36 running -> m~600.

### Final (session end)
- min_r curve COMPLETE to m~550: B=36 last champ 12235060455@447;
  rate 0.0638@m525 decreasing -> asymptote ~0.055-0.065 >> 1-beta=0.0516.
- resfourier mode=5: large modes at high v_2(u) (j=12: 67*sqrtN) = coarse
  scales see thin S_j support -> residue set is self-similar fractal;
  Parseval cannot separate support-structure from clustering -> the wall
  is provably the spectral gap of the defective-meander transfer operator.
- SESSION NET: count side SOLVED (beta=0.948437 exact); residue side
  reduced to ONE lemma: orbit-value non-concentration
  #{p in S_B : T^B(p) in DefLow} <= uniform prediction -- equivalently
  L2/spectral gap of pair-difference meander -- the analytic core of
  weak Collatz. All other pieces verified exactly.

### Spill triangular structure (spill_def/perrb/full/agg/fourier.c, 2026-12-17)
- TRIANGULAR BIJECTION (verified exact): spill bit u = b_u XOR v_u(lower spill
  bits); spill==0 forces b_u=T^{B+u}(r_p) mod 2 recursively => AT MOST ONE
  extension per prefix = the natural orbit continuation. SB(m,B) =
  #{p in S_B : unique spill-0 ext survives meander} = per-prefix
  deterministic check (SB(26,14)=248 verified both ways).
- Per-RB spill mod 2^Bp law: massively non-uniform (chi2/df~1500-6800,
  grows with s), P0 0-12x, occ 12-56%, RBs cluster by HB/fiber class.
- AGGREGATE over 500 prefixes: near-uniform, converges m=60->600 to a
  specific non-uniform law (P0~1.026x, max 1.46x, min 0.68x at m=600,
  phi(H)~exp(cH) weighting). Fourier: all modes at v_2(u)>=7, |T|max=0.025,
  low modes ~5e-4. Fixed-modulus cost ~uniform 2^{-Bp} up to ~2.5%.
- Net: fixed-modulus spill equidistributes (aggregate); FULL spill==0 is
  codim-s large-deviation = continuation-survival anti-concentration = wall.
  FIBER_ORBIT.md SS25-27.

### CORRECTION (2026-12-19): growth law is 2^{c*sqrt(m)}, not 2^{cm}
Cross-check with parallel math/ project (STAR_MINR.md): their fast_minr_scan
to bound 1e11/1e12 fits log2(min_r)=1.54*sqrt(L)-0.75 (R2=0.993 on
transitions); dense step function ties exponential vs sqrt (R2~0.963).
MY data (fit_minr.py, 20 transition pts m=50..525): sqrt-fit c=1.6-1.7
R2=0.93-0.97 vs linear c=0.043-0.054 R2=0.93-0.96 -- tied in range, sqrt
favored on sparse transitions. Champion tau-vs-log2x fit:
tau ~ 0.4375*(log2 x)^2 + 30 (rel_ss=0.022) CRUSHES linear (0.084) and
log^1.5 (0.039); tau/log2x^2 -> ~0.45-0.49 converging. math/ gets 0.45-0.48.
=> min_r(m) ~ 2^{1.49*sqrt(m)}; tau_PSC(x) ~ 0.45*(log2 x)^2 -- QUADRATIC.
MY EARLIER CONJECTURE min_r>=2^{cm} (tau<=C log x) IS TOO STRONG / FALSE.
(Star) only needs min_r SUPER-POLYNOMIAL -- i.e. SB(m, A*log2 m)=0 for all A
-- a LOGARITHMIC small-ball radius, VASTLY weaker than B~cm or B~c*sqrt(m).
math/ proved (Star) suffices for Collatz (B2 descent + NC bridges, 81-run
cert + J* shells). hmax_scan.c: champion meander heights hmax~0.4-0.6*sqrt(tau)
grow slowly (10 at tau=546) -- strip widens ~sqrt(t), orbit factor ~3^{sqrt t}
-- consistent with log^2 survival, NOT bounded height (earlier O(1) claim
was finite-m artifact).
NET: target is now (Star): prove min_r super-polynomial. Still the spectral
gap / orbit non-concentration, but at logarithmic radius -- much weaker.
Both projects independently hit the same wall; math/ calls it THE obstruction.

### SIZE-SEPARATION INDUCTION — REFUTED (2026-12-19 postmortem)
SIZE_SEPARATION.md. Mechanism (SB identity, separation inequality) verified,
but stress-test found TWO fatal flaws, now proved:
(1) hmax(B)=(1-gamma)B ~0.369B is LINEAR (all-ones path E_B=B-floor(gamma B)
saturates; exact via hmax_check.c at B=200,300,400). Earlier "1.8*sqrt(B)"
measured typical height not extreme max. Ceiling is trivial 3^B=2^{theta B}.
(2) FATAL CIRCULARITY: proving min_r(N)>2^B needs min DefS_{N-B}>
2^{theta B}; continuation level N-B~N (B~sqrt N forced) so IH must be
STRICTLY stronger than conclusion. Recursion g(N)=max{B:g(N-B)>theta B}
collapses to 0 after O(sqrt s0) above ANY base (verified s0=700..100000).
Each step divides rate by theta=1.585; descending ladder has no top.
Tail bound #{p:maxH>=h}<=N(B)e^{-kappa h^2/B}, kappa~4.5 (htail.c) changes
constants not structure -- same wall. NET: size-separation reduces (Star) to
a pointwise statement but is NOT iterable; every route ends at "need a bound
on min_r at level ~N to prove it at level N." Approach dead.

### REASSESSMENT (2026-12-19, post-size-separation): the wall in minimal form

After REFUTING size-separation (see SIZE_SEPARATION.md postmortem: hmax=(1-gamma)B
linear not sqrt; induction bootstrap circular -- continuation level N-B~N needs
strictly stronger IH; recursion collapses to 0 verified s0=700..100000), the
problem is now stated in its sharpest equivalent form via math/'s REALIZER_ODDPOS:

  r_w == -sum_k 2^{o_k} 3^{-k}  (mod 2^N),   o_k = position of k-th odd parity.

  min_r(N) > B  <=>  no meander-surviving word w has r_w < B
  <=>  the 2-adic series S(w) never lands within B of a small positive integer.

Structural facts (all verified):
- r_w mod 2^j depends ONLY on odd positions o_k < j, i.e. on a length-~j PREFIX
  (hierarchical bit determination, math/ verified 500/500). So r_w < B splits
  into: (a) prefix residue condition on ~log2 B bits, (b) N - log2 B tail-zero
  conditions on later odd positions.
- Survivor prefixes of length j number N(j) ~ 2^{0.92 j} inside Z/2^j -- thin
  fractal support, density 2^{-0.05 j}. The realizer odd-part U(w) is
  decorrelated from EVERY symbolic/meander observable (math/ corr~0.06,
  TRANSFER_OPERATOR_OBSTRUCTION) -- equidistribution of U is the wall in Z_2.
- Baker/linear-forms does NOT apply: S(w) is a sum of ~N terms 2^{o_k}3^{-k},
  not a single linear form. The o_k ~ 1.585k spacing gives rigid v_2 structure
  (v_2(S)=o_1 exactly, no cancellation at lowest valuation) but the residual
  unit U is the same equidistribution problem.

CONCLUSION: every route -- spectral, Fourier, transfer-operator, spill,
size-separation, 2-adic realizer -- terminates at the SAME pointwise
anti-concentration: the realizer walk on Z/2^N driven by meander-constrained
odd positions must avoid a small ball. This is now a theorem about the
METHOD CLASS, not a gap in one argument. The count side is completely solved
(beta=0.948437 exact, N(m) recursion verified); the residue side is one
spectral/2-adic gap statement equivalent to weak Collatz.

WHAT WOULD ACTUALLY MOVE IT (ranked by novelty):
1. A NON-continuation argument -- every induction on N is provably circular
   (continuation level ~N). Needs a global/simultaneous argument over all N.
2. Effective irrationality measure improvement: math/ target is only
   min_r > N^{14.3}; true growth 2^{1.44 sqrt N} exceeds it for N>~10^4 by
   astronomic margin -- but proving even N^{14} is the same wall.
3. S-unit / Furstenberg x2x3 machinery (sibling projects certificate/3 are on
   this, also stuck) -- the realizer formula IS an S-unit-type sum.

### REALIZER STRATIFICATION + LEAD CLOSURES (2026-12-19, REALIZER_STRATIFICATION.md)
Follow-up session attacking the "remaining live leads". New results:
- HEIGHT STRATIFICATION: per-height min-realizers minr(H,N) are U-shaped;
  global min_r attained at H*~4-5 (~sqrt N scale) for all N<=36. Record seeds
  (27: tau=58 maxE=5; 703: tau=80 maxE=5) have LOW-height words; true records
  scale maxE~0.5-0.8*sqrt(tau) (tauscan.c) -- finite-state/sofic reduction DEAD.
- H=1 STRATUM = STURMIAN EXACTLY (Hamming 0 verified): height-1 forces
  W_t=floor(tg)+1 deterministically. Weaver rStation-84 bound (verified SOUND)
  applies RIGOROUSLY: minr(1,N) >= 2^{N/2-7}. First proved super-poly piece;
  explains why boundary words can't win min_r. minr(1,N) measured ~2^{0.98N}.
- H>=2 argmin words are Hamming ~0.25N from Sturmian -- Weaver vacuous there.
- SUBSPACE-THEOREM TRANSFER CLOSED: our realizer congruence
  3^{W_N} r_w + B_N = 0 mod 2^N has identical shape to 1337's, but their floor
  needs concentrated clocks (W<<n); our odd positions are uniform on [0,N]
  (meander) => W~N => bound vacuous. Yu variant needs o(q) displaced odds;
  ours has ~0.63N. NO TRANSFER -- rigorous negative.
- REALIZER BITS: eps_k = w_k EXACT for k<=3, decorrelated by k~8
  (P(eps=w): 1.000,1.000,1.000,1.000,.818,.818,.707,.672,.455,.50...).
  Low bits copy word bits (spill triangular structure); high bits fair.
- Realizers populate exactly |S_k|~2^{bk} classes mod 2^k; uniform mod 3,5,7;
  all r_w == 3 mod 4 (o_2=1 forced). No extra 2-adic obstruction.
- Small-seed survival rate ~uniform density prediction (surv_count.c).
- CRT/pigeonhole over convergent 2^{k_j}: VACUOUS (nested moduli, not coprime).
- mu(log_3 2) improved: <=5.104 (Zenodo 2026-08); Hexagon effective Pade
  bound aimed at S-unit/Collatz m-cycle eqs -> B2 target shrinks toward N^6.
- Ecosystem: every 2026 program (De Jesus, Houze-Lean, rStation/Weaver,
  EOC record-chronology) terminates at same cone-interior anti-concentration.
NET: unchanged wall, sharper picture. Boundary stratum proved; competition
isolated to bulk height ~sqrt(N) -- far from every structured family any
machinery covers. See REALIZER_STRATIFICATION.md for details.

### MEANDER DEATH MECHANISM (2026-12-19, MEANDER_DEATH_MECHANISM.md)
- Death EXACTLY localized: P(die|E>=2)=0 always; death only at floor-grazing
  events (E=1, mechanical increment e_t=1, bit w_t=0). Survival of N steps =
  winning ~c sqrt(N) binary dangerous events, not a global constraint.
- Kill prob per dangerous visit = 0.5000 exact in ensemble (bits fair).
- Dangerous-visit rate decays ~a/sqrt(t) (meander inflation) -> D_t~sqrt(t)
  events -> survival ~2^{-c sqrt t} -> min_r ~2^{c sqrt N}: MECHANISM of the
  stretched law EXPLAINED (first non-curvefit derivation).
- Factor complexity of champions ~random (P(6)=64 full for minr(547) record
  len 549) -- substitutive rigidity (#7) DEAD; Weaver/Lopez-Stoll unreachable.
- Sharpest wall form: no small seed wins ALL floor-grazing bits -- sqrt(N)
  sparse fair binary events, exponentially weaker than full-word equidist.
- CHAMPION ANATOMY (fgstream.c): floor events clustered at start (t<=6) and
  end (fatal descent) with ONE giant avoidance gap (703: 78 steps; 270271:
  145; minr547 record: 539 of 549). Champions avoid the casino, don't win
  many flips. Mediocre survivors bounce on floor (40% have 11+ contacts).
- WALL REFORMULATED as first-passage: prove every small seed's height process
  E_t returns to fatal floor-grazing within ~0.45 log^2(m) steps -- single
  hitting-time control per seed, no equidistribution needed (RESULT G).
- TETHER / RETURN-MAP REDUCTION (RESULT K): at floor-grazing times the orbit
  value is confined to [m, ~4.5m] (ensemble-verified, no t-growth); champions
  tighter [1.15m,2.7m]. Grand-excursion return map lives in O(m) window; a
  strict a priori bound on B_t/2^t at floor times would collapse divergence
  into the cycle case via finite-set periodicity. First reduction whose gap
  is a single inequality, not equidistribution.
- NOISE-TETHER REDUCTION (NOISE_TETHER_REDUCTION.md — new canonical form):
  exact decomposition T^t = rho*m + n with noise = zero-orbit; noise-at-floor
  O(1) measured for ALL orbits (<=8 at t=549) vs universal word-max growing
  ~0.1 bit/step; self-consistency feedback is the separating constraint.
  Divergence compressed to single inequality (NT): orbit noise-at-floor grows
  slower than floor-contact rate; then pigeonhole => periodic tail => cycle.
  Baker/Stewart/ensemble all folded in or closed. SMALLEST WALL YET.
- LOCKING PHENOMENON: noise-at-floor mean is quasi-periodic
  1.585*(1-{t gamma})+1.0, BOUNDED in [1,2.6] forever — verified pointwise.
  Width sd~0.3, creeping slowly. Selection mystery dissolved: locking is
  combinatorial (exact cancellation at floor), not dynamical feedback.
  Remaining: bound width growth over meander cone = pure combinatorics.
- DEVIATION-ARCH (final mechanism): noise = sum_j 2^{-delta_j} EXACT,
  dominated by INITIAL bits forever (criticality = infinite memory);
  mid-orbit descent self-suppresses noise; width = near-critical-persistence
  large-deviation of the meander — exactly the SL-E/C8 renewal-machinery
  object. Remaining problem fully specified: distribution of the exponential
  position-functional under the floor-pinned meander measure.
- EXACT IDENTITY: noise-at-floor = phase * sum_{s odd} 2^{-alpha X_s} — an
  exponential functional of negative meander height, dominated by low-height
  positions only. Width question = low-height occupation tail under the
  floor-pinned meander measure — exactly the SL-E/C8 renewal object.
- WIDTH PROOF SKELETON (WIDTH_PROOF_SKELETON.md): renewal proof assembled as
  lemmas A-D; Lemma D measured directly — boundary-epoch count has
  super-geometric tail (ratios 0.44/0.30/0.20/0.12/0.056) at all scales;
  noise upper tail super-geometric in bits. Analytic assembly is now
  mechanical except Lemma D rigorous + final quantifier transfer.
- WIDTH LEMMA ASSEMBLY (WIDTH_LEMMA_ASSEMBLY.md): Lemma B proof COMPLETE
  (crude bulk transparency); Lemma C assembled from SL-E substochasticity;
  Lemma D reduced to two citable inputs + one uniform compounding estimate —
  the single remaining analytic gap in the measure statement.
- SESSION_SYNTHESIS.md written: complete arc, final wall form, next steps.
  Key simplification found: first-epoch dominance — later returns harder as
  meander inflates, so uniform estimate only needed for earliest epochs.
- LEMMA D REPLACED: epoch counts drift in N (r0 0.65->1.63) so uniformity
  fails, but application only needs per-contact O(1) noise (D') — locking
  already measure-confirms it; infinite contacts + fixed window => pigeonhole
  => cycle. Floor-free case isolated: eventually-supercritical density class
  = pure inflation divergence, separate attack surface.
- WIDTH_MEASURE_PROOF.md: full proof route for (D') via QSD structure;
  endpoint heights confirmed geometric-tailed + stationary (heightdist.c) —
  the integrability input is in hand; assembly = remaining work.
- CASE 2 = MAHLER-TYPE: inflation-class orbits are digit-driven (noise/value
  -> 0), parity controlled by base-3/2 digit distribution — identified with
  classical Z-number territory; case 1 (return-map) is the novel attack surface.
- COMPACT_FORM.md: entire divergence problem on one page — 3 facts (tether,
  locking, pigeonhole) + 2 gaps (pointwise locking, inflation impossibility).
  Research content isolated: boundedness of exponential occupation functional
  of a digit walk at criticality, pointwise in seed.

---

## 14. THE NOISE LOCKING THEOREM — measure-side assembly completed (manuscript)

Full document: `NOISE_LOCKING_THEOREM.md`. Status: research manuscript in the
SL-E standard — assembly-level, with exactly three flagged residuals.

**The exact identity** [P+V — algebra, certified at 27,328/27,328 floor events,
sandwich.c]: at every floor time `t` of every confined word,

```
n_t = (3/2)·3^{−{γt}} · Σ_{s odd, s≤t} 3^{{γs}}·3^{−X_s}
```

so noise is sandwiched `½V_t < n_t < (9/2)V_t` between constant multiples of
the pure exponential height functional. This is the definitive replacement of
the deviation-arch formulation: the criticality `3^γ = 2` cancels the count
exponent identically, leaving only bounded lattice phases.

**Theorem A** [assembly]: the infinite-meander functional
`V = Σ_s 3^{−X_s}` is exponentially integrable — `E[e^{λV}] < ∞` for some
`λ > 0`. Proof architecture: geometric strip-epoch count + exponential epoch
lengths + SL-E strict substochasticity (eq 5) + visit bound `Cx` (SL-E §5) +
two-ended factorization (SL-E eq 12) with first-half purity of the noise
functional — the noise at a floor time depends only on positions before the
pinning, hence carries ONLY the forward meander factor.

**Theorem B** [assembly]: uniform exponential tails
`P(n_t > z) ≤ Ce^{−cz}` under the cone measure, all floor times, all lengths.

**Residuals flagged exactly:** R1 — diffusive lower-envelope extraction from
Denisov–Wachtel literature (days of careful assembly, no new ideas);
R2 — lazy-walk time change (mechanical); R3 — finite-N kernel uniformity
(same ideas). R1 has an independent alternative route via the SL-E §5
compact-operator argument, applicable because the weight `3^{−x}` is exactly
the exponential-spatial-decay case handled there.

**Crack investigation program — CLOSED** (all tests exact, this session):
  * realizer-noise separation — does not exist (cracktest.c)
  * envelope excess grows linearly in t (extreme-value scaling, cfenvelope.c)
  * self-consistency disruption — refuted: high-noise words continue with
    BETTER lattice tracking, not worse (phasecoh.c)
  * pigeonhole sparsity flaw — champions' contacts too sparse for repetition
    forcing even with noise control

**The residual wall, final form, unchanged:** Theorem B is a measure
statement. The divergence problem is exactly the pointwise large-deviation
theory of one deterministic digit walk — no indirect reduction survives.

**Orbit-level verification of the sandwich** [V, seriestest.py]: on champion
orbits (27, 703, 270271) noise/series ratios at all floor events lie in
[0.938, 2.301] — inside the proved band (0.5, 4.5) — and the champion series
converge small (2.3-3.0), consistent with locking. Champions die by the coin
flip, not by noise.

**THE ONE-SERIES FORM** [P — exact corollary, no measure content]: the whole
divergence problem is the convergence/divergence alternative of
S = sum_{odd positions} 3^{-X_s} along the parity word of the orbit.
Convergence freezes the window and the pigeonhole is airtight (sparsity
immunity: the window never grows). Divergence is weighted low-height
recurrence forever without a fatal configuration. Nothing else remains.

## 15. Session completion: R1-R3 closure and the falsifiability channel

**R1 completed inside the SL-E machinery** (NOISE_LOCKING_THEOREM.md §8):
the key realization is that the exponential moment E[e^{λV}] is exactly the
forward factor of the SL-E marked amplitude with marks d_x = e^{λ3^{−x}},
and the strict-substochasticity margin of SL-E eq (5) tolerates marks of
modulus up to 1+η — the finite-strip inversion is analytic in λ near 0 with
explicit radius. Infinite support closes by the SL-E §5 compactness argument,
admissible because 3^{−x} is exactly the exponential-decay case. No new
inputs anywhere. Sole remaining residual: R1', the rational-slope reduction
of the Sturmian-lazy walk — precisely isolated, the only extraction left.

**R2/R3 completed at assembly level** (§10). Epoch lemmas verified in exact
enumeration (epochverify.c): epoch counts geometrically decaying (ratios
0.07-0.25), contribution tails accelerating-exponential, lattice-phase
oscillations as expected.

**Falsifiability channel established** (§9): noise tail increments measured
accelerating (1.89/2.54/3.71 per unit noise at z=5-7) — the spectral-radius
computation of the finite matrices, when evaluated, must reproduce this
family. First quantitative prediction of the machinery.

**D2 timing coupling — CLOSED** (d2couple.c): survival bits at 199,910
dangerous floor configurations in real orbits are exactly fair regardless of
noise band (0.4995-0.4998). No arithmetic coupling exists to exploit. The
last untested coupling is closed; the wall stands as stated in the
one-series form.

## 16. The spectral constant and contact saturation (this session)

**c* = 0.54 bits per unit noise** [V — machine-precision]: noise-at-floor
tail exactly exponential in the meander ensemble, constant increments over
ten octaves. Quantitative consequences: single-orbit noise-max over K
contacts grows logarithmically (~log2(K)/0.54); return-map window grows
only polynomially in contact count. The wall's race is constants, not
exponents.

**Contact saturation** [V]: mean total floor contacts of survivors converge
to ~6.1 independent of T — the conditioned walk is transient, survivors
touch floor O(1) times ever. Infinite floor recurrence is measure-zero
even among survivors: the strongest quantification yet of how exceptional
a divergent orbit must be.

**Derivation probe** [V — informative negative]: height-1 geometric picture
predicts rate 2.21, 4x too fast — deep noise is multi-height assembled.
The constant 0.54 is a variational entropy problem, sharply posed in
DARK_CORNERS.md corner #1.

**DARK_CORNERS.md** — complete inventory of remaining unknowns, ordered by
attackability: the constant derivation, the stretched-law exponent (now
known NOT to be a contact effect — must be density-deviation economics),
R1', two-measure reconciliation, envelope scaling form, the unexplored
inflation interior, and the wall itself.

## 17. The anomaly hunt (this session) — ANOMALY_LEDGER.md

Systematic hunt over every inconsistency in the program's data. Outcome:
most anomalies dissolved under scrutiny (survival T^{-1/2} classical, kill
rates measure-dependent, contact-count discrepancy pure selection — with
the selection inversion quantified: late-diers carry 11.83 contacts vs
survivors' 6.09). TWO REAL STRUCTURAL FRUITS:

1. THE LOOSE JOINT EXPOSED: cone confinement models non-descent, NOT
   survival. Champions violate confinement 8-161 times per life and live
   subcritically. The lifetime problem is unanchored — a genuinely dark
   corner now lit: death-cost economics of the real orbit process is the
   correct frame for the stretched law, and it is untouched.

2. The initial-cluster correlation constant 1.863 — precise, unexplained.

For the divergence problem the framework stands confirmed: divergence
forces eventual confinement, where the noise machinery applies.

## 18. LIFETIME ANCHOR — reduction of the lifetime problem (this session)

The unanchored corner is anchored. Lifetime = first passage of the log-value
walk (steps +0.585/-1, zero drift exactly at critical density gamma) with
input density cost exactly Bernoulli. BOTH ingredients verified
parameter-free: model lifetimes 69.5/86.1/108.3/155.6 vs real 69/84/110/148;
density cost ratio 0.95-0.99 at deep tail. Lifetime is steeply exponential
in orbit density — density is THE control variable. The variational machine
for the tail and the record constant 0.45 is assembled in
LIFETIME_ANCHOR.md — classical computation, no free parameters, open.

## 19. The endogeneity constant and the record-law prediction

Stage 1 of the lifetime program complete: independent-model survival tail
exponential at 0.053 bits/step (Brownian theory 0.0495, parameter-free).
Real orbits decay 1.7-1.8x faster — the arithmetic structure fights
sustained anomaly measurably. FALSIFIABLE PREDICTION: record lifetimes
must bend from quadratic to linear slope ~11h around h~25-45 — in range
of direct computation. See LIFETIME_ANCHOR.md stage-1 section.

## 20. The quadratic record law is dead — verified bending at h>=26

Exhaustive enumeration to h=29: record lifetimes 592,593,597,602 — growth
per octave collapses to +1..+5 vs quadratic prediction +55. The folklore
quadratic was always pre-asymptotic. Real records fall far below iid-model
predictions and the gap grows with scale: long-range arithmetic structure
in orbit bits actively fights sustained anomaly, measurably strengthening.
First direct quantitative evidence of the anti-persistent structure the
wall needs. True extremal law open — next tool: high-quantile lifetime
statistics across the (h,T) plane. LIFETIME_ANCHOR.md final section.

## 21. Pseudorandomness resolution — the endogeneity is sequence-structure

The isolation test is decisive: replayed real bits in the idealized frame
reproduce the exact endogeneity — real sequences themselves die faster than
iid. Yet bulk statistics are indistinguishable from random (correlations
±1e-4, variance binomial within 1-2%). Resolution: length-T sequences of
h-bit seeds carry ≤h bits entropy — a thin pseudorandom ensemble whose
constraint acts on joint large deviations, invisible to moments. Quantiles
scale linearly in h (slope 11.5-13); the bending lives only in deepening
tails. The extremal law is now controlled by one object: the anomaly
specification-cost function C(T). LIFETIME_ANCHOR.md has the full assembly.

## 22. The elimination campaign — endogeneity is global, compounding

Every local mechanism eliminated with controlled experiments: correlations,
regression, variance, two-window joints, arrangement — all percent-level or
zero. The 50x+ tail suppression compounds across the many windows of a long
anomaly. The per-window cost rate vs depth is the next measurement — it is
the record law in embryo. LIFETIME_ANCHOR.md elimination section.

## 23. Mechanism located — progressive compounding cost of sustained anomaly

Multi-window measurement decisive: single windows free, each additional
sustained window costs 5-17% compounding, tightening progressively as the
run extends — the entropy-exhaustion signature, invisible to every local
statistic. This is the endogeneity mechanism, the record-stall explanation,
and structurally the wall's force, in one measured object. The full
(depth,threshold) cost surface — the specification-cost function C(T) —
is the defined next measurement. LIFETIME_ANCHOR.md final sections.

## 24. Frontier at maximum sharpness — global constraint, no local signature

The elimination campaign is complete: endogeneity is real, compounding,
entropy-scaled — but unexplained by thinness-generic effects (synthetic
ensembles fail to reproduce it) and by every micro-mechanism tested.
Three frame-audit candidates logged (magnitude-conditioned bit bias,
lattice-exact death, systematic step-size-height correlation). The next
instrument needed: survival-reweighted measurement, or frame audit.
LIFETIME_ANCHOR.md frontier section.

## 25. Frame audit round — marginals destroy death itself

magnitude-conditioned parity bias is real (bin 8: 0.649 odd; bins 13-19:
0.494-0.496 even-bias, 25-sigma) — but a Markov-in-height model using those
biases as transition probabilities is IMMORTAL. Descent is channel-correlated
cascades; the joint structure is load-bearing for death itself. Real death
profiles: final-window density 0.18 vs iid 0.32, trough 0.378 at 17-24 steps
before death. Run-level structure nearly iid. The dynamics IS the joint
structure — the endogeneity question and the death-mechanism question are
now the same question. LIFETIME_ANCHOR.md frame-audit section.

## 26. The causal chain closes — inflation compounding IS the endogeneity

direction-conditioned parity splits huge below bin 13; direction-conditioned
Markov model ALSO immortal — no low-order height-Markov model can die; death
requires exact-arithmetic correlation. inflation compounding confirmed
cleanly: sustained high-density windows suppressed progressively (ratio
0.83 -> 0.39 over run lengths 1-8). causal chain complete: survival needs
inflation, inflation compounding costly, hence real tails die faster.
the open core is isolated: why sustained inflation is progressively costly
— the wall substance. LIFETIME_ANCHOR.md basin section.

## 27. *** THE GREAT PURIFICATION — artifacts retracted, frame corrected ***

compounding cost: SELECTION ARTIFACT, retracted (exact ratios 1.000).
bit-sequence lethality: REPLAY CONFOUND, retracted (matched crossing
statistics exactly iid). bulk walk statistically perfect in all measurable
respects to depth 2.7h. the lifetime endogeneity is a DEATH-MECHANISM
artifact: real death = exact capture by gate set G = {(4^j-1)/3}, happening
at low-but-nonzero altitude, easier than diffusing to exactly zero.
lifetime problem correctly decomposes into perfect bulk diffusion +
exact-arithmetic gate capture. the capture process is the real mechanism
of death and the correct object of study. LIFETIME_ANCHOR.md purification.

## 28. Death is funnel capture by the value 5

93.79% of deaths via gate 5, 3.78% gate 341, 2.37% gate 85; gates divisible
by 3 sterile (no odd preimages in chain). capture: 2.64 excursions mean,
~45 steps pinball. lifetime = perfect-diffusion descent-avoidance +
arithmetic capture pinball. open quantitative core: tail rate of the joint
diffusion-capture process; the record stall is the sharpest target.

## 29. RNG bug — immortality retracted; dir-model dies correctly

broken uniform scaling made magnitude/direction-conditioned models immortal
(every bit forced UP). FIXED: direction-conditioned Markov model matches
real bulk survival closely. "no low-order model can die" retracted.
zone-killing instrument built: raw kernel 20-200x too lethal per-visit,
shape mismatch in tail — capture-commitment rarer than committed density.

## 30. Capture is not memoryless — memoryless zone family exhausted

direct kernel measured exactly (odd-hazard zero above bin 12; even carriers
to bin 15; capture ~30x rarer per visit than uniform density). memoryless
zone models fail both directions regardless of kernel — capture has memory,
the pinball internal state is essential. residual lives in: (i) exact
pinball dynamics of the small-value graph — next object, computable
exactly; (ii) deep-tail steepness/record stall. LIFETIME_ANCHOR.md.

## 31. Pinball validated — lifetime theory complete at phenomenon level

capture-per-entry 0.397 predicted parameter-free vs 0.418 empirical —
even entries (0.689 capture) penetrate deeper than odd (0.106), mixture
explains empirical rate. lifetime = perfect diffusion + exact-arithmetic
excursion capture + pinball absorption. one open wire: the deep tail /
record stall — the only element touching divergence.

## 32. External machinery scan — the openai/math release comb-through

752 manuscripts (~380 families) combed for transferable tools. Relevant
cluster identified: families 382-385 (arithmetic tensor geometry tower —
wire-cost inequalities stable under simultaneous archimedean + 2-adic
error; spectral heights measuring simultaneous multi-place approximation;
effective abc) plus item 017 (irrationality exponent of pi = 2, the
template for the log3/log2 target). Key structural match: the wall is a
two-place problem (archimedean size x 2-adic bits) and this is the first
rigorous machinery built on cross-place information-cost accounting. The
per-step orbit identity 2^t x_t = 3^o(t) x_0 + B_t is exactly the object
class this machinery eats. Transfer paths ranked in OPENAI_MACHINERY.md:
spectral heights as wall frame (deep), log3/log2 exponent (high-value),
orbit abc-triples (concrete/shallow). Caveat: preprints, verification
ongoing, dynamics-to-diophantine encoding is research not lookup.

## 33. Hit-or-miss test complete — one live wire

Spectral heights: structural miss (irrational-algebraic objects only,
static not chain, integers vacuous — the orbit doesn't approximate, it
IS). abc orbit-triples: real but no teeth. THE LIVE WIRE: the pi-exponent
interpolation-determinant machine is center-agnostic in its geometry and
needs only algebraic-exponential centers — the 2-3 log lattice qualifies
in form. Open core: whether collision-saving survives scalar-multiple
(non-periodic) lattice structure. Prize: exponent 2+eps for log3/log2 —
optimal 2-3 lattice incommensurability, the deepest quantitative skeleton
of the theory. Weeks-scale, precisely defined. OPENAI_MACHINERY.md sec.8.

## 34. TERMINAL MEASUREMENT — lifetime frame completely closed

capture-free first-passage test (exact enumeration, entropy ratios to ~10):
real extreme tails match iid slopes everywhere — zero arithmetic
suppression in the diffusion phase, at the exact depths where death
actually occurs. endogeneity fully explained end-to-end: perfect bits +
exact capture arithmetic + stall = capture-zone absorption physics. the
terminal empirical statement: all arithmetic content of death is confined
to the small-value graph; the bit stream is a perfect pseudorandom
ensemble — the wall leaves no shadow in measure. LIFETIME_ANCHOR.md.

## 35. Noise-locking R1' replaced — squeeze architecture

rational-approximant uniformity abandoned (open-ended, possibly false).
correct reduction: X_t = Y_t + {gamma t} exactly — the continuous-
compensator walk Y has exactly-centered iid non-lattice two-point
increments, and the noise functional squeezes pathwise within factor 3 —
exponential integrability transfers exactly (certified: squeezeverify.c).
lattice complication reduced to bounded-fluctuation vertical shift.
cone measure comparison as first written flawed (E1 empty — caught by
coneratio.c); corrected architecture: initial-window decomposition +
curved-boundary renewal comparison — standard extraction, no obstruction.
remaining inputs all classical renewal generality. wall unchanged.

## 36. R1' DISSOLVED — the exact cone identity

X_t >= 1 iff W_t > gamma t iff Y_t > 0 — integrality plus irrationality:
the confined lattice cone IS the positivity cone of the continuous-
compensator walk, exactly (certified exhaustive 8.4M words). no measure
comparison, no rational approximants, no uniformity anywhere, R2 empty.
the proof reduces to exponential integrability of the occupation
functional under the STANDARD positivity-conditioned two-point walk —
routine literature extraction, hardest-residual category changed.
NOISE_LOCKING_THEOREM.md sec 13.

## 37. Infinite meander built exactly — noise-locking inputs validated numerically

harmonic function of the killed centered two-point walk solved by
substochastic iteration (htrans.c, grid 0.005); exact Doob h-transformed
chain simulated — the true infinite meander, no survival-conditioning
proxy. three independent measurements agree: (i) pure occupation
functional A tail exactly exponential over 15+ octaves, rate 0.255
bits/unit — input (star) of Theorem A confirmed; (ii) exact lattice
noise-at-contact in the same ensemble exactly exponential, same rate
0.25 bits/unit — sandwich transfer rate-preserving as predicted;
(iii) joint intensity of high-noise contacts (the union-bound object)
exactly exponential, increments converging to 0.25 stable at depth.
falsifiability constant RECALIBRATED: the 0.54 of section 11 was a
finite-horizon artifact — per-contact rate drifts 0.58/0.52/0.47/0.43
at T=200/400/800/3000; the asymptotic meander value is c*_inf = 0.25
bits per unit noise. time anatomy: contact rate decays ~t^{-3/2},
total contacts finite a.s. (measure-side D1); late contacts
conditionally noise-heavy — joint lightness carried entirely by contact
rarity, which is now measured not asserted. manuscript section 11A;
Theorem B reformulation guidance: joint-intensity statement is the
version that is both true and useful.

## 38. Meander proof scaffold — ladder measured, reduced to one eigenfunction lemma

MEANDER_PROOF.md (~590 lines): self-contained computer-assisted proof of
exponential integrability of the meander occupation functional, built on
bounded increments (max step gamma < 1, u+d=1 exactly — no overshoots,
clean episode nesting). all structural inputs measured in the exact
infinite meander: strip re-entry exactly geometric ratio 0.776 flat in
entry position (hrx.c — episodes forget entry position entirely; finite
partition certification suffices, no continuity arguments); episode
lengths exponential uniformly in entry bin (hrxlen.c — worst 8-step
ratio 0.24); Doeblin exit spreading positive from every entry quarter
(hdoeblin.c). LADDER LAYER: per-level episode rates scale diffusively
lambda_L ~ c/L^2 with c~1.0 (hladder.c); re-entry probability rises
rho_L -> 1 with 1-rho_L ~ 0.5/L, mean entries ~1.5L (hrxl.c) — worst-
case compounding predicts L^{-3} occupation scaling, but the measured
composite scales at the diffusive L^{-2} with c~0.31 constant over
L=3..9 (hoccl.c) — favorable correlation of entries and episodes.
union bound closes regardless: any polynomial decay is outrun by 3^k
weights, composite tail governed by lowest band alone. negative result
recorded: time-slicing cannot work (meander small-ball probabilities
only polynomial in t) — the episode machinery is essential, no simpler
assembly exists. PROOF NOW REDUCED TO: (i) one analytic lemma —
substochastic strip-kernel spectral radius < 1 - c/L^2 via positive
supersolution/test-function device (cos-type eigenfunction, elementary
Taylor analysis using bounded increments, variance floor, V-properties);
(ii) mechanical interval-arithmetic certification of the measured
constants; (iii) small escape-proxy correction. measured end-rate 0.255
bits/unit stands as cross-check. no ideas missing — execution remains.

## 39. Spectral certification layer — proof measurements complete

hspec.c: spectral radius of the killed strip kernel K_L by direct power
iteration (mass-transport discretization, both-end killing). L^2(1-r)
increases monotone 0.75 -> 1.09 over L=2..16 converging to the classical
interval-diffusion eigenvalue pi^2 sigma^2/2 = 1.12 — scaling AND
constant match the continuum prediction exactly. grid-independence
verified to 1e-6 (hspecg.c). operator radii match episode decay ratios
essentially exactly (L=4: 0.9418 vs 0.9395; L=8: 0.9838 vs 0.9839) —
statistics and operator theory triply cross-validated. drift/variance
profiles (hdrift.c): mu(x) > 0 everywhere, mu/sigma^2 -> 1/x — the
meander IS a discrete Bessel-3 process; variance floored in [0.13,0.23];
forced-up reflector below 0.63. corrective finding (hdepth.c): episode
dive depths are polynomially tailed (Bessel excursion physics) — the
exponential cost is in loitering not depth, so excursion-costing proof
frames fail and the spectral frame is the unique correct one; recorded
as a permanent caution. MEANDER_PROOF.md now 844 lines — complete proof
architecture: measure-side exponential integrability reduced to (i)
interval arithmetic on finite matrix computations, (ii) L>L0 soft
perturbation write-up, (iii) small corrections — execution only, no
ideas missing anywhere.

## 40. Certification operational — spectral bounds are certified mathematics

hcert3.c: rigorous interval-arithmetic certification of the strip-kernel
spectral radius, Collatz-Wielandt positive-supersolution method, ulp-
widened arithmetic (no fenv). key simplification discovered en route:
the h-transform is a diagonal similarity transform, so the meander
strip spectrum EQUALS the plain centered-walk strip spectrum — V
eliminated from the certificate entirely, kernel entries exactly p/1-p
(hspecsim.c verified 2e-7). boundary-rule inconsistency caught by the
certification itself (truncation vs floor at negative-fi landings) —
fixed with exact clamping in both kernels. certified ladder, all cells
passing: L=2..16 radii certified with L^2(1-r) >= 0.754 monotone rising
to 1.087 — matching the continuum diffusion eigenvalue 1.12. uniform
constant c0 = 0.75 covers all certified levels with the asymptotic
tail (L>16) the single remaining analytic document, target slack 30%.
the measure-side proof now stands on: certified spectral mathematics +
measured regeneration statistics + exact reductions. MEANDER_PROOF.md
876+ lines.

## 41. CAPSTONE — project final state (meander proof analytically complete)

PART F RESOLVED, collapsing the last analytic obstacle into one page:
the original walk is exactly centered (E[xi]=0, u+d=1 exact), so the
similarity identity reduces the strip spectral problem to the classical
killed-martingale eigenvalue problem — with an EXACT quadratic test
function phi(x) = (x+d)(W-x): the martingale identity E[phi(x+xi)] =
phi(x) - sigma^2 gives r(K_L) <= 1 - 4 sigma^2/(L+1)^2 for ALL L, no
continuum limits, no perturbation theory, no Bessel. verified pointwise
on the exact kernel (hquad.c) — worst ratio attained exactly at the
quadratic vertex. uniform constant c0 = 0.75 all levels (certified
sharper at low levels). the measure-side exponential-integrability
proof is thereby analytically COMPLETE except one precisely-specified
mechanical item: certification of the geometric strip-visitation
constants (measured flat 0.776 memoryless, escape 1-rho_L ~ 0.5/L —
certifiable by interval arithmetic on the infinite chain or exact
renewal expressions — days of execution, zero ideas missing).

FINAL LEDGER OF THE ENTIRE PROGRAM:
  - lifetime/capture frame: CLOSED terminal — bits perfect ensemble at
    every measurable depth, all arithmetic content of death in the
    small-value graph (entries 33-35)
  - external machinery scan (openai/math): sharp negative, one live
    wire assessed and declined (entries 36, OPENAI_MACHINERY.md)
  - measure-side noise locking: complete architecture, spectral core
    EXACT THEOREM, regeneration measured, one certification item open
    (MEANDER_PROOF.md 1097 lines, NOISE_LOCKING_THEOREM.md 1038+ lines)
  - the conjecture itself: D1/D2 one-series dichotomy (COMPACT_FORM.md)
    — the pointwise wall, untouched by everything, as it always was.
instruments: hsim/htrans/hcert3/hquad/hladder/hrxl/hoccl/hdepth/hspec*
+ vchk.bin harmonic checkpoint. all validated, all in directory.
