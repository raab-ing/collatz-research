# Realizer stratification & bit structure — 2026-12-19 session

New empirical structure on `min_r`, plus two rigorous closures of live leads.
All computations in `chim_verify/` (`minr_height.c`, `realz.c`, `realzmod.c`,
`eps_test2.c`, `recprof.c`, `tauscan.c`, `surv_count.c`).

## 1. Height stratification of `min_r` (NEW)

`minr_height.c` enumerates all cone words of length N and computes each
word's least realizer `r_w`, bucketed by the word's **max meander height**
`max_t E_t`, `E_t = W_t − ⌊tγ⌋`.

Per-height minima `minr(H,N)` are **U-shaped** in H (N=30,36):

| H | minr(30) | minr(36) |
|---|----------|----------|
| 1 | 1.6e8    | 5.1e10   |
| 2 | 927      | 927      |
| 3 | 47       | 2111     |
| 4 | 27       | 27       |
| 5 | 871      | 31       |
| 8 | 73471    | 65307    |
| 12| 1.07e9   | 1.26e8   |
| 14| —        | 6.87e10 (=2^36−1, all-ones word) |

- **H=1 stratum is astronomically hard**: `minr(1,N) ≈ 2^{0.98N}` measured
  (log2/minr: 19.8/20 … 35.6/36). Consistent with Weaver's verified bound
  `r ≥ 2^{N/2−7}` — actual is far stronger.
- **H≥2 escapes Sturmian entirely**: the H=4 argmin word at N=36 is at
  Hamming distance **9/36 ≈ 0.25N** from the nearest Sturmian factor —
  Weaver's substitution bound `N ≤ 64(D+1)²+…` is vacuous (needs D=O(√N)).
- Global `min_r` is attained at **H\* ≈ 4–5** for all N ≤ 36 — stable because
  record seeds (27: τ=58, maxE=5; 47: τ=53, maxE=5; 703: τ=80, maxE=5)
  have low-height words.

## 2. THEOREM (structural): height-1 stratum = Sturmian word

`E_t = 1` for all t forces `W_t = ⌊tγ⌋+1` — the count sequence is *determined*,
so the bit sequence is the mechanical word `b_t = ⌊tγ⌋−⌊(t−1)γ⌋` (verified:
argmin H=1 words have Hamming distance **0** to Sturmian factors at N=24,36).

**Consequence**: Weaver rStation-84 Theorem 1 (independently verified SOUND in
`math/archive/WEAVER84_INDEPENDENT_CHECK.md`) applies *rigorously* to the
entire H=1 stratum: `minr(1,N) ≥ 2^{N/2−7}` — the first proved
super-polynomial piece of the `min_r` problem. It explains *why* the boundary
stratum can't win `min_r`: near-Sturmian words have exponentially large
realizers.

## 3. Record holders obey meander height scaling (NEW)

`tauscan.c` over seeds ≤3·10⁵ (τ-cap 400): longest survivor τ=163
(m=270271), `maxE=10`, `maxE/√τ = 0.78`. Top-12 all have
`maxE/√τ ∈ [0.45, 0.81]` — **record words scale as √τ, not bounded height**.
The finite-state/sofic reduction (bounded height ⇒ finite automaton ⇒
provable spectral gap) therefore FAILS for true records: height ~ c√N grows.
(Consistent with `hmax=(1−γ)B` linear extreme vs √B typical — records sit at
the low end of typical, ~0.5–0.8√τ vs cone-typical ~1.3√N.)

## 4. Realizer bit structure (NEW)

`r_w = (−S_w) mod 2^N`, `S_w = Σ_k 2^{o_k}3^{−k}`. Bit `ε_k` of `r_w` vs
word bit `w_k` (`eps_test2.c`, N=22, all cone words):

```
P(ε_k = w_k):  k=0..3 → 1.0000 EXACT;  k=4,5 → 0.818;  k=6 → 0.707;
               k=7 → 0.672;  k=8 → 0.455;  k≥9 → ~0.50 (decorrelated)
```

- Low realizer bits literally copy word bits (triangular/carry structure —
  the spill-bit bijection `u = b_u XOR v_u(lower)` in disguise).
- By k≈8 the realizer bits are fair coin flips w.r.t. single word bits —
  the small-ball constraint `ε_k=0 ∀k>B` is genuinely high-complexity.
- `realzmod.c`: realizers populate exactly `|S_k| ~ 2^{βk}` classes mod `2^k`
  (the cone count — no extra 2-adic obstruction), while mod 3,5,7 they are
  **uniform**. Mod 4: single class (all `r_w ≡ 3 mod 4`, forced by `o_2=1`).

## 5. Small-seed survival ≈ uniform (confirms mild clustering)

`surv_count.c`: `#{m≤B : τ(m)≥N}/B` at N=20–26 gives 1.5–3.0%, matching the
cone-density prediction `2^{(β−1)N}` within small factors. The stretched
`min_r ~ 2^{1.44√N}` vs exponential `2^{(1−β)N}` remains a photo-finish in
the observed range; both are super-polynomial — immaterial for (★).

## 6. LEAD CLOSURES

### (a) Subspace-Theorem floor transfer — CLOSED (vacuous)

1337's proved floor (`first-descent.md` §§4046–4138): `3^p t + C ≡ 0 (mod 2^n)`
with `C = −3^k + Σ_j 2^{s_j−1}3^{k−j}` over **displaced-odd clocks** `s_j`,
grouped into `b` consecutive groups of total span `W`, gives
`log₂U ≥ n − W − k·log₂(3/2) − o(q)` via rational p-adic Subspace Theorem.

Our realizer congruence has the *identical shape*:
`3^{W_N}·r_w + B_N ≡ 0 (mod 2^N)`, `B_N = Σ_k 2^{o_k}3^{W_N−k}` — but our
clocks `o_k ~ 1.585k` are **uniformly dense on [0,N]** (meander survival
forces `W_t ≈ tγ` at *every* prefix). Any grouping has `W ≳ N` ⇒ bound
`≤ −k·log₂(3/2) − o(N) < 0` — vacuous. The machinery needs *concentrated*
clocks (their descent setting: initial odd-run + sparse suffix); cone words
have the opposite structure by definition. Yu's two-factor variant needs
`k = o(q)` displaced odds; ours has `k ~ 0.63N`. **No transfer.**

### (b) Convergent-length / CRT ideas (ATTACK_IDEAS 1&3) — assessed

- Idea 3 (CRT over `2^{k_j}`) is **vacuous as stated**: the moduli are nested
  powers of 2 (`2^{k_1} | 2^{k_2} | …`), not coprime — the strongest congruence
  implies all others; no over-determination. The prefix-realizer nesting
  `r_w ≡ r_{prefix} (mod 2^{k_j})` is automatic, not a constraint.
- Idea 1 (near-resonance forcing realizer structure): the danger threshold
  `r_w ≲ q/(3δ_k)` is already uniformly bounded by `μ(log₂3)` — improved to
  `μ ≤ 5.104` (Zenodo 2026-08) / effective Padé `|(K+L)ln2−Kln3| >
  exp(−4.235(0.46+ln K))` (Hexagon 2026-12-10, aimed at "S-unit and Collatz
  m-cycle equations") — shrinking the B2 target from `N^{14.3}` toward
  `N^{~6}`. Convergent refinement helps the *verification frontier*, not the
  proof obligation.

## 7. Ecosystem status (2026-12-19 scour)

- De Jesús "Exact 2-Adic Irrationality Exponents…" (Zenodo 24426773):
  `μ₂(Φ(c_γ)) = ice(c_γ)` for Sturmian slopes — **mechanical/Sturmian words
  only**; cone interior untouched.
- Houze (Lean-verified): corridor `[1,3]` exit `≤ ⌊log₂n²⌋+1`; `M(k)=k+1+z_k`
  with `z_k` = zero-run of the Sturmian realizer's binary expansion — beautiful
  but single-word.
- rStation Weaver 2/3-exponent + Paper 140: least-source bounds for
  critical-slope Sturmian prefixes — again boundary words.
- EOC repos (`eoc-lean-verification`, `eoc-divergence`): reformulate
  `r_min(N,c) = min{m odd : L_c(m) ≥ N}` as **record-chronology on real
  orbits** — same wall, still open.
- "Exact Realizer Congruences and Rational-Shadow Bounds" (Zenodo 23847288):
  valuation-word encoding, `r(w^{(j)})` nondecreasing — same nested structure.
- **Net**: every 2026 program terminates at the same pointwise
  anti-concentration; none covers the cone interior where `min_r` lives.
  Our height stratification (§1–2) is the first decomposition that *proves*
  one stratum (H=1) while isolating exactly where the competition lives
  (H~√N bulk).

## 8. Where this leaves the wall

`min_r(N) > N^{μ+1}` (now `~N^6` with improved μ) still needs a
super-polynomial lower bound on the least element of the 2-adic survivor set
`S_∞ ⊂ Z_2`. Today's results sharpen the picture:

- The boundary stratum is *done* (Weaver, exponential).
- The competition is in the bulk at height ~√N — maximally far from every
  structured family (Sturmian, bounded-height, concentrated-clock) that any
  existing machinery covers.
- The spill-0/triangular structure is exact but the carry function has
  provably fair-bit complexity by k≈8.

No new proof route emerged; two leads closed rigorously. The honest state is
unchanged: one pointwise anti-concentration statement, equivalent to weak
Collatz, attacked from every side by multiple independent projects.
