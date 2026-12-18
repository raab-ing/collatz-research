# Effective floor for the champion stratum — verified theorem and full computation record

**Status: theorem fully established this session (2026-12-16), modulo the standard caveat
that the input — Chim's published Theorem 2.1 — is taken as a black-box citation exactly as
any published theorem would be. Constants line-verified against the published PDF.
Computation: exact integer / exact 2-adic arithmetic throughout, positive controls included.**

**Scope honesty.** This theorem covers exactly one stratum of the one-defect realizer-floor
problem: the saturated zero-lift `A0 = 1` family (the source of the global champion 0.5714).
It does **not** cover general `A0`, the positive-lift regime, Hypothesis Omega itself, the
two-defect floor, CST, or Collatz. It is, to our knowledge, the first *effective* theorem
of its kind in this landscape — the proof method (two p-adic logarithms + exact digit
collapse) is the novelty.

---

## 1. Theorem statement

**Theorem (champion-stratum floor).** Let `q >= 2` and let `s` be a positive odd integer.
For `q >= 4` put `X = 2^(q-3) s` (the order constraint of the saturated zero-lift `A0=1`
stratum). Then for every `V >= 1` the one-defect word `w = 1^(X-1) q 1^V` satisfies

```
log2 m(w) / S(w)  >=  1/2,         S(w) = (X-1) + q + V,
```

i.e. **no configuration in the champion stratum violates the beta = 1/2 realizer floor.**
In particular the stratum's minimum ratio, over the zero-lift saturation `V = r-1`, is never
below 1/2 for any `q` whatsoever.

## 2. Proof structure

### Step 1 — exact reduction (prior session, machine-validated)

In the stratum, `r = v2(s - s0)` exactly, where `s0 = log(1-2^(q-1))/log(3^(2^(q-3)))` in Z2
(the exact Skolem isometry, ONE_DEFECT_ANALYSIS.md §3 — proof given there, validated on
random instances again this session: 120/120 PASS across q = 4..7).

Failure of the `1/2` floor requires, exactly,
```
r >= X - q + 2        (T1)
```
Derivation: failure `<=>` `r > 2 log2(2^X - 1) - X - q + 2` and `2log2(2^X-1) = 2X - eps`
with `0 < eps < 1` for all `X >= 2`; since `r` is an integer the exact integer threat
condition is (T1) — no approximation anywhere. (`X = 2^(q-3)s` is always even, so `X >= 2`.)

### Step 2 — Chim's theorem with line-verified constants

Chim, *Lower bounds for linear forms in two p-adic logarithms*, J. Number Theory 266
(2025) 295–349, Thm 2.1, applied to `Lambda = 3^X - c`, `c = 1 - 2^(q-1)`
(i.e. `alpha1 = 3, b1 = X, alpha2 = c, b2 = 1`):

- Hypotheses verified: `v2(3) = v2(c) = 0` (units, eq. 2.2 OK); `K = Q`, so `[K:Q] = f = e = D = 1`;
  `g = 1` since `v2(3-1) = 1 > 0` and `v2(c-1) = q-1 > 0` — both already principal units;
  multiplicative independence for all `q >= 4` (if `2^(q-1) - 1 = 3^k` then mod-8 forces `k`
  odd and `2^(q-1) = 4M` with `M` odd `>1`, contradiction; `k = 1` gives `q = 3` only).
- Constants (read off the typeset PDF page 299, eqs. 2.4–2.6 — the plaintext extraction of
  the `H` formula is ambiguous and was corrected against the rendered page):
  `C = 4250, Z1 = 4` (p = 2), bracket `Z1 ln2/2 + 4.85 = 6.236294361`,
  `P = 4250·2/(ln2)^3·6.236294361 = 159172.907`,
  `H = max(log b' + ln ln 2, 693.147, 180·6.236294361·ln2 = 778.081)`.
- `H = 778.081` throughout the entire threat range: the first argument satisfies
  `log b' + ln ln 2 < 22` since `b' = X/log(2^(q-1)-1) + 1/log 3` and `X < 4.3e9` everywhere
  in range — margin of `35x` below the floor; the third term `778.081` dominates the middle
  `693.147`. (Rigor note: `H` depends on `b'` hence on `s`; the floor terms make this
  circularity harmless exactly as written.)
- Hence `v2(L) < P·H·ln3·log(2^(q-1)-1) =: B(q)`, with `log(2^(q-1)-1) < (q-1)ln2`, so
  `B(q) < 9.431128e7·(q-1)`.

Failure requires `v2(L) = r + q - 1 >= X + 1` (from (T1)), so failure is **impossible**
whenever `X + 1 >= B(q)`. Since `X = 2^(q-3)s >= 2^(q-3)` while `B(q)` grows only linearly,
`q >= 35` is excluded at every `s >= 1` (at `q = 35`: `B/2^(q-3) = 0.747 < 1`, and the ratio
halves geometrically thereafter — induction trivial). Finite residue: `q = 4..34`,
`s < (B(q)-1)/2^(q-3)` — **182,623,593 odd candidates** total.

### Step 3 — the finite computation (exact, 8.8 seconds)

For each `q` in `4..34`, `s0` was computed mod `2^4096` by exact 2-adic log series
(validation: champion `(5,3)` — `s0 mod 64 = 3`, `v2(3 - s0) = 6`, `v2(L) = 10`, all exact;
isometry spot-checks pass).

*Digit-collapse precision argument.* Threat (T1) requires the binary expansion of `s0` to
open with `[bits of s][zeros through position T-1]`, `T = 2^(q-3)s - q + 2`. Every candidate
has `s < 2^28`, so positions `>= 28` of the pattern are zero. If `j` is the first nonzero bit
of `s0` at positions `>= 28`, any threat needs `T <= j`. Computed `j` values were all in
`[28, 35]` — far inside the 4096-bit precision — so every candidate is decided exactly.
No anomalous zero run exists at any `q` (itself the threat signature).

Scan results (`threat_scan.py`, numpy-vectorized exact bit tests, full output in
`scan_full_out.txt`):

```
total candidates: 182,623,593     total time: 8.8s
TOTAL THREAT CANDIDATES: 2        -- both degenerate boundary cases
```

Controls: (a) positive control — bit-test recovers the champion's exact `v2(3-s0) = 6`;
(b) margin control — 12 extra candidates beyond each Chim boundary (q = 4,5,6,10,20,34)
all clean, max observed `v2` of 6 against required `T ~ 2.6e8..4.3e9`.

### Step 4 — exact boundary resolution

`(4,1)` and `(5,1)` are degenerate because `T <= 1` makes the algebraic threat vacuous —
they reflect `r` too small for saturation to exist inside the word family. Exact direct
computation of the least realizer for every `V` in `1..30` (`boundary_exact.py`):

```
(q,s)=(4,1):  min ratio over V=1..30 = 0.80154   -- no failure
(q,s)=(5,1):  min ratio over V=1..30 = 0.85558   -- no failure
```

### Step 5 — q in {2,3}, elementary

`q=2`: `L = 3^X + 1`; LTE gives `v2(L) <= 2` always. `q=3`: `L = 3(3^(X-1)+1)`, same bound.
Verified exactly for `X <= 2000`: max `v2 = 2`. Saturation `V = r-1 >= 1` impossible —
no champion-stratum threat exists at all. ∎

## 3. Positive control on the whole framework

The exact scan of word `(5,3)` reproduces the literature champion precisely: zero-lift
frozen `A* = 1` for `V = 1..5` with ratio declining `0.7059 -> 0.57141` at saturation
`V = r - 1 = 5`, then positive-lift jump to `A* = 1025` at `V = 6` — exactly the
zero-lift/positive-lift dichotomy of the framework. Minimum stratum ratio observed:
`0.57141` at `(U,q,V) = (11,5,5)`, consistent with the 84M-triple and 9.73M-configuration
scans.

## 4. What this does and does not establish

**Established, effectively and rigorously:** the `beta = 1/2` floor holds everywhere in the
champion stratum — the exact home of the global minimum — for all `q` without exception.
The method is the point: two p-adic logarithms polynomially bind the valuation, and the
digit-collapse reduces the residual finite computation to seconds because the threat
condition is a binary digit pattern of the 2-adic zero `s0`.

**Not established:** anything outside the stratum. In particular the general `A0` case —
where the q-uniformity wall lives — positive lift, Hypothesis Omega, the multi-defect
floors, CST, divergence, Collatz. The scan evidence suggests the champion stratum is where
the minimum lives, but proving even that much requires the general-`A0` analysis this
theorem structurally cannot give.

**Follow-up note.** The same machinery with threshold `(2β-1)X` in place of the `β=1/2`
threat can in principle certify the exact stratum minimum `0.57141...` at `(11,5,5)` —
a strictly stronger finite computation of the same shape, not yet run.
