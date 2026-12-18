# The meander bound — Collatz reduced to a least-realizer lemma

Status: **reduction PROVED** (modulo Baker effective bound, citable);
**key lemma OPEN** but empirically supported and *vastly weaker* than the
conjecture.  This is the sharpest formulation obtained in this project.

---

## 1. Setup and notation

`T(m) = m/2` (m even), `(3m+1)/2` (m odd) — the accelerated Collatz map on
`Z_{≥1}`.  For `n ≥ 1` and `i ≥ 1`, write the parity prefix of length `i`:
`s_i(n)` = number of odd terms among `T^0(n),…,T^{i−1}(n)`.

**Affine form (exact).**  `T^i(n) = (3^{s_i} n + K_i)/2^i` where
`K_i = Σ_{p ≤ i, T^{p−1}(n) odd} 3^{s_i − s_p} 2^{p−1} ≥ 0`.

**Expanding / contracting prefix.**  Prefix `i` is *expanding* if
`3^{s_i} ≥ 2^i` (equivalently `s_i ≥ ⌈ρ i⌉`, `ρ = log_3 2 ≈ 0.6309297536`),
*contracting* if `3^{s_i} < 2^i`.  Write `E(n)` for the length of the
longest initial run of expanding prefixes of `n`'s parity word
(`E(n) = i₁ − 1` where `i₁` = position of first contracting prefix;
`E(n) = ∞` if none).

**Descent criterion (exact).**  At a contracting prefix `i`,
`T^i(n) < n ⟺ n > τ_i := K_i / (2^i − 3^{s_i})`.
Monotone in `n`: the least realizer of a word is always the hardest case.

## 2. Lemma A — first-contracting threshold is quasi-polynomial

**Claim.**  At the *first* contracting prefix `i₁` of any `n`,
`τ_{i₁} ≤ P(i₁) := 2 i₁ · exp(C·log² i₁)` for an effective constant `C`
(Baker–Wüstholz linear forms in logarithms).

**Proof.**  All prefixes `p < i₁` are expanding, so `3^{s_p} ≥ 2^p` and
`K_{i₁}/3^{s_{i₁}} = Σ_{odd p<i₁} 2^{p−1}/3^{s_p} ≤ i₁/4`, i.e.
`K_{i₁} ≤ (i₁/4)·3^{s_{i₁}}` (crudely `≤ i₁·3^{s_{i₁}}`).
Then
`τ_{i₁} = K_{i₁}/(2^{i₁} − 3^{s_{i₁}}) ≤ i₁·3^{s_{i₁}}/(2^{i₁} − 3^{s_{i₁}})`.
Write `2^{i₁} − 3^{s_{i₁}} = 3^{s_{i₁}}(e^δ − 1)` with
`δ = i₁ ln 2 − s_{i₁} ln 3 > 0`.  Baker: `δ ≥ exp(−C' log i₁ log s_{i₁})
≥ exp(−C log² i₁)`, hence `e^δ − 1 ≥ δ/2 ≥ exp(−C log² i₁)/2` and
`τ_{i₁} ≤ 2 i₁ e^{C log² i₁}`.  ∎

(For *later* contracting prefixes `K_i` can be exponentially larger —
earlier contracting prefixes contribute terms `2^{p−1}/3^{s_p} ≫ 1` — so the
quasi-polynomial bound holds **only at the first contracting prefix**.  The
reduction below uses exactly that prefix, so this suffices.)

## 3. Lemma B — the reduction

**Claim.**  If `n` never descends (`T^i(n) ≥ n` for all `i`), then
`E(n) ≥ L(n)` where `L(n) := P^{−1}(n) ≈ exp(c₁ √{log n})`.

**Proof.**  Suppose the first contracting prefix sits at `i₁ < L(n)`.
Then `τ_{i₁} ≤ P(i₁) < P(L(n)) = n`, so `n > τ_{i₁}` and the descent
criterion gives `T^{i₁}(n) < n` — contradiction.  Hence `i₁ ≥ L(n)`, i.e.
the first `L(n)` prefixes are all expanding: `E(n) ≥ L(n)`.  ∎

So every non-descender has an initial meander of length `≈ exp(c₁√{log n})`.

## 4. Lemma C — meanders need large realizers

Let `m(L) := min { r_w : w an expanding parity word of length `L` }`,
where `r_w ∈ [1, 2^L)` is the least positive realizer (the residue class
mod `2^L` determined by `w`; exists and unique by the parity-vector
bijection `Z/2^L ≅ {0,1}^L`).

**Claim.**  `E(n) ≥ L ⟹ n ≥ m(L)`.

**Proof.**  `n`'s first `L` parities form an expanding word `w`; the class
is `n ≡ r_w (mod 2^L)`, so `n = r_w + t·2^L ≥ r_w ≥ m(L)`.  ∎

Equivalently `m(L) = min{ n : E(n) ≥ L }` (the smallest witness is itself
a least realizer).

## 5. Theorem (conditional) — the whole conjecture in one inequality

**Theorem.**  Suppose `m(L) ≥ 2^{c√L}` for some `c > 0` and all large `L`.
Then every `n > n₀` descends, hence Collatz holds (finite check `n ≤ n₀`).

**Proof.**  Let `n` be a non-descender.  By Lemma B, `E(n) ≥ L(n)`.
By Lemma C, `n ≥ m(L(n)) ≥ 2^{c√{L(n)}}`.
Now `L(n) ≈ exp(c₁ √{log n})`, so
`log₂ n ≥ c·√{L(n)} = c·exp((c₁/2)√{log n})`.
But `exp((c₁/2)√{log n})` grows faster than `log₂ n`
(`(c₁/2)√{log n} ≫ log log n`), so the inequality fails for all
`n > n₀`.  Hence no non-descender exceeds `n₀`; every orbit descends
below its start, and the usual infinite-descent argument gives
`T^j(n) = 1` for some `j`.  ∎

**Weaker sufficient form.**  The same proof works with any bound
`m(L) ≥ 2^{g(L)}` where `g(L) = ω(log² L)` — i.e. least realizers of
expanding words grow faster than every polynomial in `L`.

## 6. Empirical status of the key lemma

`m(L)` computed by scanning `n = 3…6.7×10⁷` (`chim_verify/e_scan2.c`,
`e_scan2_out.txt`): first `n` with `E(n) ≥ L`:

| L | m(L) | log₂ m(L) | log₂m(L)/√L |
|---|------|-----------|--------------|
| 59 | 703 | 9.46 | 1.23 |
| 85 | 10087 | 13.30 | 1.44 |
| 105 | 35655 | 15.12 | 1.48 |
| 135–163 | 270271 | 18.04 | 1.41–1.55 |
| 164–170 | 381727 | 18.54 | 1.42–1.44 |

`c(L) := log₂ m(L)/√L` stays in `[1.06, 1.55]` over `L ∈ [60,170]`, mean
`≈ 1.37` — consistent with `m(L) ≈ 2^{1.4√L}`, i.e. `E(n) ≲ 0.5·log²n`.
(Record meanders: `E(27)=58`, `E(703)=80`, `E(270271)=163`; ratio
`E(n)/log₂n ≈ 8–12` and growing like `log n` — meanders are
*super*-logarithmic but only quadratic-logarithmic.)

The required bound `m(L) = 2^{ω(log²L)}` is **enormously weaker** than
the empirical `2^{1.4√L}` — `√L ≫ log²L`.

## 7. Equivalent formulations of the lemma (all open, all the same wall)

1. `E(n) = O(log² n)` — first meander at most quadratic in `log n`.
2. No expanding word of length `L` has realizer `< 2^{c√L}`.
3. The 2-adic `ξ_w := −Σ_{odd p} 2^{p−1}/3^{s_p} (mod 2^L)` never lands in
   `[0, 2^{c√L})` — i.e. `ξ_w`'s binary digits have no `~L`-length zero-run
   at height `~√L`.  **Same zero-run wall as Conjecture B / the
   realizer-floor track** — now with a much weaker quantitative demand.
4. Valuation form: `v₂(K_L + r·3^{s_L}) < L` for every `r < 2^{c√L}` and
every expanding `w` — an inhomogeneous `{2,3}`-approximation bound.

## 8. Why this is the best target yet

- The required lemma is a statement about **least realizers of finite
  words** — finite combinatorial objects, not orbit dynamics.
- Empirically `m(L) ≈ 2^{1.4√L}`; the proof needs only
  `m(L) ≥ 2^{ω(log²L)}` — a factor-of-`√L`-vs-`log²L` margin.
- It is **strictly weaker** than `σ_∞(n) = O(log²n)` (total stopping
  time) since `E(n) ≤ σ_∞(n)` — a known-hard but more studied target.
- It connects to existing machinery: the valuation form (4) is exactly
  the shape treated by Chim-type bounds and the realizer-floor
  `γ_{q,X}` analysis; Weaver's Sturmian exclusion (rStation 84/85) is the
  same *type* of statement at critical slope — his proof used the
  neutral drift `r = 3^β/2 = 1`; expanding words have `r > 1`
  (supercritical drift), which changes the regime but may admit an
  analogous state-counting/collision argument.

## 9. Honest status

The reduction (Lemmas A–C, Theorem §5) is rigorous modulo the effective
Baker bound — every step elementary or citable.  The key lemma
(`m(L) = 2^{ω(log²L)}`, equivalently `E(n) = o(exp(c√log n))`) is
**unproved**.  It is the weakest sufficient condition found in this
project, has explicit empirical support to `L = 170`, and is a clean
target for the realizer-floor / Chim / Weaver-style machinery.  It is
not a proof of Collatz.
