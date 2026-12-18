# Inverse-renewal bridge — exact logical audit

This document separates exact implications from merely related machinery. Its main conclusion is that the Fourier placement program and the inverse-renewal minimum-realizer program share the same arithmetic object—least positive realizers of coefficient-constrained parity words—but statistical Fourier cancellation alone cannot prove the required extremal realizer floors.

## 1. Finite affine algebra

Let \(W\) be a coefficient-first-crossing binary word of length \(k\) and weight \(d\). Write
\[
q_W=\sum_{i=1}^{d}3^{\,d-i}2^{\alpha_i},
\qquad
D_W=2^k-3^d>0,
\]
where \(\alpha_i\) is the zero-based position of the \(i\)-th one. If a positive integer \(x\) has initial input-parity word \(W\), then after \(k\) accelerated input-parity steps
\[
T^k(x)=\frac{3^dx+q_W}{2^k}.
\]
Consequently
\[
\boxed{
T^k(x)-x=\frac{q_W-D_Wx}{2^k}.
}
\]
Therefore
\[
T^k(x)<x
\quad\Longleftrightarrow\quad
x>\frac{q_W}{D_W}.
\]

The first \(k\) parity bits determine a unique congruence class modulo \(2^k\). Let
\[
r_W=\min\{x>0:x\text{ realizes }W\}
\]
be the least positive realizer. Every positive realizer is \(r_W+a2^k\) with integer \(a\ge0\). Since larger realizers only make the descent margin smaller, the exact classwise criterion is

\[
\boxed{
W\text{ has a non-descending realizer}
\iff
r_W\le\frac{q_W}{D_W}.
}
\]

Equivalently, every realizer of \(W\) descends at the first crossing exactly when

\[
\boxed{
r_W>\frac{q_W}{D_W}.
}
\]

Thus the first-crossing problem is not merely analogous to a minimum-realizer problem; it is exactly a minimum-realizer inequality.

Finite validation of the affine identity, margin identity, memory envelope, and concatenation inverse-lift algebra is in `data/cst-inverse-bridge-audit.json`, covering complete layers through weight \(13\) with zero failures.

## 2. Exact memory envelope and Diophantine roof

Because \(W\) is positive before its terminal crossing, at the position of the \(i\)-th one,
\[
3^i>2^{\alpha_i+1},
\qquad\text{hence}\qquad
\frac{2^{\alpha_i}}{3^i}<\frac12.
\]
Summing gives the exact memory envelope
\[
\boxed{
M_W=\frac{q_W}{3^d}<\frac d2.
}
\]

Write
\[
\epsilon=k-d\log_2 3>0.
\]
Then
\[
\frac{q_W}{D_W}
<
\frac d2\,\frac{3^d}{2^k-3^d}
=
\boxed{\frac{d}{2(2^\epsilon-1)}}.
\]

Any finite effective irrationality measure for \(\log_2 3\) gives a polynomial lower bound on \(\epsilon\) in terms of \(d\), and hence a polynomial bound
\[
\frac{q_W}{D_W}=O(d^A)
\]
for some effective exponent \(A\). This is the standard Baker/Rhin-type polynomial-roof input already used in the manuscript. The exact exponent is immaterial for the logical bridge.

Since \(2^k\) is exponential in \(d\), every sufficiently long non-descending realizer is automatically smaller than the modulus \(2^k\); it is therefore the least positive realizer of its class. This does not eliminate the minimum-realizer problem—it sharpens why the problem concerns the least positive representative rather than modular lifts.

## 3. Positive-path dichotomy

Let \(x\) be an ordinary positive integer and consider its infinite input-parity word. Exactly one of two possibilities occurs.

### Case A: a coefficient crossing occurs

At the first crossing time \(k\), the initial word \(W\) is coefficient-first-crossing. If every realizer of \(W\) descends, then the orbit of \(x\) has an iterate below \(x\). Thus the realizer-floor inequality
\[
r_W>\frac{q_W}{D_W}
\]
is exactly the arithmetic obstruction relevant to this case.

### Case B: no coefficient crossing ever occurs

Then every finite prefix is coefficient-positive. At every time \(t\), the affine formula is
\[
T^t(x)=\frac{3^{w_t}x+q_t}{2^t},
\qquad
\frac{3^{w_t}}{2^t}\ge1.
\]
The correction \(q_t\) is positive after the first odd bit. Therefore
\[
\boxed{
T^t(x)>x\quad\text{for every positive }t.
}
\]
The orbit cannot be periodic: a repeated state would close a positive integer cycle, while every coefficient along such a positive-word period is \(>1\) (equality \(3^w=2^t\) is impossible), so affine return would force a negative fixed point. Thus no finite state can repeat. Since there are only finitely many positive integers below any bound, the orbit therefore tends to infinity. Hence an ordinary positive integer realizing a coefficient-positive infinite parity word is automatically divergent.

This is a rigorous dichotomy, not a heuristic:

\[
\boxed{
\text{counterexample parity paths split into first-crossing paradoxical cases
and coefficient-positive infinite paths.}
}
\]

## 4. The 2-adic inverse-limit criterion

For every finite prefix \(W_L\) of length \(L\) and weight \(w_L\), the inverse congruence
\[
3^{w_L}x+q_L\equiv0\pmod{2^L}
\]
has a unique solution modulo \(2^L\). These solutions are compatible under reduction and therefore define a 2-adic inverse limit
\[
X(W)\in\mathbb Z_2.
\]

An ordinary positive integer realizes the infinite parity word \(W\) exactly when this inverse limit is that ordinary positive integer. Let \(r_L\) denote the least positive residue modulo \(2^L\). Then

\[
\boxed{
X(W)\in\mathbb Z_{>0}
\iff
(r_L)\text{ is eventually bounded}.
}
\]

Indeed, if \(X(W)=N\in\mathbb Z_{>0}\), then \(r_L=N\) for every sufficiently large \(L\). Conversely, if the least residues are bounded, nested compatibility forces one fixed positive integer to persist cofinally and then eventually, so the inverse limit is that integer.

Therefore the coefficient-positive infinite-path case is exactly a minimum-realizer growth problem:

\[
\boxed{
\text{To exclude positive-path divergence, prove }r_L\to\infty
\text{ along every coefficient-positive infinite inverse branch.}
}
\]

The explicit mechanical boundary word from `EXCEPTIONAL_CYLINDER_SURVIVAL.md` shows that coefficient-positive infinite binary paths exist abstractly. The remaining question is whether their 2-adic inverse limits can be ordinary positive integers. This is an arithmetic realizability problem, not a lattice-path existence problem.

Finite validation confirms the affine mechanism: realizers of mechanical-boundary prefixes of lengths \(5,10,20,40,80\) exactly reproduce those parity prefixes and have endpoints strictly larger than their seeds at every positive prefix time (`data/cst-positive-path-realizer.json`). This is finite confirmation of the algebra, not evidence about the infinite inverse limit.

## 5. What Fourier cancellation can and cannot do

The inverse residue appearing in the Fourier program is exactly the congruence-class representative whose least positive element is the realizer \(r_W\). Thus the shared object is exact:

\[
\boxed{
\text{inverse-residue placement}
=
\text{realizer-congruence placement}.
}
\]

The odd-mode pairing theorem further shows that the critical unpaired population is exactly the first-crossing population, up to a constant phase. Hence Fourier coefficients of critical completions are Fourier coefficients of first-crossing realizer classes.

However, Fourier cancellation is fundamentally bulk information. The minimum-realizer floor is an extremal lower-tail problem:

\[
r_W>\frac{q_W}{D_W}.
\]

Even strong cancellation or equidistribution in measure does not by itself exclude one exceptional small residue. Quantitative Fourier bounds can support discrepancy estimates, but a pointwise realizer floor requires either:

1. substantially stronger small-scale discrepancy control;
2. an independent additive-combinatorial repulsion argument;
3. inverse-renewal constraints on how small residues can extend; or
4. direct algebraic structure in the 2-adic inverse limit.

Thus Fourier and inverse renewal are compatible, but neither is a consequence of the other.

## 6. Compatibility of inverse-renewal chains

The positive-lift renewal grammar constructs longer coefficient-first-crossing words by prepending coefficient-positive uplift blocks. It is **not** a literal model of forward-time continuation after a coefficient crossing. Once a word has crossed, concatenating further bits does not produce a coefficient-positive first-crossing word in the sense required by the renewal grammar.

Accordingly:

- inverse-renewal chains constrain recursive constructions of longer first-crossing classes and small least realizers;
- they are relevant to the minimum-realizer floor;
- they should not be interpreted as actual chronological blocks of a divergent orbit without an additional theorem.

This distinction is essential. The exact shared object is the realizer congruence lattice, not the forward orbit decomposed into positive first-crossing blocks.

## 7. Conditional reduction theorem

The following is now a precise theorem schema.

Suppose:

1. for every coefficient-first-crossing word \(W\),
   \[
   r_W>rac{q_W}{D_W};
   \]
2. for every coefficient-positive infinite inverse branch, the least positive realizers satisfy
   \[
   r_L	o\infty.
   \]

Then no positive integer can have a nonterminating Collatz orbit. Indeed:

- if its parity word crosses coefficientially, hypothesis (1) gives an iterate below the seed;
- if it never crosses, hypothesis (2) shows that its inverse limit is not an ordinary positive integer, contradiction.

The first hypothesis alone would eliminate every counterexample whose parity word eventually crosses. The second is necessary because coefficient-positive infinite binary paths exist abstractly.

## 8. Exact status

Proved or exactly validated here:

1. affine descent-margin identity;
2. classwise minimum-realizer non-descent criterion;
3. memory envelope \(M_W<d/2\);
4. positive-path strict-increase mechanism;
5. 2-adic inverse-limit realizability criterion;
6. exact compatibility of inverse residues with realizer congruences;
7. finite validation artifacts with zero failures.

Unproved:

1. the first-crossing realizer floor \(r_W>q_W/D_W\);
2. growth \(r_L	o\infty\) along coefficient-positive inverse branches;
3. uniform Fourier mixing at density scale;
4. any pointwise small-scale discrepancy theorem strong enough to imply either floor;
5. a universal inverse-renewal asymptotic obstruction.

The logical connection is therefore exact, but the required extremal theorems remain open.

## Ultimately periodic parity words cannot be divergent

The inverse-limit formulation gives a clean unconditional exclusion theorem
for periodic low-complexity branches.

Let \(B\) be a finite nonempty parity block of length \(k\), weight \(d\), and
correction \(q\), and suppose an ordinary positive integer \(x\) generates the
purely periodic infinite parity word \(B^\infty\).  After one block, the
endpoint is

\[
x_1=\frac{3^d x+q}{2^k}.
\]

Because the remaining parity word is again \(B^\infty\), \(x_1\) is another
ordinary positive integer realizing the same infinite parity word.  But an
infinite parity word has at most one ordinary-integer realizer: two such
integers satisfy the same inverse congruence modulo \(2^L\) for every \(L\),
so their difference is divisible by every power of two and therefore vanishes.
Hence \(x_1=x\), giving the exact fixed-point equation

\[
(2^k-3^d)x=q.
\]

Now consider the two possible coefficient regimes.

1. **Supercritical period, \(3^d>2^k\).**  Then \(2^k-3^d<0\), while
   \(x>0\) and \(q>0\).  The fixed-point equation is impossible.  Thus no
   positive integer generates such a periodic parity word.

2. **Subcritical period, \(3^d<2^k\).**  The same equation says that the
   orbit returns exactly after the period.  Therefore it is periodic/bounded,
   not divergent.  The equality \(3^d=2^k\) is impossible for positive \(k\).

Consequently:

\[
\boxed{\text{No divergent positive Collatz trajectory has an ultimately
periodic parity word.}}
\]

Indeed, after the preperiod the tail would be a purely periodic parity word;
the argument above forces the tail either to be impossible (supercritical
case) or exactly periodic/bounded (subcritical case).

This theorem does not rule out nonperiodic or high-complexity paths, and it
does not prove the nonexistence of positive integer cycles.  Its importance is
that it validates the inverse-limit method on an infinite class of branches:
for supercritical periodic words the unique 2-adic realizer is negative or
nonintegral, never a positive integer.

Computational audit:

```text
data/cst-periodic-inverse-limit.json
```

covers all nonempty binary blocks of length at most \(6\), repeated eight
times.  For every row, the finite inverse residue satisfies the fixed-point
congruence exactly at the audited precision, with zero failures.  For example,
the repeated supercritical block `110` has

\[
k=3,\quad d=2,\quad q=5,\quad 2^k-3^d=-1,
\]

so its inverse limit is \(-5\); its finite inverse residues visibly converge to
the 2-adic expansion of \(-5\).

This result also explains why periodic positive continuations constructed from
`110` blocks are not counterexamples to the inverse-limit criterion.  They are
coefficient-positive as lattice paths, but their 2-adic realizer is negative.
The mechanical boundary survivor is much harder precisely because it is
aperiodic and has no fixed finite return equation.

### Stronger positive-path corollary

If an ultimately periodic parity word is coefficient-positive forever, its
periodic return block must be supercritical.  Otherwise, if the period map has
ratio \(3^d/2^k<1\), the total coefficient at positions inside increasingly
many repeated periods tends geometrically to zero, contradicting coefficient
positivity; equality is impossible.  But every supercritical purely periodic
tail is impossible for a positive integer by the negative fixed-point argument
above.  Therefore:

\[
\boxed{\text{No positive integer realizes any coefficient-positive ultimately
periodic infinite parity word.}}
\]

This is stronger than merely excluding divergence on such words.  It validates
the inverse-limit criterion on the entire periodic/ultimately periodic part of
the positive-cylinder tree.  The remaining adversarial branches are therefore
necessarily aperiodic.

## Zero lift digits and finite minimum-realizer windows

The inverse-lift digits give an exact finitewindow interpretation of the
positive-integrality problem.  Let \(x_L\) be the least nonnegative inverse
residue of a coefficient-positive prefix of length \(L\), and write the
compatible expansion as

\[
x_{L+1}=x_L+c_L2^L,\qquad c_L\in\{0,1\}.
\]

The residue-tree law is exact:

\[
c_L=b_L\oplus(v_L\bmod2),
\]

where \(b_L\) is the appended parity bit and \(v_L\) is the affine endpoint of
the length-\(L\) realizer.  Consequently:

1. the inverse limit is an ordinary positive integer exactly when \(c_L=0\)
   eventually;
2. a zero run \(c_T=\cdots=c_{T+m-1}=0\) means that the same ordinary integer
   \(x_T<2^T\) realizes the coefficient-positive prefix through length \(T+m\);
3. thus long zero runs are exactly finite small-minimum-realizer windows;
4. eventual vanishing is equivalent to stabilization, not merely to slow or
   irregular growth of \(x_L\).

In particular, even a proof that \(x_L\) is unbounded along every
coefficient-positive infinite branch would exclude an ordinary positive
inverse limit.  An exponential realizer floor is stronger than necessary, but
it is the natural quantitative route.

For the mechanical boundary branch through length \(512\), the exact audit

```text
data/cst-boundary-lift-digits.json
```

shows:

- zero failures of the XOR lift law;
- lift-digit density \(0.5362035\);
- longest observed zero run only \(13\);
- low 32 bits `0xc9be5bfb`;
- no visible low-complexity structure in the observed digits.

These are finite observations, not a theorem.  They nevertheless eliminate the
possibility that the boundary inverse limit is trivially periodic or visibly
terminating at this precision.
