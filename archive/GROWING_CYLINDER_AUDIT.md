# Growing-cylinder mathematical audit — first closed scope

## Proved finite theorem: weight-state reduction

**Definition.** For a binary word \(W=b_1\cdots b_L\), let \(w_t=\sum_{j\le t}b_j\). It is coefficient-positive when \(3^{w_t}\ge2^t\) for every \(1\le t\le L\). Its inverse residue is
\[
x_L(W)\equiv-\sum_{j:b_j=1}2^{j-1}3^{-w_j}\pmod{2^L}.
\]
For a positive prefix \(p\) of length \(r\) and weight \(w\), define
\[
S_L^{(p)}(a)=\sum_{\substack{U\in\{0,1\}^{L-r}\pU\text{ positive}}}
e^{2\pi i a x_L(pU)/2^L}.
\]

**Theorem.** If \(p,q\) are positive prefixes of the same length \(r\) and same weight \(w\), then for every integer frequency \(a\),
\[
S_L^{(q)}(a)=\lambda(p,q,a,L)\,S_L^{(p)}(a),
\qquad |\lambda|=1.
\]
Explicitly, if
\[
X_L(p)\equiv-\sum_{\substack{j\le r\ p_j=1}}2^{j-1}3^{-w_j}\pmod{2^L}
\]
is the fixed prefix contribution at modulus \(2^L\), then
\(\lambda=e^{2\pi i a(X_L(q)-X_L(p))/2^L}\).

**Proof.** Positivity of every suffix position depends only on current total weight, hence only on \((r,w)\), not on the arrangement of ones in the prefix. The inverse-residue contribution of a suffix one at position \(j\) is \(-2^{j-1}3^{-w_j}\); its odd index \(w_j\) also depends only on the initial weight and suffix bits. Therefore the suffix sum is identical for \(p\) and \(q\). The prefix itself contributes a constant modular additive term, whose exponential is the unit-modulus factor \(\lambda\). \(\square\)

**Exact range.** The theorem is finite and exact for every \(L\ge r\), every admissible positive prefix state \((r,w)\), and every integer \(a\). No positivity, density, renewal, or frequency-size assumption is needed. If a putative state \((r,w)\) has no positive prefix arrangement it is vacuous; computational scans restrict to nonzero arrangement counts.

**Consequence.** Conditional Fourier magnitudes depend only on \((L,r,w,a)\). This is a proved theorem, not numerical evidence.

## Proved finite theorem: conditional odd-mode pairing

Fix \(L,r,w\). Pair length-\(L\) completions differing only in the final bit. They have identical inverse residues modulo \(2^{L-1}\) and their length-\(L\) inverse residues differ by \(2^{L-1}\); hence their contributions cancel at every odd frequency. A completion is unpaired exactly when the zero extension at length \(L\) is invalid but the one extension is valid. If
\[
m(L)=\min\{u:3^u\ge2^L\},
\]
this occurs exactly for positive length-\((L-1)\) completions of weight \(m(L)-1\). Thus the conditional critical population is
\[
F_L(r,w)=\#\{\text{positive completions of state }(r,w)\text{ through length }L-1
\text{ of total weight }m(L)-1\}.
\]
This formula was independently brute-force validated at small lengths. It is exact, but the use of \(\sqrt{F_L(r,w)}\) as a random-cancellation benchmark is a heuristic normalization, not itself a theorem.

The strong complex-coefficient form of the weight-state theorem has now been validated by exact sparse cyclotomic integer arithmetic in `data/cst-weight-state-exact-cyclotomic-v2.json`: 132 same-state prefix-pair rows, 6,468 individual frequency comparisons, zero failures. Every frequency modulo \(2^L\) is checked through length 8; lengths 9 and 10 use the recorded sample frequencies. Canonicalization modulo \(zeta^{2^{L-1}}+1\) avoids floating-point equality and cyclotomic-basis ambiguity.

## Normalization audit

- **Frequency zero:** \(S_L^{(p)}(0)=C_L(r,w)\), the exact conditional completion count.
- **Odd \(a\):** paired bulk cancels exactly; unconditional control would require bounding a sum over at most \(F_L(r,w)\) critical completions.
- **Even \(a\):** final-bit cancellation does not apply; the trivial population scale is \(C_L(r,w)\), and \(\sqrt{C_L(r,w)}\) is only a randomness benchmark.
- No scan result proves uniform mixing.

## Density-frequency audit

In the scan, `density_odd` was chosen as \(2^{\lfloor\log_2 C_L(r,w)\rfloor}+1\), with a valuation-one analogue. This makes the Fourier wavelength comparable to the conditional mean spacing up to constant factors, but it is not a canonical frequency and is not the only mathematically dangerous one. Uniform theorems must quantify over all frequencies or a proved sufficient covering family.

## Transfer-operator audit

The computation is an exact nonstationary lattice-path transfer product on weight states. A one-bit insertion at position \(j\) with new weight \(u\) multiplies by
\[
\exp\!\left(-2\pi i\,a\,2^{j-1}3^{-u}/2^L\right),
\]
while zero insertion multiplies by \(1\), subject to \(3^u\ge2^j\). This is a valid exact DP construction. No spectral gap, joint-spectral-radius bound, contraction, Lyapunov exponent, or operator-norm inequality has yet been proved.

## Mass-weighting audit

Aggregate mass of a weight state was computed as
\[
\frac{N_r(w)C_L(r,w)}{A_L},
\]
where \(N_r(w)\) is the number of positive length-\(r\) prefixes of weight \(w\). This is the correct finite-\(L\) cylinder mass. However, low-mass cylinders remain mathematically admissible. No mass-zero or small-mass exclusion can establish the Collatz conjecture unless independently proved unavoidable for a divergent trajectory.

## Current computational evidence — not theorem

The first growing-cylinder scan through \(L=300\) found no density-frequency explosion. Odd modes showed order-one fluctuations relative to the critical square-root benchmark; valuation-one modes were smaller. Length \(149\) was exceptional. These are finite numerical observations only.

## Explicitly unproved statements

1. Convergence of the finite-\(L\) completion measures to a limiting Gibbs/renewal measure.
2. Any uniform mixing, spectral-gap, discrepancy, or exponential-sum bound.
3. Any bound uniform in frequency \(a\), length \(L\), prefix weight \(w\), or renewal depth.
4. Any theorem excluding exceptional cylinders, rare cylinders, or measure-zero inverse paths.
5. Any connection strong enough to rule out an infinite divergent Collatz trajectory.
6. The cause and asymptotic role of exceptional rational-Dyck layers such as \(L=149\).
7. Compatibility or mutual reinforcement of the Fourier and inverse-renewal obstruction frameworks.

## Immediate proof-oriented next steps

1. Exhaustively compare full complex coefficients for all same-state prefix pairs at small lengths, using exact cyclotomic or modular arithmetic where feasible.
2. Classify exact rational-Dyck lengths and compute their conditional Fourier behavior as a separate family.
3. Attempt to construct infinite nested admissible cylinder paths adversarially, without any mass restriction.
4. Derive the exact tilted-meander/ladder-renewal operator and determine whether known nonarithmetic random-walk renewal theorems supply convergence or mixing.
5. Formalize the finite weight-state and pairing theorems in Lean.


## Conditional critical/first-crossing bijection

At a nonzero critical length, write \(d=\lfloor L/\log_2 3floor\). Every positive length-\((L-1)\) parent \(P\) of weight \(d\) gives a first-crossing word \(P0\) and an unpaired positive terminal-one word \(P1\). Their inverse residues differ by the constant final-one term
\[
x_L(P1)-x_L(P0)\equiv -2^{L-1}3^{-(d+1)}\pmod{2^L}.
\]
Consequently conditional odd-mode magnitudes are exactly conditional first-crossing Fourier magnitudes. This finite theorem is validated exhaustively at small lengths in `data/cst-conditional-critical-bijection.json`.

## Exceptional-layer audit update

Strict upper-record layers form an infinite exact rational-Dyck family; see `EXCEPTIONAL_LAYER_ANALYSIS.md`. Length 149 is genuinely such a layer, but adversarial comparison does not support a persistent Fourier-amplification family: ordinary length 64 produced the largest observed density-scale coefficient \(3.925\sqrt F\), while exact-record length 233 was not anomalous. Thus length 149 remains structurally special but no exceptional Fourier mechanism is proved.

## Audit correction: naive cylinder-uniform odd mixing is false

The exact rigid critical family documented in `TRANSFER_OPERATOR_ANALYSIS.md`
and certified in `data/cst-critical-rigidity.json` shows that deep admissible
cylinders can have critical population exactly one.  Explicitly, for
\(2^K<3^r<2^{K+1}\) and \(L=K+1\), the all-one prefix of length \(r\) has

\[
F_L(r,r)=1,
\]

with linearly growing renewal depth.  Its conditional odd Fourier coefficient
is a single unit-modulus phase for every odd frequency.  Therefore the
strongest unrestricted cylinder-uniform square-root mixing statement is not
merely unproved; it is false.  Future transfer-operator claims must explicitly
exclude or separately control these rigid critical states.

## Strengthened rigidity correction

The rigidity family is universal.  For every positive state \((r,w)\), if
\(2^s<3^w<2^{s+1}\) and \(L=s+1\), then \(F_L(r,w)=1\).  The unique critical
completion appends zeros through the parent length and then a terminal one.
This is certified in `data/cst-critical-saturation.json`.

Consequently every positive state has infinitely relevant critical-saturation
structure, and unrestricted decay-to-zero odd mixing is impossible.  This is a
precise theorem about normalization and uniformity, not evidence of large
Fourier coefficients.

### Normalization caveat for saturation rigidity

The \(F=1\) rigidity theorem affects the critical square-root benchmark, not
population-normalized discrepancy.  Since completion populations are at least
\(2^{\lfloor (L-r)/3\rfloor}\), a unit saturation coefficient is exponentially
small relative to \(C\).  Therefore the theorem does not invalidate
population-normalized mixing; it only rules out unrestricted decay of the
critical-normalized statistic.
