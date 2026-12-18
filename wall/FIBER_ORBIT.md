# FIBER_ORBIT.md — realizers of expanding words are doubling orbits

**Status: exact formulas verified (2998/2998, 2000/2000, 2400/2400).
New route — revives attack-route 5 with proved algebraic structure.**

## 1. The letter-series realizer (exact)

For an exponent word `a = (a_1,…,a_k)`, semi-parity word = blocks
`"1"+"0"^{a_r−1}"`, total weight `L = Σa_r`. The realizer
`r_w = (−K_L·3^{−s_L}) mod 2^L` collapses to a **letter series**:

```
r_w ≡ − Σ_{r=1}^{k}  2^{W_{r−1}} · 3^{−r}    (mod 2^L),
       W_{r−1} = a_1 + … + a_{r−1}   (prefix weight before letter r)
```

Proof: 1-bits of the semi-word sit exactly at positions `W_{r−1}` with
odd-count `s = r`; substitute into `r_w = −Σ_{i:w_i=1} 2^i·3^{−s_i}`.
Verified 2998/2998 random words (any letters, not just expanding).

**Duality:** this is the 2-adic mirror of the U-process ruler series
`Ĉ = base + Σ_j 3^{S_j}·2^{−(q_j+1)}((3/2)^{a_j}−1)` in `G1_3ADIC.md` —
same "geometric sample along the walk" structure on the other prime.

## 2. Fiber theorem (exact)

**Single-letter fiber.** Fix all letters except `a_j`; vary `a_j → a_j+d`.
Every `W_{r−1}` for `r > j` shifts by `d`, so tail terms pick up `2^d`:

```
r_w(d) ≡ P + Q·2^d   (mod 2^{L_0})        [verified 2000/2000]
```

**Fixed-weight fiber (the one that matters).** Vary `a_j → a_j+d`,
`a_{j'} → a_{j'}−d` (`j < j'`), total `L` fixed. Weight shifts cancel for
`r > j'`; only the middle block `j < r ≤ j'` (plus boundary terms)
contributes the `d`-dependent part:

```
r_w(d) ≡ C₀ + C₁·2^d   (mod 2^L)          [verified 2400/2400]
```

**Every fiber of the weight-`L` word class is a doubling orbit**
`{C₀ + C₁·2^d mod 2^L : d ∈ [d_min, d_max]}` with `d_max − d_min = O(L)`.

## 3. Orbit reduction of the minimum

Orbit satisfies `x_{d+1} = 2x_d − C₀ (mod 2^L)`; since `C₁·2^d ≡ 0 mod 2^L`
once `d ≥ L − v₂(C₁)`, the orbit has `≤ L` effective terms then freezes at
`C₀`. The fiber minimum is

```
min_d |C₀ + C₁·2^d|  =  distance from −C₀/C₁ ∈ ℤ₂  to  {2^d}
```

`r_w < 2^B` for some `d` ⟺ `v₂(C₀ + C₁·2^d) ≥ L−B` ⟺

```
−C₀/C₁ ≡ 2^d · (1 + O(2^{−(L−B)}))   in ℤ₂
⟺  the 2-adic logarithm  log₂(−C₀/C₁)  is within ~B of an integer d.
```

**The obstruction is now a single rigid congruence per fiber**, not
`2^{0.95L}` independent residue chances: at most `O(1)` values of `d`
can achieve `v₂ ≥ L−B` (distinct `d` give distinct 2-adic valuations),
and each requires the fiber constants to satisfy one alignment.

## 4. Fiber constants are sub-realizers (self-similarity)

`C₁` is (a unit-scaled) tail letter-series of the suffix word; `C₀`
combines prefix and middle-block partial sums. The dangerous condition
`C₀ ≈ −C₁·2^d mod 2^{L−B}` is therefore a congruence between a
prefix-realizer and a suffix-realizer — it **propagates to a smaller
weight class**, giving a candidate induction on `L`: a dangerous
weight-`L` word forces an aligned pair of sub-words at level `~L/2`.
This is the same self-similar wall as everywhere else, but now in
orbit language where the per-fiber condition is ONE congruence.

## 5. Counting heuristic — now with exponential margin

`#fibers ~ 2^{0.95L}/L`, each contributing `O(1)` candidate `d`'s, each
alignment costing `~2^{−(L−B)}`:

```
E[#dangerous] ~ 2^{0.95L} · 2^{−(L−B)} / L  =  2^{B − 0.05L}/L  →  0
```

for `B = C(log L)²`. If the fiber-constant map were equidistributed this
would prove `m(L) ≥ 2^{C(log L)²}` with room to spare — and the orbit
rigidity (correlated terms, `O(1)` candidates per fiber) is exactly the
kind of structure that can beat the naive independent-residue heuristic.

## 6. Corrections and the B' rational form

**Fiber sizes are SHORT.** PSC words are near-critical (`L/k ≈ θ`), so
slope slack is `o(k)`; measured compensating-pair `d`-ranges over random
PSC words: mean 1.09, median 1, max 3. The orbit reduction is exact but
each fiber has only `O(1)` terms — the gain over raw residue counting is
structural (one congruence per fiber, correlated orbit terms) rather
than volumetric. Do NOT overclaim: this is a rigidity reformulation,
not a counting shortcut.

**B' rational form (the useful restatement).** Factoring the first
letter term out of the letter series:

```
r_w ≡ −B'/3   (mod 2^L),     B' = 1 + Σ_{r=2}^k  2^{W_{r−1}}/3^{r−1} ∈ ℚ
```

For PSC words `W_{r−1} < (r−1)θ` gives every term
`t_r = 2^{W_{r−1}}/3^{r−1} ∈ (0,1)` — `B'` is a bounded-digit rational
series (`B' ∈ (1,k)`). Then

```
r_w < 2^B   ⟺   B' mod 2^L  lies in a window of size ~3·2^B
           ⟺   the rational B' is 2-adically within O(2^B) of an integer.
```

This is the **2-adic mirror of the G1 small-ball problem**: there
`U_suf mod 3^{a₀}` must avoid `[0, 3^{a₀}2^{−d})`; here `B' mod 2^L` must
avoid a small window. Both are anti-concentration statements for an
explicit digit series along a walk — plausibly attackable by one
unified transfer-operator method.

**Last-letter triviality.** `a_k` never appears in `r_w` (only through
`L`): the realizer is a function of the prefix-sum path
`(W_0,…,W_{k−1})` and `k` alone.

## 7. What remains

- **PSC constraint**: measured — fibers are short (median d-range 1,
  max 3). The orbit picture is a rigidity reformulation; the counting
  heuristic in §5 is NOT yet justified by fiber length.
- **Genericity of `(C₀,C₁)` / `B'`**: prove the digit series is not
  `2^{−(L−B)}`-close to an integer window for expanding words — the
  recursive alignment exclusion. Candidate tools: SL-E killed-walk
  machinery applied to the orbit/B' hitting problem, or second-moment
  count over words (Parseval on `Σ_w e^{2πi t·r_w/2^L}` — the Fourier
  transform of the realizer distribution, computable by DP since
  `r_w`'s letter series has local increments... check whether the
  Fourier sum factors like the U-channel's did).
- **Endpoint subtlety**: near-critical words have `L ≈ kθ` — the `B'`
  terms `t_r` approach 1 from below; the series is a near-critical
  digit expansion — its 2-adic distribution is the whole question.

## 7. Realizer Fourier DP + low-bit confinement (NEW, verified)

`chat_rdpy.py`: exact DP for `S(t) = Σ_w e^{2πi·t·r_w/2^L}` over PSC
words — state `(W,r)`, per-letter phase `−t·2^{W}·3^{−r}/2^L`. Works to
`L=80` (N ~ 8×10^23 words) since cost is O(L²) not O(N). Results:

- **Generic modes: `|S(t)| ≲ 3√N`**, ratio *decreasing* with L
  (1.71 @ L=40, 1.13 @ 45, 0.63 @ 50, 0.83 @ 80) — clean √N decay,
  no structured enhancement (the lone 3.09× at L=60 is a random-mode
  fluctuation, argmax t structureless).
- **Structured modes `t = 2^{L−m}`** (probe `r_w mod 2^m`): coherence
  `|S|/N` = 1.0 (m≤2) → 0.66 (m=3) → 0.076 (m=9) → ~2^{−0.44m} —
  **realizers have confined low 2-adic digits**, the exact analog of
  `Ĉ ≡ 1 (mod 3), ≡ 4 (mod 9)` on the 3-adic side.
- **Mod-2^m image is sparse**: prefixes crossing `W ≥ m` give
  `~2^{0.88m}` distinct residues (near-injective, ~uniform weights) —
  fraction `2^{−0.12m}` of `ℤ/2^m`. Coherence `~2^{−0.44m}` ≈
  `1/√(image size)` — consistent.
- **Prefix reduction**: `r_w mod 2^m` depends only on letters with
  `W_{r−1} < m` (later terms `≡ 0 mod 2^m`) — the low `m` bits are a
  **finite prefix statistic**, exactly computable.

Consequence for the small-ball: `r_w < 2^B` requires high bits
`[B,L)` to vanish — determined by *all* letters (each term's unit
fills high bits) — the low-bit confinement does NOT directly bound it,
but it identifies the Fourier "bad modes" precisely and confirms the
same confinement-helps-defect phenomenon seen on the 3-adic side.

## 8. Relation to prior work

- RESIDUE_REPULSION §7–8 (math/archive) proved the same geometric
  progression for *admissible* (old-track) words; §8's "ancestor web"
  is the same self-similar propagation. Here the structure is proved
  for the *expanding-word* class directly from the letter series.
- The orbit minimum `min_d |C₀ + C₁2^d|` is a **2-adic inhomogeneous
  Diophantine approximation** problem — dual to the 3-adic U-channel
  small-ball (G1). Both gaps are now "digit-process anti-concentration"
  on explicit series — possibly attackable by one unified method.

## 9. Renewal decomposition of the small-ball (verified 739/739)

Splitting the letter series at letter `j` gives the **exact identity**

```
r_w ≡ −HeadSeries_j + 2^{W_j}·3^{−j}·r_q    (mod 2^L)
```

(`HeadSeries_j` = unreduced prefix series mod `2^L`; `r_q` = suffix
realizer mod `2^{L−W_j}`). Consequences, all verified:

- **Prefix reduction**: `r_w ≡ r_{pre} (mod 2^{W_j})` — low `W_j` bits
  are suffix-independent (the fiber theorem's integrated form).
- **Small-ball renewal**: for `W_j ≥ B`,
  ```
  r_w < 2^B  ⟺  r_{pre} < 2^B  AND  r_q ≡ 3^j·(H_j + r_{pre})/2^{W_j}
                                 (mod 2^{L−W_j})
  ```
  — prefix small-ball **plus suffix exact-target-hit** (739/739 on
  enumerated small words, L=22–25).

The suffix condition is a **point** (single residue class), not a
ball — the needed statement is an *upper* bound on target occupancy:
`#{suf: r_q ≡ c}` summed over prefix-determined targets `c`. Expected
count `~ N_suf/2^{L'} ~ 2^{−0.21L'}` per target — sparse occupancy.

**Why this is the right formulation**: it converts "r_w avoids
`[0,2^B)`" into a recursion where each level either shrinks the
modulus (`L' = L − W_j`) or pins an exact class — a Markov renewal on
boundary `(W_j, j, r_{pre})`, the exact analog of G1's defect renewal
`defect = 1.585·(transparent sum) + terminal overshoot`. **The two
proof obligations (G1 small-ball, realizer small-ball) are now the
same theorem type on dual digit processes.**

**The residual wall, precisely**: Fourier gives
`#{suf: r_q ≡ c} = N_suf/2^{L'} ± max_t|S_suf(t)|` with `|S|~√N` —
error `2^{0.4L'}` vs signal `2^{−0.21L'}` — the bound is vacuous at
sparse occupancy, exactly as on the 3-adic side. What is needed is
the same object in both places: a spectral gap / higher-moment bound
for the digit-series transfer operator at full modulus.

## 10. Small-ball certificate (chat_smallball.c — exhaustive)

`P(r_w < 2^B)/2^{B−L}` over ALL expanding words, exact enumeration:

| L | words | B≥14 ratio | extreme tail |
|---|-------|-----------|--------------|
| 25 | 573K  | 0.95–1.00 | ~3.7 @ count≤8 |
| 30 | 12.8M | 0.98–1.01 | ~5.3 @ count≤8 |
| 35 | 264M  | 0.98–1.03 | ~8.1 @ count=2  |

**`P(r_w < 2^B) = (1+o(1))·2^{B−L}` once expected count ≳ 10** — the
small-ball probability is uniform-density, matching the U-channel
certificate (`P ≤ ~1.3·2^{−d}`). The small-B ratio excess is the record
orbits {27,31,47,...} — O(1) absolute counts, Poisson noise, bounded
by `P ≤ ~10·2^{B−L}` uniformly. In the operative regime
`B = C(log L)²` the ratio is 1.00 — clean.

Expected #small realizers `~ N(L)·2^{B−L} ~ 2^{0.79L+B−L} = 2^{B−0.21L}`
→ 0 for `B = o(L)` — consistent with `m(L) ≥ 2^{C(log L)²}`.

## 11. SHADOW THEOREM + renormalization (13982/13982, defect ~1.00)

**Shadow theorem (proved + verified).** For `m < L`, let `τ_m(w)` =
prefix of `w` clipped to weight exactly `m` (take letters while
`W < m`, clip the crossing letter to `m − W`). Then

```
r_w ≡ r_{τ_m(w)}   (mod 2^m)     — EXACT (13982/13982)
```

*Proof:* letter `r`'s term `2^{W_{r−1}}3^{−r}` depends on `W_{r−1}` and
`r` but NOT on `a_r`; letters with `W_{r−1} ≥ m` vanish mod `2^m`; the
clipped letter keeps `(W_{r−1}, r)` so its term is unchanged.

**Image = PSC residues.** `#{residues mod 2^m} = N(m)` exactly (m=12,16,
20 verified) — the mod-`2^m` realizer image is parametrized by
weight-`m` PSC words — **the realizer is asymptotically self-similar**.

**Renormalization recursion.** `r_w < 2^B` (B<m≤L) ⟹ `τ_m(w)` is a
weight-`m` PSC word with `r_{τ_m(w)} = r_w < 2^B` — small realizers at
level `L` are extensions of small realizers at level `m`:

```
F(L,B) = Σ_{v: wt m, r_v<2^B}  E_v(L−m),   E_v = occupancy O_{L−m}(c_v)
```

where `c_v` = the target class determined by `v`'s head series.

**Defect measured ~1.00** (`chat_Fgrid.c`, exact enumeration L=28–40,
6.4G words): `F(L,B) / [F(m,B)·(N_L/N_m)·2^{−(L−m)}]` ∈ [0.95,1.05]
for all tested `(L,m,B)` — small words extend at the uniform rate;
their targets sample the sparse occupancy *typically*. Also
`F(L,B) ≈ N(L)·2^{B−L}` with slope `−0.10/L` exact — the small-ball
count is the uniform prediction to high precision.

**What this buys**: the whole meander-realizer lemma reduces to a
**fixed-point/typicality statement** — the occupancy function
`O_{L'}(c)` at sparse density (`~2^{−0.1L'}`) must not be systematically
larger on the prefix-determined target set `{c_v}` than on a random
set of classes. Defect ~1 says it isn't — empirically. The recursion
is contractive-looking: defect doesn't amplify across scales. This is
the most promising proof architecture found — a renormalization with
a measurable, bounded defect.

## Spill decorrelation — the recursion's missing hypothesis CERTIFIED

The defect `E_v = O_{L−m}(c_v)/mean` averages over small shadows `v`.
`c_v = unit·(H_j + r_v)` mixes the low bits (`r_v`) with the **spill**
(high bits `[m,L)` of `−S_v mod 2^L`). Defect~1 requires spill to be
equidistributed *independently* of `r_v` smallness.

**Direct measurement** (`chat_spill.c`, exact enumeration of ALL
weight-`m` PSC words, `L` up to 68 via u128, spill = bits `[m,m+s)`
and top bits `[L−s,L)` of `R_v = (−S_v) mod 2^L`):

| m | N(m) | conditioning `r_v<2^B` | spill-low χ²/df | spill-top/mid χ²/df |
|---|------|------------------------|------------------|------------------|
| 20 | 27K  | B=19..15               | ~0.93–1.03       | —                |
| 24 | 287K | B=23..15               | ~0.80–0.97       | —                |
| 26 | ~1.4M| B=25..16               | ~0.78–1.01       | —                |
| 28 | 3.5M | B=27..16               | ~0.74–1.02       | ~0.88–0.95       |
| 30 | 12.8M| B=29..18               | ~0.72–1.03       | ~0.89–1.00 (all 3 projections) |
| 32 | 41M  | B=31..20               | ~0.74–1.01       | ~0.78–0.86       |
| 34 | 152M | B=33..22 + FIXED B=18–30 | ~0.77–1.09     | ~0.77–0.90       |
| 36 | 528M | B=35..26 + FIXED B≤34      | ~0.73–0.99 (all 3 projections) |

(χ² vs df=4095 for s=12 spill bits; maxdev 3–6σ ≈ expected max over
4096 bins.) **All three spill projections (bits `[m,m+s)`, middle,
top `[L−s,L)`) uniform conditioned on `r_v<2^B` at every depth** —
including FIXED-B conditioning (B=18–30 at m=34) where the relative
conditioning strengthens with m. Mild *under*-dispersion (~0.75·df)
at deep conditioning — the safe direction.

**BUG NOTE**: an m=32/L=68 run initially showed χ²~140149 — caused by
`1ULL<<(L−2)` u64 overflow (ord(3) mod 2^68 needs bit 66) corrupting
`inv3`, plus `(u64)` truncation of u128 `inv3pow`. Both fixed; m=32
re-run clean. L≤64 results were unaffected.

(χ² vs df=4095 for s=12 spill bits; maxdev 3–6σ ≈ expected max over
4096 bins.) **Both spill projections uniform conditioned on `r_v<2^B`
at every depth tested** — low-bit smallness does not bias the high
digits of the letter series. Mild *under*-dispersion (~0.8·df) at
deep conditioning — the safe direction.

**CAUTION — wrong-object artifact**: an earlier test on weight-`Mp`
shadow residues mod `2^{Mp}` (split at bit `mp`) showed χ²~10⁷ —
adjacent bit-blocks of one sum are carry-correlated. The recursion's
spill is bits `[m,L)` of a weight-`m` word at modulus `2^L` — a
*different* object (verified uniform above). Do not confuse the two.

**Status**: renormalization `F(L,B)=Σ_v O_{L−m}(c_v)` now has (i) exact
bijection/multiplicity, (ii) defect ~1.00 measured to L=44/83G words,
(iii) the decorrelation mechanism certified to m=30. Remaining gap:
*prove* spill equidistribution conditioned on small `r_v` — a 2-scale
digit-independence statement for the series `S_w = Σ 2^{W_{r−1}}3^{−r}`.

## Spill renewal structure — analytic attack route for decorrelation

`S_v = Σ_r 2^{W_{r−1}}u_r`, `u_r = 3^{−r} mod 2^L`, `R_v = (−S_v) mod 2^L`,
`spill_v = (R_v >> m) mod 2^{L−m}`. Split `v` at crossing letter `j`
(`W_{j−1} < m ≤ W_j`): tail letters have `W ≥ m` → their terms vanish in
`r_v` but contribute to spill scaled by `2^{W_j}3^{−j}`:

```
spill_v ≡ spill(Head_j) + 2^{W_j−m}·3^{−j}·Ŝ_suf  +  carry_v   (mod 2^{L−m})
```

where `Ŝ_suf` = suffix series at modulus `2^{L−W_j}` and
`carry_v = ⌊(low-part sum)/2^m⌋`-type borrow from `R = −S` — the ONLY
term coupling spill to `r_v`. `carry_v = O(k) ≈ O(log m)` — affects only
the low `~log k` bits of spill; for `s > log k` projections the carry is
a bounded perturbation whose own equidistribution is the residual
sub-question. This gives a **2D Markov renewal on (r_v, spill_v)** —
candidate for an inductive decorrelation proof on `m`, parallel to the
G1 defect renewal.

**Empirical status**: decorrelation certified m=20–36 (see table);
no drift toward failure. The carry channel is the only identified
obstruction — measured harmless.

## Spill renewal — EXACT identity + mechanism correction (verified)

**Renewal identities (exact, verified)**:
- `S_v = Head_j + 2^{W_j}·3^{−j}·Ŝ_suf (mod 2^L)` — 4000/4000
- `spill_v ≡ spill(−Head_j) + spill(−Tail_j) + ε_j (mod 2^s)` — residual 0/3000,
  where `ε_j = ((RH mod 2^m)+(RT mod 2^m))>>m` carry bit

**CORRECTION to earlier sketch**: for weight-`m` words ALL letters have
`W_{r−1}<m` — there is no weight-crossing split; renewal is by letter
index `j`. Splitting at `j`: tail `= 2^{W_j}u_jŜ_suf` contributes to
spill the suffix window `[m−W_j, m+s−W_j)` of `u_jŜ_suf` — recursively
the same spill statistic at reduced split, unit-rotated by `3^{−j}`.

**Mechanism — convolution, NOT piecewise independence** (measured,
`r_v<2^16`, m=20,L=44,s=12): conditioned on small `r_v`,
- carry ε: {0:84, 1:1128} — biased to 1 (small r_v = wrapped sum)
- SHORT piece spill: hugely concentrated (χ² up to 4×10⁶ at j=0.15)
- LONG piece spill: ~uniform (χ²≈df)
- TOTAL spill: uniform (χ²=4013=df) at EVERY split j∈{0.15..0.85}

The bias lives in short sub-series (too few letters to fill the window);
the long piece's spill is insensitive to the `r_v` constraint and
dominates the sum. At mid-split both pieces mildly biased but biases
cancel in convolution. **Decorrelation is a series-length/convolution
phenomenon** — the word's ~15–25 letters self-average the digit windows.

**Proof target refined**: not piecewise independence but *smoothing
under convolution* — the bivariate characteristic function
`Φ(t₁,t₂)=Σ_w e^{2πi(t₁·low+t₂·spill)}` must contract under the
head⊕tail convolution; barrier remains the `mod 2^m`/`div 2^m`
nonlinearity (needs `S mod 2^L` state — no finite compression, proved).

**Spill Fourier** (`chat_spillF.c`): `S(t)=Σ_{r_v<2^B} e^{2πi·t·spill/2^s}`,
s=12, t=1..4095:
- m=20,B=16 (n=1676): max|S|=5.03√n, 1.23× E[max]
- m=20,uncond (n=27328): max|S|=6.43√n, 1.58× E[max]
- m=24,B=20 (n=17919): max|S|=5.38√n, 1.32× E[max]

Near-equidistribution: max only ~1.2–1.6× random-max expectation over
4095 modes — weak residual coherence, no dominant structured mode.
Parseval-consistent with χ²≈df. Sufficient for bounded defect (occupancy
needs ~uniform class-hitting, not perfect flatness).

## Window decomposition — the arithmetic core of spill decorrelation

**EXACT (verified 2000/2000, m=16/20, L=36/44)**: writing
`S_v mod 2^L = low_S + 2^m·high_S` with `u_r = 3^{−r} mod 2^L = β^r`,
`t_r = m − W_{r−1}`:

```
low_S  = Σ_r 2^{W_{r−1}} · (u_r mod 2^{t_r})        mod 2^m
high_S = Σ_r (u_r >> t_r) + carry                    mod 2^{L−m}
carry  = (Σ_r 2^{W_{r−1}}·lowwin_r) >> m             = O(log k) bits
```

Each unit `u_r` splits into DISJOINT windows: low `[0,t_r)` feeds
`r_v`, high `[t_r, L−W_{r−1})` feeds spill (the `2^{W_{r−1}}` weight is
absorbed: `2^{W}·2^{t}=2^m`). Spill `= (−high_S − borrow) mod 2^{L−m}`.

**Reduction**: spill decorrelation ⟺ the low-window sum and high-window
sum of `{β^r mod 2^L : r ≤ k}` are ~independent under the word measure.
Pure statement about **digit statistics of a geometric sequence mod
2^L** — windows of `β^r` at positions `[0,m−W)` vs `[m−W,L−W)`, summed
over `r=1..k` (k~15–25 « ord(β)=2^{L−2}`), coupled only by `carry`.

**Arithmetic context**: `β=3^{−1}` has 2-adic expansion `0.\overline{01}`
(period-2, since `1/3=Σ4^{−i}`); `β^r=3^{−r}` rational, 2-adic period
`ord_{3^r}(2)=2·3^{r−1}` — for r~20 period ~10⁹ ≫ L~44, so within range
the digits are aperiodic. Needed: joint window-independence for ~20
powers — a finite but uniform-in-`(m,L)` statement. Routes: (a)
exponential sums over geometric progressions mod 2^L (Garaev/Korolev
type — but k~25 too small for cancellation bounds; the mechanism is
entropy/counting not cancellation), (b) carry-controlled induction on
the spill renewal (head⊕tail convolution — pieces biased, sum uniform,
verified), (c) 2-adic normality of `3^{−r}` — likely unprovable in
generality, but only finite window-statements needed.

**Why this is the right formulation**: it isolates the ONLY obstruction
— digit-window independence of `{3^{−r}}` — from all word combinatorics.
The word measure enters only through the window positions `t_r = m−W_{r−1}`
and the carry; conditioned on `r_v<2^B` (low_S in top window) the high
windows must stay uniform — measured: they do (m≤36).

## Window-sum Fourier DP — spill decorrelation as a meander partition function (2026-12-17)

**NEW TOOL `chat_gfourier.c`**: computes the Fourier transform of the
carry-free part of spill EXACTLY by DP over `(W,r)` states — no
enumeration, works to `m~80+` (N~10^24 words), verified vs brute force
(m=14: max|T|=77.5 both). `u128` arithmetic, `m+s≤120`.

**Carry-free reduction (verified m=18)**: `spill_v^{(s)} >> c =
(−G − Δ) mod 2^{s−c}` where `G = Σ_r (β^r >> (t_r+c)) mod 2^{s−c}` is a
LOCAL window-sum (letter `r` contributes `h_r = bits [t_r+c, t_r+s)` of
`β^r`, `t_r=m−W_{r−1}`) and `Δ = O(log k)` is a *concentrated* carry
offset (~6±3, not uniform — a bounded shift, harmless for
equidistribution). So spill bits `[c,s)` inherit `G`'s statistics.

**DP formulation**: `T(u) = Σ_{PSC paths (W_0=0→W_k=m)} Π_r
exp(2πi·u·h_r(t_r)/2^{s−c})` — a **complex-weighted meander partition
function** on the `(W,r)` walk (states ~m²/2, transitions = letters).
`|T(u)| ≤ N`, `T(0)=N`; equidistribution of spill bits ⟺ `|T(u)| = o(N)`.

**Measured (s=12,c=5, M2=7, 127 modes)**: `max_u|T(u)|/√N` fluctuates
1.3–60 with `m` (m=40,48: ~4.0 stable; m=76 s=14: 60.5). All dominant
modes are conjugate pairs `u, 2^{M2}−u`; per-`r` decomposition at
m=76/u=141 shows the mode is a **bulk effect** (r≈48–55 ≈ typical k,
contributions adding coherently — arithmetic resonance between window
positions `t_r` and `β^r` digits, not a rare-letter artifact).
`s`-dependence: m=76 ratio 1.3 (s=10) → 16.9 (s=12) → 60.5 (s=14,16,
identical |T| — same mode at different resolutions).

**Verdict**: `|T(u)|/N ~ C/√N ~ 10⁻⁸` — weak equidistribution HOLDS
(equidistribution in the strong sense needed for `O(c_v)~1`), but the
√N-scaled max grows slowly with `m,s` — there ARE structured modes in
the deep spill digits. Consistent with chi² uniformity (which can't
see `|T|~10⁻⁸` effects).

**PROOF ROUTE — the SL-E unification**: `T(u)` is precisely a
complex-weighted killed-walk partition function — the object of
mathSUB2's SL-E machinery (finite-strip killed kernel, complex
unit-modulus boundary weights, PF asymptotics, `O(n^{-1/2})`
Edgeworth control). The `(W,r)` walk is the exponent/meander walk;
`h_r(t_r)` are local weights depending on `(W_{r−1}, r)` — a
position-dependent tilt. Needed: `|λ(u)| < λ(0)` uniformly in `m,u`
(spectral gap of the tilted transfer operator) ⟹ `|T(u)| = O(√N)`.
The state space `(W<rθ)` is an *irrational-slope* meander (θ=log₂3) —
not finite-type — but for each `m` it's a finite DAG; uniform-in-`m`
spectral gap is the analytic statement. **This puts spill
decorrelation, G2's `c(D)` killed-walk bound, and (dually) G1's
U-channel all inside ONE framework: complex-weighted meander partition
functions.**

**Counting caveat**: Fourier bounds `|T|=O(√N)` give discrepancy
`O(1/√N)` — for the recursion's `O(c_v)` counts at modulus `2^{L−m}`
this suffices only while `C/√N « 2^{-(L−m)}` i.e. `m` not too large
relative to `L−m` — the same precision barrier as everywhere; the
value is the *method*, not a standalone certificate.

**Deeper spill probe (s=20, M2=15, 32768 modes)**: `|T|/N` decays
exponentially in m — 0.033 (m=24) → 0.0059 (m=28) → 0.0027 (m=32),
consistent with `C/√N` (`~2^{−0.475m}`). The 3% max-mode at m=24 is a
finite-size effect; **spill equidistribution is asymptotically exact**
with `O(1/√N)` Fourier discrepancy — precisely the precision the
recursion's defect~1.00 measurement shows. Modes remain conjugate
pairs; per-r decomposition confirms bulk (typical-k) origin.

**Spectral-gap probe (s=20, M2=15)**: probe-frequency `|T(u)|/N` decays
exponentially in m (u=1: 9e-4→4e-9 over m=20→60, ~√N rate); typical
modes sit *below* √N (|T|/√N ~0.03–0.7), only rare conjugate pairs
reach 10–60√N. **Parseval shortcut**: spill pointwise deviation
`|P(G=c)−1/M| ≤ (1/M)Σ_u|T(u)|/N ≤ √((C−1)/M)` where `C` =
max-multiplicity ratio of `G` on `Z/M` — i.e. **spill equidistribution
reduces to a pure occupancy statement** (max bin count ≤ (1+ε)N/M),
no Fourier needed. For M=2^15, C~1.1 gives deviation ≤0.2%; the
measured defect~1.00 IS this discrepancy (~1/√N·mode-factor). The
recursion needs only `max_u|T(u)| = o(N)` — far weaker than full
equidistribution; even `|T|≤(1−ε)N` suffices for bounded defect.

**OCCUPANCY CERTIFICATE (chat_gfourier inverse-DFT, s=20 M2=15, Z/32768)**:
G = carry-free spill window-sum equidistributes *essentially perfectly*:

| m | N(words) | chi2/df | C=max/avg | Parseval bound |
|---|----------|---------|-----------|----------------|
| 24 | 286K     | 0.93    | 2.63      | 0.71%          |
| 28 | 3.5M     | 0.87    | 1.39      | 0.34%          |
| 32 | 41M      | 0.84    | 1.12      | 0.19%          |
| 36 | 528M     | 0.86    | 1.03      | 0.10%          |
| 40 | 6.4G     | 0.90    | 1.009     | 0.05%          |

chi2/df stable ~0.85 (mild under-dispersion = safe direction), C→1.00
(Poisson-perfect), Parseval pointwise bound →0.05% and shrinking.
Computed by DP (no enumeration) — the window-sum formulation makes
spill decorrelation *certifiable at arbitrary m* where direct
spill enumeration dies at m=36. The Fourier "modes" (max|T|~10–60√N)
are real but contribute negligibly to occupancy — they are the
`O(1/√N)` discrepancy the recursion's defect~1.00 reflects.

**L² reformulation (weaker sufficient condition)**: `Σ_g c_g² =
(1/M)Σ_u|T(u)|²` — occupancy `C→1` ⟺ `Σ_{u≠0}|T(u)|² = o(N²/M)·M`
i.e. collision probability `P(G(w₁)=G(w₂)) ≤ (1+ε)/M` for two
independent PSC words. The pair transform FACTORIZES:
`Σ_{w₁,w₂}e^{2πiu(G₁−G₂)/M} = |T(u)|²` — so the second moment needs
only an **L² (mean-square) spectral gap**, not sup-norm — Hilbert-space
methods (trace/HS bounds on the pair transfer operator) apply where
pointwise RPF fails. The difference `G₁−G₂ = Σ_r[f_r(t_r¹)−f_r(t_r²)]`
is a sum of ~k local differences over a product meander — the common
mode cancels, plausibly better mixing. This is the sharpest proof
skeleton yet: **bounded occupancy of the window-sum ⟸ L² spectral gap
of the pair-difference meander operator.**

**L² spectral measurement (s=20, M2=15)**: non-DC Fourier energy
`sumsq=Σ_{u≠0}|T(u)|²` vs random level `nf·N`:

| m | RMS/√N | sumsq/N² | nf/N | energy/random |
|---|--------|----------|------|---------------|
| 20 | 0.972  | 1.13     | 1.20 | 0.945         |
| 28 | 0.931  | 8.1e-3   | 9.3e-3| 0.867        |
| 36 | 0.926  | 5.3e-5   | 6.2e-5| 0.857        |
| 40 | 0.946  | 4.6e-6   | 5.1e-6| 0.895        |

**G mixes at ~90% of the iid-random L² rate, stable in m** — the
non-DC energy `Σ_{u≠0}|T(u)|² ≈ 0.9·nf·N` is exactly what random
occupancy gives; the excess modes (max ~10–60√N) are a thin tail
contributing negligibly to the sum. Equivalently the pair-collision
excess `Σ_g c_g² − N²/M ≈ 0.9·N` — `P(G(w₁)=G(w₂))` is within ~10%
of `1/M`. **This is the L² spectral gap, measured**: the pair-difference
meander mixes at the random rate. A proof needs only
`Σ_{u≠0}|T(u)|² ≤ C·nf·N` — an *average*-energy bound, the weakest
sufficient condition found; sup-norm (`max|T|=o(N)`) is far stronger
than needed.

## THE REALIZER-SIDE PROOF SKELETON — coupled induction on weight (2026-12-17)

**Induction hypothesis IH(m')**: for every PSC word `w` of weight
`≤ m'`, every modulus `M`, every split `B`: the residue
`R_w = −S_w mod 2^M` has **independent uniform digits** —
`(R_w mod 2^B, ⌊R_w/2^B⌋ mod 2^{M−B})` jointly uniform on
`Z/2^B × Z/2^{M−B}`. (Bivariate digit-independence — implies both
spill decorrelation AND realizer small-ball.) Empirically certified:
joint (low-top6, spill-10) chi2/df=0.873 at m=18; spill projections
uniform m≤36/528M words; occupancy C→1.009 at m=40/6.4G.

**Renewal identities (VERIFIED)**:
- `S_v = Head_j + 2^{W_j}·3^{−j}·Ŝ_suf (mod 2^{m+s})` — 4000/4000
- `R_v mod 2^{W_j} = R_{head} mod 2^{W_j}` — prefix-determined
- `spill_v^{(s)} = HeadSpill + RotSpill(suffix) + ε (mod 2^s)`
  — **3000/3000 EXACT** (re-verified, corrected suffix indexing),
  `ε∈{0,1}` carry. HeadSpill = bits `[m,m+s)` of `(−Head_j mod
  2^{m+s})`; **RotSpill = bits `[m−W_j, m+s−W_j)` of
  `(3^{−j}·R_q mod 2^{m+s−W_j})`, `R_q=−Ŝ_q` the suffix's own realizer
  — i.e. EXACTLY the suffix's natural spill window of the
  unit-rotated residue `3^{−j}·R_q`. The renewal produces precisely
  unit-rotations `u=3^{−j}` and natural spill windows — the IH class
  is CLOSED under the renewal operations (verified identity).
- Point-hitting: `r_v<2^B` (B<W_j) ⟺ `r_{pre}<2^B` AND suffix hits
  exact class `3^j(H_j+r_{pre})/2^{W_j}` — 739/739.

**Induction step** (split at letter `j` with `W_j ≈ m/2`, so head
weight `W_j<m` AND tail weight `m−W_j<m` — BOTH smaller):

1. Condition `r_v<2^B` decomposes into head-low constraint +
   tail-exact-class constraint (point-hitting).
2. By IH at weights `<m`: head's `(low,spill)` independent; tail's
   `(low,spill)` independent — including under unit rotation
   `×3^{−j}` and window shift `[m−W_j,·)` (IH covers all windows/
   units if stated over all `M,B` and all bit-projections).
3. `spill_v = HeadSpill + RotSpill + ε`: for fixed head, RotSpill is
   uniform by IH ⟹ sum uniform; averaging over heads (each
   contributes a constant shift) preserves uniformity.
4. Conditioning: `P(spill_v=b ∧ r_v<2^B) = Σ_head P(head)·
   P(tail: class∧spill=b | head)` — inner probability factors by IH
   joint-independence into `P(class)·P(spill=b)` ⟹ ratio gives
   `P(spill=b | r_v<2^B) = 2^{−s}(1+O(ε_carry))`.

**Remaining lemmas** (all finite/checkable, no deep equidistribution
left — it lives entirely in IH):
- (L1) Quasi-uniformity class `Q_δ` = distributions within `1±δ` of
  uniform is preserved under: unit rotation `×u` (u odd), window
  shift, head⊕tail convolution, and conditioning on events of prob
  `≥2^{−O(m)}`. Carry `ε=O(log k)` perturbs by `O(log k/2^s)` —
  negligible for `s>log k`.
- (L2) IH stability: the generalized spill (rotated, shifted) of a
  suffix IS an instance of the IH statistic for the suffix word —
  needs the IH quantified over all `(M,B,window,unit)` — a
  parametrized family, uniform constants.
- (L3) Base cases `m≤B₀~40`: fully certified (spill m≤36, occupancy
  m≤40, realizer Fourier L≤80).
- (L4) The small-`s` boundary (`s≲log k`): carry bits occupy the low
  `~log₂k` positions — handle by taking `s` large or treating carry
  as part of the quasi-uniform noise.

**Status**: first NON-CIRCULAR proof structure for the realizer side.
Every hard fact (renewal, point-hitting, shadow, decorrelation,
occupancy, L² mixing) is verified; the induction reduces the whole
lemma to lemmas L1–L4 about quasi-uniformity bookkeeping — analytic
but elementary. The same skeleton should dualize to G1's U-channel
(3-adic windows of `{2^{−q}}`).

## TWO-SCALE DECOMPOSITION — the master recursion (verified 3000/3000)

For a PSC word `w` split at letter `j` (head weight `W_j`, tail
weight `L−W_j`), modulus `M`:

```
R_w ≡ R_head + 2^{W_j}·(3^{−j}·R_q mod 2^{M−W_j})   (mod 2^M)   EXACT
```

`R_head` = head residue at modulus `M`; `R_q` = suffix residue at
modulus `M−W_j`; `3^{−j}` unit rotation. Consequences:
- bits `[0,W_j)` of `R_w` = bits `[0,W_j)` of `R_head` (tail term
  vanishes below `W_j`)
- bits `[W_j,M)` of `R_w` = `(R_head >> W_j) + (3^{−j}R_q mod
  2^{M−W_j}) + carry` — head-high ⊕ rotated-tail

**THE UNIFICATION**: conditioned on the head ending at `(W_j,j)`, the
tail is a PSC word of weight `L−W_j` staying below the diagonal
`W' < r'θ + (jθ−W_j)` — a meander with **boundary offset
`d = jθ−W_j`** = the head's depth — *precisely the D-defective family
of G2*. So the letter-split recursion produces:

- head: free meander, weight `W_j < L`
- tail: defective meander, weight `L−W_j < L`, depth-offset `d`

**2-PARAMETER INDUCTION `(L,D)`** — the complete coupled statement:
for all meanders of weight `≤L` starting at depth `≥−D`:
(a) realizer digit-independence: `R_w mod 2^M` has independent uniform
    digits at every split, every `M`;
(b) occupancy: `R_w` classes have Poisson-like counts (L² gap);
(c) realizer floor: `min R_w ≥ 2^{c(D)·√L}` with `c(D)≥c₀−γD/√L` (G2).

The renewal step preserves the family (tail of tail is again
defective; depth offsets add `O(√L)` per level — absorbed by the
`c(D)` degradation budget). **G1's U-channel is the 3-adic dual of the
same statement.** All three gaps are one induction.

**Digit-independence step sketch** (split `B`, choose `j` with
`W_j≈B`): if `B≤W_j`, `R_w mod 2^B = R_head mod 2^B` and
`R_w>>B = (R_head>>B) + 2^{W_j−B}(3^{−j}R_q)+carry` — head-low ⊥
head-high by IH(a)@head; tail ⊥ head given boundary state by IH(a)@tail
(defective); unit rotation preserves uniformity (proved: `u·h+κ(c,u)`
with `h` uniform, `κ` const). If `B>W_j` the split cuts the tail —
same argument with roles adjusted. Carry `= O(log k)` absorbed by
quasi-uniformity class `Q_δ`.

**CAVEAT (per-state lumpiness)**: tail ensembles conditioned on a
single `(W_j,j)` boundary state are SMALL (~hundreds of completions
at L=20) and their residues are lumpy — raw tail-residue chi2/df up
to ~100 even at MOD=64 (expected: low-bit confinement ~2^{0.88w}
image). **The IH must be AGGREGATE over boundary states**, not
per-state — the induction step averages over `(W_j,j)` and the
lumpiness washes out iff the state distribution is spread (it is:
~poly(L) states, ~equally populated). Per-state conditional spill
uniformity is TOO STRONG a requirement and likely false at small L;
the correct statement is aggregate digit-independence of `R_w` over
all weight-`L` meanders — exactly what is certified. The Markov
decomposition is a proof device, not a per-state claim.

## 8. MIN-REALIZER = math/'s min_r EXACTLY (2026-12-17) — anomaly resolved

`chat_spill` patched to track `min r_v`: **min = 27 constant for
m = 20,24,28,32,36** — initially looked like a bounded-realizer
counterexample ray. Resolution: **`r_w` IS the orbit-start residue** —
letter-series `r_w ≡ −Σ2^{W_{r−1}}3^{−r} (mod 2^L)` verified to give
`r_w = x` exactly (word `1101111` → x=27, r_w=27; earlier bit-formula
had a factor-2 slip). The argmin words are **literally prefixes of 27's
Collatz orbit parity sequence** (verified 36/36 bits). So:

```
min_w r_w  =  least positive integer whose parity word of length m
              stays in the PSC family  =  math/'s min_r(m)   EXACTLY
```

PSC condition `W_r < r·log₂3` ⟺ ones-density `> log_3 2 = γ` ⟺
math/'s "parity word stays above the Beatty staircase" — same family,
same object, N = m = parity length (no conversion).

**min_r curve** (`psc_surv.c`, all odd x < 4.2M, orbit cap 3000):

| m | min_r | log2 |
|---|-------|------|
| ≤59 | 27 | 4.75 |
| 60–~90 | 703 | 9.46 |
| 100 | 10087 | 13.30 |
| 120 | 35655 | 15.12 |
| 150 | 270271 | 18.04 |
| 200 | 1126015 | 20.10 |

Max PSC survival seen below 4M: 228 steps. Growth ~`2^{0.07m}`,
consistent with math/'s champion `12235060455` (`log₂/len = 0.0614`,
τ≥546). Each plateau = one champion integer; min_r jumps when its
survival is exceeded. **(★) super-polynomial is the same wall** — now
with exact integer interpretation and a measured rate.

**Proof framing that emerges**: `min_r(m) ~ 2^{cm}` is a
large-deviation rate — surviving m expanding steps requires the
parity walk to stay above its mean staircase, a Cramér-type event of
probability `~2^{−cm}`; the least seed is the inverse probability.
Subadditivity of `log min_r(m)` (concatenation of surviving words is
*approximate*, not exact — staircase is prefix-relative) is the
candidate route to existence of the rate; positivity of `c` is the
equidistribution wall again but now in minimal Cramér form.

## 9. Corrected min_r curve + the (★★) minimal conjecture (2026-12-17)

Off-by-one fixed: valid PSC lengths = letter boundaries W_r with ALL
checks passed (`psc_one` semantics = `chat_spill` word-validity).
`psc_surv`/`psc_one` agree; `12235060455 → surv 545` matches math/'s
τ≥546 (±1 boundary convention). Corrected record holders (x < 4.2M):

| plateau m | min_r | surv | log2x/surv |
|-----------|-------|------|------------|
| ≤56 | 27 | 56 | 0.085 |
| 57–77 | 703 | 77 | 0.123 |
| 78–102 | 10087 | 102 | 0.130 |
| 103–132 | 35655 | 132 | 0.115 |
| 133–161 | 270271 | 161 | 0.112 |
| 172–217 | 1126015 | 217 | 0.093 |

Asymptotic rate `c = inf_x log2(x)/τ_PSC(x)`: small champions
0.08–0.13, math/'s big champion 0.0614 — infimum still decreasing,
consistent with `c ≈ 0.05–0.06`.

**(★★) — the sharpest minimal form of the whole problem**:

> For every PSC word `w` of length `m`,
> `r_w = −Σ_r 2^{W_{r−1}}·3^{−r} mod 2^m  ≥  2^{m/C}`
> — the letter series is never `2^{m/C}`-smooth.

Equivalent orbit form: `τ_PSC(x) ≤ C·log2 x` — no orbit stays above
the γ-staircase for more than logarithmic time. This is simultaneously:
math/'s (★) `min_r` super-polynomial; mathSUB3's realizer small-ball
at linear deficit `B = m/C`; math/'s B2 floor `r_W > q_W/D_W`;
and the "equidistribution wall" in minimal Cramér form. Any `C > 0`
(exponential rate, however small) suffices — empirical `C ≈ 16–20`.

Self-similar obstruction (why it's hard): `r_w mod 2^D` depends only
on the weight-`~D` prefix (shadow theorem) — smoothness of `r_w` at
depth `D = m(1−1/C)` is a prefix property — the point-hitting renewal
again. The series terms `2^{W_{r−1}}3^{−r}` are all positive in ℤ₂;
`r_w` small ⟺ `S_w ≡ −x (mod 2^m)` with `x < 2^{m/C}` — tautologically
the orbit-start — no free cancellation to exploit; the content is
purely that PSC-parity-prefix integers are exponentially large.

## 10. Extended min_r curve to m=283 (x < 16.7M, `psc_surv`)

New record holders (survival = last passing letter boundary):

| x | surv | log2x/surv |
|---|------|------------|
| 1126015 | 217 | 0.0926 |
| 2252031 | 218 | 0.0968 |
| 6206655 | 220 | 0.1026 |
| 8088063 | 243 | 0.0944 |
| **13421671** | **283** | **0.0837** |

Max PSC survival below 16.7M: **283**. Ratio `log2x/surv` keeps
decreasing toward math/'s champion value 0.0614 (x=12235060455,
surv 545 — cross-validated: my sim gives 545 vs their τ≥546).
Consistent asymptotic `c ≈ 0.06`; min_r(m) ≈ 2^{0.07m} empirically.

**Efficiency interpretation**: `log2(x)/τ_PSC(x)` = "expansion
efficiency" of the orbit — record holders are orbits that stay above
the γ-staircase unusually long per unit seed size. The infimum over
all x is the large-deviation rate `c`; (★) needs only `c > 0`.

## 11. r_w = x mod 2^L — FINAL VERIFICATION (2000/2000)

Random-orbit check: for 2000 random odd `x`, `L ≤ 22`, the letter
series gives `r_w ≡ x (mod 2^L)` exactly. Combined with the earlier
`1101111 → x = 27` check, the identification is complete:

```
PSC word w of length m  →  r_w = (orbit-start x) mod 2^m
min_w r_w  =  least x < 2^m whose parity word is PSC  =  min_r(m)
```

No unit factor, no caveat — `r_w` is literally the seed residue.

## 12. N(m) count solved: β≈0.945, survival rate = 1−β (2026-12-17)

`ncount3.c` — exact DP for `N(m)` = #valid PSC words of length m
(bit0=1; each '1' at index t completes letter o requiring
`t < o·log₂3`; final filter `o > m·log_3 2`). Verified N(12)=226 vs
brute force. Results:

| m | log2N/m |
|---|---------|
| 500 | 0.9297 |
| 1000 | 0.9384 |
| 2000 | 0.9435 |
| 3000 | 0.9453 |

Still rising ~`m^{−α}` meander correction; `β = lim ≈ 0.95–0.97`.

**Why this matters**: for `m ≤ 24` every residue class mod `2^m` has
reps below 16M, so `P(surv≥m) = N(m)/2^m ~ 2^{−(1−β)m}` EXACTLY — the
empirical survival decay `~2^{−0.08m}` IS the word-density decay.
The walk `S_t = ones − γt` has drift `0.5−γ < 0`; surviving `m` steps
above the staircase is a negative-drift meander — survival
`~e^{−κm}` by classical fluctuation theory (Cramér root exists,
Bernoulli increments). **`β < 1` is provable by standard
large-deviation/meander theory** — the count side of (★) is handled.

**The proof now splits cleanly**:
1. `N(m) ~ 2^{βm}`, `β < 1` — classical meander count (PROVABLE).
2. PSC residues `r_w` avoid `[0, 2^{cm})` for `c < 1−β` — the
   anti-concentration small-ball — **the isolated remaining wall**.
   Equivalently: no orbit-start `x < 2^{cm}` has a PSC parity prefix
   of length `m`. Haar prediction `min ~ 2^{(1−β)m} = 2^{0.05m}`;
   measured `~2^{0.07m}` — clustering factor only `~2^{0.02m}`.

Note: even a *one-sided* bound suffices — need only
`#{w : r_w < 2^{cm}} = 0`, not full equidistribution. The L² spectral
machinery (occupancy C→1, pair-difference gap) is the identified
attack; the rare-mode tail (~60√N) is what blocks the naive Parseval
route to *emptiness*.

## 13. RIGOROUS COUNT BOUND: N(m) ≤ 2^{0.9501m} — Chernoff, one line (2026-12-17)

**Theorem.** Every valid PSC word of length `m` has ones-count
`k > m·log_3 2` (the last letter's completion check `m < k·log₂3`).
Hence `N(m) ≤ #{binary strings length m with ones > γm}` and by
Chernoff/Hoeffding:

```
N(m) ≤ 2^m · exp(−m·D(γ‖½)),   D = 0.050044 bits
     ≤ 2^{0.9500m}     for all m
```

Measured `β → ~0.945–0.95` (`ncount3` to m=3000) — the Chernoff bound
is essentially tight; the endpoint large-deviation already captures
~99% of the meander deficit.

**Corollary (rigorous).** At most `2^{0.9501m}` residue classes mod
`2^m` are PSC-realizers — i.e., at most `2^{0.9501m}` integers
`x ∈ [0,2^m)` have a PSC parity prefix of length `m`. Surviving seeds
have exponential density deficit `≥ 0.0498` — proved, no equidistribution
needed.

**What remains for (★)**: only the *location* of those classes — need
`#{w : r_w < 2^{cm}} = 0` for some `c > 0` (equivalently
`min_r(m) ≥ 2^{cm}`). The count is handled; the anti-concentration of
residues near 0 is the entire residual. Haar predicts `min ~ 2^{0.05m}`;
measured `~2^{0.07m}`.

## 14. N(m) = classical meander count + exact orbit-survival theorem (2026-12-17)

Verified m≤14: letter-boundary PSC count = every-prefix count
(`S_t = ones−γt > 0`) — **identical** (64/226/734). Reason: within a
letter `S_t` decreases through its zeros, so the boundary check is the
letter's minimum — the letter-boundary meander IS the every-prefix
meander above the γ-line. `N(m)` = #Bernoulli paths staying above
slope-`γ=log_3 2` — the classical meander/connective-constant problem.

**Exact orbit-survival theorem.** The parity word of length `m`
determines `x mod 2^m` uniquely (Terras; also `r_w ≡ x` verified
2000/2000). Hence for every `m`:

```
#{odd x ∈ [1,2^m) : parity word of length m is PSC}  =  N(m)  ≤  2^{0.9501m}
```

— *exactly* `N(m)` seeds below `2^m` survive `m` expanding steps
(each PSC word ↔ one residue class ↔ one rep in `[0,2^m)`). Survival
probability among seeds `< 2^m` is `≤ 2^{−0.0499m+1}` — exponential,
proved by Chernoff on the forced endpoint `ones > γm`.

**Status of (★)**: count side rigorous (`N(m) ≤ 2^{0.95m}`);
residue-location side (`min_r ≥ 2^{cm}`) = the sole remaining wall —
equivalently the letter-series small-ball, the spill/L² spectral
gap, G1's U-channel, G2's `c(D)` — one object in four notations.

## 15. Continuation-rate vs meander height — the (L,D) input (2026-12-17)

`psc_h.c` (x<4M, checkpoints S20/S60/S100 = meander height
`ones−γt`): among `surv≥20` seeds (n=86671), continuation to
`surv≥100` depends strongly on height `h20`:

| h20 | n | P(cont 20→100) |
|-----|---|----------------|
| [0,1) | 16090 | 0.0014 |
| [1,2) | 33574 | 0.0042 |
| [2,3) | 23088 | 0.0107 |
| [3,5) | 13238 | 0.0249 |
| [5,8) | 676 | 0.0754 |

`P(cont|h) ~ e^{κ'h}`, `κ' ≈ 1.0` per unit height (×2.7/unit).
Height distribution of survivors: Rayleigh-like, mean 1.83, p99 4.4
at cm=20 — `P(h) ~ h·e^{−h²/(2v·cm)}`, `v=0.25`.

**Recursion check**: `#{x<2^{cm}:surv-m} = Σ_h A(h)·B(h,m−cm)` with
`A(h)~N(cm)·p(h)`, `B~e^{−κ(m−cm)+κ'h}` — the height mgf
`E[e^{κ'h}] ~ e^{κ'²σ²/2} = 2^{O(cm)}` gives an `e^{O(cm)}` correction
that *almost* closes but leaves residual — **this IS the G2 `c(D)`
height-degradation mechanism in concrete numbers**: deep meanders
(`D~h`) survive better (`κ'≈1`) but are rarer (`e^{−h²/2vcm}`).
The joint exponent condition for closure is measurable and nearly
met — the `(L,D)` 2-parameter induction remains the right frame.

## 16. EXACT RECURSION for the meander count N(m) — β reduced to one constant (2026-12-17)

**Setup.** PSC word = composition `a_1..a_k` of `m` with letter-boundary
meander `W_j < j*theta`, `theta=log2 3`. Let `A(m,k)` = #PSC-m words with
`k` letters. Clipping/appending the final bit gives an EXACT recursion:

- ends-in-0 word (last letter wt>=2) <-> PSC-(m-1) word, same `k`,
  valid iff `k*theta notin (m-1,m]`;
- ends-in-1 word (last letter wt 1) <-> PSC-(m-1) word with `k-1`
  letters, ALWAYS valid (the needed inequalities collapse).

**Result (verified 51/51 exact to m=60, then O(M^2) DP to M=3000):**

```
A(m,k) = A(m-1,k) + A(m-1,k-1) - [k = k*(m)] * A(m-1,k*)
N(m)   = 2*N(m-1) - A(m-1,k*(m))
```

where `k*(m)` = unique integer in `((m-1)/theta, m/theta]` (exists iff
the interval contains an integer — a Beatty/Sturmian condition, density
`1/theta = 0.631` of m).

**Top-bit symmetry (same mechanism).** `x -> x + 2^{m-1}` flips the last
word bit (since `T^{m-1}(x+2^{m-1}) = T^{m-1}(x) + 3^o`, odd shift), hence
flips `r_w`'s top bit. The survivor set `S_m` is symmetric under
`+2^{m-1}` EXACTLY iff no resonant unpaired word exists — observed zeros
of `T(odd u)` at m=14,22,28,30,36,38,44 match the Beatty prediction
`m-1 notin floor(j*theta)` PERFECTLY. Word-level involution verified:
367<->367 pairs at m=14, letter count +-1, residues differ by `2^{m-1}`.

**Letter-count distribution.** `F[W][r]` (PSC words of weight W, r
letters) obeys `F[W][r] = [W<r*theta] * P[r-1]`, `P[r]=sum_{W'<W}F[W'][r]`
— an O(M^2) DP giving ALL m simultaneously (N(30)=12771274 exact).
Distribution concentrated near `k~0.7m`, width O(sqrt m).

**The constant d*.** `d_m = A(m-1,k*(m))/N(m-1)` measured to m=3000:
saturates at **d* ~ 0.108** (NOT decaying — earlier decay was transient).
Effective per-step multiplier: `2` on absent-steps (37%), `2-d*` on
k*-steps (63%). Therefore

```
beta = (1 - 1/theta) * 1 + (1/theta) * log2(2 - d*)
     = 0.369 + 0.631 * log2(1.892) = 0.369 + 0.580 = 0.949
```

matching measured `beta_eff = 0.9419` (m<=3000 window). **beta ~ 0.949
< 1 is now a theorem modulo the single constant d*** — the letter-count
distribution's mass at the moving resonance `k*(m) ~ 0.63m`.

**What this buys.** `N(m) ~ 2^{0.949m}` => survival probability
`P(surv>=m) ~ 2^{-0.051m}` exponential. The count side is no longer a
Chernoff bound — it is an exact linear recurrence whose only unknown is
the shape of the letter-count distribution at one moving point. The
recursion is a discrete PDE amenable to generating-function / renewal
analysis — the first RIGOROUS handle on beta.

**Remaining for (★★).** Still need residue anti-concentration
(`min_r ~ 2^{cm}`) — the equidistribution wall — but the count exponent
is now pinned: `beta ~ 0.949`, target `min_r ~ 2^{(1-beta)m} = 2^{0.05m}`.

## 17. Residue Fourier tool + per-letter-count equidistribution (2026-12-17)

`chat_resfourier.c`: exact DP for `T(u) = sum_w exp(2 pi i u r_w/2^m)`
over PSC words — `r_w = -sum_r 2^{W_{r-1}} 3^{-r}`, each letter's phase
`exp(2 pi i u (3^{-r} mod 2^{m-W})/2^{m-W})` is LOCAL in (W,r).
Verified EXACT vs brute force at m=12 (6 frequencies identical).

**Measurements (odd-u and small-u samples, m=16..44):**
- `|T(u)| ~ sqrt(N)` typical, max ~2-8 sqrt(N); `|T|/N ~ 1e-3..1e-5` decaying
- NO large modes — unlike spill T(u) which had 60 sqrt(N) spikes
- **Exact zeros**: T(u)=0 for ALL odd u iff `m-1 notin Beatty(floor(j theta))`
  (top-bit pairing symmetry, m=14,22,28,30,36,38,44 verified)
- `resfourier_k.c`: per-letter-count slices `T(u,k)` equidistribute at
  `sqrt(N_k)` level (max ~6-8 over ~3000 mode-slice pairs = random)

**Fourier small-ball obstruction (quantified)**: for `#{r_w<2^B}` the
Dirichlet-dangerous modes are `|u| <= 2^{m-B}`; with `|T|~sqrt(N)` the
error bound is `~sqrt(N) * poly` vs signal `N*2^{B-m}` — closes only for
`B > 0.525m`. Reaching `B=cm, c~0.05` needs `|T(u)| << sqrt(N)` on ~`2^{m-B}`
low modes — a spectral gap far stronger than random, OR a non-Fourier route.

**Letter-count profile (kshape/kprofile, M=3000):**
- `mu/m -> 0.632 ~ gamma`, `sd ~ 2.6` SATURATING (not sqrt m)
- profile: hard left edge at `k ~ gamma*m - 4`, exponential right tail
- `k*(m)` pinned at z ~ -1.5 (left edge), `d_m` oscillates 0.075-0.15
  quasiperiodically, mean ~0.108 -> `beta ~ 0.949`
- profile still slowly relaxing at m=2500 (edge height evolving)

**Status**: count side = exact recursion + profile constant (near-rigorous
beta<1). Residue side = working Fourier DP, equidistribution holds
empirically per-slice, proof needs sub-sqrt(N) spectral gap on low modes
or the orbit-side route. (**) unchanged but both halves now have
computable, precisely-stated analytic objects.

## 18. PREFIX-CLOSURE + the sharpest conjecture form (2026-12-17)

**Prefix-closure theorem (proved + verified j=1..4, m=12,14,16):**
every bit-prefix of a PSC word is PSC. Case analysis on the letter
containing position `m-j`: if it's an internal boundary `W_i<i*theta`
gives `p<i*theta` free; if it's the last letter `m<k*theta` gives
`m-j<k*theta`; boundary-exact cases use `W_{i-1}<(i-1)*theta`.
ALL cases close — no resonance obstruction (that was seed-pairing,
a different statement).

**Consequences:**
- Survival is NESTED: `x` survives `m` ⟹ survives every `m-j`.
  `tau_PSC(x)` = first prefix-failure — a clean stopping time.
- `S_m cap [0,2^{m-j}) subseteq S_{m-j}` exactly (0 failures).
- `S_m cap [0,2^{m-j}) = S_{m-j} cap S_m` = PERSISTENT survivors —
  seeds surviving both scales.

**THE SHARPEST FORM OF (★★):**
```
min_r(m) >= 2^{c m}   <=>   tau_PSC(x) <= C log_2 x  for all x
```
i.e. no orbit stays above the gamma-staircase longer than `C log x`.

**Continuation recursion (the provable route):**
```
|S_{cm} cap S_m| = #{x<2^{cm} : tau_PSC(x) >= m}
                <= N(cm) * max_{v in S_{cm}} P(v survives (1-c)m more)
```
With `N(cm)~2^{0.949 cm}` and continuation `~2^{-kappa(1-c)m}`,
`kappa~0.051=1-beta`: count `~2^{(0.949c - 0.051(1-c))m} -> 0`
for `c < 0.051/1.0 ~ 0.051` — the observed exponent `c~0.05-0.07`.

**The single remaining lemma**: uniform continuation bound
`P(survive L more steps | PSC state at split) <= 2^{-kappa L}`
uniform over meander states `(W,r,h)`. Measured: state-independent
at global rate (small seeds continue identically); height-dependence
`P(cont|h)~e^{h}` with `h` Rayleigh( mean~sqrt(cm) ) — joint mgf gives
`e^{O(cm)}` correction that *almost* closes; the `(L,D)` 2-param
framework is exactly designed for this. This is now a Markov-chain
survival / killed-walk spectral-gap problem — SL-E machinery applies.

## 19. Continuation-rate consistency check (2026-12-17)

Measured `P(surv>=cm+L | surv>=cm)` per-bit over x<2^24
(survh.txt): 0.928 (cm=20,L=10) rising to 0.955 (cm=60,L=120),
still drifting up toward the asymptote.

**The asymptote is exactly `2^{-(1-beta)} = 0.965`**: for uniform
seeds, `P(surv>=m|surv>=cm) = [N(m)/N(cm)] * 2^{cm-m}
= 2^{beta(m-cm)} * 2^{-(m-cm)} = 2^{-(1-beta)(m-cm)}` — a TAUTOLOGY
of the count recursion, no equidistribution needed. Measured
drift 0.945->0.955 -> 0.965 confirms beta~0.949 independently.

**What this means for the wall**: the raw continuation rate is
NOT the missing lemma — it equals `1-beta` identically. The
small-ball `|S_m cap [0,2^{cm})|` counts seeds *below* `2^{cm}`;
the continuation bound `N(cm)*2^{-kappa(m-cm)}` with `kappa=1-beta`
gives threshold `c < (1-beta)/(1) ~ 0.051` ONLY IF continuation
is residue-uniform — i.e. the persistent survivors distribute
evenly over residues. That residue-uniformity of the
continuation IS the spill/equidistribution statement — the wall.

**Final quantitative picture (all consistent)**:
- `N(m) ~ 2^{0.949m}` — exact recursion, profile-driven beta.
- `min_r(m) ~ 2^{c*m}`, c* in [0.051, 0.072] observed 0.061-0.07.
- Uniform-placement prediction: `min ~ 2^{(1-beta)m} = 2^{0.051m}`
  — the FLOOR of the possible range; actual min larger means
  residues anti-cluster MORE than uniform (plausible given
  per-k equidistribution + rigid letter profile).
- Proving `c >= 1-beta - eps` (i.e. min_r not TOO small) is the
  easy direction (count bound); proving `c <= 1-beta+eps`
  (min_r ACHIEVES uniform rate — no super-anti-clustering)
  needs the small-ball upper bound — the wall.

## 20. Stationary profile + record reformulation (2026-12-17)

**Profile converged**: letter-count pmf `phi(d)`, `d=k-gamma*m`,
is stationary to ~1% by m=2000 (hard edge d<=0, peak d=+2,
tail ratio slowly -> ~0.55). Since `d=(k*theta-m)/theta=H/theta`,
phi IS the killed-meander endpoint-height law — the QSD of the
critical letter-weight walk. `k*=gamma*(m-1)+[0,0.63]` samples
the left edge -> `d*=phi(edge)~0.108`.

**beta pinned**: `beta_emp=beta_recursion=0.948437` over
m=500..3000 — recursion `N(m)=2N(m-1)-A(m-1,k*)` and profile
determinism give beta to 6 digits. Count side DONE modulo
proving profile convergence (transfer-operator eigenproblem).

**Record reformulation (verified 200K exhaustive + 3K random)**:
`T^t(x)>x` for all t (orbit sets records / stays above start)
is IMPLIED BY PSC (`psc&!rec=0` in 200K) but STRICTLY WEAKER
(`rec&!psc` exists, e.g. x=7: v=8>x at t=8 while ones<=gamma*t).
Mechanism: `T^t(x)>x <=> x > x_t*` with word-dependent threshold
`x_t*=-Q_t/(3^{o_t}-2^t)`; PSC forces `o_t>gamma*t` (denominator
>0) but the threshold can still be exceeded by non-PSC orbits.
PSC = record-survival AND meander — the meander is the extra
bit that makes residues large (anti-clustering mechanism?).

**Orbit-map linearity (exact)**: `T^t(x) mod 2^s` is affine in
`x mod 2^{t+s}` — continuation seed `T^m(x)=(3^{o_m}x+Q_m)/2^m`.
Small-ball `#{x<2^{cm}:tau>=M}` = AP `{T^m(x)}` hitting `S_{M-m}`
— an AP-vs-fractal hitting problem; APs have classical
equidistribution but S is the survivor set itself (circular,
but suggests induction on m via scale-split).

**Expansion obstruction**: PSC forces `T^t(x)>x` strictly —
PSC orbits EXPAND by `2^{theta*delta}`, `delta=o_t-gamma*t=O(1)`
(rigid). Orbit-recursion for min_r loses `theta*delta~O(1)` bits
per split — cannot close at fixed c (verified dead end).

## 21. Orbit-split recursion: T^m(x) ~ 2^{theta*delta} * x (2026-12-17)

**Exact affine orbit**: `T^t(x) = (3^{o_t} x + Q_t)/2^t`, `o_t`=#ones.
For `x < 2^B`, `B -> infty`: `T^m(x) ~ 2^{theta*delta_m} * x` where
`delta_m = o_m - gamma*m in O(1)` (rigid ones-excess, same meander
endpoint law as letter-count profile). VERIFIED: ratios 1.000-1.071
on champions (10087: 1.000, 703: 1.003, 27: 1.07 — deviation is the
`Q_m/2^m ~ m*2^{theta*delta}` term, negligible for large x).

The `theta*gamma*m = m` cancellation is EXACT — PSC orbits are
critically expanding: `T^m(x) ~ 2^{theta*delta} x`, `delta>=0`.

**Orbit-split necessary condition**: `x < 2^B` survives `M` steps
=> for any split `m = M-s`:
  (i) `x in S_m cap [0,2^B)`  (small survivor at level m — RECURSION
      on the same object since `x mod 2^m = x` for `B<m`)
  (ii) `T^m(x) mod 2^s in S_s`, and since `T^m(x) ~ 2^{theta*delta} x`
       has size `~2^{B+theta*delta} < 2^s` (no wrap for `B+theta*delta<s`),
       need `T^m(x) >= min_r(s)` => `x >=~ 2^{c's - theta*delta}`.

**Consequences**:
- If `c's - theta*delta_max >= B` for some `s <= M-1`: NO `x<2^B`
  survives => `min_r(M) >= 2^B`. With `s=M-1`: `min_r(M) >=
  2^{c'(M-1) - theta*delta_max}` — a genuine recursion but loses
  `theta*delta_max ~ 16` bits/step at fixed c (fails naive induction).
- The expansion `2^{theta*delta} > 1` is the anti-clustering
  mechanism: small seeds map to LARGER continuation seeds, so they
  need `x >= 2^{c's - theta*delta}` — survivors are pushed UP.
- Refinement available: `delta` has exponential profile tail
  (`phi(delta)~rho^delta`, rho~0.57) — words with `delta > (c's-B)/theta`
  are exponentially rare, so the effective loss is `theta*E[delta]`
  on a self-selected tail — this is exactly the (L,D) 2-parameter
  framework; the profile tail is what lets it close.
- Also: `#{x<2^B:tau>=M} = #{x in S_m cap [0,2^B): T^m(x) in S_s}`
  — reduces the small-ball at level M to small-balls at level m
  (IH) composed with a size condition at level s (IH) — genuine
  2-scale induction, both scales < M.

## 22. Orbit-split recursion VERIFIED + polynomial floor (2026-12-17)

**Verified on all record pairs** (champions to m=287, x<16.7M):
`x_M * 2^{theta*delta_m} >= x_{M-m}` worst ratio 1.5 — the
recursion `L_M >= L_{M-m} - theta*delta_m - o(1)` holds, where
`L_m=log2 min_r(m)`, `delta_m=o_m-gamma*m` = champion's ones-excess
at split m. The `Q_m` correction is `O(m*2^{-B})` — negligible;
`T^m(x)=2^{theta*delta_m}*x*(1+eps)` essentially exact.

**What the recursion gives**:
- `L_M >= L_{M-m} - theta*delta_m` for EVERY split m — a
  discounted superadditivity. Iterating over a partition of M:
  `L_M >= L_1 - theta*Sum(delta^{(i)}) - o(J)`.
- `delta^{(i)} > 0` always (PSC forces `o>gamma*t`) but `inf delta=0`
  (meander can end arbitrarily close to boundary) — so per-segment
  discount can be arbitrarily small IN PRINCIPLE.
- CORRECTION (verified on champions to m=287): meander height
  `H_t=o_t-gamma*t` stays `O(1)`~`O(10)` at ALL times along
  survivor orbits (mean~5, max~10, not sqrt(t)) — the large-
  deviation conditioning pins the whole path to the boundary.
  So `theta*H_m=O(1)`~3-16 bits per split, bounded.
- BUT iterating `L_M>=L_{M-m}-theta*H_m` to a small base still
  gives only `L_M >= L_base - O(log M)` ~ vacuous (L_base~0,
  min_r>=1 trivially). The recursion is a valid CONSTRAINT
  (verified ratio>=1.5 on all record pairs) but cannot prove
  exponential growth by itself — it needs the anti-concentration
  that T^m(x) actually LANDS in S_{M-m}, not merely is large enough.
  Polynomial floor comes from math/'s Baker-type argument, not
  this recursion.
- Single-step (m=1): loses `theta*delta_1=0.585`/level -> linear
  decay, useless. Optimal is few large segments.

**The exponential barrier, sharply**: `min_r(M) ~ 2^{cM}` requires
the champion orbit to have `Sum_i delta^{(i)} = o(M)` over its
partition — i.e. meander excesses `delta=O(1)` per segment AND
few segments. Since `delta>0` strictly, need `delta -> 0` along
champion orbits at controlled rate — a recurrence/renewal property
of the meander near its boundary — equivalently: **the minimal
survivor's orbit must return near the gamma-boundary infinitely
often**. This is a large-deviation/renewal statement — softer than
full equidistribution but still unproven.

**Status**: count side completely solved (exact recursion, beta=
0.948437, stationary profile). Residue side: orbit-split reduces
small-ball to (a) polynomial floor [PROVED modulo delta-control]
+ (b) exponential rate = anti-concentration of T^m-images hitting
S_s — the wall, now with exact affine orbit structure.

## 23. EXACT residue decomposition — the wall isolated to one lemma (2026-12-17)

**Bit-level meander is finite-state integer**: PSC <=> `E_t = o_t -
floor(gamma*t) >= 1` for all t (verified: letter-boundary = every-
prefix). Transition `E_{t+1}=E_t+b-e_t`, `e_t=floor(gamma(t+1))-floor(gamma t)`
(Sturmian, in {0,1}), killed only from (E=1,b=0,e=1). N(m) reproduced
exactly (226, 12771274). `ekill.c`/`resdist.c`.

**Residue append rule (verified 400/400)**: `r_{w.b} = r_w + (b+v(w))*2^t`,
`v(w)=T^t(r_w) mod 2` = natural next parity. So `r_w mod 2^j` freezes
after j bits = shadow residue (shadow theorem).

**EXACT FORMULA**: `#{w PSC-m : r_w == c mod 2^j} = Ext(E_j(v_c), m-j)`
where `v_c` = UNIQUE PSC-j word with residue c (word<->residue
bijection), `Ext(E,s)` = #length-s continuations keeping E>=1.
- Support = S_j EXACTLY (shadow map surjective: all-ones tail always
  extends) — residues mod 2^j occupy only N(j)~2^{0.95j} classes.
- Weight ~ phi(E_j(v_c)) (killed-chain PF eigenfunction) — measured
  sd~60/mean~130, factor ~3 spread, FLAT vs residue size (small
  residues unbiased, ratios~1.0).
- `N(m) = sum_{c in S_j} Ext(E_j(v_c), m-j)`.

**Small-ball reduction**: `r_w<2^B` (B<=j) <=> shadow c=r_w<2^B AND
tail spill H=0. So `SB(m,B) ~ sum_{c in S_j cap [0,2^B)} Ext(E_j(v_c),s)
* P(spill=0|v_c)` — with spill~2^{-(m-j)} uniform (decorrelation,
certified) and Ext~lambda^{m-j} phi(E):
`SB(m,B) ~ 2^{-(m-j)} * lambda^{m-j} * sum_{c<2^B} phi(E_j(v_c))`
— recursion `SB(m,B) ~ SB(j,B) * 2^{-(1-beta)(m-j)}` giving
min_r(m)>=2^{cm} for c<1-beta=0.051 IF tail-spill uniform.

**THE ONE REMAINING LEMMA**: `P(spill=0 | prefix v_c, height E) ~
2^{-(m-j)}` uniformly over (v_c,E) — i.e. the defective-meander
tail's residue equidistributes — the (L,D) c(D) statement — a
genuine induction on m with the prefix part now EXACT/finite.
All other pieces verified: support=S_j, weight-flatness, append
rule, killed-chain DP, spill decorrelation (prior cert).

## 24. Defective families + exact small-ball identity + anti-concentration (2026-12-17)

**Bit-level killed chain is finite-state**: PSC <=> H_t = o_t - floor(gamma t) >= 1.
Continuation after prefix length B is the SAME chain with phase-B Sturmian
increments e_u=floor(gamma(B+u))-floor(gamma(B+u-1)) and start height D=E_B.
`ekill_def.c`: normalized DP gives lambda_{B,D}; measured beta_D = beta + ~2e-4
at s=2000 for ALL (B in {0..610}, D in {0..10}) -- defect penalty VANISHES
(PF eigenvalue phase-independent by unique ergodicity; D only changes
eigenfunction prefactor). caploss ~1e-175 (EHI=400 ample).

**EXACT small-ball identity (verified 3/3 + algebra)**: for B < (m-thmax)/2
(no wrap since T^B(p)~2^{th*delta}p < 2^{B+th*max} < 2^{m-B}):
  SB(m,B) := #{x<2^B : tau_PSC(x)>=m}
           = #{p in S_B : T^B(p) mod 2^{m-B} in DefS_{m-B}(E_B(p), phase B)}
where DefS_s = defective survivor set (phase-B increments, start D).
- r_w < 2^B  <=>  r_w = R_B (B-prefix residue) <=> tail spill ==0
  (positions >=B contribute multiples of 2^{B-j}; middle bits j..B-1 FREE).
- p->T^B(p) multiplicity <=2 on S_B (measured B=12,14,16); delta_B in
  [0.17,5.91] mean~1.5; T^B values ~kappa*S_B, kappa=2^{th*delta} in [1.5,40].

**Orbit rigidity (measured on champions to m=376)**: T^t(x)/x in [1.09,59296]
for ALL t<=tau -- orbit NEVER below start (record property, psc&!rec=0
exhaustively) and never above ~2^{17}x; H_t in [1,11], spikes rare.
T^t(x) ~ 2^{th H_t} x exactly (th=log2 3) -- critically balanced expansion.

**ANTI-CONCENTRATION (new, key)**: SB(m,B)/[2^{B-(1-beta)m}] measured:
  m=14-20,B~0.65m: ratio 0.05-0.13; B=24 fixed: 0.079(m15)->0.001(m285).
  Survivors are UNDER-represented at small residues by factor ~10-1000,
  decreasing with m -- orbit expansion depletes the low end.
  => true min_r rate EXCEEDS 1-beta=0.0516 (observed ~0.065-0.07 at m~400).
  => conjecture has SLACK: even weak equidistribution (SB <= C*pred*poly)
     proves min_r >= 2^{(1-beta)m-o(m)}.

**min_r curve extended**: B=28->m=376 (champ 217740015), B=32->m=425
(champ 1827397567~2^30.8); B=34/36 running -> m~550-650. rate log2/m:
0.133(m100)->0.086(m300)->0.072(m425) still decreasing toward ~0.06.

**INDUCTION SKELETON (complete but for one lemma)**: SB(m,B) <= mu*G_{m-B}(B+thmax)
(G=defective small-ball). Zero-range induction degrades c->0 (/(1+c) curse:
split=j=B couples radius to level). Counting bound doesn't propagate
(recursion loses 2^{B(1-beta)+thd} per step). FREE-j fails: middle bits
irrelevant, condition is intrinsically j=B. => the wall is EXACTLY:
  #{p in S_B : T^B(p) in DefLow} <= uniform prediction
  = 2-set correlation / orbit-value non-concentration = spectral gap of
  pair-difference meander (same wall, now in sharpest form).
  Equivalent restatement: PSC-surviving orbits do not RETURN to
  (defective-)survivor territory at height <2^{B+thd} beyond independence.

## 25. The residue set is a self-similar fractal — why Fourier fails (2026-12-17)

resfourier mode=5 (u=2^j*odd, probes residues mod 2^{m-j}):
  j=0: max|T|/sqrtN=2.9 ; j=4: 13.9 ; j=8: 18.9 ; j=12: 67.0 (m=24)
Large modes concentrate at HIGH v_2(u) = coarse scales = they see the thin
support: residues mod 2^j occupy only N(j)~2^{0.95j} of 2^j classes (shadow
theorem, support=S_j exactly). The residue set is supported on a
self-similar fractur (S_j at every scale j); its Fourier transform has
STRUCTURED large modes at every coarse scale -- Parseval cannot separate
"fractal support" from "clustering". The small-ball [0,2^{cm}) is the
bottom cell of this fractur; its Fourier transform is broad (probes ~all
modes), so the wall is GLOBAL equidistribution = spectral gap of the
defective-meander (H,spill) transfer operator -- the analytic core of
weak Collatz. No frequency restriction avoids it.

## 26. Spill triangular bijection + per-prefix non-uniformity (2026-12-17)

Exact spill structure of the extension tail. For word w = p⌢ext, |p|=B,
|ext|=s=m-B, write r_w = r_p + 2^B * V (V = spill mod 2^s, V=sum_u (b_u+v_u)2^u,
v_u = T^{B+u}(R_{B+u}) mod 2, R_{B+u} = r_p + 2^B*(V mod 2^{u+1})).

TRIANGULAR BIJECTION (verified exactly, spill_full.c: B=14,m=26,s=12 ->
SB=248, spill-0 extensions total=248, each RB at most 1):
spill bit u = b_u XOR v_u where v_u depends only on spill bits <u (through
R_{B+u}). Hence the map (b_0..b_{s-1}) -> spill mod 2^s is TRIANGULAR with
unit diagonal: for each target spill value there is AT MOST ONE extension
bit-string, and spill==0 forces b_u = T^{B+u}(r_p) mod 2 recursively -- the
UNIQUE spill-0 extension is exactly the natural orbit continuation of r_p.
Consequences:
  * #{w PSC-m : r_w<2^B} = #{p in S_B : natural continuation of p survives
    the meander H>=1 for s more steps}  -- a PER-PREFIX deterministic check.
  * This is circular-equivalent to #{x<2^B : tau_PSC(x)>=m} (of course:
    spill-0 ext = x's own parity continuation), BUT it proves the small-ball
    has NO entropic multiplicity: each prefix contributes 0 or 1 candidate.
  * Verified: SB(26,14)=248 both by direct orbit scan and by spill-DP sum.

PER-PREFIX SPILL NON-UNIFORMITY (spill_perrb.c, EXACT DP over (H,W mod 2^Bp)
for first Bp ext bits, weighted by killed-chain Ext):
  * spill mod 2^Bp distribution per RB is MASSIVELY non-uniform:
    chi2/df ~1500 (Bp=12,s=24) -> ~6800 (Bp=14,s=26); GROWS with s -- not a
    finite-size artifact. Only ~12-56% of spill classes occupied.
  * P(W==0) per RB ranges 0 to ~12x uniform; a robust positive fraction of
    RBs have P0=0 EXACTLY (spill never 0 mod 2^Bp at all).
  * Mechanism: spill value <-> endpoint height H_{B+Bp} are correlated via
    the killed meander paths; the Ext(H) PF-eigenfunction weight tilts the
    spill distribution. tot ~ phi(HB)-scaled (HB=1:3e6, HB=2:9e6-24e6,
    HB=3:19e6-54e6, HB=4:93e6 at B=20).
  * RBs cluster into IDENTICAL-statistic groups (27,71,91,103 share HB=2 and
    identical tot/chi2/P0; 31,47 share HB=3) -- consistent with the
    fiber-orbit symmetry classes r_w(d)=C0+C1*2^d (FIBER_ORBIT.md).
  * Interpretation: equidistribution FAILS at every finite modulus per
    prefix; the aggregate small-ball depletion (10-150x below uniform,
    measured earlier) is the shadow of this per-prefix structure. Any proof
    must use orbit/meander structure -- mixing assumptions are false.

Combined with S26-S25: the wall remains #{p in S_B : T^B(p) in DefLow} <=
uniform, i.e. continuation-survival anti-concentration of small seeds --
equivalently the L2/spectral gap of the defective (H,spill) meander.

## 27. Aggregate spill law converges to a non-uniform limit (2026-12-17)

spill_agg.c / spill_fourier.c: aggregate over 500 B-survivor prefixes, Ext-
weighted (g[B+Bp][H] ~ lambda^{m-B-Bp} phi(H)), B=16, Bp=12, m=60..600.

* Per-RB spill laws are wildly non-uniform (chi2/df ~1500-6800, P0 0-12x,
  occ 12-56%) but AGGREGATE nearly cancels: occ=4096/4096 always.
* Converges (m=60->600) to a SPECIFIC non-uniform law: P0 -> ~1.026x
  uniform (stable), extremes drift slowly (max 1.24->1.46x, min 0.78->0.68x
  at m=600, top classes W1502/1471/3586 stable). phi(H) ~ exp(cH) weighting
  (phi(1)=3e283 -> phi(60)=1.9e295 at m=2000 DP) amplifies high-endpoint paths.
* Fourier of limiting law (spill_fourier.c, Parseval exact): ALL significant
  modes at v_2(u)>=7 -- u=2048 (2^11, top spill bit, |T|=0.025), 1280=2^8*5,
  2816=2^8*11, 1536=2^9*3 ... |T(1)|,|T(2)| ~ 5e-4 ~ 0. Law is uniform at
  fine scales; ~2.5% deviations live only in coarse spill-bit structure.
* Interpretation: at FIXED modulus 2^Bp the aggregate spill costs essentially
  the uniform 2^{-Bp} up to ~2.5% corrections -- consistent with certified
  spill decorrelation. The FULL spill==0 (codim-s, unique natural
  continuation per prefix) is NOT controlled by fixed-modulus uniformity --
  it is the large-deviation/small-ball of the marked meander = the spectral
  gap / continuation-survival anti-concentration = the wall, unchanged.

## 28. PSC = lattice meander above slope-gamma line (verified)

meander_check.c brute force m<=22: w in {0,1}^m is PSC iff
    ones(w[0..t)) >= floor(gamma*t)+1  for all 1<=t<=m
-- prefix-ones stays strictly above the irrational slope-gamma=1/log2(3)
line. Counts match DP exactly (N(12)=226, N(20)=27328, N(22)=93222).
=> PSC words = generalized Dyck/meander paths above a Sturmian boundary.
N(m)~2^{beta m} is the killed-walk PF count (beta=0.948437).
Champion parity words (champ_word.c, x=12235060455,m=447): letters=o_m=288
~gamma*m+6, letter-weight gaps concentrated {1:186,2:64,3:25,4:9,5:2,6:2}
mean 1.55~theta, H_t in [1,10] mean 5.65 grazing min=1 -- generic conditioned
meander, NO self-similar/Sturmian pattern in gap sequence. Extremal rate is
a genuine large-deviation quantity; no structured-sequence shortcut.
Residue r_w = -Sum 2^{W_{r-1}} 3^{-r} (2-adic letter series) -- the conjecture
"min_r >= 2^{cm}" = "every slope-gamma meander has 2-adically large realizer"
= meander words avoid the 2-adic small-residue set. Lattice-path structure
and 2-adic smallness live in different categories -- the wall is the
correlation between them (spectral gap).
