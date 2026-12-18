# Exceptional rational-Dyck layer analysis — first closed scope

## Exact arithmetic classification

Let \(\alpha=\log_2 3\). A strict upper-record pair \((k,d)\) is a positive upper approximation \(k/d>\alpha\) whose bit error
\[
\epsilon_d=k-d\alpha
\]
is smaller than every previous positive upper error. The strip argument already recorded in `CST_ATTACK.md` proves:

1. every strict upper-record pair is coprime;
2. no proper lattice point lies in the strip
   \[
   \alpha<\frac{t}{w}<\frac kd;
   \]
3. consequently coefficient positivity \(3^w>2^t\) coincides exactly with chord positivity \(wk>td\);
4. the coefficient-first-crossing count is exactly
   \[
   \frac1k\binom kd
   \]
   by the rational cycle lemma.

Because \(\alpha\) is irrational, its continued fraction produces infinitely many successively better upper approximations, so this exact rational-Dyck family is infinite. This proves the existence of an infinite exceptional arithmetic family, though it does not by itself prove exceptional Fourier behavior.

The reproducible table through weight \(210\) is `data/cst-exceptional-upper-record-layers.json`. Its first nontrivial rows are

\[
\begin{array}{c|c|c|c}
k&d&\epsilon_d\text{ (bits)}&(2^k-3^d)/2^k\ \hline
27&17&0.0556375&0.0378308\
46&29&0.0360875&0.0247037\
65&41&0.0165375&0.0113975\
149&94&0.0135249&0.00933096\
233&147&0.0105124&0.00726015\
317&200&0.00749986&0.00518502
\end{array}
\]

All tested rows are coprime and strip-empty. The count for \((149,94)\) is exactly

\[
F_{149}=\frac1{149}\binom{149}{94}
=1851651965537096155939804262166579952960,
\]

equal to the independently computed first-crossing population.

## Rational-Dyck height form

On a strict upper-record layer, coefficient-positive paths are exactly rational-Dyck paths. Define
\[
h_t=w_t(k-d)-z_td=wk-td,
\]
where \(w_t,z_t\) are the numbers of ones and zeroes in the first \(t\) bits. The endpoint has \(h_k=0\), and proper-prefix positivity is \(h_t>0\). Thus the irrational lattice-renewal constraint collapses exactly to a rational meander constraint with increments
\[
1:\ h\mapsto h+(k-d),\qquad
0:\ h\mapsto h-d.
\]
This is genuine extra structure. It does not, however, by itself imply inverse-residue clustering: inverse residues are modular images of correction terms, and multiplication by the fixed odd unit \(-3^{-d}\) can destroy naive integer-memory ordering modulo \(2^k\).

## Exact conditional critical bijection

Let \(d=\lfloor L/\alpha\rfloor\) and suppose \(3^d<2^L\). A critical parent \(P\) is a coefficient-positive length-\((L-1)\) word of weight \(d\). Then:

- \(P0\) is first-crossing at length \(L\);
- \(P1\) is the unpaired positive terminal-one completion;
- their inverse residues differ by the constant
  \[
  x_L(P1)-x_L(P0)\equiv -2^{L-1}3^{-(d+1)}\pmod{2^L}.
  \]

Therefore, at every frequency, the conditional odd-mode magnitude surviving final-bit pairing is exactly the corresponding conditional first-crossing Fourier magnitude. This is a finite exact theorem, not a heuristic. Exhaustive small-length validation is in `data/cst-conditional-critical-bijection.json` with zero failures.

## What the length-149 evidence does and does not show

Length 149 has the arithmetic ingredients for rigidity:

\[
3^{94}=706965049015104706497203195837614914543357369<2^{149},
\]
\[
2^{149}-3^{94}=6658797337875234031939788887132653648015943,
\]
so the relative defect is only \(0.009330962483814745\). Since \(\gcd(149,94)=1\), every first-crossing necklace is primitive and exactly one rotation is coefficient-positive.

The conditional growing-cylinder scan does show elevated mass-weighted odd-frequency statistics at length 149 relative to nearby lengths:

\[
\begin{array}{c|c|c|c}
L&\text{low1 max}&\text{low1 mass mean}&\text{density-odd mass mean}\ \hline
148&0.773&0.493&0.178\
149&1.812&0.746&0.438\
151&0.418&0.131&0.133
\end{array}
\]

However, this cannot yet be interpreted as dangerous clustering. Square-root-scaled coefficients of order \(0.5\)–\(1.8\) are compatible with ordinary random cancellation; neighboring lengths often show *stronger than random* cancellation. Elevated random-scale values are not evidence of nonzero limiting drift.

## Adversarial comparison across exact-record layers

A dedicated scan (`data/cst-positive-fourier-weight-state-dyck-compare.json`) compared exact-record lengths \(65,149,233\) with neighboring ordinary lengths. The results refute the simple hypothesis that rational-Dyck layers have persistent exceptional Fourier amplification:

1. The largest observed density-scale odd coefficient was
   \[
   3.925\sqrt{F}
   \]
   at ordinary length \(64\), not at exact-record length \(65\), in a cylinder of aggregate mass about \(0.22\).
2. Exact-record length \(233\) was not anomalous:
   \[
   \text{low1 mass mean}=0.041,\qquad
   \text{density-odd mass mean}=0.037,
   \]
   comparable to neighbors \(232\) and \(235\).
3. Exact-record length \(65\) showed moderate small-length effects but less than its neighbor \(64\).

Thus the supposed length-149 Fourier anomaly does **not** replicate at the next accessible exact-record layer. The rational-Dyck structure is exact and infinite, but no persistent Fourier obstruction associated with that family has been demonstrated.

## Current proved statements

1. Strict upper-record layers form an infinite exact rational-Dyck family.
2. On those layers, coefficient positivity is exactly rational-chord positivity.
3. Their first-crossing count is exactly \(\binom kd/k\).
4. Conditional critical terminal-one coefficients are exactly conditional first-crossing coefficients up to a constant unit-modulus phase.
5. Weight-state reduction and odd-mode pairing are exact finite theorems.

## Current unproved statements

1. No theorem yet bounds Fourier coefficients uniformly over rational-Dyck layers.
2. No theorem yet separates such layers from ordinary layers in the transfer operator.
3. No persistent exceptional Fourier amplification has been established.
4. No finite scan excludes rare resonant frequencies or exceptional cylinders.
5. The rational-Dyck rotation structure may still be useful in a proof, but a logical mechanism connecting it to inverse-residue mixing remains open.
