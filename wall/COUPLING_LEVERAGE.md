# Single-orbit coupling leverage — the Garcia–Tal mechanism (GPT-6.3 Astra, verified)

Result of the final external question (2026-12-19). **The single-orbit condition
gives genuine, provable leverage** — it is NOT illusory. This reframes the
least-realizer problem and supplies the "never-crossing-tail extraction" lemma
the first reviewer flagged as missing. Verification status at the end.

## The central equivalence (verified correct)

```
A divergent positive Collatz orbit exists
  ⟺  ∃ positive integer n with τ(n)=∞        (infinite coefficient stopping time)
  ⟺  ∃ positive integer realizing an infinite cone word
  ⟺  m_N is bounded  ⟺  m_N is eventually constant
```

Therefore

```
   m_N → ∞   ⟺   no divergent positive Collatz trajectories.
```

**Mere unboundedness of `m_N` — not super-polynomial, not polynomial, not even
logarithmic growth — solves the divergent-trajectory problem.** This confirms the
first external review ("Collatz implies only the unquantified `min_r→∞`") and means
the quantitative growth-rate analysis was *more* than the divergence problem needs.
Nontrivial cycles are still not excluded by this.

## The chain (each step verified)

1. **Power-saving occupation** (Garcia–Tal, Acta Arith. 90 (1999) 245–250 — real
   reference; plus a self-contained proof): every individual divergent orbit
   satisfies `#(O∩[1,X]) = O(X^β)` with `β<1`. The mechanism is exactly the
   coupling: forward injectivity (`T^L` is injective on a non-periodic orbit, else
   a repeat) turns a typical-seed contraction estimate into an extremal one.
   Self-contained proof verified: split seeds ≤X by whether the first L=⌊log₂X⌋
   parity bits have >αL ones; exceptional count `O(X^{H_2(α)})` by entropy,
   ordinary count `O(X^{α log₂3})` by injectivity+affine contraction; both
   power-saving for `½<α<γ`.
2. **Summable reciprocals**: `Σ_j 1/x_j < ∞` (dyadic summation of power-saving).
3. **Finite correction budget**: `R_j = Σ_{odd i<j} ln(1+1/(3x_i)) ↑ R_∞ < ∞`.
4. **Escape of coefficient height**: from `x_j = x_0 C_j e^{R_j}` (exact product
   identity, verified to machine precision) and `x_j→∞`, `R` bounded, get
   `h_j = ln C_j = a_j ln3 − j ln2 → +∞`, i.e. `a_j − γj → +∞`.
5. **Infinite cone suffix theorem**: `h_j→∞` ⟹ infinitely many strict future
   minima `i` of `h`; at each, the suffix is a cone word, so **`τ(x_i)=∞`**.
   (Verified the combinatorial future-min⟹cone logic: 0 violations.)

## Consequences / new rigorous coupling tools

- **Escape excludes mechanical/Sturmian**: a divergent parity word has
  `a_j−γj→∞`, hence is NOT bounded-discrepancy. Confirms the Idea-2 dead end from
  a new angle: the enemy is increasingly super-critical, never mechanical.
- **Finite global correction budget** `B_i = R_∞−R_i ↓ 0` shared across the orbit:
  dangerous factors satisfy `δ(i,k) ≤ B_i`, so late ones are near-resonant
  (`{k_r γ}→0`); disjoint dangerous factors have summable deficits
  `Σ{k_rγ} < ∞` ⟹ `Σ k_r^{-7.616} < ∞`.
- **Laminar first-crossing intervals** (next-smaller-element / Cartesian tree):
  crossing intervals are disjoint or nested, never partially overlapping
  (verified: 914 tested, 0 violations). Nested tail-minimum starts must separate
  `→∞` as the budget shrinks.
- **Realizer compatibility** is exact: `T^d(r_u+2^d z) = T^d(r_u) + 3^a z`
  (verified exact). Since `3^a` is a unit mod `2^ℓ`, suffix compatibility is a
  permutation — so pure symbolic compatibility forbids nothing; the whole problem
  is **ordinary-integer smallness** of the inverse 2-adic image.

## The clean arithmetic target

```
   no divergent orbit   ⟺   Φ(C_γ) ∩ Z_{>0} = ∅,
```

where `Φ` is the Bernstein–Lagarias conjugacy and `C_γ` the cone of infinite
words. No varying polynomial threshold — a single arithmetic avoidance statement.

## Honest assessment

This is a **clarification/reframe with new rigorous tools, not a solution.**
- It supplies the missing never-crossing-tail lemma (making the reduction rigorous).
- It correctly relocates the target to *mere unboundedness* and to the clean
  2-adic avoidance statement, and constrains what a divergent parity word must
  look like (super-critical, non-mechanical).
- But the core arithmetic gap — **no positive integer realizes an infinite cone
  word** — remains open and is essentially as hard as no-divergence itself. The
  coupling tools (finite budget + rotation + laminar) are suggestive but have not
  yet been turned into a contradiction.

## Verification log

- Product identity `x_j=x_0 C_j e^{R_j}`: rel err ≤ 9e-16. ✓
- Future-min⟹cone logic: 0 violations (n=27,703). ✓
- Power-saving injectivity/contraction proof: logically verified step-by-step. ✓
- Garcia–Tal reference exists; injectivity mechanism matches the paper. ✓
- Laminar nesting: 914 tested, 0 violations. ✓
- Affine realizer compatibility exact. ✓
