# Focused attack on the coefficient stopping time problem

**Status.** This is a research artifact, not a proof of Collatz and not a proof of the coefficient stopping time conjecture. It sharpens the problem into an exact finite-dimensional sign problem and verifies that sign condition through coefficient-stopping layer \(23\). The full conjecture remains open.

**Literature update, December 2026.** Work published or posted in late 2026 is substantially ahead of the finite-layer enumeration in this workspace. In particular, De Jesús reports a proof that every counterexample must be the least eligible seed of its parity class and must have at least \(82\) maximal odd runs; Hikawa reports finite candidate-set reductions, exact verification through weight \(10{,}000\), and layerwise stopping-time equality through coefficient stopping time \(633{,}986\) after combination with Rozier–Terracol's finite initial-value verification; and Alpöge's stop-at-the-drop manuscript gives a Lean-formalized finite-check reduction. Those results are mostly unrefereed preprints or computer-assisted research artifacts, but their methods are now the correct baseline. The present workspace should therefore not be read as state-of-the-art verification. Its role is to isolate and test the remaining arithmetic obstruction: the dependence between a word's correction term and the least realizer of its congruence class. In Rozier–Terracol/Niu terminology, a non-descender at a coefficient crossing is precisely a paradoxical sequence; cyclic rotation therefore propagates one hypothetical paradoxical object through an entire necklace of modular realizers.

## 1. Why this branch matters

Let

\[
T(x)=
\begin{cases}
x/2,&x\text{ even},\\
(3x+1)/2,&x\text{ odd}.
\end{cases}
\]

The ordinary stopping time is

\[
\chi(x)=\min\{k\ge1:T^k(x)<x\},
\]

and the coefficient stopping time is

\[
\tau(x)=\min\{k\ge1:3^{m_k(x)}<2^k\},
\]

where \(m_k(x)\) is the number of odd entries in the first \(k\) parity bits. Always \(\tau(x)\le\chi(x)\). Terras and Garner conjectured equality for every \(x\ge2\).

This conjecture does **not** solve Collatz by itself: a divergent orbit could have both quantities infinite. But proving it would eliminate nontrivial cycles and would reduce the remaining problem entirely to the existence of a finite coefficient stopping time for every orbit.

## 2. Exact coefficient-stopping classes

For \(n\ge1\), define

\[
\kappa(n)=\lfloor n\log_2 3\rfloor,\qquad
\sigma_n=\kappa(n+1)+1.
\]

The nontrivial coefficient-stopping layers are indexed by admissible odd-position vectors

\[
\mathcal A_n=
\left\{
(\alpha_1,\dots,\alpha_{n+1}):
0=\alpha_1<\cdots<\alpha_{n+1},\quad
\alpha_{i+1}\le\kappa(i)\ (1\le i\le n)
\right\}.
\]

Such a vector determines a parity word of length \(\sigma_n\), hence a unique residue class modulo \(2^{\sigma_n}\). Define

\[
S(\boldsymbol\alpha)=
\sum_{i=1}^{n+1}3^{\,n+1-i}2^{\alpha_i}.
\]

For every \(x\) in the class,

\[
T^{\sigma_n}(x)=
\frac{3^{n+1}x+S(\boldsymbol\alpha)}{2^{\sigma_n}}.
\]

The canonical representative \(1\le x_0<2^{\sigma_n}\) is determined by

\[
x_0\equiv-(\overline{3^{\,n+1}})S(\boldsymbol\alpha)
\pmod{2^{\sigma_n}},
\]

where the bar denotes inversion modulo \(2^{\sigma_n}\). Writing \(y_0=T^{\sigma_n}(x_0)\), the exact Diophantine equation is

\[
2^{\sigma_n}y_0=3^{n+1}x_0+S(\boldsymbol\alpha).
\tag{1}
\]

## 3. Canonical descent property: an exact reformulation

Define the **Canonical Descent Property**:

\[
\boxed{\text{For every }n\ge1\text{ and every }\boldsymbol\alpha\in\mathcal A_n,
\quad y_0<x_0.}
\tag{CDP}
\]

### Theorem

The coefficient stopping time conjecture is equivalent to CDP.

### Proof

Even integers have \(\tau(x)=\chi(x)=1\). Integers \(x\equiv1\pmod4\), apart from the irrelevant already-convergent value \(1\), have \(\tau(x)=\chi(x)=2\).

Every remaining integer \(x>1\) with finite coefficient stopping time belongs to exactly one nontrivial class. Write it as

\[
x=x_0+q2^{\sigma_n},\qquad q\ge0,
\]

where \(x_0\) is canonical, and put

\[
D_n=2^{\sigma_n}-3^{n+1}>0.
\]

The affine formula gives

\[
T^{\sigma_n}(x)-x=(y_0-x_0)-qD_n.
\tag{2}
\]

If CDP holds, then \(y_0-x_0<0\), so the right side of (2) is negative for every \(q\ge0\). Thus ordinary descent occurs at the coefficient stopping time. No earlier ordinary descent is possible because \(\tau\le\chi\). Hence \(\chi(x)=\tau(x)\).

Conversely, if CDP fails for some canonical \(x_0\), then there is no descent at \(q=0\) in (2). There was no earlier coefficient contraction by construction, hence no earlier ordinary descent. Therefore \(\chi(x_0)\ne\tau(x_0)\), so the coefficient stopping time conjecture fails. ∎

This is a useful reformulation because it removes all higher members of every arithmetic progression. Only the finitely many canonical representatives in each layer remain — although there are still infinitely many layers.

## 4. Computational verification through layer 23

Two independent implementations were used:

- `cst.py`: transparent exact Python implementation;
- `cst_fast.cpp`: optimized 64-bit C++ implementation.

The implementations agree exactly on counts, ascent/fixed/descent totals, and normalized margins for layers \(1\le n\le12\) (`data/cst-cross-validation.json`). The layer counts also match OEIS A100982.

For every layer \(1\le n\le23\), every canonical solution satisfied \(y_0<x_0\). There were no fixed or ascending canonical solutions.

| \(n\) | \(\sigma_n\) | classes in layer | canonical ascents |
|---:|---:|---:|---:|
| 18 | 31 | 1,900,470 | 0 |
| 19 | 32 | 5,936,673 | 0 |
| 20 | 34 | 13,472,296 | 0 |
| 21 | 35 | 39,993,895 | 0 |
| 22 | 37 | 87,986,917 | 0 |
| 23 | 39 | 257,978,502 | 0 |

Across all layers \(1\le n\le23\), the total number of verified canonical classes is

\[
408{,}434{,}810.
\]

Including even integers and the \(1\bmod4\) family, these layers form a union of exact natural density

\[
\frac{273{,}072{,}139{,}013}{274{,}877{,}906{,}944}
\approx0.9934306545364961.
\]

Therefore:

> **Computer-generated theorem.** On an explicit union of congruence classes of natural density at least \(0.9934306545\), the ordinary stopping time equals the coefficient stopping time.

This is stronger than checking finitely many initial integers because the theorem applies to entire infinite arithmetic progressions. It is still only a finite-layer theorem. It also does not imply convergence to \(1\): after the first descent, the smaller landing value may belong to an unverified higher layer.

## 5. Why the sign problem is hard

The identity

\[
(2^{\sigma_n}-3^{n+1})x_0-S(\boldsymbol\alpha)
=2^{\sigma_n}(x_0-y_0)
\tag{3}
\]

follows directly from (1). Thus CDP is exactly the positivity of the left side of (3). Both sides are integers, so failure requires only a sign change — but that sign is controlled by the interaction of three exponentially growing objects:

\[
2^{\sigma_n},\qquad 3^{n+1},\qquad S(\boldsymbol\alpha).
\]

The hardest layers occur when \(3^{n+1}/2^{\sigma_n}\) is close to \(1\), equivalently when \(n+1\) gives a good approximation to \(\log2/\log3\). This is a Diophantine approximation obstruction. Baker-type bounds can control it, but the resulting estimates have not historically been strong enough to finish the induction.

## 6. A compressed valuation-continued-fraction form

The odd positions can be replaced by gaps. Let \(A=n+1\), define internal gaps

\[
g_i=\alpha_{i+1}-\alpha_i\qquad(1\le i<A),
\]

and let \(x_1=x_0\). Between consecutive odd iterates,

\[
x_{i+1}=\frac{3x_i+1}{2^{g_i}},
\tag{4}
\]

where every internal \(x_{i+1}\) is odd. If \(g_A=\sigma_n-\alpha_A\), then

\[
y_0=\frac{3x_A+1}{2^{g_A}}.
\tag{5}
\]

Internally, the equality of gap and valuation means

\[
v_2(3x_i+1)=g_i.
\tag{6}
\]

Thus the coefficient-stopping classes are encoded by exact 2-adic valuation constraints in a continued-fraction-like recurrence. This is perhaps the most promising representation uncovered so far: it turns parity words into a finite noncommuting arithmetic dynamical system whose sign stability can be studied recursively.

## 7. Exact tree transitions and complementary arithmetic coordinates

The following recurrence is now implemented and tested in `cst_recurrence.py`. Let a parent in layer \(n\) have

\[
M=2^{\sigma_n},\qquad P=3^{n+1},\qquad Px+S=My,
\]

and let a child be formed by appending the admissible odd position \(j\). Put

\[
d=\sigma_{n+1}-\sigma_n\in\{1,2\},\qquad M'=2^dM,\qquad P'=3P,
\qquad S'=3S+2^j.
\]

Let \(c\in[0,M)\) be the unique solution of

\[
3Pc+2^j\equiv0\pmod M,
\qquad
H=\frac{3Pc+2^j}{M}\in\mathbb Z.
\]

There is a unique \(q\in\{0,\dots,2^d-1\}\) such that

\[
H+3Pq+3y\equiv0\pmod{2^d}.
\]

Write \(z=x+c+qM\), and let \(r=1\) when \(z\ge M'\) and \(r=0\) otherwise. Then the canonical child pair is exactly

\[
\boxed{x'=z-rM',\qquad
y'=\frac{H+3Pq+3y}{2^d}-r3P.}
\tag{7}
\]

Indeed, substituting \(S=My-Px\) gives

\[
3P(x'-x)+3My+2^j=P'x'+S',
\]

and the two displayed division/carry operations are the unique reduction of \(z\) into the canonical interval. The carry \(r\) is only \(0\) or \(1\) because \(x,c<M\) and \(q<2^d\). The test suite compares this recurrence against independent modular inversion for every child through layer \(7\).

This recurrence exposes the proof obstacle in miniature. The bit \(q\) is a pure divisibility object, determined modulo \(2^d\), while the carry \(r\) is a pure size object, determined by whether \(z\) crosses the real threshold \(M'\). A tree induction must control their interaction; controlling either one alone is insufficient.

### 7.1 Positional-deficit form of the correction term

Write the weight as \(d=n+1\) and let \(\alpha=\log_2 3\). For the zero-based odd positions \(\alpha_i\), define positional deficits

\[
s_i=\kappa(i-1)-\alpha_i\ge0.
\]

Since

\[
\frac{2^{\kappa(m)}}{3^m}=2^{-\{m\alpha\}},
\]

the normalized correction term \(M_w=S/3^d\) has the exact real expansion

\[
\boxed{
M_w=\frac{S}{3^d}
=\frac13\sum_{i=1}^{d}2^{-s_i-\{(i-1)\alpha\}}.
}
\tag{8}
\]

This is the complementarity equation needed in the current literature: small positional deficits make the correction term large but impose strong congruence structure on the least realizer, while large deficits weaken both. The tests verify (8) numerically against exact rational arithmetic on all low-layer classes.

The deficits have a ballot-like one-step structure. If \(g_i=\alpha_{i+1}-\alpha_i\), then

\[
s_{i+1}-s_i=\bigl(\kappa(i)-\kappa(i-1)\bigr)-g_i.
\tag{8a}
\]

The parenthesis is always \(1\) or \(2\), so a deficit can increase by at most one at a time; larger odd-position gaps make deficits decrease. This is implemented as `deficit_increments` and tested through layer \(7\).

The low-layer census also shows the desired complementarity empirically. In every inspected layer through \(15\), the maximum normalized correction \(M_w\) occurs at the zero-defect/Sturmian extreme positions \(\alpha_i=\kappa(i-1)\), but the associated canonical realizers are enormous rather than small. Conversely, the largest observed ratios \((q_w/\Delta)/x\) occur at small realizers with moderate, not maximal, correction terms. This is not yet a theorem, but it is precisely the correlation a proof must explain.

### 7.2 Exact reciprocal-product form

At an odd input \(z\),

\[
T(z)=\frac{3z+1}{2}=\frac{3z}{2}\left(1+\frac1{3z}\right).
\]

Hence, if \(\rho=3^d/2^{\sigma_n}\) and \(Q\) denotes the product of \(1+1/(3z)\) over the odd inputs before the coefficient crossing, then

\[
T^{\sigma_n}(x)=\rho xQ.
\]

Comparison with \(T^{\sigma_n}(x)=\rho(x+M_w)\) gives the exact identity

\[
\boxed{M_w=x(Q-1).}
\tag{9}
\]

This is not an approximation. It explains why reciprocal sums of odd inputs control the correction term, and it is checked exactly with rational arithmetic in `tests/test_cst_recurrence.py`.

### 7.3 A sharp nonmonotonicity warning

The naive tree invariant “descent margin cannot decrease too fast” is false. At layer \(11\), the parent positions

\[
(0,1,3,4,6,7,9,11,12,14,15,16)
\]

have \((x,y)=(482299,244441)\), hence margin \(\delta=x-y=237858\). Appending position \(17\) gives the child

\[
(x',y')=(89083,67726),\qquad \delta'=21357,
\]

so

\[
\frac{\delta'}\delta=0.08978886562570945\ldots
\]

Thus a successful invariant cannot simply propagate the scalar margin \(x-y\). It must carry additional congruence/run information.

## 8. The precise next proof target

The rooted tree of admissible positions is generated by appending a new final odd position. Consequently, a proof of CDP could in principle be an induction over that tree. What is missing is a sufficiently strong invariant.

The exact target is:

> **Open invariant problem.** Find a recurrence or inequality for the canonical pair \((x_0,y_0)\) under the rooted-tree child operations which proves that the sign of \(x_0-y_0\) is preserved, or which bounds the exceptional branches strongly enough to finish by finite computation.

Useful subtargets:

1. **Done locally:** derive exact recurrences for \(y_0\) corresponding to the modular recurrences for \(x_0\). See equation (7).
2. Couple the run-length valuation recurrence with the realizer congruence. This is also identified in De Jesús's research ledger as the unexploited source of arithmetic information.
3. Analyze the positional-deficit series (8) together with, not separately from, the congruence \(x\equiv-3^{-(n+1)}S\pmod{2^{\sigma_n}}\).
4. Determine whether the smallest canonical \(x_0\) in each layer is always the worst case for the normalized margin \((x_0-y_0)/D_n\); this held in the inspected low layers but is not yet proved.
5. Analyze the gap sequences \((g_i)\) rather than raw parity words. Extremal examples have highly structured gaps concentrated in \(\{1,2,3,4\}\).
6. Extend verification beyond layer 23 only after extracting more structure; brute force alone will not finish the proof.
7. **Descent-floor form (see `RESIDUE_REPULSION.md`).** CDP is exactly `y=(x+M)/ρ_k < x`, i.e. `x(ρ_k−1) > M`; the margin `x·D/S = x(ρ_k−1)/M` is tightest at *convergent* layers (`ρ_k→1`, good `log₂3` approximations), bottoming near `≈3.8` at `d=17`. The proof must couple memory `M` to realizer `x` precisely at those layers. Equivalent modular forms (`u·3^d ≥ S`, `ρ > S/D`) are characterizations, not independent certificates.

### 8.1 A sharper formulation after the 2026 literature

The open sign problem can now be stated as a complementarity problem. Let \(w\) be a first-crossing word of weight \(d\), length \(k\), correction \(q_w\), coefficient gap \(\Delta=2^k-3^d\), and least positive realizer \(r_w\). Descent is equivalent to

\[
\boxed{\Delta r_w>q_w.}
\tag{10}
\]

The quantities are not independent:

\[
3^d r_w+q_w\equiv0\pmod{2^k}.
\]

Equivalently, \(r_w\) is the least positive modular reading of the rational cycle point \(q_w/\Delta\), while ordinary descent asks about its real size. A successful proof must therefore compare a 2-adic/modular reading with a real reading of the same rational object. This is exactly the divisibility-versus-size pattern emphasized in the introduction, but now with a precise missing lemma:

> **Missing complementarity lemma.** Prove that positional defects which make the normalized correction \(q_w/3^d\) large enough to threaten descent also force the least realizer \(r_w\) to be correspondingly large through the valuation/run congruences.

This is the correct local target. A scalar tree invariant may still be impossible; the explicit nonmonotonic example in §7.3 shows that the invariant must remember congruence or run state.

### 8.2 The one-defect complementarity testbed

De Jesús's realizer-floor work isolates the simplest unsolved version of the same problem: accelerated-Syracuse valuation words

\[
w=1^Uq1^V,\qquad U,V\ge1,\ q\ge2.
\]

The exact congruence can be written in a form especially useful here. Put \(N=q+V\) and write a putative realizer as

\[
m+1=2^{U+1}A,\qquad A\ \text{odd}.
\]

Then realization of the finite word forces

\[
\boxed{
3^{U+1}A\equiv1-2^{q-1}\pmod{2^N}
}
\tag{11}
\]

and conversely the least positive residue \(A\) gives the least realizer

\[
\boxed{m(w)=2^{U+1}A-1.}
\tag{12}
\]

This formula is implemented independently in `cst_one_defect.py` and checked by brute force on small grids. It reproduces the documented low champions

\[
m(1^{11}5\,1^5)=4095,
\qquad
m(1^5 4\,1)=63.
\]

The decisive point is the positive exponential sum

\[
L=3^{U+1}A+2^{q-1}-1.
\]

By (11), \(2^{q+V}\mid L\), and since \(L>0\),

\[
\boxed{q+V\le v_2(L).}
\tag{13}
\]

Thus a small least realizer can occur only when the exponential sum \(3^{U+1}A+2^{q-1}-1\) has an anomalously large dyadic valuation. This is exactly the divisibility-half of the divisibility-versus-size problem. The size half is immediate:

\[
m+1=2^{U+1}A.
\]

Consequently the uniform one-defect floor reduces to a concrete exponential-congruence question:

> **One-defect valuation problem.** Prove a uniform lower bound, with exponent \(>1/2\), on \(U+1+\log_2 A\) relative to \(U+v_2(L)\) for the least positive solution \(A\) of (11). Equivalently, show that the dyadic valuation of \(L\) cannot remain large enough to cancel the forced size \(2^{U+1}A\), apart from controlled exceptional families.

This is much narrower than CST, but it is a faithful microcosm of the missing complementarity lemma. The exceptional champions have exactly this flavor. For example \((U,q,V,A)=(11,5,5,1)\) gives

\[
L=3^{12}+2^4-1=531456=519\cdot2^{10},
\qquad v_2(L)=10,
\]

so \(q+V=10\) saturates the valuation bound. Similarly \((5,4,1,1)\) gives \(L=736=23\cdot2^5\), again saturating it. These sporadic exponential near-collisions are the precise enemies.

### 8.3 Bezout normal form and the zero-lift saturation phenomenon

The one-defect congruence has a more structural form. The intermediate odd value \(y\) after the defect satisfies

\[
\boxed{3^{U+1}A-2^{q-1}y=1.}
\tag{14}
\]

Thus \((A,y)\) is a positive Bezout pair. Impose the trailing run through

\[
y\equiv-1\pmod{2^{V+1}}.
\tag{15}
\]

Let \((A_0,y_0)\) be the minimal positive Bezout pair, and write

\[
r=v_2(y_0+1).
\tag{16}
\]

The general solution is

\[
A=A_0+t2^{q-1},\qquad y=y_0+t3^{U+1},
\tag{17}
\]

with a unique lift \(t\bmod 2^{V+1}\). If \(V+1\le r\), then \(t=0\). If \(V+1>r\), then \(t\) is nonzero and necessarily divisible by \(2^r\). This gives the exact transition theorem now tested in `cst_one_defect.py`.

Every low champion found so far is a **saturated zero-lift case**:

\[
t=0,\qquad V+1=r.
\tag{18}
\]

For example:

\[
\begin{array}{c|c|c|c|c}
(U,q,V)&A_0&y_0&r&\text{Bezout near-collision}\\hline
(11,5,5)&1&33215&6&3^{12}-2^4\cdot33215=1\
(5,4,1)&1&91&2&3^6-2^3\cdot91=1\
(3,8,4)&49&31&5&3^4\cdot49-2^7\cdot31=1\
(4,12,2)&59&7&3&3^5\cdot59-2^{11}\cdot7=1
\end{array}
\tag{19}
\]

A targeted scan inverted the search: rather than scanning \(V\), it scanned small odd \(A\), \(U\le240\), \(q\le36\), and computed

\[
N=v_2(3^{U+1}A+2^{q-1}-1)
\tag{20}
\]

directly. In \(84{,}000{,}000\) evaluated triples, with \(1{,}199{,}988\) admissible valuation events, no ratio below the champion \(0.5714117969\) was found. Every event below \(0.65\) was one of the sporadic zero-lift families above. This is evidence, not proof; see `scan_one_defect.py` and `data/one-defect-scan-A20000.json`.

The proof problem is now extremely concrete:

> **Zero-lift coincidence problem.** Classify or bound the sporadic large values of
> \[
> v_2\!\left(\frac{3^{U+1}A_0+2^{q-1}-1}{2^{q-1}}\right)
> =v_2(y_0+1),
> \]
> where \((A_0,y_0)\) is the minimal positive Bezout pair of (14).

> **Positive-lift modular-window problem.** If \(t
e0\), prove that the additional factor \(t2^{q-1}\) in \(A=A_0+t2^{q-1}\) is large enough to compensate for \(V-r\), except in finitely many or effectively classifiable modular windows.

These two problems are the sharpest current microcosm of the full CST complementarity lemma.

### 8.4 Bit-exhaustion carry-quotient duality

A closely related identity, prominent in the December 2026 Lean suites and now independently implemented here, applies to any dyadic shell. Let

\[
2^K\le y_0<2^{K+1},\qquad y_0=2^K+u,
\]

and let \(a,C\) be the weight and correction of the length-\(K\) parity word of \(y_0\). Since

\[
T^K(y_0)=\frac{3^ay_0+C}{2^K},
\]

we have the exact bit-exhaustion decomposition

\[
\boxed{
T^K(y_0)=3^a+Q,
\qquad
Q=\frac{3^au+C}{2^K}\in\mathbb Z.
}
\tag{21}
\]

Now extend the inverse congruence. For any \(M\ge1\), there is a unique

\[
0\le\widetilde u<2^{K+M},
\qquad
3^a\widetilde u+C\equiv0\pmod{2^{K+M}},
\qquad
\widetilde u\equiv u\pmod{2^K}.
\tag{22}
\]

Write

\[
h=\left\lfloor\frac{\widetilde u}{2^K}\right\rfloor\in[0,2^M),
\]

so that \(h\) is the block of upper digits added when the congruence is lifted. Direct expansion gives

\[
Q+3^ah\equiv0\pmod{2^M},
\]

and therefore

\[
\boxed{
T^K(y_0)\equiv3^a(1-h)\pmod{2^M}.
}
\tag{23}
\]

Thus the carry quotient—and hence the next dyadic shell of the orbit—is controlled by the upper digits of a modular inverse lift. This is the same complementarity object appearing in miniature in the one-defect pair \((A,Z)\): numerator digits on one side, carry quotient on the other.

The identity is implemented in `cst_bit_exhaustion.py` and tested exactly over small dyadic shells. It suggests the following unified formulation of the remaining obstruction:

> **Upper-digit carry problem.** Understand the distribution of the upper digits \(h\) in the inverse lift (22) as the parity word evolves. Long chains of strict valleys or near-critical first crossings force these digits into narrow sets; the proof must show that such digit chains are impossible or force the realizer to be large.

This is now probably the best candidate for the “magic object”: not the scalar margin \(x-y\), but the coupled pair consisting of a parity-word correction \(C\) and the upper digits of its \(2\)-adic inverse lift.

### 8.5 Incoming-history CRT coupling

A second, complementary coupling comes from looking backwards rather than forwards. Suppose the gaps between consecutive odd inputs are

\[
g_1,\ldots,g_t,
\]

counted in accelerated steps. Consecutive odd inputs obey

\[
x_{j+1}=\frac{3x_j+1}{2^{g_j}}.
\]

Writing \(S=g_1+\cdots+g_t\), iteration gives

\[
x_t=\frac{3^t x_0+C_t}{2^S}
\]

for a correction \(C_t\) determined entirely by the gaps. Consequently, modulo \(3^t\), the unknown earlier value \(x_0\) disappears:

\[
\boxed{x_t\bmod 3^t\text{ is determined by the previous }t\text{ odd-input gaps}.}
\tag{24}
\]

Algorithmically the residue is generated by

\[
r\leftarrow(3r+1)2^{-g_j}\pmod{3^t},
\]

because \(2\) is invertible modulo every power of \(3\).

At the start of a maximal outgoing odd run of length \(\ell\), the valuation congruence also gives

\[
x\equiv2^\ell-1\pmod{2^{\ell+1}}.
\tag{25}
\]

Since the moduli are coprime, CRT combines (24) and (25) into a single class of stride

\[
\boxed{3^t2^{\ell+1}}.
\tag{26}
\]

Thus every interior run start is not merely positive or large in real size: it must occupy a highly constrained arithmetic progression. Pure repetition arguments miss this because they look only at forward parity overlap. This incoming-history coupling is implemented in `cst_history_packing.py` and validated directly against actual accelerated orbits.

The refined complementarity problem is therefore:

> **CRT placement obstruction.** For a first-crossing word, show that the rational correction product required by near-non-descent cannot be supplied by run starts constrained to these incoming-history/outgoing-run CRT progressions, especially when distinct starts in the same progression must occupy distinct terms.

This is currently the most concrete arithmetic mechanism coupling size, positional defects, and orbit history. The literature contains a verified finite word in which depth-9 packing eliminates a candidate that passes all forward-overlap tests, but whether collective packing is logically stronger than the individual CRT floors in general remains open.

### 8.6 Run-compressed correction ceilings

The reciprocal correction product compresses exactly over a maximal odd run. If the run starts at \(x\) and has length \(\ell\), then

\[
\boxed{
\prod_{j=0}^{\ell-1}\left(1+\frac1{3x_j}\right)
=1+\frac{1-(2/3)^\ell}{x}.
}
\tag{27}
\]

Consequently the full correction product is a product over maximal run starts rather than individual odd inputs. Non-descent \(y\ge x\) is equivalent to

\[
\boxed{Q\ge \frac{2^k}{3^d}.}
\tag{28}
\]

For a coefficient-first-crossing word, every interior value exceeds the seed \(x\): each proper prefix has coefficient ratio \(>1\), and the affine correction is positive. Therefore every noninitial run start must be the first or a later term of its CRT progression strictly above \(x\). Replacing each such start by its first CRT term gives an upper ceiling on every compatible correction product; the initial run is kept exactly at \(x\). If

\[
\boxed{
Q_{\mathrm{CRT-floor}}<\frac{2^k}{3^d},
}
\tag{29}
\]

then non-descent is impossible for that class. This is a sufficient certificate, not a complete decision procedure.

The implementation in `cst_placement.py` was tested on the mandatory low candidates:

\[
\begin{array}{c|c|c|c}
(x,k,d)&\text{endpoint margin}&\text{first certifying depth}&\text{observation}\\hline
(47,54,34)&1&4&\text{floors saturate at the actual orbit}\
(63,54,34)&2&2&\text{floors saturate at the actual orbit}\
(27,59,37)&4&0&\text{already certified without history}
\end{array}
\]

At depth about \(6\), the CRT-floor ceilings for \(47\) and \(63\) become exactly their actual correction products: nearly every interior run start is the first admissible CRT term above the seed. Thus the most dangerous small-seed architectures appear to be **first-term packings**. This is a useful sharpening of complementarity: close candidates do not merely satisfy the congruences; they saturate their smallest allowed placements.

As an additional finite check, even depth-\(2\) individual CRT ceilings certify every canonical class through layer \(12\) in the current implementation. This does not prove the asymptotic statement; it is a scaling benchmark. The decisive question is whether the ceiling margin grows fast enough on semiconvergent layers.

Define the CRT lift multiplicity \(m_i\) of a noninitial run start by

\[
x_i=F_i+m_iL_i,
\]

where \(F_i\) is the first term of its CRT progression strictly above the seed. First-term packing is \(m_i=0\). At depth \(8\), all three mandatory low candidates

\[
(47,54,34),\qquad(63,54,34),\qquad(27,59,37)
\]

have \(m_i=0\) for every noninitial maximal run start. This is now a tested structural fact, not merely a visual pattern. The natural invariant candidate is therefore a packing-defect functional such as

\[
\sum_i m_i,
\qquad
\sum_i m_iL_i,
\]

or a defect-weighted version. The critical conjectural mechanism is that near-critical correction maxima force unusually small packing defect, while simultaneous first-term packing imposes affine-floor congruences that force the realizer upward.

The sharpest local form is an exact increment–distance equation. If

\[
G_i=(a_i-x)\bmod^*L_i
\]

is the distance from the seed to the next term of the CRT class (with residue \(0\) interpreted as \(L_i\)), then first-term packing is equivalent to

\[
\boxed{x_i-x=G_i.}
\]

The left side is real orbit growth; the right side is purely congruential. Equivalently, using the prefix affine form \(x_i=(3^{d_i}x+C_i)/2^{p_i}\),

\[
\boxed{
\left(\frac{3^{d_i}}{2^{p_i}}-1\right)x+\frac{C_i}{2^{p_i}}
=(a_i-x)\bmod^*L_i.
}
\]

This is the explicit affine-floor coupling at the heart of the attack. At depth \(8\), it holds for every noninitial run start of all three low candidates \(47,63,27\).

## 9. Modular inheritance, signed positional expansions, and margin residues

### 9.1 Exact modular inheritance and signed positional expansions

Position-tree insertion is always internal. If a parent layer has length \(k=\sigma(n)\) and the child appends position \(j\), admissibility gives \(j\le\kappa(n+1)=k-1\). Parent and child parity words agree before position \(j\), while the child has a new odd bit at \(j\). Therefore their least realizers satisfy

\[
\boxed{x_{\mathrm{child}}=x_{\mathrm{parent}}+b_i2^j,\qquad b_i\ \mathrm{odd}.}
\]

Unrolling the unique root \(x=3\) gives the exact signed positional expansion

\[
\boxed{x_w=3+\sum_{i=3}^{d}b_i2^{\alpha_i},\qquad b_i\ \mathrm{odd}.}
\tag{30}
\]

If \(s_i=\kappa(i-1)-\alpha_i\) is the positional deficit at the appended index, the transition recurrence gives the rigorous coefficient bound

\[
\boxed{|b_i|<2^{s_i+3}.}
\tag{31}
\]

Thus each unit of positional defect buys at most one additional binary digit (plus a constant) of cancellation strength. This is a precise weighted-complementarity coupling.

Negative coefficients are inverse wraparounds. With \(t=s_i+1\),

\[
\boxed{b_i=-m,\qquad m\equiv3^{-i}\pmod{2^t},\qquad 0<m<2^t,}
\tag{32}
\]

so \(x_i=x_{i-1}-m2^{\alpha_i}\). Realizer collapses are therefore controlled exactly by inverse powers of \(3\) modulo powers of \(2\). This is implemented in `cst_inheritance.py`.

The sparse layer-\(15\) convex hull vertices \(62807035,1989627,45263,3751,991\) all end in such inverse-wraparound collapses. Nonzero hull vertices are regenerated rather than persistent because internal insertion changes the inheritance modulus at every edge.

### 9.2 Two-adic series form

The canonical realizer has the exact series representation

\[
\boxed{x_w\equiv-\sum_{i=1}^{d}2^{\alpha_i}3^{-i}\pmod{2^k},}
\tag{33}
\]

with \(3^{-i}\) interpreted in the \(2\)-adic units. The \(b_i\) are the signed carry digits produced when these shifted units are added. Lowering \(\alpha_i\) by \(s_i\) multiplies the real memory contribution by \(2^{-s_i}\), moves the \(2\)-adic summand \(s_i\) bits earlier, and permits at most \(s_i+3\) digits of cancellation strength. Memory loss and cancellation capacity are therefore governed by the same variable. This is implemented in `cst_two_adic_series.py`.

### 9.3 Margin congruence and top-edge repulsion

Let \(D=2^k-3^d\), \(M=q/3^d\), and \(z=x-y\). The affine identity becomes

\[
\boxed{q+3^d(x-y)=Dy,}
\tag{34}
\]

hence

\[
\boxed{z=x-y\equiv-q3^{-d}\pmod D.}
\tag{35}
\]

Moreover

\[
\boxed{-M<z<D,}
\tag{36}
\]

because \(z=(D/2^k)x-(3^d/2^k)M\) and \(0<x<2^k\). Thus, once \(M<D\), a negative margin is represented modulo \(D\) within distance \(M\) of the top edge. If \(R\) is the least residue in (35), a sufficient descent certificate is

\[
\boxed{0<R<D-M.}
\tag{37}
\]

The ambiguous top zone is separated exactly by realizer size:

\[
\boxed{
z<0\iff x<\frac{3^d}{D}M,
\qquad
z>D-M\iff x>2^k-M.
}
\tag{38}
\]

Critical positive margins occur only when \(x\) is extremely close to the top of the modulus; critical negative margins occur in a much smaller realizer region.

Scans through layer \(18\) found no class near the critical ratio \((D-R)/M<1\). Layer-\(18\) minima by memory-loss bin were

\[
\begin{array}{c|c}
M_0-M&\min (D-R)/M\\hline
0\--0.5&904460.92\
0.5\--1&45084.13\
1\--1.5&10292.88\
1.5\--2&699.33\
2\--3&183.84\
\ge3&5372.89
\end{array}
\]

and the global minimum at layer \(16\) was \(29.594\). This strong modular top-edge repulsion is implemented in `cst_margin.py`.

### 9.4 Christoffel cofactors and few-term critical congruences

For coprime rational mechanical words, the Christoffel cofactor \(F\) and index \(j^*\) satisfy

\[
F q_{\mathrm{mech}}\equiv3^{d-1-j^*}2^{k-1}\pmod D.
\]

Consequently the margin residue obeys

\[
\boxed{3^{j^*+1}FR\equiv-2^{k-1}\pmod D.}
\tag{39}
\]

A critical top gap \(G=D-R\) would give the pure few-term congruence

\[
\boxed{3^{j^*+1}FG\equiv2^{k-1}\pmod D.}
\tag{40}
\]

Sturmian zero-defect corrections differ from the rational mechanical correction by explicit low-rank defect monomials, so the same method produces few-term exponential congruences in the actual admissible case. This is now the sharpest algebraic attack.

The revised central target is **modular margin complementarity**: prove that high-memory classes have margin residues repelled from the top edge by much more than their normalized memory, while top-critical residues in low-memory classes are harmless because their realizers lie near the modulus top.


### 9.5 Coupled Bezout carries along the position tree

The realizer jump and endpoint jump of one position-tree edge are not independent. For a parent layer of weight \(d=n+1\), length \(k=\sigma(n)\), appended position \(j\), tailwidth \(t=k-j\), and child length increment \(\delta=\sigma(n+1)-k\), define the odd realizer coefficient \(b\) by \(x'=x+b2^j\). Then there is an integer endpoint carry \(c\) such that

\[
\boxed{c2^t-b3^{d+1}=1,}
\tag{41}
\]

and the endpoints obey the exact recurrence

\[
\boxed{2^\delta y'=3y+c.}
\tag{42}
\]

Thus every position-tree edge is literally a signed Bezout pair between a power of \(2\) and a power of \(3\). Positive and negative realizer cancellations are coupled to positive and negative endpoint carries. Unrolling (42) gives a rational exponential carry series for \(y\); using (41) and the signed positional expansion of \(x\), that series collapses exactly back to the affine identity \(2^k y=3^dx+q\). This collapse is a consistency check, but the edgewise Bezout pair is genuinely new structural information. It is implemented in `cst_bezout_edges.py`.

### 9.6 Exact numerical-semigroup form of non-descent

The affine identity can be rewritten as

\[
\boxed{q=Dy+3^d(y-x).}
\tag{43}
\]

Therefore a non-descending class would provide a nonnegative representation of \(q\) in the numerical semigroup generated by \(D\) and \(3^d\). Since \(D\equiv2^k\pmod{3^d}\), reducing (43) modulo \(3^d\) forces

\[
\boxed{y\equiv q2^{-k}\pmod{3^d}.}
\tag{44}
\]

Let \(Y\in\{1,\ldots,3^d\}\) be the least positive residue in (44). Every positive integer congruent to \(Y\) modulo \(3^d\) is at least \(Y\). Hence a non-descender would force

\[
q\ge DY.
\]

Consequently

\[
\boxed{DY>q}
\tag{45}
\]

is an exact, sufficient numerical-semigroup descent certificate, independent of approximation. Equivalently, if \(G_0=(q-DY)/3^d\) is the unique signed semigroup-representation coefficient, non-descent requires \(G_0\ge0\). In all tested layers \(1\)–\(7\), \(DY>q\); layer-\(15\) hull data give much larger certifying ratios for high-memory classes. This formulation is implemented in `cst_semigroup.py`.

When the endpoint itself is the least residue, \(y=Y\), the coefficient \(G_0\) is exactly the negative margin \(y-x\), so (45) is an exact reformulation of descent. The advantage is that \(Y\) is purely modular: it is a tail-weighted inverse power-of-two residue modulo \(3^d\), not an orbit magnitude.

The normalized form of the canonical representation is especially useful. Write

\[
\delta=\frac{D}{3^d}=\frac{2^k}{3^d}-1,
\qquad
M=\frac q{3^d}.
\]

If \(Y\) is the least positive endpoint residue and \(G_0\) is the signed integer defined by

\[
q=DY+3^dG_0,
\]

then division by \(3^d\) gives the exact balance

\[
\boxed{M=G_0+\delta Y.}
\]

Thus the semigroup certificate \(DY>q\) is exactly \(G_0<0\). A non-descender would require \(G_0\ge0\), so normalized correction memory would have to be representable as a nonnegative integer plus a nonnegative multiple of the layer gap \(\delta\). Equivalently, modulo one,

\[
\boxed{\{M\}=\{\delta Y\}.}
\]

This is a rigid integer-lattice hitting condition: the fractional part of the positional correction memory must be hit by a small positive integer multiple of the exponential two/three gap. It is independent of the size of the realizer \(x\). When the actual endpoint is least residue, as it is throughout the champion data below, \(G_0=y-x\), so this collapses back to the endpoint margin; the modular formulation is nevertheless valuable because \(Y\) is determined directly by the tail correction congruence.


#### Exact normalized endpoint–margin identity

The semigroup balance becomes even sharper when written in terms of the actual endpoint rather than only its least residue. Let

\[
\delta=\frac{D}{3^d}=\frac{2^k}{3^d}-1,
\qquad
M=\frac q{3^d},
\qquad
G=x-y.
\]

The normalized endpoint equation \(y=(x+M)/(1+\delta)\) rearranges exactly to

\[
\boxed{M=\delta y-G.}
\]

Consequently

\[
\boxed{\frac qD=y-\frac G\delta}
\qquad\text{and}\qquad
\boxed{y-\frac qD=\frac G\delta.}
\]

Thus the continuous clearance between the endpoint and the correction quotient is exactly the positive margin measured in units of the exponential gap. For the exceptional endpoint-preserving chain, the continuous endpoint excesses \(G/\delta\) are approximately

\[
237.7,\qquad230.4,\qquad178.0.
\]

The correction floor therefore does not move independently of the trajectory margin: renewal consumes exactly the same finite resource \(G/\delta\). If exact renewal ever makes \(G\) negative, the correction inequality \(q\ge Dx\) is automatic; hence the only remaining obstruction in that endpoint-preserving regime is the mixed-adic congruence required to realize the next inverse uplift integrally.

Regression implementation: `normalized_endpoint_data` in `cst_semigroup.py`.


#### Endpoint excess is a strict renewal Lyapunov function

Define the continuous endpoint excess

\[
E=y-\frac qD=\frac G\delta.
\]

Under exact renewal the endpoint \(y\) is fixed. If the uplift coefficient is \(C=1+c\), its normalized memory is \(M_P\), and the suffix memory/gap are \(M,\delta\), then

\[
M'=M_P+\frac MC,
\qquad
\delta'=\frac{\delta-c}{C}.
\]

Therefore

\[
E'=y-\frac{M'}{\delta'}
=y-\frac{M+CM_P}{\delta-c},
\]

and subtraction gives the exact positive decrement law

\[
\boxed{
E-E'=\frac{cM+C\delta M_P}{\delta(\delta-c)}>0.
}
\]

Thus every coefficient-compatible exact renewal strictly consumes endpoint excess. Since \(0<\delta-c<\delta<1\) on nontrivial lattice layers and \(M_P\ge1/3\) (the leading inverse term \(1/3\) is always present), one even has the crude universal consumption bound

\[
E-E'>\frac{M_P}{\delta}>\frac13.
\]

In practice the decrement is much larger once the gap is nearly exhausted. Consequently, an exact renewal chain cannot continue indefinitely while preserving positive endpoint excess. If exact collisions could be prolonged indefinitely, \(E\), and hence the margin \(G=\delta E\), would necessarily cross zero: the chain would create a coefficient-length non-descender. This is a precise inverse form of the renewal threat. Proving descent therefore amounts to proving that the mixed-adic integrality congruences fail before this Lyapunov resource is exhausted.

The length-\(24\) endpoint-renewal graph contains \(8{,}452\) exact split edges; every one preserves endpoint, strictly decreases margin, and strictly decreases endpoint excess, with no exceptions. Artifacts: `data/cst-endpoint-renewal-graph-5-24.json` and the exact formula validation `data/cst-endpoint-renewal-lyapunov-audit.json` (`cst_endpoint_graph_audit.py`), with zero endpoint, margin, excess, or decrement-formula violations. Regression implementation: `endpoint_excess_renewal_decrement` in `cst_renewal.py`.


The scan has now been extended through length \(27\) (`cst_endpoint_graph_scan.py`, artifact `data/cst-endpoint-renewal-graph-5-27.json`). It contains \(502{,}514\) lattice nodes and \(54{,}481\) exact endpoint-preserving renewal edges, again with zero endpoint-conservation or margin-monotonicity violations. Most importantly, the depth\/margin Pareto frontier is extremely steep:

\[
\begin{array}{c|c|c|c}
\text{maximum chain depth}&\text{minimum base margin}&x&y\\hline
2&39&283&244\\
3&75&319&244\\
4&13508&27391&13883
\end{array}
\]

Thus depth-three renewal is dominated by the exceptional \(319\to283\to251\) chain, but the cheapest observed depth-four chain already requires almost two hundred times more integer margin fuel. Deep variable renewal is therefore possible, yet apparently very expensive: long endpoint-preserving chains occur only when the initial margin is large enough to pay the repeated uplift costs. This is exactly the joint memory\/residue Pareto obstruction needed asymptotically. Artifact: `data/cst-endpoint-renewal-depth-margin-5-27.json`.

Coefficient weighting makes the phenomenon sharper. Of the \(54{,}481\) exact edges, \(43{,}263\) use the trivial uplift `1`. After removing those trivial edges, the depth frontier becomes

\[
\begin{array}{c|c|c|c}
\text{depth}&\text{chains}&\min\text{ margin}&\text{minimizing uplift sequence}\\hline
2&9973&39&110\\
3&193&75&110,110\\
4&1&83199&110,110,110
\end{array}
\]

Thus nontrivial deep renewal is overwhelmingly a repeated-`110` phenomenon in this range. The unique nontrivial depth-four chain is purely repeated `110` and starts with margin \(83{,}199\), while the depth-three minimum remains the exceptional margin-\(75\) chain. This strongly validates the decision to solve the repeated-fixed-block automaton first: it is not merely a toy case, but the dominant nontrivial deep-renewal mechanism in the finite graph. Artifact: `data/cst-endpoint-renewal-nontrivial-depth-margin-5-27.json`.


A faster exact scanner now extends the **lattice-restricted** renewal graph through length \(31\) (`cst_endpoint_graph_fast.cpp`, artifact `data/cst-endpoint-renewal-graph-fast-canonical-5-31.json`). It covers

\[
3{,}066{,}519\ \text{nodes},\qquad 67{,}339\ \text{exact edges},
\]

again with zero endpoint-conservation or margin-monotonicity violations. No depth-five chain appears. The overall depth-four minimum is still the margin-\(13{,}508\) chain containing a trivial `1` edge. After filtering trivial edges, the cheapest depth-four chain is purely repeated `110` and begins at margin \(73{,}340\). It is exactly the cofactor-\(204\) homothety chain

\[
\begin{aligned}
148711&=204\cdot9^3-5,\\
132187&=204\cdot8\cdot9^2-5,\\
117499&=204\cdot8^2\cdot9-5,\\
104443&=204\cdot8^3-5,
\end{aligned}
\qquad y=75371.
\]

Thus, within that lattice-restricted graph, even the cheapest nontrivial depth-four example found through length \(31\) is a large-cofactor member of the exact repeated-center family. This is much stronger evidence that deep low-margin renewal is controlled by the same mixed-adic scaling obstruction rather than by an unstructured variety of variable uplifts.


#### Generalized subcritical suffixes

The lattice-restricted graph is not the complete renewal graph. If \(W=PB\) is coefficient-positive first-crossing and \(P\) is overcritical, coefficients inside \(B\) are multiplied by \(C_P>1\). Consequently \(B\) itself may dip below the critical coefficient while the concatenation remains positive. Exact regeneration can therefore terminate in a **subcritical suffix** that is not itself a lattice first-crossing word. This is not a technicality: at length \(27\), the exceptional chain has exactly such a continuation.

Indeed the generalized suffix scan (`cst_generalized_renewal_graph29.cpp`, artifact `data/cst-generalized-renewal-graph-5-29.json`) indexes the least realizer of every suffix of every lattice word, whether or not that suffix is first-crossing. Through length \(29\) it contains

\[
5{,}855{,}160\ \text{suffix nodes},\qquad621{,}429\ \text{exact edges},
\]

with zero endpoint-conservation or margin-monotonicity violations. For comparison, the lattice-only graph through length \(27\) had only \(54{,}481\) edges. Most exact regeneration therefore involves subcritical suffixes.

The exceptional endpoint-\(244\) chain extends one step deeper in this generalized graph:

\[
\begin{array}{c|c|c|c}
\text{word length}&x&y&G\\hline
27&251&244&7\\
24&283&244&39\\
21&319&244&75\\
19&719&244&475
\end{array}
\]

with inverse uplift sequence `110`, `110`, `11`. The length-\(19\) base word is

`1111001111000101010`,

which is not itself coefficient-positive first-crossing. Thus the exceptional length-\(27\) word is not merely the end of a depth-three lattice chain; it is the terminal visible end of a depth-four generalized exact chain. This substantially sharpens the renewal obstruction: deep regeneration can tunnel through subcritical suffixes, so a proof cannot restrict attention only to lattice first-crossing suffixes.

Even in the generalized graph, however, no nontrivial depth-five chain appears through length \(29\), and the cheapest nontrivial depth-four chain is precisely the margin-\(475\) endpoint-\(244\) chain above. The overall maximum depth is five, but only when trivial uplift `1` edges are allowed. Hence the depth/margin Pareto phenomenon survives the correct generalized model, while its finite numerical values must be reinterpreted.


The new base target \(719\) is itself spectrally isolated in the certified small scales. Exhaustive positive-strip checks find no endpoint residue \(719\) at scales \((3,2),(11,7),(19,12)\). At scale \((38,24)\), the complete spectrum below \(2048\) consists only of \(692,1424,1687\), so \(719\) is absent there as well. Thus the generalized depth-four chain is terminal in all currently exhaustive endpoint-residue scales, although higher continued-fraction scales remain open.


A parallel scan of all populated lattice layers through length \(24\) found the certificate everywhere outside the trivial length-\(2\) cycle:

\[
\begin{array}{c|c|c}
k&\#\text{ words}&\min Y/\lfloor q/D\rfloor\hline
5&2&2.510&12&82.6713&85&27.8316&476&21.6718&961&17320&2652&12221&8045&30.523&17637&26624&51033&18.77
\end{array}
\]

The scan artifact is `data/cst-semigroup-scan-2-24.json`. A much faster exact uint64 scanner extends the same audit through layer \(n=23\) (length \(39\), \(257{,}978{,}502\) lattice words) with no certificate failures; see `cst_semigroup_fast.cpp` and `data/cst-semigroup-fast-15-23.jsonl`. The closest observed semigroup frontier occurs at length \(27\): the word

`110110111111001111000101010`

has \(Y=244\), \(\lfloor q/D\rfloor=65\), hence ratio \(Y/\lfloor q/D\rfloor=3.753846\). It is also the closest observed carry-frontier word: cancellation \(C=19\), required cancellation \(20\), and clearance only \(1\). Thus the binary-inverse and ternary-semigroup frontiers identify the same exceptional object. High champions obey the same certificate with rapidly growing margins, and their endpoints are exactly the least positive \(3^d\)-residues:

\[
\begin{array}{c|c|c|c}
n&Y&\lfloor q/D\rfloor&Y/\lfloor q/D\rfloor\hline
40&4541&204&22.2693&428885&170&2522.85146&28084790&826&34000.96199&369943204&692&534600.01252&6231106441&2036&3060464.85305&33945820957&6670&5089328.48
\end{array}
\]

See `data/cst-semigroup-champions.json`. This dual modular floor is now a second independent proof target:

> **Semigroup endpoint-residue floor.** Prove an asymptotic lower bound on the least positive residue \(Y\equiv q2^{-k}\pmod{3^d}\) stronger than the correction quotient \(q/D\) for coefficient-positive first-crossing lattice words.

Because \(q\) is itself a triangular sum of shifted powers of two in base three, this may be more amenable to a carry/odometer proof than the original binary inverse-realizer floor.

### 9.7 Recursive Bezout reduction of critical gaps

The mechanical critical congruence can be reduced rather than merely scanned. Put

\[
A_0=3^{j^*+1}F.
\]

A critical top gap satisfies \(A_0G\equiv2^{k-1}\pmod D\). In the dominant negative-cofactor case \(F=-E\), write the positive quotient as \(L\). The congruence unfolds exactly to

\[
\boxed{LD=2^{k-1}+E3^{j^*+1}G.}
\tag{46}
\]

Equivalently,

\[
\boxed{
2^{k-1}(2L-1)
=
3^{j^*+1}\bigl(L3^{d-j^*-1}+EG\bigr).
}
\tag{47}
\]

Since \(2L-1\) is odd, this implies the pure high-valuation event

\[
\boxed{
v_2\!\left(L3^{d-j^*-1}+EG\right)=k-1.
}
\tag{48}
\]

Thus a critical margin gap is itself an anomalous dyadic-valuation collision of one-defect type.

The linear equation also reduces the problem to a smaller modulus. Let

\[
M_2=E3^{j^*+1},
\qquad
L_0\equiv D^{-1}2^{k-1}\pmod{M_2},
\]

with \(L_0\) least positive, and define

\[
g_0=\frac{L_0D-2^{k-1}}{M_2}.
\]

Then all negative-branch solutions are

\[
\boxed{L=L_0+tM_2,\qquad G=g_0+tD,}
\tag{49}
\]

so the least positive critical gap is \(g_0\bmod D\). This is a recursive Bezout reduction: the original congruence modulo the large denominator \(D\) is replaced by an inverse problem modulo the smaller cofactor modulus \(E3^{j^*+1}\).

Examples agree exactly with brute force:

\[
\begin{array}{c|c|c|c}
n&(E,j^*)&L_0&g_0\ \hline
3&(5,1)&32&32\
6&(5,4)&122&190\
7&(13,3)&284&436\
10&(1631,3)&17618&11334\
12&(13,8)&206672&406128
\end{array}
\]

For coprime negative-cofactor layers through \(200\), the normalized least gaps \(g_0/D\) stayed positive, with minimum approximately \(0.012626\) at layer \(30\). Several cofactor families exhibit rigid small-affine asymptotics; for example the \(j^*=5\) family at layers \(26,41,56,71\) satisfies

\[
\boxed{39g_0=8D+128}
\tag{50}
\]

exactly, so \(g_0/D\to8/39\). These are empirical/algebraic clues, not yet a uniform proof, but they show that the critical gaps are generated by a structured recursive cascade rather than by arbitrary inverse residues.

The open theorem is now precise:

> **Recursive critical-gap floor.** Prove an effective lower bound on the least positive solution \(G\) of (40), or equivalently on \(g_0\bmod D\) in (49), large compared with normalized memory \(M=q/3^d\). Then extend the same floor through the explicit Sturmian defect correction.

This is the sharpest current form of the descent problem.



### 9.8 Defect-expanded exact critical equations

The recursive mechanical reduction now extends to actual admissible positions. Let \(J\) clear both the Christoffel carry index \(j^*\) and every positional-defect index, and define the positive defect monomial sum

\[
B=\sum_{j,u}3^{J-j}2^{\alpha_j+u},
\tag{51}
\]

where the sum runs over unit defects from the mechanical roof down to the actual position. A critical top gap \(G\) satisfies the exact congruence

\[
\boxed{
F\bigl(3^{J+1}G+B\bigr)
\equiv
3^{J-j^*}2^{k-1}
\pmod D.
}
\tag{52}
\]

In the dominant negative-cofactor case \(F=-E\), write \(C=3^{J-j^*}\). The congruence unfolds into the positive exact equation

\[
\boxed{
LD=E\bigl(3^{J+1}G+B\bigr)+C2^{k-1}.
}
\tag{53}
\]

Rearranging \(LD=L(2^k-3^d)\) gives

\[
\boxed{
2^{k-1}(2L-C)
=
3^dL+E\bigl(3^{J+1}G+B\bigr).
}
\tag{54}
\]

Since \(C\) is odd, \(2L-C\) is odd. Therefore a defected critical gap forces the exact low-rank high-valuation identity

\[
\boxed{
v_2\!\left[
3^dL+E\bigl(3^{J+1}G+B\bigr)
\right]=k-1.
}
\tag{55}
\]

This is the desired simultaneous intertwining: the Christoffel cofactor, the Sturmian defect monomials, the critical gap, and the dyadic valuation all appear in one exact equation. It was validated for zero-defect classes at layers \(12,13,18,21,22\), including exact equality of the predicted valuation.

Because \(3\) is invertible modulo \(D\), equation (52) also gives an exact least critical-gap residue for every defected class. For zero-defect Sturmian classes in coprime layers through \(100\), normalized least gaps remained positive but could be smaller than in the pure mechanical scan; the minimum observed ratio was approximately

\[
g/D=0.0025863
\qquad(n=45).
\]

Even this smallest ratio corresponded to an enormous absolute gap, but the scan shows that defect corrections genuinely move the critical congruence and cannot be treated as a negligible perturbation without proof. The exact low-rank valuation equation (55) is therefore the correct defect-aware object.

The proof target is now extremely concrete:

> **Defect-aware valuation floor.** Show that the positive low-rank exponential sum in (55) cannot have dyadic valuation \(k-1\) when \(G\) is below the memory-critical scale, except in controlled finite families.

This is the current sharpest exact form of CST's missing complementarity lemma.



### 9.9 Exact size form and the memory floor

The descent inequality itself is a direct size comparison. Since

\[
y=\frac{3^dx+q}{2^k},
\]

non-descent \(y\ge x\) is exactly equivalent to

\[
\boxed{q\ge Dx.}
\tag{56}
\]

Thus descent is equivalent to the exact inequality

\[
\boxed{q<Dx.}
\tag{57}
\]

In normalized memory form \(M=q/3^d\), write

\[
\delta=\frac{D}{2^k}=1-\frac{3^d}{2^k}.
\]

Non-descent requires

\[
\boxed{\frac{x}{M}\le\frac{1-\delta}{\delta}=\frac{3^d}{D}.}
\tag{58}
\]

The threshold depends strongly on the Diophantine quality of the layer: it is near \(1\) on poor approximations but large on sharp semiconvergent layers. Hence the correct approximation-aware safety factor is

\[
\boxed{\frac{Dx}{q}=\frac{\delta}{1-\delta}\frac{x}{M}.}
\]

Descent is exactly \(Dx/q>1\).

A modified fast enumerator now tracks the minimum realizer, maximum normalized memory, and minimum per-class ratio \(x/M\). Through layer \(26\):

\[
\begin{array}{c|c|c|c|c}
n&\min x&M\text{ there}&x/M&Dx/q\ \hline
15&991&2.0686&479.07&267.79\
16&251&2.5937&96.77&3.805\
17&167&2.0624&80.97&31.24\
18&111&1.7083&64.98&55.08\
19&1695&2.3992&706.50&163.75\
20&1307&1.9764&661.30&424.80\
21&871&1.6510&527.58&50.08\
22&927&2.9517&314.05&144.43\
23&671&2.4972&268.70&254.33\
24&155&3.3173&46.73&13.91\
25&103&2.5448&40.47&29.56\
26&1639&3.5777&458.11&70.32
\end{array}
\tag{59}
\]

The small-realizer classes always have low memory. This is exactly the complementarity frontier in its simplest quantitative form. However the raw ratio \(x/M\) is not the full obstruction: on strong semiconvergent layers the threshold \(3^d/D\) is large. The final column \(Dx/q\) is the exact safety factor. Its minimum in this range is \(3.805\) at layer \(16\), much smaller than the raw ratios suggest. Thus sharp semiconvergent layers remain the dangerous ones, as expected.

The Diophantine explanation is explicit. Writing \(\epsilon_d=\lceil d\log_2 3
ceil-d\log_2 3\), the smallest positive values up to weight \(300\) occur at

\[
d=17,41,94,147,200,253,\ldots
\]

with the later gaps equal to \(53\). These correspond to layers

\[
n=16,40,93,146,199,252,\ldots
\]

and have \(\delta\approx0.0247,0.0114,0.00933,0.00726,0.00519,0.00311,\ldots\), respectively. Thus the first genuinely sharper stress layer after the verified range is layer \(40\), followed by the \(53\)-spaced semiconvergent cascade. This is the correct computational target for any future non-exhaustive search.

The central theorem can therefore be stated cleanly:

> **Approximation-aware memory-floor theorem target.** Prove a uniform lower bound on
> \[
> \frac{Dx_w}{q_w}
> \]
> for admissible coefficient-first-crossing position vectors, strong enough to keep it above \(1\) as the Diophantine error \(\delta\) varies.

Small realizers arise only through deep inverse-power cancellations, while low memory arises only through positional defects. The missing proof is still the coupling between those two phenomena, but (56)–(58) make the exact quantitative requirement explicit.

### 9.10 Exact repetition factorization in non-coprime layers

The Christoffel cofactor machinery in its primitive form requires coprime weight and length. Non-coprime layers nevertheless have an exact algebraic renormalization. Write

\[
g=\gcd(d,k),\qquad d=gA,\qquad k=gS,\qquad \gcd(A,S)=1,
\]

and define the transfer factor

\[
\boxed{
H=\sum_{r=0}^{g-1}2^{rS}3^{(g-1-r)A}.
}
\tag{60}
\]

The rational mechanical word of slope \(A/S\), repeated \(g\) times, has correction \(q_{\mathrm{rep}}\). Direct block decomposition gives the exact factorizations

\[
\boxed{q_{\mathrm{rep}}=Hq_0}
\tag{61}
\]

and

\[
\boxed{D=D_0H,}
\tag{62}
\]

where \(q_0\) and \(D_0=2^S-3^A\) belong to the primitive parameters. Consequently

\[
\boxed{\frac{q_{\mathrm{rep}}}{D}=\frac{q_0}{D_0}.}
\tag{63}
\]

For example layer \(15\), \((d,k)=(16,26)=2(8,13)\), has

\[
D_0=1631,\qquad H=14753,\qquad q_0=14501,
\]

and both exact factorizations are tested in `cst_repetition.py`.

The repeated mechanical roof is often not itself admissible as a coefficient-first-crossing word, but it is the natural rational reference for the defect expansion. Equations (61)–(63) therefore connect the non-coprime layers directly to the recursive Stern–Brocot cascade. They also explain why non-coprime layers should not be treated as a separate exceptional case: their large denominator contains a renormalized transfer factor.


### 9.11 Exact small-seed verification and lattice-path realizer spacing

The size comparison has a particularly useful finite formulation. Let \(q_0(n)\) be the correction of the zero-defect roof at layer \(n\). Since admissible positions are componentwise no larger than the roof positions,

\[
q_w\le q_0(n)
\tag{64}
\]

for every admissible position vector \(w\). If its least realizer \(x\) were non-descending, the exact criterion \(q_w\ge Dx\) would imply

\[
\boxed{
x\le \frac{q_w}{D}\le \frac{q_0(n)}{D}.
}
\tag{65}
\]

Consequently layer \(n\) can be verified without enumerating its position tree: scan the odd integers up to the exact rational bound \(q_0(n)/D\), compute their accelerated parity words directly, and check whether any word first crosses at the terminal length with a non-descending endpoint. Here the accelerated input-parity step is

\[
T(v)=\begin{cases}
v/2,&v\ \text{even},\
(3v+1)/2,&v\ \text{odd}.
\end{cases}
\]

The small scalar factor in (65) is decisive. On the sharp semiconvergent layers, the maximum memory grows only linearly while the Diophantine error supplies only another polynomial factor under Baker-type irrationality-measure bounds. Thus the search is over polynomially large seeds even though the modulus \(2^k\) is exponential. The exact bounds and scan results are

\[
\begin{array}{c|c|c}
n&q_0/D&\text{exact terminal words below bound}\ \hline
40&867.1395&0\
93&2419.6807&0\
146&4862.0536&0\
199&9266.5400&0\
252&19584.9048&0\
305&72058.0651&0
\end{array}
\tag{66}
\]

so all these stress layers are verified directly. Layer \(305\), corresponding to weight \(306\), is especially important: it is a sharper continued-fraction stress point than the simple \(53\)-spaced table alone suggested. The scan is implemented in `cst_small_seed_verify.py` and was cross-validated against the known minimum-realizer champions at layers \(18,24,25,26\). The roof correction is computed by the exact recurrence \(Q(d)=3Q(d-1)+2^{\lfloor(d-1)\log_2 3\rfloor}\), cross-validated against the defining positional sum; this is the same recurrence used in Hikawa's reproducibility programs and makes large-weight exact evaluation inexpensive.

This reduction is also part of the current literature frontier. Hikawa's archived Research Note II independently develops the same finite candidate-set construction, reports exactly the same three low-weight candidates \((d,x)=(34,47),(34,63),(37,27)\), counts layers dynamically, and carries exact candidate-bound computations much farther. The present implementation should therefore be read as an independent exact realization and extension of that reduction, not as a claim of priority. Its new use here is primarily to locate and analyze minimum-realizer champions rather than merely to certify candidate-free layers.

The same direct scan can locate minimum realizers far beyond exhaustive enumeration. Scanning successive odd seeds gives the first exact coefficient-first-crossing seed, which is the least positive realizer because the first \(k\) input parity bits determine a unique residue modulo \(2^k\). The stress-layer champions currently found are

\[
\begin{array}{c|c|c|c|c|c}
n&k&\min x&y&M&Dx/q\ \hline
40&65&4591&4541&2.3525&22.499\
93&149&432923&428885&1.6032&2543.387\
146&233&28290175&28084790&6.0452&34224.470\
199&317&371871359&369943204&3.6094&536994.074\\
252&401&6250517663&6231106441&6.3433&3069629.103\\
305&485&33980539439&33945820957&6.8227&5093912.124
\end{array}
\tag{67}
\]

Layers \(252\) and \(305\) were found with a validated 128-bit parallel seed scanner (`cst_seed_scan128.cpp`). The champions' exact safety factor therefore grows rapidly along the semiconvergent cascade even though these are precisely the layers where the Diophantine threshold is largest.

The bound in (65) also has a clean conditional consequence. If

\[
\epsilon_d=k-d\log_2 3>0,
\qquad k=\sigma(d-1),
\]

then

\[
D=3^d(2^{\epsilon_d}-1),
\qquad
\frac{q_0}{D}=\frac{M_0}{2^{\epsilon_d}-1}.
\tag{70}
\]

Moreover \(M_0<2d/3\): each zero-defect summand satisfies

\[
\frac{2^{\kappa(i-1)}}{3^i}
<
\frac{2\cdot2^{(i-1)\log_2 3}}{3^i}
=
\frac23.
\tag{71}
\]

Any finite effective irrationality measure for \(\log_2 3\) therefore gives a polynomial upper bound

\[
\frac{q_0}{D}=O(d^A)
\tag{72}
\]

for some explicit \(A\). Hence a positive exponential realizer floor

\[
x_{\min}(n)\ge 2^{cn}
\qquad(c>0)
\tag{73}
\]

for all sufficiently large \(n\) would reduce the coefficient stopping time conjecture to a finite computation. The small-seed scan is precisely the practical verification algorithm for that finite residue.

This computation also exposes the correct scaling mechanism. The coefficient-first-crossing position vectors are binary lattice paths of length \(k\), weight \(d\), whose proper prefixes satisfy \(3^w>2^t\). They can therefore be counted by dynamic programming. The resulting counts agree exactly with exhaustive enumeration through layer \(20\), including

\[
108950,\ 312455,\ 663535,\ 1900470,\ 5936673,\ 13472296
\]

at layers \(15\)–\(20\). At the stress layers the mean modular spacing \(2^k/C(n)\) is already close to the observed minimum realizers:

\[
\begin{array}{c|c|c|c}
n&C(n)\text{ bits}&2^k/C(n)&\min x\ \hline
40&52.441&6034&4591\
93&130.444&385398&432923\
146&209.272&13891907&28290175\
199&288.401&406509844&371871359\
252&367.688&10666234950&6250517663\\
305&447.071&261666178650&33980539439
\end{array}
\tag{68}
\]

Ignoring lattice-boundary prefactors, the exponential part of \(C(n)\) is the binomial entropy of the terminal density \(p=d/k\to1/\log_2 3\). Writing \(\alpha=\log_2 3\) and \(H\) for binary entropy, the mean spacing therefore has exponential rate

\[
\boxed{
\frac1n\log_2\frac{2^k}{C(n)}
\longrightarrow
\alpha\left(1-H(1/\alpha)\right)
\approx0.0793186.
}
\tag{69}
\]

Thus the typical spacing scale of the realizer residues grows exponentially in \(n\), while the non-descent bound \(q_0/D\) grows only polynomially under standard linear-forms-in-logarithms estimates. This does not yet prove the memory floor: modular residues could in principle have anomalously small minimum elements, and small-layer data do show substantial extremal fluctuations. But it isolates the missing theorem in a much sharper form:

> **Exponential realizer-floor target.** Prove that the least positive realizers of coefficient-first-crossing classes are exponentially large in the layer index, apart from subexponential extremal fluctuations.

If such a floor holds with any positive exponent, Baker-type control of the Diophantine error would leave only finitely many layers to inspect, and the small-seed scan supplies a practical finite verification method for those layers.

The inverse floor has an exact dual extremal form. For an odd seed \(x\), let \(\ell(x)\) be the largest integer such that the first \(\ell(x)\) accelerated parity prefixes are coefficient-positive. Since a first-crossing word begins with an odd bit and is positive through length \(k-1\), any least realizer \(x<X\) of length \(k\) would satisfy \(\ell(x)\ge k-1\). Therefore, if

\[
L(X)=\max\{\ell(x):1\le x<X,\ x\ \mathrm{odd}\},
\]

then immediately

\[
\boxed{
x_{\min}(k)\ge X
\qquad\text{for every }k\ge L(X)+2.
}
\]

This is an exact inverse-floor certificate: no lattice enumeration and no inverse congruence solving is required. Equivalently, \(L(X)+1\) is the maximum coefficient stopping time among odd seeds below \(X\). This formulation is not new in the literature baseline: Hikawa independently uses the same finite-range maximum \(L(N)\), including the exact value \(L(72265)=135\) attained at \(35655\). Our scan reproduces that value exactly as positive-prefix length \(134\) plus one (`data/cst-positive-prefix-extremum-72266.json`). The additional computation here extends the extremal inverse-floor data much farther and couples it explicitly to lattice-path order statistics. Moreover, the maximum is usually attained by a seed whose failure word is itself an exact first-crossing word of length \(L(X)+1\), making the offset sharp.

The first scans used the exact arbitrary-precision parallel scanner `cst_positive_prefix_scan.py`. A fixed-width \(2048\)-bit scanner `cst_positive_prefix_fast.cpp` now performs the same comparisons exactly in this range: powers of three through weight \(1001\) fit in \(2048\) bits, while for seed bounds near \(10^{10}\) and cap \(1000\) the worst all-odd accelerated growth is below \(700\) bits, far inside the fixed width. It agrees exactly with the arbitrary-precision scanner through \(10^9\) and with the independent \(L(72265)\) literature value. Exact scans give

\[
\begin{array}{c|c|c|c}
X&L(X)&\text{argmax seed}&(\log_2X)/L(X)\\hline
10^3&80&703&0.12457\
10^4&80&1407&0.16610\
10^5&134&35655&0.12395\
10^6&175&626331&0.11389\
10^7&245&8088063&0.09491\
10^8&375&63728127&0.07087\
10^9&394&217740015&0.07588\
10^{10}&446&2788008987&0.07448\n10^{11}&546&12235060455&0.06693\
\end{array}
\]

In particular,

\[
\boxed{
x_{\min}(k)\ge10^{11}\qquad(k\ge548),
}
\]

while the seed \(12{,}235{,}060{,}455\) itself is the exact least realizer of a first-crossing word of length \(547\), weight \(345\), endpoint \(10{,}740{,}669{,}913\), and \(126\) maximal odd runs. Thus the transition at lengths \(547/548\) is exactly certified rather than statistical. Consolidated data are in `data/cst-positive-prefix-inverse-floor.json`; champion bits for the two largest cases are in `data/cst-positive-prefix-champion-1e10-bits.txt` and `data/cst-positive-prefix-champion-1e11-bits.txt`.

These extrema also measure clearance above the zero-defect non-descent roof. Because each champion is the smallest seed in the entire initial interval attaining its crossing length, it is a global minimum realizer for that length, not merely the minimum of one enumerated necklace. Exact comparison with \(q_0/D\) gives

\[
\begin{array}{c|c|c|c|c}
k&d&x_{\min}&\lfloor q_0/D\rfloor&x_{\min}/(q_0/D)\\hline
81&51&703&100&6.97\
135&85&35655&97&367.35\
246&155&8088063&145&55676.36\
395&249&217740015&222&976981.69\
447&282&2788008987&2384&1169336.05\
547&345&12235060455&597&20486135.83
\end{array}
\]

Artifact: `data/cst-positive-floor-champion-roof-clearance.json`. Thus the inverse-order-statistic floor is not merely exponential in abstraction; at the largest scanned length it already sits more than twenty million times above the exact maximum-memory non-descent threshold. This is strong finite evidence for the separation required by the realizer-floor target.

The same two computations combine into a large finite layer certificate. Since \(L(10^{11})=546\), every least realizer of crossing length \(k\ge548\) is at least \(10^{11}\). Exact incremental evaluation of the roof recurrence

\[
Q(d)=3Q(d-1)+2^{\lfloor(d-1)\log_2 3\rfloor}
\]

shows that the first weight for which \(q_0/D\ge10^{11}\) is \(d=190{,}537\), at length \(301{,}994\), where the quotient is \(710{,}220{,}447{,}737.6364\ldots\). Hence every layer \(10{,}001\le n\le190{,}535\) has \(q_0/D<10^{11}\), while its crossing length is far above \(548\). A hypothetical non-descender would need \(x\le q/D\le q_0/D<10^{11}\), contradicting the inverse floor. Therefore

\[
\boxed{
\text{CST descent is computationally certified through layer }n=190{,}535
\ \text{(weight }190{,}536\text{)}.
}
\]

Layers \(1\)–\(10{,}000\) are supplied by the direct small-seed verification artifacts; layers \(10{,}001\)–\(190{,}535\) by the inverse floor/roof combination. Certificate metadata and exact reproducible scanners are `data/cst-inverse-floor-layer-certificate.json`, `cst_inverse_layer_certificate.py`, and the fixed-width C++ verifier `cst_inverse_layer_scan.cpp`; the C++ scan rechecks the recurrence through the first crossing in about 2.1 seconds (`data/cst-inverse-layer-scan-190537.json`). The same verifier is sharp at the weight-\(400{,}000\) maximum: radius \(710{,}220{,}447{,}737\) first crosses at weight \(190{,}537\), while radius \(710{,}220{,}447{,}738\) has no crossing through weight \(400{,}000\) (`data/cst-inverse-layer-scan-400000-floorcheck.json`, `data/cst-inverse-layer-scan-400000.json`). This is independent of the Rozier–Terracol finite initial-value verification, though Hikawa's archived Research Note II already uses related candidate reductions and, after combining them with Rozier–Terracol, reports stopping-time equality much farther. The new feature here is the direct inverse-extremal scan as the large finite radius.

The radius has now been increased to the sharp weight-\(400{,}000\) roof maximum. A length-\(32\) modular sieve (`cst_positive_prefix_sieve.cpp`) rejects every residue whose first \(32\) parity prefixes are not coefficient-positive; its population is exactly the lattice-path count \(A_{32}=41{,}347{,}483\), independently confirming the permutation/count correspondence. Surviving residues are then re-scanned with exact \(2048\)-bit arithmetic. The exhaustive scan of odd seeds below

\[
X=710{,}220{,}447{,}738
\]

gives

\[
\boxed{L(X)=546,}
\]

again attained by \(12{,}235{,}060{,}455\); no new longer survivor appears in the entire interval from \(10^{11}\) to \(X\). The independent-placement interpretation of this plateau is quantitative rather than dramatic: at \(X\), the exact lattice-path model expects about \(3.15\) length-\(547\) survivors after the odd-density correction, so their complete absence is a moderate negative fluctuation (roughly \(e^{-3.15}\approx0.043\) under a Poissonized model), but still not by itself evidence against inverse-count scaling (`data/cst-positive-order-statistic-plateau.json`). The scan examined \(6{,}837{,}264{,}182\) sieve survivors and is recorded in `data/cst-positive-prefix-extremum-q0max400k.json`. Therefore every first-crossing realizer of length at least \(548\) is bounded below by \(X\). Since layer \(10{,}001\) already has length \(15{,}853\), and the exact roof scan proves \(q_0/D<X\) for every weight through \(400{,}000\), the inverse-floor/roof argument now gives

\[
\boxed{
\text{CST descent is computationally certified through layer }n=399{,}999
\ \text{(weight }400{,}000\text{)}.
}
\]

The combined certificate is `data/cst-inverse-floor-layer-certificate-400k.json`. This verification uses the exhaustive inverse scan instead of the Rozier–Terracol finite initial-value range; it is therefore an independent computational route to the same weight scale, though not a new asymptotic proof.

The roof scan has since been extended with no additional inverse-seed computation. At the same radius \(X=710{,}220{,}447{,}738\), the exact C++ recurrence audit finds no weight \(d\le1{,}000{,}000\) with \(q_0/D\ge X\) (`data/cst-inverse-layer-scan-1000000.json`). Consequently the inverse-floor/roof certificate now extends to

\[
\boxed{
\text{CST descent is computationally certified through layer }n=999{,}999
\ \text{(weight }1{,}000{,}000\text{)}.
}
\]

Artifact: `data/cst-inverse-floor-layer-certificate-1m.json`. The same scan has now been extended through weight \(2{,}000{,}000\), again with no crossing of the radius (`data/cst-inverse-layer-scan-2000000.json`), so the certified range was weight \(2{,}000{,}000\) / layer \(1{,}999{,}999\) (`data/cst-inverse-floor-layer-certificate-2m.json`).

The rigorous rotation-interval certificates described in the next section now extend the same inverse-floor/roof argument dramatically, again with no additional inverse-seed computation. The exact integer scan covers weights through \(2{,}000{,}000\), and the conservative fixed-point interval scan covers every weight from \(2{,}000{,}001\) through \(10{,}781{,}273\). At the next weight the rigorous point lower enclosure crosses the same radius. Therefore

\[
\boxed{
\text{CST descent is computationally certified through layer }n=10{,}781{,}272
\ \text{(weight }10{,}781{,}273\text{)}.
}
\]

The combined certificate is `data/cst-inverse-floor-layer-certificate-10781273.json`. It is sharp at the weight grid for this radius: weight \(10{,}781{,}274\) / layer \(10{,}781{,}273\), of length \(17{,}087{,}915\), is exactly the first roof-crossing weight, so the same inverse radius \(X\) cannot certify any further layer by itself.

The roof quotient itself simplifies dramatically. Writing \(\alpha=\log_2 3\) and \(\{u\}\) for fractional part, the roof recurrence gives the normalized memory as a finite rotation sum

\[
M_d=\frac{q_0}{3^d}
 =\sum_{j=0}^{d-1}2^{-\alpha-\{j\alpha\}},
\qquad
\delta_d=\frac{2^k-3^d}{3^d}
 =2^{1-\{d\alpha\}}-1,
\qquad
\boxed{\frac{q_0}{D}=\frac{M_d}{\delta_d}.}
\]

This identity is exact, not an approximation. It replaces the exponentially large integer quotient by a Birkhoff sum over an irrational rotation and a terminal Diophantine gap. Spot checks against the exact integer recurrence agree at weights \(10,51,85,345\), and an exploratory double-precision scan reproduces the peak near weight \(190{,}537\). The continued-fraction convergent data explain the scale: the sharp convergent is

\[
\frac{301994}{190537},
\]

and the next convergent denominator is \(10{,}590{,}737\) because the next partial quotient is \(55\). Thus the weight-\(190{,}537\) peak and its small multiples dominate a very long interval. Numerically the multiples \(190537,381074,571611,762148,952685\) have slowly decreasing roof quotients near \(7.10\times10^{11}\), but the double scan is not yet a proof because the terminal gaps are only \(10^{-7}\)–\(10^{-8}\). This motivated the rigorous fixed-point/interval rotation scan through the intervening weights described below.

A first fixed-point rotation scan has now been implemented (`cst_roof_rotation_scan.cpp`). It computes fractional parts of \(d\alpha\) by exact multiplication of a \(256\)-bit floor approximation to \(\alpha\) modulo \(2^{256}\), accumulates the rotation memory by Kahan-compensated long-double arithmetic, and evaluates the terminal gaps after exactly complementing the high fractional bits. Through weight \(12{,}000{,}000\) it finds no crossing of the radius before the next upper convergent

\[
d=10{,}781{,}274,\qquad k=17{,}087{,}915,
\]

where the estimated quotient jumps to approximately \(2.12366\times10^{14}\). Before that crossing, the largest quotient after weight \(2{,}000{,}000\) is only approximately \(710{,}218{,}098{,}938.76\) at weight \(2{,}095{,}907\), about \(3.3\times10^{-6}\) below the radius. The closest value overall remains the already exactly certified weight-\(190{,}537\) peak. Thus the numerical scan predicts first crossing exactly at \(10{,}781{,}274\), with a large safety margin for every intervening weight above \(2{,}000{,}000\). Artifact: `data/cst-roof-rotation-scan-12m-summary.json`. The numerical extension has since been superseded by the rigorous fixed-point interval certificate described next.

The rigorous version is `cst_roof_interval_scan.cpp`, together with the generated table `cst_roof_interval_constants.inc`. It uses the exact rotation identity rather than the giant-integer recurrence, but unlike the padded floating-point scans every rounding direction is explicit integer interval arithmetic. Fractional parts of \(d\alpha\) are computed modulo \(2^{256}\) from the verified integer \(\lfloor\alpha2^{256}\rfloor\). At weight at most \(10{,}781{,}273\), the propagated approximation error is below \(9.32\times10^{-71}\), while each fractional part is padded symmetrically by two fixed-\(2^{-63}\) units. The exponentials \(2^{-x}\) are evaluated as products of conservative lower/upper bit-factor intervals; memory terms use upper endpoints and ceiling division by \(3\); block prefix sums are exact unsigned 128-bit integers; the terminal factor \((1-u)/u\) uses an upper endpoint for \(u\) and rounds down. Quotient overflow or an unresolvably small terminal gap saturates upward rather than being skipped. Thus the production decision path uses no floating-point arithmetic.

The implementation was checked against exact integer roof ceilings for every weight \(1\) through \(5000\), using block sizes \(1,7,16,4096\): all \(20{,}000\) upper integers dominated the corresponding exact ceilings, with no missing weights. The production scan was likewise invariant across block sizes \(1,7,4096\). Its result through the tail range is

\[
\max_{2{,}000{,}001\le d\le10{,}781{,}273}
\left\lceil \operatorname{upper}\left(\frac{q_0(d)}{2^k-3^d}\right)\right\rceil
=710{,}218{,}098{,}945,
\]

attained as an upper certificate at weight \(2{,}095{,}907\), with no upper interval reaching the radius \(X=710{,}220{,}447{,}738\). The integer margin below the radius is

\[
710{,}220{,}447{,}738-710{,}218{,}098{,}945=2{,}348{,}793.
\]

Combining this rigorous tail scan with the exact big-integer scan through weight \(2{,}000{,}000\) (`data/cst-inverse-layer-scan-2000000.json`) gives the finite roof certificate

\[
\boxed{\frac{q_0(d)}{2^k-3^d}<X\qquad(1\le d\le10{,}781{,}273).}
\]

The complete machine-readable certificate, including implementation hashes, endpoint-padding checks, block-invariance checks, and exact small-weight validation metadata, is `data/cst-roof-interval-certificate-10781273.json`. Consequently the exact big-integer audit through the next upper convergent is confirmatory rather than necessary for the finite roof statement.

The point enclosure `cst_roof_interval_point.cpp` completes the crossing determination at the next weight. It computes lower as well as upper fixed-\(2^{-63}\) memory sums and lower/upper terminal-gap endpoints at \(d=10{,}781{,}274\). The exact integer comparison is

\[
\operatorname{mem}_{\mathrm{lo}}
>
X\,\delta_{\mathrm{hi}},
\]

so the rigorous lower bound \(\operatorname{mem}_{\mathrm{lo}}/\delta_{\mathrm{hi}}\) already exceeds the radius; numerically the enclosed quotient is approximately \(2.12366\times10^{14}\). No floating-point rounding enters this inequality. Combining the point lower certificate with the tail upper certificate therefore gives

\[
\boxed{
\frac{q_0(d)}{2^k-3^d}<X\quad(1\le d\le10{,}781{,}273),
\qquad
\frac{q_0(d)}{2^k-3^d}>X\quad\text{at }d=10{,}781{,}274.
}
\]

Thus the first roof crossing at radius \(X=710{,}220{,}447{,}738\) is certified exactly at weight \(10{,}781{,}274\) (layer \(10{,}781{,}273\), length \(17{,}087{,}915\)). The point artifact is `data/cst-roof-first-crossing-certificate-10781274.json`.

As an intermediate verification layer, `cst_roof_rotation_certify.cpp` repeats the scan with explicit conservative inflation of the memory sum and terminal gap. The fractional-part fixed-point error is below \(10^{-60}\) for this range; long-double conversion, elementary-function, and compensated-summation errors are padded at the much larger \(10^{-10}\) relative scale. After weight \(2{,}000{,}000\), the largest inflated tail quotient through \(10{,}781{,}273\) is approximately

\[
710{,}218{,}099{,}153.83,
\]

still below the radius \(710{,}220{,}447{,}738\), and the padded scan reports no tail crossing (`data/cst-roof-rotation-certified-tail-10781273.jsonl`). This remains useful independent corroboration, but as a proof it is superseded by the exact interval certificate.

The rotation filter has also been ported to dependency-free Rust (`cst_roof_rotation.rs`). Rust lacks x87 `long double`, so the port uses `f64` with larger explicit pads; even after that conservative inflation, its maximum tail upper value through \(10{,}781{,}273\) is approximately \(710{,}218{,}101{,}202.53\), leaving more than \(2.34\) million below the radius (`data/cst-roof-rotation-rust-certified-tail-10781273.jsonl`). Thus the numerical tail certificate is robust to the precision difference between the two implementations.

This dual formulation also clarifies the missing asymptotic theorem. For a fixed length \(L\), the input-parity inversion map modulo \(2^L\) is a permutation. Hence the number of seeds in a complete residue system whose first \(L\) parity bits remain coefficient-positive is exactly the lattice-path count \(A_L\) of positive binary prefixes. The realizer-floor problem is therefore the extremal placement problem for these rare lattice-path residues: do they avoid the initial interval \([1,X)\) for anomalously long, or does their first occurrence follow the inverse-count scale? Empirically, the maximizing seeds above all have odd density very close to the critical density \(1/\log_2 3\approx0.63093\), and at \(X=10^8\) the observed survival tail agrees with the exact lattice-path expectation within a few percent through length \(300\).

A crude inverse-count reference is the length at which the expected number of length-\(L\) survivors drops through one. After the odd-residue factor-of-two correction, for \(X=10^9,10^{10},10^{11}\) those reference lengths are \(404,464,526\), compared with observed maxima \(394,446,546\). Thus the first two large scans are close to inverse-count scaling but not centered exactly on it, while the \(10^{11}\) scan is a positive extremal fluctuation: about \(0.479\) length-\(546\) survivors were expected under independent placement. This supports the exponential inverse-count scale, but not a sharp universal constant; extremal fluctuations remain substantial. The corrected survival-tail comparison at \(X=10^9\) is much stronger than the raw periodicity check: observed counts agree with the exact odd-density expectation within a few tenths of a percent through length \(200\). After normalizing by the binomial sampling scale \(\sqrt{\lambda}\), most deviations through length \(394\) are order-one; the only excursion above \(2\) is a deficiency at length \(150\) with \(z\approx-2.30\). Thus even the genuinely nonperiodic placement regime currently looks statistically consistent with near-uniform residue placement rather than systematic initial-interval avoidance (`data/cst-positive-survival-tail-crossover-analysis.json`).

The average side of this order-statistic problem has an exact large-deviation rate. Write

\[
\rho=\frac1{\log_2 3}\approx0.6309297536
\]

for the critical odd-step density and let \(A_L\) count binary words of length \(L\) all of whose prefixes satisfy coefficient positivity. Uniformly random input bits give a lattice walk \(S_t\), and

\[
\frac{A_L}{2^L}
=
\Pr\{S_t>\rho t\ \text{for }1\le t\le L\}.
\]

The terminal event alone has binary Chernoff rate

\[
D_2(\rho\|1/2)=1-h_2(\rho)\approx0.0500444728,
\qquad
h_2(\rho)\approx0.9499555272.
\]

Conversely, after tilting the walk to any slope \(\rho+\epsilon\), there is positive probability of remaining above the boundary for the entire horizon; the change-of-measure cost is \(D_2(\rho+\epsilon\|1/2)\). Letting \(\epsilon\downarrow0\) gives the standard positive-lattice-path large-deviation theorem

\[
\boxed{
A_L=2^{L(1-D_2(\rho\|1/2)+o(1))},
\qquad
\frac{2^L}{A_L}=2^{(0.0500444728+o(1))L}.
}
\]

This is not merely a randomness heuristic: because input-parity inversion modulo \(2^L\) is a permutation, \(A_L\) is the exact number of residue classes in a complete block whose length-\(L\) parity prefix is coefficient-positive. Since coefficient positivity forces an odd first bit, these are odd residue classes; their density among odd seeds is therefore \(A_L/2^{L-1}\), with mean odd-seed spacing \(2^{L-1}/A_L\). This factor of two does not change any exponent, but it does change finite order-statistic expectations. It is also the same exponential tail phenomenon appearing in Terras's classical stopping-time density theorem. Exact dynamic-programming counts through length \(1000\) are in `data/cst-positive-prefix-counts.json` (`cst_positive_paths.py`). Their finite rates decrease from \(0.1647\) at length \(50\) to \(0.06158\) at length \(1000\), moving toward the asymptotic value \(0.050044\).

Per unit of layer weight \(d\approx\rho L\), the same exponent is \(D_2(\rho\|1/2)/\rho=(\log_2 3)D_2(\rho\|1/2)\approx0.0793186\), exactly the mean-spacing rate in equation (69). Thus the lattice-enumeration budget and the positive-prefix survival budget are two coordinates of the same large-deviation phenomenon.

Thus the inverse-count scale is already rigorously exponential. The remaining realizer-floor problem is exactly a placement problem for these rare residue classes:

\[
\boxed{
\text{prove that the first positive-prefix residue in the initial interval occurs near the inverse-count scale.}
}
\]

Even a much weaker lower bound with any positive exponential rate would suffice for the finite-layer reduction. The strong order-statistic form predicts exponent \(D_2(\rho\|1/2)\); the proof requirement is only some positive exponent.

A new exact order-statistic census makes the placement mechanism visible without upward seed censoring. The Rust scanner `cst_positive_residue_order.rs` enumerates the lattice-positive parity words themselves, decodes each inverse residue \(x\equiv-q3^{-w}\pmod{2^L}\), and retains the smallest residues. Its populations agree exactly with the independent positive-path dynamic program at every length \(21\le L\le40\). The exact minimum remains \(27\) throughout this range because seed \(27\) has positive-prefix lifetime \(58\). Thus the inverse floor is initially governed by finite-lived exceptional record holders, not by the continuum spacing scale. At length \(40\), for example, the mean positive-residue spacing in integer coordinates is \(171.72\) (equivalently \(85.86\) in odd-seed index units), while the first exact residues are

\[
27,31,47,63,71,91,103,703,1055,1407,\ldots
\]

The seeds \(27,31,47,63,71,91,103\) have exact positive lifetimes \(58,55,53,53,50,44,41\), respectively. The next survivors \(703,1055,1407\) have lifetimes \(80,79,80\). Consequently inverse-floor growth is a record-extinction process: small residue classes persist until their coefficient-positive trajectories fail, after which larger record holders take over. This is precisely the placement obstruction in concrete form. Independent-order statistics are a useful mean model, but any proof must explain the deterministic lifetime distribution of these exceptional small classes. Artifact: `data/cst-positive-residue-order-census-21-40.json`. The normalized lower-tail gaps are also close to the independent exponential-spacing model: at length \(40\), using the integer-coordinate mean spacing, the first \(99\) consecutive gaps have mean \(0.99973\) and variance \(0.96599\), compared with model values \(1\) and \(1\) (`data/cst-positive-residue-order-tail-analysis.json`).

The record-extinction picture now has an exact inverse-floor transition table. A fixed-width parallel scanner (`cst_inverse_floor_small.cpp`) records the least survivor at every positive-prefix length. Because every smaller seed is scanned exhaustively, the resulting minima are exact rather than censored. Through the length-\(245\) regime the transitions are

\[
\begin{array}{c|c}
L&m(L)\ \hline
1&1\
2&3\
4&7\
7&27\
59&703\
81&10087\
105&35655\
135&270271\
164&362343\
165&381727\
173&626331\
176&1027431\
183&1126015\
224&8088063\
246&13421671\
287&20638335\
292&26716671\
298&56924955\
308&63728127\
376&217740015\
395&1200991791\
398&1827397567\
433&2788008987
\end{array}
\]

Thus the floor is constant for long intervals and then jumps discontinuously when the current record holder dies. The striking gap \(27\mapsto703\) at length \(59\) is not an artifact of scan censoring: there is no odd seed below \(703\) with positive-prefix length \(59\). Likewise \(m(81)=10087\), even though \(703\) is the celebrated length-\(80/81\) champion. The scan through \(10^8\) completes the exact floor through length \(375\), where \(63{,}728{,}127\) is the sole remaining survivor below that bound. The scan through \(10^9\) adds exactly one further transition, \(m(376)=217{,}740{,}015\), and completes the exact floor through length \(394\) (`data/cst-positive-inverse-floor-transitions-1e9-summary.json`). The scan through \(10^{10}\) adds \(m(395)=1{,}200{,}991{,}791\), \(m(398)=1{,}827{,}397{,}567\), and \(m(433)=2{,}788{,}008{,}987\), completing the exact floor through length \(446\) (`data/cst-positive-inverse-floor-transitions-1e10-summary.json`).

The transition points also give the first direct empirical measurement of inverse-floor growth. Using the integer-coordinate mean spacing \(2^{L}/A_L\), the floor is typically a small multiple of that spacing rather than a power-law outlier: after the early exceptional regime, most ratios lie between about \(2\) and \(10\), falling to \(0.63\) at the length-\(376\) transition. The odd-seed index spacing \(2^{L-1}/A_L\) is the appropriate unit for survivor-count expectations, while the integer-coordinate spacing is the appropriate unit for the numerically recorded residues themselves. A least-squares fit of \(\log_2 m(L)\) at the transition points with \(L\ge100\) gives slope

\[
0.04753\ \text{bits/step},
\]

already close to the inverse-count large-deviation exponent \(0.05004447\). This is not evidence for a sharp constant-order minimum—the record-extinction fluctuations are large—but it is the strongest exact finite evidence yet that the inverse floor grows with the predicted positive exponential rate. Artifact: `data/cst-positive-inverse-floor-transition-analysis-1e10.json`.

### Exact Fourier access to inverse-residue placement

The placement problem also has a much more tractable exact Fourier formulation. Since

\[
x(\boldsymbol\alpha)\equiv-\sum_{i=1}^w2^{\alpha_i}3^{-i}\pmod{2^L},
\]

a root-of-unity sum over coefficient-positive words is a weighted lattice-path sum. Tracking only the current length and odd weight therefore computes any Fourier coefficient in \(O(L^2)\) operations, without enumerating the exponentially many positive words. The implementation `cst_positive_fourier.py` was validated exactly against brute-force enumeration at small lengths, and `cst_positive_fourier_highprecision.py` uses high-precision arithmetic to control catastrophic cancellation.

The first nontrivial mode exhibits strong arithmetic cancellation. At lengths \(25,30,55,60\) (and many others) the frequency-one coefficient vanishes to more than \(90\) digits, evidently an exact zero rather than numerical noise. At nonzero lengths the coefficient is typically far below the square-root cancellation scale. The zero lengths through \(80\) are

\[
11,14,17,19,22,25,28,30,33,36,38,41,44,47,49,52,55,57,60,63,66,68,71,74,76,79.
\]

The exact zeros have a rigorous pairing explanation. Adding \(2^{L-1}\) to a seed leaves its first \(L-1\) parity bits unchanged and toggles the final bit. Every positive word ending in \(0\) is therefore paired with the corresponding positive word ending in \(1\), and their inverse residues differ by \(2^{L-1}\); at odd Fourier frequency their contributions cancel. The only possibly unpaired words are critical-weight words ending in \(1\), satisfying \(3^{w-1}<2^L<3^w\). Such a word can have a positive length-\((L-1)\) prefix only when

\[
\left\{\frac{L}{\log_2 3}\right\}<\frac{1}{\log_2 3}.
\]

Consequently, for every odd frequency \(a\),

\[
\boxed{
\left\{\frac{L}{\log_2 3}\right\}>\frac{1}{\log_2 3}
\quad\Longrightarrow\quad
\sum_{\boldsymbol\alpha\text{ positive}}
e^{2\pi i a x(\boldsymbol\alpha)/2^L}=0.
}
\]

The observed zero lengths through \(80\) satisfy this criterion with no exceptions (`data/cst-positive-fourier-zero-theorem-check.json`). Thus the nonzero Fourier coefficients are exactly a critical-boundary cocycle: when the final-bit sector is nonempty, cancellation is governed by the lattice large-deviation boundary rather than by bulk randomness. In fact the surviving critical sector is precisely the first-crossing population. Every positive word of weight greater than the minimum admissible weight cancels with its final-bit partner; the unpaired minimum-weight words ending in \(1\) are exactly the usual first-crossing lattice words. Exact dynamic-programming counts confirm this identity: at length \(40\), for example, the minimum-weight terminal-one count is \(820{,}236{,}724\), equal to the independently scanned first-crossing population. Consequently the inverse-residue Fourier problem is not diluted by higher-weight extensions:

\[
\boxed{
\sum_{\boldsymbol\alpha\text{ positive}}e^{2\pi i a x(\boldsymbol\alpha)/2^L}
=
\sum_{\boldsymbol\alpha\text{ first-crossing}}e^{2\pi i a x(\boldsymbol\alpha)/2^L}
\qquad(a\ \mathrm{odd}).
}
\]

This is a substantial exact reduction of the placement problem to the same first-crossing boundary words appearing in the negative-beta census. Artifact: `data/cst-positive-fourier-critical-counts-1-80.json`. This is a new concrete route toward discrepancy bounds for positive inverse residues. After the exact reduction, the correct random-cancellation benchmark is \(\sqrt{F_L}\), where \(F_L\) is the first-crossing population, rather than \(\sqrt{A_L}\). Through length \(80\), frequency-one magnitudes divided by \(\sqrt{F_L}\) have mean \(0.447\) and maximum \(3.257\), attained at length \(51\) (`data/cst-positive-fourier-mode1-firstcrossing-scaling-10-80.json`). Small odd frequencies \(3,5,7,9\) show the same order-one behavior (`data/cst-positive-fourier-small-odd-frequencies-10-80.json`). The extension through length \(150\) is stronger still: for lengths \(81\)–\(150\), frequency-one scaled coefficients have mean \(0.088\) and maximum \(0.879\), while frequency three has mean \(0.092\) and maximum \(1.004\) (`data/cst-positive-fourier-modes-81-150.json`). Thus the first Fourier modes remain consistent with random-level square-root cancellation even when the exact pairing zero does not apply.

The odd-frequency reduction is only one dyadic layer of the full spectrum. Even frequencies retain the paired bulk and obey an exact parent-multiplicity recursion. If \(P_L\) denotes the positive length-\(L\) words and \(w(V)\) is the weight of a length-\((L-1)\) parent, then

\[
\boxed{
S_L(2c)
=
\sum_{V\in P_{L-1}}
\left(
\mathbf 1_{3^{w(V)+1}\ge2^L}
+
\mathbf 1_{3^{w(V)}\ge2^L}
\right)
e^{2\pi i c x_{L-1}(V)/2^{L-1}}.
}
\]

Thus even modes are weighted Fourier sums at half the dyadic precision. The two indicators are the numbers of positive one-bit children, so the full spectrum has a multiscale dyadic transfer structure rather than a single random-cancellation mechanism. This recursion is validated exhaustively at small lengths in `data/cst-positive-fourier-even-recursion.json`.

More generally, frequencies with large \(2\)-adic valuation are exact coarse-prefix modes. If \(a=2^{L-r}c\), then \(e^{2\pi i a x/2^L}=e^{2\pi i c x/2^r}\) depends only on the first \(r\) input-parity bits. Since inverse inversion is a permutation modulo every dyadic modulus,

\[
\boxed{
S_L(2^{L-r}c)
=
\sum_{V\in P_r} C_L(V)e^{2\pi i c x_r(V)/2^r},
}
\]

where \(C_L(V)\) is the number of positive length-\(L\) continuations of the fixed prefix \(V\). Consequently coarse modes are not expected to look random: they measure the fixed-prefix completion weights of the lattice renewal process. This factorization is validated in `data/cst-positive-prefix-completion.json`.

The leading example is already visible modulo \(8\). Lattice positivity forces every positive word to begin `11`, so every inverse residue is \(3\pmod4\). The mod-\(8\) mode at frequency \(2^{L-3}\) therefore measures the completion imbalance between prefixes `110` and `111`. At length \(300\),

\[
\frac{C_{300}(110)}{A_{300}}=0.16164879967533616,
\qquad
\frac{C_{300}(111)}{A_{300}}=0.8383512003246638,
\]

so

\[
\frac{|S_{300}(2^{297})|}{A_{300}}
=
\frac{C_{300}(111)-C_{300}(110)}{A_{300}}
=
0.6767024006493277,
\]

exactly matching the independent broad-spectrum computation. The ratio \(C_{300}(111)/C_{300}(110)\) is \(5.186250699098614\). This large coarse coefficient is therefore a deterministic early-prefix renewal bias, not evidence against fine-scale uniform placement. Conversely, the sampled modes with bounded \(2\)-adic valuation—including the largest odd character modulo the relevant odd-index lattice—remain at or below square-root scale relative to the total positive population through length \(300\) (`data/cst-positive-fourier-spectrum-sample.json`). The correct discrepancy problem now separates into (i) exact fixed-prefix renewal weights and (ii) fine-scale cancellation around those weights.


The completion weights have a still sharper state reduction. If two actually positive prefixes have the same length \(r\) and the same weight \(w\), then they have exactly the same number of positive length-\(L\) completions. Indeed, every future lattice inequality \(3^{w+b_t}\ge2^{r+t}\) depends only on the accumulated weight at the end of the prefix, not on where its ones occurred. Write \(F_L(r,w)\) for this common completion count. The exact backward recurrence is

\[
\boxed{
F_L(r,w)=
\mathbf 1_{3^w\ge2^{r+1}}F_L(r+1,w)
+
\mathbf 1_{3^{w+1}\ge2^{r+1}}F_L(r+1,w+1),
}
\]

with \(F_L(L,w)=1\). The normalized quantities

\[
\mu_{L,r}(V)=\frac{C_L(V)}{A_L}
\]

are therefore exactly cylinder-consistent: the masses of the valid one-bit children of a prefix sum exactly to the parent mass. Because dyadic inversion is a permutation modulo every \(2^r\), these prefix cylinders are simultaneously inverse-residue cylinders. Thus the finite-length positive inverse residues induce a compatible Markov measure on the \(2\)-adic inverse-residue tree (`data/cst-positive-completion-measure.json`; zero cylinder-consistency failures through prefix depth \(8\) and length \(2000\)).

This changes the null model for placement. Positive inverse residues should not be expected to approach the uniform measure modulo fixed powers of two. They must instead be compared with the nonuniform completion measure. At length \(2000\), for example,

\[
\mu_{2000,3}(3\bmod8)=0.16002253242759717,
\qquad
\mu_{2000,3}(7\bmod8)=0.8399774675724029,
\]

while the other six residue classes modulo \(8\) have mass zero. At modulus \(32\), the three weight-four prefixes have exactly equal masses \(0.16002253242759717\) at residues \(7,15,27\), and the remaining mass \(0.519932403\) lies at residue \(31\). These plateaus are exact consequences of the length/weight state reduction. Uniformity modulo \(2^r\) is therefore the wrong benchmark even before fine-scale randomness is considered.

The same recurrence defines a finite-horizon \(h\)-transformed renewal chain. Whenever a child is lattice-valid, set

\[
q_L(r,w;b)=\frac{F_L(r+1,w+b)}{F_L(r,w)},\qquad b\in\{0,1\}.
\]

The two valid probabilities sum exactly to one. At a critical boundary state the zero child is invalid and the one child is forced; after sufficient uplift both children become random. Numerically, deep-uplift zero probabilities move toward the critical Cramér-tilted reference

\[
1-\frac1{\log_2 3}=0.36907024642854247\ldots,
\]

although finite-horizon corrections remain visible through length \(3000\) (`data/cst-positive-htransition-measure.json`). The exact finite-\(L\) chain is rigorous; what remains open is the limiting renewal/Gibbs theorem needed to make the \(L\to\infty\) measure and its mixing properties unconditional. The convergence of \(C_L(111)/C_L(110)\) from \(5.059102899539778\) at length \(100\) to \(5.259915524565\) at length \(20{,}000\) is strong evidence for such a limit, with a numerical \(1/L\)-correction extrapolation near \(5.26113\), but it is not yet a proof (`data/cst-positive-completion-ratio-extended.json`).

Consequently the placement problem now has a precise probabilistic formulation: prove mixing and small-scale cancellation for the inverse-residue additive functional under this lattice-renewal measure, relative to its exact nonuniform coarse cylinders. Random-like cancellation of bounded-valuation modes is evidence for the mixing part; it does not contradict, and cannot override, the exact coarse-prefix measure.


The first conditional computation supports exactly that separation. For a fixed positive prefix \(p\), let \(S_L^{(p)}(a)\) be the inverse-residue Fourier sum restricted to positive completions of \(p\), and let \(C_L(p)\) be their number. The fixed prefix contributes only one overall phase, so the same lattice DP computes the conditional sum. High-precision computation through length \(300\) for prefixes `110`, `111`, and `1111`, frequencies \(1,2,3,4\), gives

\[
\max_{p,a,L}
\frac{|S_L^{(p)}(a)|}{\sqrt{C_L(p)}}
<
0.063,
\]

and at length \(300\) every tested conditional coefficient is below \(1.5\times10^{-4}\) in the same square-root normalization (`data/cst-positive-fourier-conditional.json`). Thus the large coarse measure does not cascade into detectable low-frequency clustering inside the cylinders tested: after conditioning on the exact prefix class, the completions still exhibit strong cancellation. This is numerical evidence, not a theorem, but it is precisely the conditional mixing behavior required for fine-scale inverse-residue placement.

The fixed low residue classes also create exact frequency aliases. Every positive inverse residue is odd, so for every integer frequency \(a\),

\[
\boxed{
S_L(2^{L-1}-a)=-\overline{S_L(a)}.
}
\]

The stronger forced congruence \(x\equiv3\pmod4\) gives

\[
\boxed{
S_L(2^{L-2}+a)=e^{3\pi i/2}S_L(a)=-iS_L(a).
}
\]

Thus neither the largest odd frequency below \(2^{L-1}\) nor the dyadic edge frequency \(2^{L-2}+1\) is independent evidence about fine-scale placement: their magnitudes are forced to equal the frequency-one magnitude. Both identities are validated numerically in `data/cst-positive-fourier-alias.json`. Genuine intermediate-scale information must instead use frequency families whose \(2\)-adic valuation and odd part are both allowed to scale.

A first such intermediate scan uses frequencies of magnitude about \(2^{L/2}\), frequencies near the inverse-population scale \(2^{0.95L}\), and frequencies with valuation proportional to \(L\). Odd-frequency magnitudes are normalized by \(\sqrt{F_L}\), because the final-bit pairing removes the paired bulk exactly; bounded-valuation even frequencies are normalized by \(\sqrt{A_L}\). On the original selected lengths through \(300\), almost all mid-scale coefficients are far below square-root scale, with one isolated maximum \(2.227\sqrt{F_L}\) at length \(149\) (`data/cst-positive-fourier-intermediate.json`). A second scan avoids those selected lengths and instead uses \(L=101,123,151,173,211,241,293,299\). There every nonvanishing tested mode is below \(0.267\) of its appropriate square-root scale, and all but one are below \(0.062\) (`data/cst-positive-fourier-intermediate-extended.json`). Lengths \(101,293,299\) have zero first-crossing population, so their odd modes vanish exactly by the pairing theorem; their even modes remain small.

The modes with valuation proportional to \(L\) behave differently. Frequencies such as \(3\,2^{L/4}\) and \(3\,2^{L/3}\) remain far above the random square-root floor when that floor is normalized by \(A_L\), even though their normalized magnitudes \(|S_L(a)|/A_L\) decay rapidly. This is exactly the predicted renewal-measure effect at linearly growing prefix depth. It is not presently evidence of local clustering: those modes still probe coarse inverse cylinders, just at depth proportional to \(L\). The sharp open problem is therefore conditional cancellation inside cylinders whose prefix length itself grows with \(L\).

The first growing-cylinder experiment sharpens the problem further. Conditional inverse-residue Fourier magnitudes also depend only on the prefix length and weight, not on the arrangement of its ones. Indeed, the prefix contributes one fixed overall phase; thereafter both lattice validity and the inverse-residue increment of a new one bit depend only on the current accumulated weight. Thus, up to a phase, there is a single conditional Fourier sum \(S_L(r,w;a)\) for every positive prefix in state \((r,w)\). The final-bit pairing also survives conditioning. If \(F_L(r,w)\) denotes the number of critical length-\((L-1)\) completions of weight \(\lceil L/\log_2 3\rceil-1\), then \(F_L(r,w)\) is the correct odd-frequency square-root population inside that cylinder; even frequencies retain the full completion count \(C_L(r,w)\).

A scan of every reachable weight state at prefix length \(r=L/2\), for \(L=80,149,186,262,300\), used low frequencies, suffix-mid frequencies of size about \(2^{(L-r)/2}\), and density-matched frequencies of size comparable to \(C_L(r,w)\) (`data/cst-positive-fourier-weight-state.json`). The density modes are the first ones whose wavelengths are of order the conditional mean spacing. The outcome is favorable but nuanced:

- valuation-one density and mid modes remain small: their maxima over all scanned states are \(0.182\) and \(0.0589\), respectively, of the full conditional square-root scale;
- odd modes show order-one random-scale fluctuations, not exponential growth: maxima are \(1.81\) for frequency one, \(1.58\) for suffix-mid, and \(1.41\) for density-scale frequencies, each normalized by the correct conditional critical population;
- the largest mid-scale odd maximum at length \(186\) occurs in an extreme uplift cylinder of aggregate mass only \(1.8\times10^{-23}\);
- for density-scale odd modes, the maxima by length are \(1.41,1.02,0.215,0.156,0.024\) at \(L=80,149,186,262,300\), while the completion-mass-weighted means are \(0.110,0.438,0.129,0.057,0.0064\).

Length \(149\) is genuinely an exact rational-Dyck layer, and its mass-weighted conditional odd-frequency statistics are elevated relative to immediate neighbors. A dedicated adversarial scan, however, refutes the stronger hypothesis of a persistent rational-Dyck Fourier-amplification family: the largest observed density-scale coefficient in the comparison is \(3.925\sqrt F\) at ordinary length \(64\), while exact-record length \(233\) is not anomalous (`data/cst-positive-fourier-weight-state-dyck-compare.json`, `EXCEPTIONAL_LAYER_ANALYSIS.md`). Thus length \(149\) remains arithmetically special but no exceptional Fourier mechanism is presently established. The precise open theorem remains a uniform mixing bound for the nonstationary weight-state transfer operator, with explicit dependence on frequency, renewal depth, prefix weight, and conditional population; finite scans cannot supply such a theorem.




The computation has now been extended at 160-digit precision through length \(300\) for frequencies \(1\) and \(3\) (`cst_positive_fourier_extend_151_300.py`, artifact `data/cst-positive-fourier-modes-151-300.json`). Lengths with empty first-crossing population are exact zeros by the pairing theorem and were not recomputed numerically. Among the \(95\) nonzero lengths in \(151\le L\le300\), the largest scaled coefficient is only

\[
0.18950759298131806
\]

(frequency \(1\), length \(186\)), and the mean scaled magnitude is \(0.01658\). At length \(300\), where

\[
F_{300}=6{,}206{,}542{,}678{,}025{,}330{,}760{,}041{,}752{,}690{,}001{,}599{,}487{,}835{,}420{,}188{,}604{,}033{,}597{,}109{,}748{,}906{,}463{,}205{,}053{,}156{,}170{,}491,
\]

the frequency-one and frequency-three scaled magnitudes are only \(6.91\times10^{-5}\) and \(3.11\times10^{-5}\), respectively. A noisy power-law fit over lengths \(81\)–\(300\) gives

\[
|S_L(a)|\approx F_L^{\beta},\qquad
\beta\approx0.466\ (a=1),\qquad
\beta\approx0.462\ (a=3),
\]

below the random square-root exponent \(1/2\) (`data/cst-positive-fourier-scaling-analysis-81-300.json`). This should not yet be interpreted as an asymptotic exponent theorem: the fit residuals are large and Diophantine length-to-length fluctuations dominate. It does, however, rule out any visible low-frequency obstruction to uniform placement through length \(300\). The caveat is equally important: low modes measure only coarse uniformity. Initial-interval placement requires control of high-frequency modes or an independent small-scale discrepancy mechanism.

### 9.12 Exact rational-Dyck counts and the terminal dyadic-boundary cascade

The lattice-path count becomes exact on the sharp semiconvergent layers. Let a binary word have \(z\) zeroes and \(w\) ones in a proper prefix. Chord positivity for the endpoint \((k,d)\) is

\[
wk>td
\quad\Longleftrightarrow\quad
w(k-d)>zd,
\tag{74}
\]

where \(t=z+w\). For coprime \((k,d)\), the rational cycle lemma counts these positive paths exactly as

\[
\frac1k\binom{k}{d}.
\tag{75}
\]

Coefficient positivity is instead

\[
3^w>2^t
\quad\Longleftrightarrow\quad
\frac{t}{w}<\alpha,
\qquad \alpha=\log_2 3.
\tag{76}
\]

Since \(k/d>\alpha\), the coefficient boundary is stronger. If \(k/d\) is a sufficiently good upper semiconvergent, however, no lattice ratio \(t/w\) with \(0<t<k\) lies in the narrow strip

\[
\alpha<\frac{t}{w}<\frac{k}{d}.
\tag{77}
\]

There is a simple record-approximation proof of strip emptiness. Put

\[
\epsilon_d=k-d\alpha>0.
\tag{77a}
\]

If a proper prefix were chord-positive but coefficient-crossing, then

\[
\alpha<\frac{t}{w}<\frac{k}{d},
\]

so

\[
0<t-w\alpha<w\left(\frac kd-\alpha\right)=\frac{w\epsilon_d}{d}\le\epsilon_d,
\tag{77b}
\]

because a proper prefix has \(w\le d\). Thus it would be a strictly better positive upper approximation to \(\alpha\) with weight at most \(d\). This is impossible when \(d\) is a strict upper-approximation record weight. Moreover coprimality is automatic for such a record: if \(g=\gcd(k,d)>1\), then

\[
0<\frac kg-\frac dg\alpha=\frac{\epsilon_d}{g}<\epsilon_d
\tag{77c}
\]

would already be a better upper approximation at the smaller weight \(d/g\). Hence every strict upper-record pair is coprime, so the rational cycle lemma applies and identity (78) is exact. Since \(\alpha\) is irrational, upper record approximations occur infinitely often; the observed record family through weight \(9616\) is tabulated in `data/cst-cycle-exact-records.json`.

Then chord positivity and coefficient positivity coincide, and the exact first-crossing class count is

\[
\boxed{
C(n)=\frac1k\binom{k}{d}.
}
\tag{78}
\]

An exact integer strip audit certifies this identity for every best-approximation record layer tested through weight \(9616\), including

\[
n=16,28,40,93,146,199,252,305,970,1635,\ldots,9615.
\]

The implementation is `cst_cycle_count.py`; the audit artifact is `data/cst-cycle-exact-records.json`. Thus, on the most dangerous Diophantine layers, the mean-spacing exponential rate in (69) is not merely a heuristic entropy fit: the class count is exactly binomial up to the factor \(1/k\).

The exhaustive realizer point sets are also empirically close to uniform modulo \(2^k\). Normalize each nearest-neighbor gap by the mean spacing \(2^k/C(n)\). In layers \(12\)–\(16\), the fraction of normalized gaps below \(0.1\) is \(0.076\)–\(0.097\), while the fraction above \(2\) is \(0.126\)–\(0.131\); exponential order statistics predict approximately \(0.0952\) and \(0.1353\), respectively. The minimum normalized gaps are \(0.0065\)–\(0.0153\). These data are recorded in `data/cst-realizer-gap-statistics.json`. They strongly support the mean-spacing model, but they are not a proof of a minimum-residue floor: uniformity in distribution is much weaker than the required quantitative repulsion of the smallest point.

A systematic minimum-realizer scan of every layer \(31\le n\le150\), using a search limit of three mean spacings, found champions in 108 layers and censored no-hit cases in 12. Among the hits, the ratio \(x_{\min}/(2^k/C(n))\) has mean approximately \(1.035\), geometric mean \(0.659\), median \(0.868\), and upper quartile \(1.567\). Excluding low-layer anomalies does not materially change the distribution: for \(n\ge50\) the mean is \(1.152\), geometric mean \(0.848\), and median \(1.041\). Thus the least residue is typically an order-one multiple of mean spacing, with occasional small order-statistic fluctuations but no observed collapse toward polynomial scale. The scan data are in `data/cst-seed-scan-systematic.json`.

The exact cycle structure also has useful rotation algebra. If the first bit is odd and \(\rho(w)\) is the left cyclic rotation of the word, then its correction term is exactly

\[
q_\rho=\frac32\left(q-3^{d-1}\right)+2^{k-1}.
\tag{83}
\]

If \(x_\rho,y_\rho\) are the rotated realizer and endpoint, direct substitution gives the exact identity

\[
\boxed{
3^d\left(T(x)-x_\rho\right)
=
2^{k-1}\left(3y+1-2y_\rho\right).
}
\tag{84}
\]

Thus cyclic rotation is not an arbitrary permutation of residues: it is rigidly coupled to the accelerated forward iterate and to the endpoint \(y\). This is the first exact algebraic connection between the rational-Dyck rotation structure and the realizer congruence. It is implemented and tested in `cst_rotation.py`.

Exhaustive low-layer computation first revealed, and the rotation recurrence now proves, a sharper combinatorial-arithmetic law: the positive rotation is always the unique rotation minimizing the correction term \(q\) (equivalently normalized memory \(q/3^d\)). This holds for every necklace through the tested layers \(8,10,12\). This identifies the coefficient-positive rotation directly with the minimum-memory rotation and provides a new exact coupling between lattice geometry and the correction height.

This theorem is directly relevant to the run-splitting obstruction in the archived realizer-bound literature. De Jesús notes that Hercher's geometric recurrence exploits cyclicity, whereas a finite first-crossing path has a fixed starting point and therefore re-injects the seed size at every run. The minimum-memory rotation theorem partially restores the missing cyclic structure: the coefficient-positive seed is not an arbitrary endpoint of the rotation necklace, but its strict memory minimizer. A hypothetical non-descender also has all proper forward iterates above the seed, so these interior starts are simultaneously dynamical successors and higher-memory rotations. Relating those two orderings is now a concrete route toward strengthening run-splitting bounds.

The correction obeys an exact one-bit rotation recurrence. If the rotated-off bit is zero,

\[
q'=q/2,
\]

while if it is one,

\[
q'=\frac32\left(q-3^{d-1}\right)+2^{k-1}.
\]

Thus cyclic rotation induces a piecewise-affine inverse dynamical system on memory. The odd branch simplifies further using \(D=2^k-3^d\):

\[
q'=\frac{3q+D}{2}.
\tag{85}
\]

The same recurrence has a direct modular form for inverse residues. For a length-\(L\), weight-\(w\) word \(W\), write

\[
x(W)\equiv-q(W)3^{-w}\pmod{2^L}
\]

for its inverse residue, and let \(W'\) be its one-bit left rotation. If the rotated-off first bit is \(b\in\{0,1\}\), then the two branches of the correction recurrence imply immediately

\[
\boxed{
2x(W')\equiv3^b x(W)+b\pmod{2^L}.
}
\tag{87r}
\]

Equivalently, since \(x(W)\) has parity \(b\),

\[
x(W')\equiv \frac{3^b x(W)+b}{2}\pmod{2^{L-1}}.
\]

Thus cyclic rotation of inverse residues is not an arbitrary modular permutation: modulo half precision it is exactly one accelerated Collatz step. The two lifts to modulo \(2^L\) differ by \(2^{L-1}\), hence have the same first \(L-1\) input-parity bits and opposite final bit. Selecting the correct lift is precisely a final-bit cocycle. This is the same dyadic ambiguity underlying the exact Fourier pairing cancellation, and it gives a direct algebraic link among cyclic rotation, forward Collatz dynamics, and inverse-residue placement. Exhaustive validation over every seed modulo \(2^L\) for lengths \(2\le L\le12\) found no inverse-word or congruence failures (`data/cst-inverse-residue-rotation-law.json`).

The endpoint-coupling identity is now parity-uniform. If the rotated-off first bit is \(b\in\{0,1\}\), write

\[
T_b(x)=\frac{3^bx+b}{2}.
\]

Then the realizer and endpoint of the one-step rotation satisfy exactly

\[
\boxed{
3^d\left(x_\rho-T_b(x)\right)
=
2^{k-1}\left(2y_\rho-(3^by+b)\right).
}
\tag{87a}
\]

For \(b=1\) this is the earlier odd-start identity; for \(b=0\) it is the missing even-start analogue. Thus there is no separate unresolved even case: every one-step cyclic rotation has the same inverse dyadic coupling form. The identity is implemented as `rotation_endpoint_defect` and exhaustively validated on rotation orbits through low layers.

This yields a proof of the minimum-memory rotation law. Let \(q_t\) be the correction after \(t\) left rotations and let \(w_t\) be the number of odd bits in the first \(t\) rotated-off positions. Both affine branches have nonnegative intercept, so unrolling gives

\[
q_t=A_tq_0+B_t,
\qquad
A_t=\frac{3^{w_t}}{2^t},
\qquad
B_t\ge0.
\tag{86}
\]

If the initial rotation is coefficient-positive, then \(A_t>1\) for every proper prefix. Since \(q_0>0\),

\[
\boxed{
q_t-q_0=(A_t-1)q_0+B_t>0
\qquad(1\le t<k).
}
\tag{87}
\]

Therefore the coefficient-positive rotation is the strict minimum-memory rotation in its cyclic orbit. The proof is independent of coprimality and of the exact rational-Dyck count. It also gives a second proof that such a positive rotation is unique: two positive rotations would both have to be strict minima of the same cyclic \(q\)-orbit. The recurrence is implemented as `rotate_correction_step` in `cst_rotation.py`; exhaustive verification through layer \(16\) covers \(499{,}254\) rotation necklaces with zero failures (`data/cst-positive-rotation-memory.json`).

The minimum-realizer champions also exhibit a rigid terminal inverse-collapse form. Let \(s\) be the terminal positional deficit at weight \(d\), let \(\alpha_d\) be the terminal odd position, and write \(k_p=\sigma(n-1)\). In every high champion examined, the terminal positional coefficient is negative,

\[
x_{\mathrm{child}}=x_{\mathrm{parent}}-m2^{\alpha_d},
\]

where \(m\) is exactly the least positive inverse-power residue

\[
\boxed{\rm\equiv3^{-d}\pmod{2^{s+1}},
\qquad 0<m<2^{s+1}.
}
\tag{79}
\]

Moreover the tail exponent satisfies exactly

\[
r=k_p-\alpha_d=s+1.
\tag{80}
\]

Dividing the parent equation \(x_{\mathrm{parent}}=m2^{\alpha_d}+x_{\mathrm{child}}\) by \(2^{k_p}\) gives

\[
\boxed{
\frac{x_{\mathrm{parent}}}{2^{k_p}}
=
\frac{m}{2^{s+1}}
+
\frac{x_{\mathrm{child}}}{2^{k_p}}.
}
\tag{81}
\]

Hence a small child realizer is equivalent to the parent normalized realizer lying extremely close above the inverse-power dyadic boundary \(m/2^{s+1}\). The validated examples are

\[
\begin{array}{c|c|c}
n&\text{boundary}&x_{\mathrm{child}}/2^{k_p}\ \hline
40&3/4&2.49\cdot10^{-16}\
93&9/16&1.21\cdot10^{-39}\
146&3/4&4.10\cdot10^{-63}\
199&1/2&2.79\cdot10^{-87}\
252&1/2&2.42\cdot10^{-111}\
305&1/8&6.80\cdot10^{-136}
\end{array}
\tag{82}
\]

Thus the champions are generated by repeated low-complexity dyadic boundary collisions, not by unstructured modular accidents. The detailed artifact is `data/cst-terminal-collapse-champions.json`. This terminal cascade is now the most concrete finite signature of the inverse-lift obstruction.


### 9.13 Ladder concatenation: additive memory versus inverse-modular class ids

The ladder-chain decomposition has a second, arithmetic use beyond the purely combinatorial order budget. Concatenating parity words gives exact recurrences in the two complementary coordinates. If \(A\) and \(B\) are binary parity words of lengths \(L_A,L_B\) and weights \(d_A,d_B\), then direct comparison of the odd-position sums gives

\[
\boxed{
q(AB)=3^{d_B}q(A)+2^{L_A}q(B).
}
\tag{88}
\]

Dividing by \(3^{d_A+d_B}\) gives the normalized-memory concatenation law

\[
\boxed{
M(AB)=M(A)+\frac{2^{L_A}}{3^{d_A}}M(B).
}
\tag{89}
\]

At a valid inner ladder cut the prefix coefficient is still above one, so \(2^{L_A}/3^{d_A}<1\): later block memories are discounted by the remaining coefficient budget. Thus memory concatenates by positive addition.

The class-id coordinate concatenates in the opposite, inverse-modular way. Write the concatenated realizer as

\[
x_{AB}=x_A+h2^{L_A}.
\]

Substitution into the two affine endpoint equations gives the exact lift congruence

\[
\boxed{
3^{d_A}h\equiv x_B-y_A\pmod{2^{L_B}},
}
\tag{90}
\]

hence

\[
\boxed{
x_{AB}\equiv
x_A+2^{L_A}3^{-d_A}(x_B-y_A)
\pmod{2^{L_A+L_B}}.
}
\tag{91}
\]

Equations (89) and (91) are the sharpest statement of complementarity yet obtained: correction memory is positive additive under concatenation, while the realizer is transformed by inverse powers of \(3\). The inverse factor \(3^{-d_A}\) in (91) is exactly the same inverse-power mechanism visible in the terminal positional-collapse coefficients.

A concatenation is **endpoint frozen** when

\[
y_A=x_B.
\tag{92}
\]

Then the canonical lift is zero, so \(x_{AB}=x_A\), and the concatenated word is dynamically coherent: the endpoint of the prefix is the least realizer of the suffix. Consequently endpoint ratios multiply exactly,

\[
\frac{y_{AB}}{x_{AB}}
=
\frac{y_A}{x_A}\frac{y_B}{x_B}.
\tag{93}
\]

The final descent margin has the exact block-margin form

\[
\boxed{
x_{AB}-y_{AB}
=
(x_B-y_B)-(y_A-x_A).
}
\tag{94}
\]

The high champions exhibit this mechanism at their final ladder concatenations:

\[
\begin{array}{c|c|c|c}
n&\text{chain orders}&\text{final frozen?}&y/x\ \hline
146&(104,5,8,29)&\text{yes}&0.9927400590\
199&(188,5,5,1)&\text{no exact final freeze}&0.9948149946\
252&(196,56)&\text{yes}&0.9968944617\
305&(259,46)&\text{yes}&0.9989782834
\end{array}
\tag{95}
\]

For layer \(305\), the frozen suffix has

\[
x_B-y_B=2{,}228{,}324{,}670,
\qquad
y_A-x_A=2{,}193{,}606{,}188,
\]

whose difference is exactly the final descent margin

\[
34{,}718{,}482.
\]

Thus the sharpest champions are near-critical races between the descent margin of a smaller-order suffix block and the growth already accumulated by the prefix. Exact concatenation data are in `data/cst-chain-lift-champions.json`; the recurrences are implemented and tested in `cst_chain.py`. This ladder-concatenation calculus is now a concrete framework for a strong-induction attack: blocks have smaller order, but their descent margins must overcome the endpoint growth of the prefix.


### 9.14 Positional-memory dynamics and the affine rotation invariant

The positional memory coordinate also gives an exact form of the forward trajectory itself. If \(w_t\) odd bits occur in the first \(t\) positions, define

\[
A_t=\frac{3^{w_t}}{2^t},
\qquad
M_t=\sum_{i=1}^{w_t}3^{-i}2^{\alpha_i}.
\]

Then the accelerated forward iterate satisfies exactly

\[
\boxed{
v_t=A_t(x+M_t).
}
\tag{96}
\]

At \(t=k\) this reduces to the normalized endpoint equation \(y=A(x+M)\). For a coefficient-positive proper prefix, \(A_t>1\) and \(M_t>0\), so \(v_t>x\); this is the exact dynamical reason that the positive seed is minimum along its forward first-crossing path.

Cyclic rotation has a corresponding exact positional-memory formula. If \(M^{(t)}\) is the normalized memory of the \(t\)-fold rotation and \(A=3^d/2^k\), then

\[
\boxed{
M^{(t)}=A_t(M-M_t)+\frac{A_t}{A}M_t
=A_tM+A_t\left(\frac1A-1\right)M_t.
}
\tag{97}
\]

Since \(A_t>1\) and \(A<1\), this gives a quantitative proof of strict memory increase under rotation. More importantly, eliminating the partial-memory term between (96) and (97) gives the affine rotation invariant

\[
\boxed{
D v_t-q_{\rho^t}
=
A_t(Dx-q),
\qquad D=2^k-3^d.
}
\tag{98}
\]

Because \(Dx-q=2^k(x-y)\), this is an amplified form of the rotation-margin transfer law. For a hypothetical non-descender write

\[
H=q-Dx=2^k(y-x)\ge0.
\]

Then (98) becomes

\[
\boxed{
q_{\rho^t}=D v_t+A_tH.
}
\tag{99}
\]

Consequently the rotated class descends only when its realizer is sufficiently far **above** the forward iterate:

\[
\boxed{
x_{\rho^t}-v_t>\frac{A_tH}{D}.
}
\tag{100}
\]

But the first \(k-t\) parity bits of \(x_{\rho^t}\) and \(v_t\) agree, hence

\[
\boxed{
x_{\rho^t}\equiv v_t\pmod{2^{k-t}}.
}
\tag{101}
\]

Therefore rotation descent is controlled by a quantized modular uplift. In particular, if \(x_{\rho^t}\le v_t\), a rotation of a non-descender cannot descend. Since coefficient positivity gives \(v_t>x\), any rotation realizer smaller than the original seed is itself non-descending. Thus the minimum-realizer rotation in the necklace of a hypothetical non-descender is also non-descending. This is a rigorous propagation constraint, though not yet a contradiction: non-positive rotations may have an earlier coefficient crossing, so ordinary minimal-counterexample descent does not directly control their length-\(k\) endpoint.

The forward congruence is implemented in `cst_necklace.py`; the affine invariant and memory-excess form are implemented in `cst_rotation.py`; exact positional-memory dynamics are implemented in `cst_dynamics.py`. Champion necklace data are codified in `data/cst-necklace-minimality-champions.json`. A negative calibration is important: in low layers the positive rotation is usually **not** the minimum-realizer rotation of its necklace, so the high-champion necklace-minimality phenomenon is exceptional rather than universal.


### 9.15 Sweep levels and the split-rotation concatenation bridge

Positional memory has a direct rational-Catalan interpretation. If the \(i\)-th odd step occurs at zero-based position \(\alpha_i\), its endpoint coefficient level is

\[
\ell_i=\frac{3^i}{2^{\alpha_i+1}}.
\]

Its positional memory term is exactly the reciprocal level, up to the fixed factor \(2\):

\[
\boxed{
\frac{2^{\alpha_i}}{3^i}=\frac{1}{2\ell_i},
\qquad
M=\sum_{i=1}^d\frac1{2\ell_i}.
}
\tag{102}
\]

Thus memory is not an arbitrary arithmetic weighting: it is the reciprocal-level functional of precisely the levels sorted by the sweep map. This connects the memory-minimization theorem directly to rational-Dyck sweep combinatorics. The archived sweep literature develops the combinatorial bijections but does not appear to couple them to \(\rho\), class ids, or realizer size; that coupling is therefore a potentially useful open direction rather than duplication.

There is also an exact bridge between cyclic rotation and ladder concatenation. Split a word as \(AB\), with lengths \(L_A,L_B\) and weights \(d_A,d_B\). Rotating after \(A\) gives the concatenated word \(BA\). Hence the concatenated class-id lift rule applies directly:

\[
\boxed{
x_{BA}\equiv
x_B+2^{L_B}3^{-d_B}(x_A-y_B)
\pmod{2^{L_A+L_B}}.
}
\tag{103}
\]

Equivalently, writing \(x_{BA}=x_B+h2^{L_B}\),

\[
\boxed{
3^{d_B}h\equiv x_A-y_B\pmod{2^{L_A}}.
}
\tag{104}
\]

Thus every cyclic rotation uplift is itself a concatenation lift of smaller split parts. This is the exact recursive bridge needed for a strong-induction analysis: the inverse modular quantity controlling rotation wraparound is determined by class ids and endpoints of proper subwords. The identity is implemented as `rotated_split_class_id` in `cst_chain.py` and validated exhaustively on low-layer splits.

A useful frozen-endpoint corollary follows immediately. Suppose the forward endpoint after \(A\) is exactly the least realizer of \(B\):

\[
v_{L_A}=x_B.
\tag{105}
\]

Then \(x_{BA}=x_B+h2^{L_B}\) with canonical integer \(0\le h<2^{L_A}\), so

\[
\boxed{
x_{BA}\ge x_B=v_{L_A}>x.
}
\tag{106}
\]

Hence exact endpoint freezing completely eliminates downward modular wraparound at that rotation. This is precisely the pattern visible at the principal ladder boundaries of the layer-\(146,252,305\) champions. More generally, writing

\[
v_{L_A}=x_B+\ell2^{L_B},
\]

the uplift is controlled by a comparison between the concatenation lift \(h\) and the endpoint modulus excess \(\ell\). Exact boundary data are codified in `data/cst-chain-rotation-uplifts.json`; in all examined high-champion boundaries the canonical lift dominates the endpoint excess, and the resulting rotated realizers are astronomically larger than the champion seed.


### 9.16 Integer margin-uplift duality and logarithmic odd-tail localization

The uplift race has an especially clean margin form. Let \(z=x-y\) be the integer descent margin, let \(z_t\) be the margin of the \(t\)-fold rotation, and write \(u_t=h_t-\ell_t\) for the exact uplift coefficient. Dividing the affine margin decomposition by the appropriate power of two gives the exact integer identity

\[
\boxed{
2^t z_t=3^{w_t}z+D u_t,
\qquad D=2^k-3^d.
}
\tag{107}
\]

For a hypothetical non-descender, write \(G=y-x\ge0\), so \(z=-G\). Then

\[
\boxed{
2^t z_t=D u_t-3^{w_t}G.
}
\tag{108}
\]

Consequently a positive integral uplift \(u_t\ge1\) forces the rotation to descend whenever

\[
\boxed{
3^{w_t}G<D.
}
\tag{109}
\]

The original non-descender also obeys a small ascent-margin roof. Since \(q\le q_0\) and \(Dx>0\),

\[
G=\frac{q-Dx}{2^k}\le\frac{q_0}{2^k},
\]

so integrality gives

\[
\boxed{
G\le\left\lfloor\frac{q_0}{2^k}\right\rfloor.
}
\tag{110}
\]

Thus positive uplift certainly forces rotation descent whenever

\[
\boxed{
3^{w_t}\left\lfloor\frac{q_0}{2^k}\right\rfloor<D.
}
\tag{111}
\]

Equivalently, in the early and middle part of the word every rotation is sharply polarized: non-positive uplift means it cannot descend, while strictly positive uplift forces descent. The only rotations escaping this polarization occur after almost all odd bits have been consumed. Exact computed bounds are strikingly small:

\[
\begin{array}{c|c|c}
n&q_0/2^k\text{ integer roof}&d-w_{\rm safe}\text{ odd-tail bound}\ \hline
40&9&7\
93&22&8\
146&35&8\
199&48&9\
252&60&9\
305&73&11\
970&233&12
\end{array}
\tag{112}
\]

Here \(w_{\rm safe}\) is the largest consumed odd weight satisfying (111). Because \(q_0/2^k\) grows only linearly while \(D/3^d\) is polynomially bounded below by linear-forms estimates, the uncertified odd tail has size \(O(\log d)\) on sharp layers. This is a major structural localization: dangerous positive modular uplifts can only occur in a sparse terminal region containing logarithmically many odd bits. Precisely such sparse tails are amenable to low-rank valuation and inverse-collapse analysis.

The exact identity is implemented in `cst_uplift.py`; the computed bounds are implemented in `cst_tail.py` and stored in `data/cst-tail-localization.json`.


### 9.17 Exact prefix modular rigidity

The odd-tail localization has an independent and slightly sharper dynamical formulation. Suppose the original coefficient-positive class is a non-descender. Then

\[
x\le \frac{q_0}{D},
\qquad
M=\frac q{3^d}\le\frac{q_0}{3^d}.
\tag{113}
\]

At a proper split after \(t\) bits with \(w_t\) odd bits consumed, the forward endpoint is exactly

\[
v_t=A_t(x+M_t),
\qquad
A_t=\frac{3^{w_t}}{2^t},
\qquad
0<M_t<M.
\]

Consequently

\[
v_t
<
\frac{3^{w_t}}{2^t}
q_0\left(\frac1D+\frac1{3^d}\right)
=
\frac{3^{w_t}}{2^t}\frac{q_0 2^k}{D3^d}.
\tag{114}
\]

If

\[
\boxed{
3^{w_t}q_0<D3^d,
}
\tag{115}
\]

then the right side is below \(2^{k-t}\). But the rotation realizer satisfies

\[
x_{\rho^t}\equiv v_t\pmod{2^{k-t}}.
\]

Thus no downward modular wrap is possible:

\[
\boxed{
x_{\rho^t}\ge v_t>x.
}
\tag{116}
\]

This proves that every rotation capable of beating the original seed must occur after almost all odd bits have been consumed. More precisely, if \(w_{\rm rigid}\) is the largest integer satisfying (115), then any harmful rotation has remaining odd weight at most

\[
\boxed{
d-w_{\rm rigid}=O(\log d)
}
\tag{117}
\]

on sharp layers, using effective linear-forms control of \(D/3^d\). The exact computed rigid-tail bounds are:

\[
\begin{array}{c|c}
n&d-w_{\rm rigid}\\ \hline
40&7\\
93&8\\
146&8\\
199&9\\
252&9\\
305&11\\
970&12
\end{array}
\tag{118}
\]

This is a rigorous reduction of the modular-realizer problem to a sparse terminal inverse problem. The large prefix cannot produce a harmful rotation at all; only the final logarithmically many odd bits can. It also explains why terminal inverse collapse and final endpoint-freezing structures dominate the extremal champions.

Using the exact recurrence \(Q(d)=3Q(d-1)+2^{\lfloor(d-1)\log_2 3\rfloor}\) for the zero-defect correction, the same computation extends immediately to much larger literature benchmark weights:

\[
\begin{array}{c|c|c}
d&d-w_{\rm rigid}&\text{polarization tail}\\ \hline
971&12&12\\
1000&9&9\\
9616&15&15\\
10000&9&8
\end{array}
\tag{119}
\]

These values fluctuate with the Diophantine error, but remain tiny compared with the total weight. They are stored in `data/cst-tail-localization-extended.json`.

The exact bound is implemented as `rigid_consumed_weight` in `cst_tail.py` and included in `data/cst-tail-localization.json`.


### 9.18 Cyclic inverse-uplift quantization and sparse inverse preimages

The uplift race has a second, crosswise cyclic identity. Let \(u_t\) be the forward uplift coefficient at the split \(AB\), and let \(u'_t\) be the corresponding inverse uplift coefficient for rotating \(BA\) back to \(AB\). If \(w_t\) odd bits occur in \(A\), \(r_t=d-w_t\), and \(z=x-y\), then exact affine concatenation gives

\[
\boxed{
2^t u'_t+3^{r_t}u_t=z.
}
\tag{120}
\]

This identity is exhaustively validated in low layers and is implemented in `cst_uplift.py`. For a hypothetical non-descender, write \(z=-G\) with \(G=y-x\ge0\). If a rotation is harmful, meaning \(x_{\rho^t}<x\), then necessarily \(u_t<0\), and the identity becomes

\[
\boxed{
2^t u'_t=3^{r_t}(-u_t)-G.
}
\tag{121}
\]

The right side is surprisingly small. Indeed, harmful negative uplift implies \(\ell_t>h_t\ge0\), and the forward-endpoint estimate used in prefix rigidity gives

\[
-u_t<\ell_t<\frac{q_0}{D\,3^{r_t}}.
\]

Therefore

\[
0<3^{r_t}(-u_t)<\frac{q_0}{D},
\qquad
0\le G\le\frac{q_0}{2^k}<\frac{q_0}{D},
\]

so

\[
\boxed{
|2^t u'_t|<\frac{q_0}{D}.
}
\tag{122}
\]

Consequently, whenever

\[
\boxed{
2^t\ge \frac{q_0}{D},
}
\tag{123}
\]

integrality forces

\[
\boxed{\nu'_t=0
\quad\text{and}\quad
3^{r_t}(-u_t)=G.
}
\tag{124}
\]

Vanishing inverse uplift has a precise dynamical meaning: after following the suffix \(B\), the rotated trajectory lands exactly on the original seed \(x\). Thus the smaller rotation realizer is a sparse inverse preimage of the original seed. It must drop below itself before merging (by minimality of a smallest counterexample) and then recover above itself, all inside a suffix containing only the logarithmically many terminal odd bits forced by prefix rigidity.

On sharp layers the quantization condition is overwhelmingly satisfied at every potentially harmful rotation. Since a harmful rotation occurs only after the rigid consumed-weight threshold, its cut obeys \(t\ge w_{\rm rigid}+1\). Exact ratios are stored in `data/cst-uplift-quantization.json`; for example, \(2^{w_{\rm rigid}+1}/(q_0/D)\) is already astronomically large at layers \(40,93,146,199,252,305,970\). Asymptotically, the left side is exponential in \(d\) along non-tail positions, while Rhin-type linear-forms control makes \(q_0/D\) only polynomial in \(d\). Thus inverse freezing is the generic structural form of any harmful tail rotation.

This reduces the remaining obstruction again: one must rule out sparse inverse-preimage paradoxical recoveries in terminal tails with \(O(\log d)\) odd bits.


### 9.19 Inverse-freeze bootstrap: exclusion of harmful rotations

The inverse-freezing quantization has a strong contraction property. Suppose inverse freezing occurs for a harmful rotation whose suffix \(B\) has length \(s\), weight \(r\), and correction \(q_B\). Exact inverse preimages obey

\[
x=T^B(x_{\rho^t})=\frac{3^r x_{\rho^t}+q_B}{2^s}.
\]

Since the rotation is harmful, \(x_{\rho^t}<x\), hence

\[
\boxed{
(2^s-3^r)x<q_B.
}
\tag{125}
\]

For a suffix of length \(s\) and weight \(r\), positional ordering gives the universal correction maximum

\[
q_B\le 2^{s-r}(3^r-2^r).
\]

Moreover \(2^s>3^r\), because the suffix coefficient is the final coefficient divided by a proper positive prefix coefficient. At fixed \(r\), the resulting upper ratio is largest at the smallest admissible length \(s=\operatorname{bitlength}(3^r)\). Therefore

\[
\boxed{
x<
C(r):=
\frac{(3/2)^r-1}{1-3^r/2^{\operatorname{bitlength}(3^r)}}.
}
\tag{126}
\]

This ceiling is independent of the ambient layer. It is implemented as `inverse_freeze_ceiling` in `cst_inverse_freeze.py` and brute-force validated on all short suffixes in the regression tests.

The ceiling feeds back into prefix modular rigidity. If \(x<X\), then harmful rotations can occur only when the remaining odd weight \(r\) satisfies approximately

\[
3^r\le \frac{3^d}{2^k}(X+M_0),
\]

and the exact integer version is implemented as `tail_radius`. Thus a large seed roof forces a small odd tail, the small odd tail forces a much smaller inverse-freeze ceiling, and that smaller ceiling forces an even smaller admissible tail. This inverse-freeze bootstrap contracts rapidly.

Exact stress-layer results are:

\[
\begin{array}{c|c|c|c}
n&\text{initial tail radius}&\text{terminal integer bound}&\text{quantization}\ \hline
40&6&2&\text{yes}\
93&7&15&\text{yes}\
146&7&15&\text{yes}\
199&8&15&\text{yes}\
252&8&15&\text{yes}\
305&10&15&\text{yes}\
970&11&129&\text{yes}\
1635&11&129&\text{yes}
\end{array}
\tag{127}
\]

For every layer \(31\le n\le150\), quantization holds and the terminal integer bound is at most \(15\). Thus a harmful rotation would force the original seed to be extraordinarily small—far inside the Rozier–Terracol verified range and indeed within trivially checkable finite bounds. Since a genuine counterexample seed cannot be that small, no harmful rotation exists in these layers. Consequently:

\[
\boxed{
\text{Any hypothetical non-descender in these certified layers is necklace-minimal.}
}
\tag{128}
\]

This is a rigorous mechanism explaining the strict necklace-minimality observed empirically in all high-champion data. Section 9.22 strengthens the conclusion: once inverse freezing is forced, terminal-suffix contraction excludes harmful rotations structurally, independently of the numerical ceiling values. The ceiling bootstrap remains important quantitative corroboration. This still does not prove the full conjecture: necklace-minimal non-descenders remain possible in principle. The reduction is now exact:

\[
\boxed{
\text{It remains to exclude a coefficient-positive non-descender that is the minimum realizer of its rotation necklace.}
}
\tag{129}
\]

Artifacts are `data/cst-inverse-bootstrap-stress.json` and `data/cst-inverse-bootstrap-31-150.json`.

A broader exact audit through layer \(1000\) found quantization failures only at the tiny layers \(2,4\); after those exceptions the terminal inverse-ceiling integer bound never exceeds \(129\). Thus the harmful-rotation branch is closed not only on the sharp record layers but on a broad dense set of layers. The summary is stored in `data/cst-inverse-bootstrap-2-1000-summary.json`.

Asymptotically, the same construction gives a much sharper conditional size constraint in the harmful branch. Since \(M_0=O(d)\) and the tail radius is logarithmic in the seed bound, the remaining odd weight is \(O(\log d)\). Away from Diophantine spikes the inverse ceiling is then polynomially small in \(d\); Rhin-type control makes those spikes at most polylogarithmic in \(r\). Thus any non-necklace-minimal counterexample would have seed size far below the already polynomial candidate roof. The necklace-minimal case isolated in (129) is therefore genuinely the central remaining case, not merely one of two comparable possibilities.


### 9.20 Primitive necklaces and the terminal trichotomy

A coefficient-first-crossing word is primitive as a cyclic word. Indeed, if it were a proper repetition \(W=U^j\), its full coefficient would be the \(j\)-th power of the coefficient of \(U\). Since the full coefficient is below \(1\), the coefficient of the first copy of \(U\) would already be below \(1\), contradicting first crossing at the end of \(W\). Consequently, nontrivial cyclic rotations of a first-crossing word are distinct binary words and hence distinct congruence classes modulo \(2^k\). Distinct least realizers cannot be equal unless their full residue classes coincide, so necklace-minimality is strict in the primitive case.

Combining primitivity, polarization, inverse freezing, and the inverse-bootstrap exclusion gives a clean terminal trichotomy for a hypothetical necklace-minimal non-descender in the certified quantization range. At a late rotation cut:

1. **positive uplift** (\(u_t>0\)): the rotation is forced to descend in the polarized regime;
2. **forward freezing** (\(u_t=0\)): the rotated realizer is exactly the forward endpoint \(v_t>x\);
3. **inverse freezing** (\(u_t<0\)): inverse-freezing quantization makes the rotated trajectory merge into the original seed after the suffix. Since harmful smaller rotations are excluded and the realizers are distinct, such a rotation is strictly larger than \(x\). It therefore descends below itself when it merges into \(x\), then recovers by the end of the rotation—a genuine paradoxical inverse-preimage segment.

Thus the remaining necklace-minimal case has no diffuse modular behavior at all: every late rotation is either a descent certificate, an exact forward iterate, or a strictly larger paradoxical inverse preimage of the original seed.

\[
\boxed{
\text{Remaining target: exclude this rigid forward/inverse-freezing rotation trichotomy.}
}
\tag{130}
\]

This is now a dynamical inverse-tree problem rather than the original exponential minimum-realizer problem.


### 9.21 Divisibility obstructions to freezing

The cyclic inverse-uplift identity also gives direct divisibility obstructions. If exact forward freezing occurs, \(u_t=0\), then

\[
2^t u'_t=z.
\]

A genuine non-descender has nonzero negative margin \(z=-G\), so exact forward freezing at a late cut forces \(2^t\mid G\). But \(G\) is a small positive integer bounded by the zero-defect roof. Consequently, once \(2^t>G\), exact forward freezing is impossible. Thus the zero-uplift branch of the terminal trichotomy can occur only at comparatively early cuts or in exceptional boundary cases; late terminal rotations reduce to positive uplift versus inverse freezing.

There is also a modulo-\(3\) obstruction to inverse freezing. Along a realized parity word, immediately after an odd accelerated step the value is congruent to \(2\pmod3\); subsequent even halvings multiply the residue by \(2\) modulo \(3\), so the endpoint of any positive-weight realized parity word is never divisible by \(3\). Therefore:

\[
\boxed{
x\equiv0\pmod3
\quad\Longrightarrow\quad
\text{no positive-weight inverse-freezing rotation can merge into }x.
}
\tag{131}
\]

In the inverse-freezing quantization range, every negative terminal uplift must inverse-freeze. Hence if a hypothetical counterexample seed is divisible by \(3\), negative terminal uplifts are impossible. Together with the forward-freezing divisibility obstruction, this leaves only positive terminal uplifts:

\[
\boxed{
x\equiv0\pmod3
\quad\Longrightarrow\quad
\text{terminal rotations are forward-dominated in the quantization range}.
}
\tag{132}
\]

This modulo-\(3\) class split is a further rigid constraint on the remaining necklace-minimal case. It does not yet eliminate the case \(x\not\equiv0\pmod3\), where sparse inverse preimages remain arithmetically possible.

The residue obstruction can be refined using the terminal zero run. If the word has \(E\) trailing zeros after its last odd bit, then its endpoint is \(2\pmod3\) when \(E\) is even and \(1\pmod3\) when \(E\) is odd. Every inverse-freezing suffix containing the last odd bit has this same trailing zero count. Hence inverse freezing is residue-compatible only when

\[
x\equiv y\pmod3,
\qquad\text{equivalently}\qquad
3\mid G.
\tag{133}
\]

Therefore inverse preimages can occur only in the single residue class selected by the terminal zero run: \(x\equiv2\pmod3\) when \(E\) is even, and \(x\equiv1\pmod3\) when \(E\) is odd. If the seed residue does not match that class, negative terminal inverse-freezing uplifts are impossible outright.


### 9.22 Terminal-suffix contraction and valley exclusion

The inverse-preimage obstruction has a sharper completion in a least-counterexample framework. The missing ingredient is the terminal-suffix contraction forced by coefficient positivity. Let \(A_t=3^{w_t}/2^t\) be the proper-prefix coefficient and \(\rho=3^d/2^k<1\) the final coefficient. For every proper cut \(1\le t<k\), coefficient positivity gives \(A_t\ge1\), so the coefficient of the terminal suffix is
\[
\frac{3^{d-w_t}}{2^{k-t}}
=\frac{\rho}{A_t}<1.
\tag{134a}
\]
Thus every proper terminal suffix of a coefficient-positive first-crossing word is coefficient-contracting. This is implemented as `proper_terminal_suffixes_contract` in `cst_lattice.py`.

Now suppose that \(x\) is the least positive integer violating the coefficient stopping-time conjecture, and that a harmful inverse-frozen rotation \(a=x_{\rho^t}<x\) merges into \(x\) after the terminal suffix \(B\) of length \(s=k-t\):
\[
T^B(a)=x.
\]
Because \(a\) realizes the rotated word, this is a genuine accelerated forward trajectory segment. If \(a=1\), its forward orbit remains in the trivial \(1,2\) cycle and cannot merge into a nontrivial counterexample \(x>2\). Hence \(a\ge2\). Since the terminal suffix coefficient is below \(1\), the coefficient stopping time of \(a\) is at most \(s\). Minimality of \(x\) gives equality of ordinary and coefficient stopping times for \(a\), so the trajectory must descend below \(a\) somewhere before the endpoint \(x\).

Let
\[
m=\min_{0\le j\le s}T^j(a).
\]
Because the endpoint satisfies \(T^s(a)=x>a\), the minimum \(m<a\) is attained at an interior index. If \(m=1\), the orbit is trapped in the trivial cycle and again cannot merge into \(x>2\). Otherwise choose the last index \(j\) with \(T^j(a)=m\). The remaining terminal segment from that valley to \(x\) is itself a proper terminal suffix of the original first-crossing word, so its coefficient is also below \(1\). Therefore the coefficient stopping time of \(m\) is at most the remaining segment length. Since \(m<x\), minimality implies that \(m\) descends below itself before the endpoint \(x\) is reached. But that produces a value smaller than \(m\) after its last occurrence, contradicting the definition of \(m\).

Consequently:
\[
\boxed{
\text{a harmful inverse-frozen rotation cannot occur for a least coefficient-stopping counterexample}.
}
\tag{134}
\]
This valley-exclusion argument uses only terminal-suffix contraction and inverse endpoint merger. In particular it does not depend on the numerical inverse-ceiling bounds; those bounds remain valuable as independent quantitative corroboration. Once quantization forces harmful rotations to inverse-freeze, the harmful branch is therefore excluded structurally rather than merely finitely. The necklace-minimal reduction remains exactly as in (129), but its proof no longer depends on small-seed verification in the certified range.

### 9.23 Updated first-crossing literature: reciprocal sums and the exact open inequality

The November 2026 revision of De JesÃºs's first-crossing preprint adds two restrictions not present in the earlier audit. First, an initial square \(UU\) inside a failing word has period bounded logarithmically in the crossing length. Second, for a counterexample of least crossing length, the reciprocal-sum estimate of Nikzad--Frinkle--Bagherzadeh implies

\[
\rho_k=\frac{3^d}{2^k}>\exp(-B_1/3)=0.9441733669\ldots .
\]

Equivalently, a shortest counterexample has an extremely shallow coefficient crossing. The proof uses distinctness of the first \(k\) trajectory inputs: a repeated input would create a shorter cyclic counterexample. This cyclic-distinctness argument is conceptually close to the rotation analysis here, although it does not use cyclic necklaces of parity words.

Most importantly, the revision states the remaining obstruction in almost exactly the realizer-floor form used in this workspace. For a first-crossing word \(w\), descent is certified whenever its least eligible realizer satisfies

\[
\boxed{
r(w)>\frac{C_w}{2^k-3^d}
=\frac{M_w}{\rho_k^{-1}-1}.
}
\tag{135}
\]

Here \(C_w=q\) and \(M_w=q/3^d\) in the notation of this workspace. Equality is already a counterexample. Thus the open problem is precisely a lower bound on the least realizer relative to the correction-roof quotient. The present cyclic-uplift work attacks the same inequality from the opposite side: it constrains how much smaller or larger the realizers of cyclic rotations can be, and thereby reduces the unresolved case to necklace-minimal counterexamples.

This makes the synthesis explicit:

\[
\boxed{
\text{De JesÃºs: prove a realizer floor;}\qquad
\text{present work: control cyclic realizer rearrangement.}
}
\tag{136}
\]

A proof that necklace minimality forces such a floor, or rules it out through inverse-preimage structure, would address the residual case identified by the revised first-crossing literature.


### 9.24 Half-modulus wrap digits and the cyclic carry cocycle

A sharper cyclic object emerges from comparing successive rotation realizers. Let \(x_t\) be the least realizer of the \(t\)-fold rotation, with indices modulo \(k\). The one-step rotation congruence loses one binary digit, but exactly

\[
\boxed{
T(x_t)-x_{t+1}=e_t2^{k-1},
\qquad e_t\in\mathbb Z.
}
\tag{137}
\]

Because \(1\le x_t\le2^k\), the digit is small: \(e_t\in\{-1,0\}\) after an even input bit and \(e_t\in\{-1,0,1,2\}\) after an odd input bit. These are the **half-modulus wrap digits** of the necklace. Positive digits are downward modular wraparounds; negative digits are upward wraparounds; zero digits are exact forward steps.

Unrolling the recurrence around the full necklace gives the exact margin identity

\[
\boxed{
\sum_{t=0}^{k-1}e_t\,2^t3^{r_{t+1}}=y-x,
}
\tag{138}
\]

where \(r_{t+1}\) is the number of odd bits remaining after step \(t\). More generally, define the partial weighted wrap sum

\[
S_t=\sum_{i<t}e_i\,2^i3^{r_{i+1}}.
\]

At a weight-bearing cut \(t\) it satisfies the exact uplift divisibility law

\[
\boxed{
S_t=-3^{r_t}u_t.
}
\tag{139}
\]

Consequently:

- forward freezing \(u_t=0\) is exactly \(S_t=0\);
- inverse freezing is exactly
  \[
  \boxed{S_t=S_k=y-x,}
  \tag{140}
  \]
  equivalently the remaining tail weighted wrap sum vanishes.

Thus inverse freezing is no longer merely a congruence accident. It is a **carry-freezing event** in a finite cyclic weighted digit system. The tail equation

\[
\sum_{i=t}^{k-1}e_i\,2^i3^{r_{i+1}}=0
\tag{141}
\]

is a sparse signed exponential carry equation in digits restricted to \(\{-1,0,1,2\}\). Exhaustive small-layer inspection shows both trivial zero tails and nontrivial carry chains such as consecutive \((2,-1)\) digits across zero bits. This gives a concrete finite-automaton/exponential-Diophantine formulation of the remaining inverse-preimage obstruction.

The new implementation is `cst_wrap.py`; regression tests validate the digit ranges, the margin identity, the partial uplift divisibility law, and the inverse-freezing tail-zero criterion.

Most importantly, this construction restores a form of cyclicity that the finite first-crossing run proof lacked. The cost is a sequence of bounded carry digits. Controlling those digits is now the precise route from necklace minimality toward the realizer floor required by the first-crossing literature.


### 9.25 Exact carry-automaton classification of inverse-freezing tails

The zero-sum tail equation admits a complete local carry form. Reindex the tail from the freezing cut and write its bits as \(b_j\). Adjacent coefficients in the weighted tail sum obey

\[
2c_j=3^{b_{j+1}}c_{j+1}.
\]

Consequently every integer zero-sum digit vector is generated by adjacent carry relations. Because even-bit wrap digits lie in \(\{-1,0\}\) and odd-bit wrap digits in \(\{-1,0,1,2\}\), the carries are forced to be nonnegative integers \(C_j\) satisfying

\[
\boxed{
e_j=2C_j-3^{b_j}C_{j-1},
\qquad C_{-1}=C_{s-1}=0.
}
\tag{142}
\]

The sign asymmetry of the digit alphabet is essential: a negative carry can never return to the nonnegative terminal boundary, so every boundary-zero carry orbit is nonnegative. The recurrence has an exact dynamical form:

\[
\boxed{
b_j=0:\quad C_j=\left\lfloor\frac{C_{j-1}}2\right\rfloor,
\qquad e_j=-(C_{j-1}\bmod 2),
}
\tag{143}
\]

while

\[
\boxed{
b_j=1:\quad
C_j\in\left\{
\left\lfloor\frac{3C_{j-1}}2\right\rfloor,
\left\lceil\frac{3C_{j-1}}2\right\rceil
\right\},
\qquad
e_j=2C_j-3C_{j-1}.
}
\tag{144}
\]

Thus zero bits deterministically right-shift the carry, emitting the carry parity as a negative digit. Odd bits either multiply by \(3/2\) or round that product up. Starting from zero, the first nonzero activation at an odd bit necessarily has digit \(2\); terminal zero runs emit negative digits while erasing the remaining carry.

For a tail of odd weight \(r\), there are at most \(2^r\) rounding choices and hence at most \(2^r\) carry orbits. Therefore inverse-freezing tails are not arbitrary modular accidents: they belong to a finite, explicitly enumerable family. This is implemented as `zero_tail_carry_orbits` in `cst_wrap.py`. Regression tests verify that every inverse-freezing tail digit sequence at layer \(8\) is one of these carry orbits and that every generated orbit has zero weighted tail sum.

This reduces the sparse inverse-preimage obstruction to a finite inverse-odometer problem:

\[
\boxed{
\text{Determine which of the }\le2^r
\text{ carry orbits can occur in a necklace-minimal counterexample.}
}
\tag{145}
\]


### 9.26 Exact margin recurrence and correction reference orbit

The wrap digit also has an exact endpoint form. If \(b_t\) is the rotated-off bit, then

\[
\boxed{
3^d e_t=(3^{b_t}y_t+b_t)-2y_{t+1}.
}
\tag{146}
\]

Combining this with the realizer recurrence gives a one-step recurrence for the signed descent margin \(z_t=x_t-y_t\):

\[
\boxed{
z_{t+1}=\frac{3^{b_t}z_t-e_tD}{2},
\qquad D=2^k-3^d.
}
\tag{147}
\]

Indices are cyclic, so this is a periodic integer recurrence driven only by the bounded wrap digits. Its sign structure is sharp:

- \(e_t=0\): the margin is merely scaled by \(1/2\) or \(3/2\);
- \(e_t>0\): a positive defect \(D\) is subtracted, driving the rotation toward non-descent;
- \(e_t<0\): a positive defect \(D\) is added, driving the rotation toward descent.

Thus positive wrap digits are non-descent forcing terms, while negative wrap digits are descent forcing terms. In particular, a late exact-forward zero digit preserves the tiny negative margin of a hypothetical counterexample but consumes one binary divisibility at every odd step. Nonzero digits create modulus-scale positive or negative margin excursions that must later cancel through the carry-tail automaton.

The correction terms supply a wrap-free reference orbit. Their rotation recurrence is

\[
q_{t+1}=
\begin{cases}
q_t/2,&b_t=0,\
(3q_t+D)/2,&b_t=1.
\end{cases}
\tag{148}
\]

After division by \(D\), this is the exact affine reference dynamics

\[
\boxed{
R_{t+1}=
\begin{cases}
R_t/2,&b_t=0,\
(3R_t+1)/2,&b_t=1,
\end{cases}
\qquad R_t=q_t/D.
}
\tag{149}
\]

It is periodic exactly, with no modular inversion and no wrap digits. The strict minimum-memory theorem says that the coefficient-positive rotation is the minimum of this reference orbit. The remaining realizer problem can therefore be viewed as a comparison problem between:

1. the exact positive correction orbit \(R_t\);
2. the integer inverse-realizer orbit \(x_t\);
3. the margin orbit \(z_t\), driven by the bounded carry digits \(e_t\).

Implemented regression tests validate both the endpoint form (146) and the cyclic margin recurrence (147) on complete low-layer necklaces.


### 9.27 Necklace-minimal activation law

Necklace minimality imposes a sharp restriction on the first wrap digit. The first bit of a coefficient-positive word is odd. If the initial rotation is the strict minimum realizer of its necklace and \(e_0>0\), then

\[
x_1=\frac{3x+1}{2}-e_0\,2^{k-1}\ge x
\]

would imply

\[
x+1\ge e_0 2^k.
\]

For \(e_0=2\) this is impossible, while for \(e_0=1\) it forces the boundary residue \(x=2^k-1\). That residue has only odd accelerated parity steps and therefore cannot realize a coefficient-contracting word of weight \(d<k\). Consequently

\[
\boxed{
\text{necklace minimality}\quad\Longrightarrow\quad e_0\le0.
}
\tag{150}
\]

The margin recurrence has an additional parity law. Since \(D=2^k-3^d\) is odd, integrality of

\[
2z_{t+1}=3^{b_t}z_t-e_tD
\]

forces

\[
\boxed{
e_t\equiv z_t\pmod 2.
}
\tag{151}
\]

At the initial rotation of a hypothetical non-descender, \(z_0=-G\). Together with \(e_0\le0\) this gives the exact initial alternative

\[
\boxed{
e_0=
\begin{cases}
0,&G\ \text{even},\\
-1,&G\ \text{odd}.
\end{cases}}
\tag{152}
\]

Thus the first rotation is either exact-forward frozen or is forced one half-modulus upward. This parity alternative is visible verbatim in the champion data.

The same argument controls the first nonzero wrap digit anywhere. Before that digit all rotation realizers are exact forward iterates. Since

\[
v_t+1\le (3/2)^t(x+1),
\]

a positive activation at time \(t\) compatible with necklace minimality would require

\[
(3/2)^{t+1}(x+1)>2^{k-1}.
\]

Hence if

\[
\boxed{
x+1\le \frac{(4/3)^k}{2},
}
\tag{153}
\]

no positive digit can be the first nonzero digit. The first nonzero digit must therefore be negative:

\[
\boxed{
\text{small necklace-minimal seeds have an initial exact-forward segment
followed by a mandatory upward wrap.}
}
\tag{154}
\]

The inverse-bootstrap terminal seed bounds are enormously smaller than the activation bound (153) at every audited stress layer; see `data/cst-wrap-activation.json`. For example, at layer \(970\) the terminal inverse bound is \(129\), while the activation bound has about \(10^{192}\) digits scale. Thus, in the certified reduction regime, a hypothetical necklace-minimal counterexample must begin with exact-forward rotations and then jump upward by half a modulus before any downward modular activation can occur.

This is a rigid odometer picture: the tiny negative initial margin first persists under exact-forward steps, a negative wrap digit then creates a modulus-scale positive margin excursion, and later positive digits must cancel that excursion finely enough to return to the tiny negative margin. The carry automaton is exactly the arithmetic mechanism of that cancellation.

In fact the activation time is exact. Let \(\tau\) be the first index with \(e_\tau\ne0\). Under the activation bound (153), the preceding digits vanish and the first nonzero digit is \(-1\). Along the initial zero-digit segment the margin recurrence is simply

\[
z_{j+1}=\frac{3^{b_j}z_j}{2}.
\]

Multiplication by \(3\) does not change the binary valuation, while division by \(2\) lowers it by one. Hence

\[
v_2(z_j)=v_2(z_0)-j.
\]

The parity law (151) requires \(z_\tau\) to be odd because \(e_\tau=-1\). Therefore

\[
\boxed{
\tau=v_2(G)
}
\tag{155}
\]

for a hypothetical small necklace-minimal non-descender. More generally, the same argument applies to any necklace-minimal realizer satisfying the activation bound, with \(G\) replaced by \(|x-y|\). The high champions obey this law exactly: their first nonzero wrap digit is \(-1\), and its index equals the binary valuation of their signed margin. This is now regression-tested in `tests/test_cst_wrap.py`.

Thus the initial cyclic odometer of a hypothetical counterexample is not free. Its exact-forward length is precisely the binary valuation of its already small margin. Only after that valuation is exhausted can the mandatory upward modular jump occur.



### 9.28 Terminal zero-digit cascade and ternary margin divisibility

Let \(\lambda\) be the last index with a nonzero wrap digit. Every later digit vanishes, so the margin recurrence over the remaining terminal segment is purely multiplicative. If that segment has length \(L\) and contains \(r\) odd bits, then

\[
\boxed{
2^L z_0=3^r z_{\lambda+1}.
}
\tag{156}
\]

Since \(\gcd(2,3)=1\), it follows immediately that

\[
\boxed{
3^r\mid z_0.
}
\tag{157}
\]

For a hypothetical non-descender \(z_0=-G\), the number of odd bits after the last nonzero wrap digit is therefore bounded by the ternary valuation of the already tiny margin:

\[
\boxed{
r\le v_3(G).
}
\tag{158}
\]

Thus the terminal inverse-collapse cascade is not merely an empirical feature of champions. It is forced by divisibility: nonzero wrap activity cannot terminate until only logarithmically many odd bits remain. After the last nonzero digit, all rotation realizers obey exact forward steps, so the terminal rotations form a genuine inverse-Collatz chain merging into the original seed.

The bound is quantitatively strong because

\[
G<\frac{q}{2^k}\le \frac{q_0}{2^k}.
\]

For example, this gives \(G\le233\) at layer \(970\) and \(G\le393\) at layer \(1635\). Hence the initial activation time and terminal cascade weight obey the finite bounds

\[
\tau=v_2(G),\qquad r\le v_3(G),
\]

with \(v_2(G)\le7\) and \(v_3(G)\le4\) at layer \(970\). Exact layerwise values are stored in `data/cst-margin-valuation-bounds.json`.

The boundary of the cyclic odometer is therefore controlled by the prime factorization of a very small integer:

\[
\boxed{
\text{binary valuation controls initial activation;
ternary valuation controls terminal inverse collapse.}
}
\tag{159}
\]


### 9.29 Margins are a modular geometric progression

The one-step margin recurrence has an even simpler modular form. Since the wrap-digit term is a multiple of \(D\),

\[
z_{t+1}\equiv \frac{3^{b_t}z_t}{2}\pmod D.
\]

Because \(D\) is odd, \(2\) is invertible modulo \(D\). Thus, if \(w_t\) odd bits occur before cut \(t\),

\[
\boxed{
z_t\equiv z_0\,3^{w_t}2^{-t}\pmod D.
}
\tag{160}
\]

This multiplication orbit is automatically periodic after one necklace cycle because

\[
3^d2^{-k}\equiv1\pmod D,
\]

which is exactly the defining relation \(D=2^k-3^d\).

The representatives carry the descent information. For any rotation,

\[
z_t=x_t-y_t=\frac{Dx_t-q_t}{2^k}.
\]

If the rotation descends, then \(z_t>0\), and positivity of \(q_t\) together with \(x_t<2^k\) gives

\[
0<z_t<D.
\]

Hence every descending rotation margin is literally the least positive residue of the modular geometric progression (160). A non-descending rotation is an exceptional negative representative; when its margin is small, it is congruent to a residue near \(D\). In particular, the necklace-minimal counterexample problem can now be stated as a modular-multiplication avoidance problem:

\[
\boxed{
\text{Can the orbit }-G\,3^{w_t}2^{-t}\pmod D
\text{ avoid positive least residues at exactly one cyclic position?}
}
\tag{161}
\]

This is a major compression of the original problem. The same bit sequence controls both the coefficient-positive real multipliers \(3^{w_t}/2^t\) and the modular multipliers \(3^{w_t}2^{-t}\pmod D\). Early in a small-seed necklace there is no modular reduction: the negative margin is simply scaled until binary valuation exhaustion forces the first upward activation. The rest of the necklace is the arithmetic dance by which this modular geometric progression returns to its tiny negative initial representative.


### 9.30 Arithmetic quantization of the margin and the first jump

The semigroup form gives an additional divisibility constraint. Let

\[
g=\gcd(q,D).
\]

Since \(q=Dy+3^dG\) and \(D\) is coprime to \(3\), every common divisor of \(q\) and \(D\) divides the non-descent margin:

\[
\boxed{
g\mid G.
}
\tag{162}
\]

Thus a large reduced-shadow gcd is an immediate obstruction to a small-margin counterexample. More importantly, the prime factorization of \(G\) is now constrained from three directions:

1. \(v_2(G)\) fixes the initial activation time;
2. \(v_3(G)\) bounds the terminal inverse-collapse weight;
3. every prime factor of \(\gcd(q,D)\) must occur in \(G\).

The first upward jump also has an exact quantitative form. Write \(\tau=v_2(G)\), let \(w_\tau\) odd bits occur before \(\tau\), and define the odd positive integer

\[
H=\frac{3^{w_\tau}G}{2^\tau}.
\]

Immediately before activation the counterexample margin is \(z_\tau=-H\). If the activation bit is \(b_\tau\), the forced digit \(e_\tau=-1\) gives

\[
\boxed{
z_{\tau+1}=\frac{D-3^{b_\tau}H}{2}.
}
\tag{163}
\]

Hence the positive modular excursion does not begin at an uncontrolled point: it begins within \(O(H)\) of \(D/2\), where \(H\) is small because both \(G\) and \(\tau\) are small. The rest of the necklace is a bounded-digit odometer that must transport this nearly half-modulus positive margin to the terminal near-third-modulus cancellation, using only the coefficient-positive bit sequence, and return with error exactly \(-G\).

This is a substantially sharper arithmetic picture of the remaining obstruction.


### 9.31 Zero-run wrap exclusion and exact terminal doubling

A nonzero wrap digit on a zero bit is necessarily \(-1\), hence it is an upward half-modulus jump. Suppose \(j\) is the last nonzero wrap digit inside the terminal zero run. Every later bit is zero and every later wrap digit vanishes, so all subsequent rotation realizer transitions are exact halvings. The jump gives

\[
x_{j+1}=\frac{x_j}{2}+2^{k-1}>2^{k-1}.
\]

There are \(k-1-j\) exact halvings remaining before the cycle returns to \(x_0\), hence

\[
\boxed{
x_0>2^j.
}
\tag{164}
\]

Consequently, once \(x_0\) is small compared with the exponentially late trailing-zero positions, no nonzero wrap digit can occur inside the terminal zero run. This smallness is quantitative rather than merely heuristic. A non-descender obeys the zero-defect roof \(x_0<q_0/D\), while the final odd position \(p\) is at least \(d-1\). Exact evaluation through layer \(1000\) gives
\[

\frac{q_0}{D}<2^{d-1}

\]
for layer \(3\) and every audited layer \(n\ge5\), with the tiny exception \(n=4\) recorded explicitly; the audit is stored in `data/cst-zero-run-exclusion.json`; Rhin-type polynomial control makes the same separation overwhelmingly asymptotic. Thus the exclusion is unconditional throughout the currently certified reduction regime and in the asymptotic polynomial-roof regime. Since every trailing-zero position is strictly larger than \(p\), the jump bound (164) is incompatible with the roof there. Therefore every trailing-zero transition is exact:

\[
\boxed{
x_{i+1}=x_i/2
\quad\text{throughout the terminal zero run.}
}
\tag{165}
\]

If the final odd bit is at position \(p\) and is followed by \(E\) zeros, then the rotation immediately after that odd bit is exactly

\[
\boxed{
x_{p+1}=2^E x_0.
}
\tag{166}
\]

This proves the exact terminal doubling chain observed in the champions, rather than treating it as a numerical coincidence.

The final odd transition itself satisfies

\[
\frac{3x_p+1}{2}-e_p2^{k-1}=2^E x_0,
\]

so

\[
\boxed{
x_p=\frac{2(2^E x_0+e_p2^{k-1})-1}{3}.
}
\tag{167}
\]

For small \(x_0\), \(e_p=-1\) is impossible because the numerator would be negative. Hence the terminal odd transition has only three types:

1. \(e_p=0\): a small exact odd inverse preimage;
2. \(e_p=1\): a lower-third modulus-scale preimage;
3. \(e_p=2\): an upper modulus-scale preimage.

The high champions exhibit types \(0\) and \(1\). Type \(1\) is not inverse freezing of the actual Collatz trajectory; it is a downward modular wrap. This distinction is important: exact zero-run freezing is unconditional in the small-seed regime, while inverse freezing at the final odd cut occurs exactly in the \(e_p=0\) branch.


### 9.32 Terminal modulo-\(3\) selection law

The exact terminal doubling chain interacts sharply with the modulo-\(3\) inverse-freezing obstruction. Let \(p\) be the final odd position, followed by \(E\) zeros. Integrality of the terminal odd preimage formula (167) requires

\[
2^{E+1}x+e_p2^k\equiv1\pmod3.
\tag{168}
\]

On the other hand, the endpoint of the original realized word satisfies

\[
y\equiv
\begin{cases}
2\pmod3,&E\ \text{even},\\
1\pmod3,&E\ \text{odd}.
\end{cases}
\tag{169}
\]

If inverse freezing is residue-compatible, then \(x\equiv y\pmod3\), equivalently \(3\mid G\). In either parity case one then has

\[
2^{E+1}x\equiv1\pmod3.
\]

Substitution in (168) forces

\[
e_p2^k\equiv0\pmod3.
\]

Since \(e_p\in\{0,1,2\}\) in the small-seed terminal regime, this gives the exact selection law

\[
\boxed{
3\mid G\quad\Longrightarrow\quad e_p=0.
}
\tag{170}
\]

Thus residue-compatible inverse freezing forces the final odd transition itself to be an exact inverse step, not merely an exact trailing-zero chain. The converse also holds: if \(e_p=0\), the final odd-plus-zero suffix is a genuine inverse merger into \(x\), and the endpoint residue theorem forces \(x\equiv y\pmod3\). Consequently the final odd digit is an exact margin-divisibility detector:

\[
\boxed{
e_p=0\quad\Longleftrightarrow\quad 3\mid G.
}
\tag{171}
\]

Conversely, if \(e_p>0\), then \(3\nmid G\), so no positive-weight inverse-freezing rotation can merge into the original seed.

This creates a powerful terminal dichotomy:

1. **Exact-inverse branch:** \(3\mid G\) and \(e_p=0\). The final odd rotation is a genuine inverse preimage, and the terminal inverse cascade is dynamically real.
2. **Modular-terminal branch:** \(e_p>0\). Then inverse freezing into \(x\) is modulo-\(3\) impossible, so negative inverse-freezing terminal uplifts cannot occur at all.

Low-layer exact-zero-run necklaces obey the first implication without exception; it is regression-tested in `tests/test_cst_wrap.py`.


### 9.33 Isolated terminal activation in the modular branch

The terminal divisibility theorem interacts with the margin-divisibility detector in a particularly rigid way. Suppose the modular-terminal branch holds, so \(3\nmid G\). Since the number \(r\) of odd bits after the last nonzero wrap digit satisfies \(3^r\mid G\), necessarily \(r=0\). Thus there are no odd bits after the last nonzero digit. Zero-run wrap exclusion also rules out nonzero digits in the trailing zeros themselves. Consequently the last nonzero digit must occur exactly at the final odd position \(p\).

In the small-seed non-descender regime a negative final odd digit is impossible, so

\[
\boxed{
3\nmid G
\quad\Longrightarrow\quad
e_p\in\{1,2\},\quad
e_j=0\ \text{for every }j>p.
}
\tag{172}
\]

Hence the modular branch has an isolated terminal activation: one positive downward wrap at the final odd bit, followed by an exact halving chain.

Writing \(E\) for the trailing zero count, the terminal margin cascade is explicit:

\[
z_{p+1}=-2^E G,
\qquad
\boxed{
z_p=\frac{e_pD-2^{E+1}G}{3}.
}
\tag{173}
\]

The second value is positive and modulus-scale, while the following exact halvings carry the small negative margin back to \(z_0=-G\). Thus the sign excursion in the modular branch is compressed into the terminal even rotations, which are dynamically benign because they descend into the original seed.

This gives a sharp branch comparison:

- exact-inverse branch \(e_p=0\): terminal inverse preimages are real and \(3\mid G\);
- isolated modular branch \(e_p\in\{1,2\}\): inverse freezing is impossible, terminal activation is unique, and its arithmetic is completely explicit.


### 9.34 Parallel structural audit tooling

The structural reduction is now accompanied by a multiprocess auditor, `cst_parallel_audit.py`. For every audited layer it computes the inverse-bootstrap tail radius and terminal integer ceiling, the positive-wrap activation comparison, the zero-run exclusion comparison, and the maximum binary/ternary valuations available to a positive counterexample margin. This makes the inverse/odometer constraints dense layerwise data rather than isolated stress-layer computations.



The first full parallel audit covered layers \(3\le n\le10{,}000\)—9998 layers in 22.7 seconds on 48 processes. The structural picture is uniform: the only quantization or zero-run exclusion failure in the range is the tiny layer \(4\); positive-wrap activation bounds hold everywhere; the terminal inverse-ceiling bound never exceeds \(129\); the largest initial logarithmic odd-tail radius is \(14\), attained at layer \(9615\); and the positive-margin ceilings imply \(v_2(G)\le11\), \(v_3(G)\le7\) throughout the range. The complete rowwise artifact is `data/cst-parallel-structural-audit-3-10000.json`.

In addition, `cst_terminal.py` provides a unified terminal-branch report: exact zero-run freezing, exact terminal doubling, final odd digit, exact-inverse versus isolated-modular branch, terminal tail weight, and validation of the terminal margin formula. Regression tests exercise both terminal branches on the high-champion necklaces.




The generalized enumerator also exposed the exact bounded-tail boundary law. If a carry orbit begins with nonnegative initial carry \(C\) and ends at zero over a tail of odd weight \(r\), then its weighted tail sum is

\[
oxed{-3^r C.}
ag{174}
\]

Thus positive-margin counterexample tails cannot be represented with a nonnegative incoming carry and terminal zero carry; they require a negative incoming boundary state or a nonzero terminal boundary state. This sign asymmetry is now a central clue. It is implemented in `bounded_tail_carry_orbits`, which enumerates sparse carry orbits for prescribed nonzero boundary states and records their exact weighted sums. This is the first component of the finite carry/odometer constraint solver.




A first signed-boundary probe strengthens the boundary clue. For the elementary tails `100` and `1100`, scanning incoming carries in \([-5,5]\) found no negative incoming carry that returned to terminal carry zero. This motivates the conjectural signed-carry return obstruction: a negative incoming carry cannot return to zero through the bounded digit alphabet. If proved, positive-margin counterexample odometers would face a fundamental sign incompatibility. The experimental enumerator is `signed_tail_carry_orbits` in `cst_wrap.py`; broader sparse-tail scans are the next step.




### Negative-carry sign invariance theorem

The signed-carry return obstruction is in fact exact. Let a boundary carry \(C_{j-1}\) be negative. Since it is integral, \(C_{j-1}\le-1\).

On a zero bit, the digit constraint \(e_j\in\{-1,0\}\) and
\(e_j=2C_j-C_{j-1}\) imply
\[
2C_j=C_{j-1}+e_j\le-1+0<0,
\]
so \(C_j<0\).

On an odd bit, \(e_j\in\{-1,0,1,2\}\) and \(e_j=2C_j-3C_{j-1}\) imply
\[
2C_j=3C_{j-1}+e_j\le-3+2=-1,
\]
so again \(C_j<0\).

Therefore negativity of a carry is a strict invariant:

\[
\boxed{C_{j-1}<0\quad\Longrightarrow\quad C_j<0.}
\]

Consequently a negative incoming boundary carry can never return to terminal carry zero, no matter how long the tail is. The finite scans were evidence for a theorem with a one-line inductive proof. Hence any zero-terminal carry episode must begin with nonnegative incoming carry; combined with the boundary sum law \(S=-3^rC\), its weighted tail sum is nonpositive. Positive-margin inverse-collapse episodes therefore cannot close exactly at terminal carry zero. This is a major sign obstruction for the cyclic-odometer counterexample model.




### Fractional cyclic carriers

Dividing the exact margin recurrence by \(D\) gives a dual carry recurrence. Put
\[
c_t=\frac{z_t}{D}.
\]
Then
\[
\boxed{c_{t+1}=\frac{3^{b_t}c_t-e_t}{2}.}
\]
Thus the necklace is a fractional cyclic carrier. For a hypothetical small non-descender its boundary value is
\[
\boxed{c_0=-\frac GD\in(-1,0).}
\]
By contrast, an integer cyclic carry representation telescopes over the full cycle to a weighted sum equal to \(D\) times its integer boundary carry. Hence the counterexample problem is precisely a quantization-gap problem: realize a cyclic bounded-digit carrier whose boundary state is a strict fraction in \((-1,0)\). The exact orbit is implemented as `fractional_carry_orbit` in `cst_wrap.py`.




### Irrational-slope lattice-path formulation

Coefficient positivity is a lattice-path condition. After \(t\) steps containing \(w_t\) odd bits, the coefficient is exactly
\[
A_t=3^{w_t}2^{-t}.
\]
A first-crossing word therefore satisfies
\[
A_t\ge1\quad(t<k),\qquad A_k<1.
\]
Equivalently, its lattice path stays on or above the irrational slope \(\log2/\log3\) at every proper prefix and drops below it only at the endpoint. Since an odd step multiplies the coefficient by \(3/2\), a crossing below \(1\) can occur only on a zero bit; hence every such word has a nonempty terminal zero run. This geometric formulation is implemented in `cst_lattice.py` and is the natural entry point for Christoffel/Sturmian combinatorics.




### Unique-weight quantization theorem

The lattice condition quantizes the odd weight. Because the final crossing must occur on a zero bit, the penultimate coefficient \(2A_k\) lies in \([1,2)\). Hence
\[
\boxed{2^{k-1}\le3^d<2^k.}
\]
For fixed length \(k\), at most one power of \(3\) can lie in this dyadic interval, since consecutive powers of \(3\) differ by a factor \(3>2\). Thus a coefficient-positive first-crossing word of length \(k\) has either a unique possible odd weight or no admissible odd weight at all. This is the exact arithmetic source of the sparse length/weight distribution observed in the scans, and is implemented as `admissible_odd_weight` in `cst_lattice.py`.




### Ordinary stopping-time bridge

Coefficient positivity has a direct ordinary-dynamics consequence. Along the realized trajectory,
\[
T^t(x)=A_tx+B_t,\qquad B_t\ge0.
\]
Since \(A_t\ge1\) at every proper prefix, none of those proper values can lie below \(x\). Hence a non-descending endpoint \(y\ge x\) implies that the ordinary accelerated-Collatz stopping time of \(x\) exceeds the full coefficient-crossing length \(k\). This bridge is implemented in `cst_stopping.py` and regression-tested on generated first-crossing words. It reframes the remaining necklace-minimal case as an anomalous long-survival problem in ordinary Collatz dynamics, not merely a modular-residue problem.




### Inverse-ceiling stopping-time certificate

The inverse-bootstrap terminal ceiling \(129\) is far inside the directly verifiable range. Exact accelerated-Collatz evaluation for \(2\le x\le129\), excluding the trivial accelerated fixed cycle at \(x=1\), gives maximum ordinary stopping time \(59\), attained at \(x=27\), with data in `data/cst-stopping-times-1-129.json`. Thus any harmful rotation forcing the original seed into the inverse-ceiling range is incompatible not only with coefficient descent data but also with ordinary finite stopping-time verification. This certificate supports the ordinary stopping-time bridge; it does not by itself bound a necklace-minimal seed.




### Terminal inverse preimages are never harmful

In the exact-inverse terminal branch, the final odd preimage is
\[
x_p=(2^{E+1}x-1)/3,
\]
where \(E\ge1\) is the nonempty terminal zero-run length. For \(x>1\),
\[
x_p-x=((2^{E+1}-3)x-1)/3>0.
\]
Thus the terminal inverse preimage is always larger than the original seed. It cannot be the harmful smaller rotation needed to activate inverse-bootstrap ceilings. Consequently harmful rotations, if they exist at all, must occur strictly before the final odd transition. This further localizes the remaining obstruction away from the terminal inverse branch itself.




### Terminal power-tail divisibility law

The joint automaton yields an exact divisibility law on the elementary terminal tail \(10^E\). Besides the all-zero orbit, the unique nonzero boundary-zero carry chain begins \((2,-1)\) and continues with zero digits. Writing the incoming activated margin as \(-H\), integrality forces
\[
\boxed{2^{E+1}\mid H,}
\]
and the terminal margin is then exactly
\[
\boxed{-3H/2^{E+1}.}
\]
Thus nonzero terminal carry chains impose pure dyadic quantization on the activation margin. This is implemented as `terminal_power_tail_return` in `cst_joint.py` and explains the admissible values \(H=4\) for \(10\) and \(H=8\) for \(100\) found in the probe.




### Oddness incompatibility at first activation

The first-activation quantization makes the activated margin odd. Indeed, with \(\tau=v_2(G)\),
\[
H=3^{w_\tau}G/2^\tau
\]
is odd. On the other hand, a nonzero boundary-zero carry chain traversing the elementary terminal tail \(10^E\) requires \(2^{E+1}\mid H\), impossible for \(E\ge1\) when \(H\) is odd. Therefore such a pure terminal power-tail chain cannot originate at the first activation. Any nonzero terminal carry chain compatible with a counterexample must either begin after further interior structure has changed the margin parity or involve additional odd bits before the terminal zero run. This is a sharp time/separation constraint linking initial activation to terminal collapse.




### Reverse activation congruences

The joint automaton now has a general reverse divisibility mechanism. For a prescribed digit vector, unrolling the margin recurrence gives
\[
z_j=(A_jH+B_jD)/2^j
\]
with \(A_j\) odd. Hence integrality is equivalent to nested power-of-two congruences on the activated margin \(H\), computable exactly by `activation_congruence` in `cst_joint.py`. This generalizes the terminal power-tail law beyond the special shape \(10^E\): every returning terminal carry chain has an associated dyadic activation congruence. Since the first-activation margin is odd, any chain whose least positive congruence forces \(H\equiv0\pmod2\) cannot originate at first activation.




### Zero-sum tail parity theorem

The congruence scan has a one-line exact proof. Let a tail have weighted wrap sum zero:
\[
\sum_{j=0}^{s-1}e_j2^j3^{r_{j+1}}=0.
\]
Modulo \(2\), every term with \(j\ge1\) vanishes, while the first power of three is odd. Therefore
\[
\boxed{e_0\equiv0\pmod2.}
\]
Since integrality of the margin recurrence gives \(e_0\equiv z_0\pmod2\), the incoming margin \(z_0\) is even. Equivalently, a zero-sum/inverse-freezing tail can never begin at the first activation, where \(z_\tau=-H\) with \(H\) odd. If the tail begins on a zero bit, the conclusion strengthens to \(e_0=0\); on an odd bit it forces \(e_0\in\{0,2\}\). Thus inverse freezing is strictly separated from the initial upward activation.




### Leading-zero stripping theorem

The zero-sum parity theorem propagates through an initial zero run. If a zero-sum tail begins with a zero bit, its first digit must be even, hence necessarily \(e_0=0\). That first term then contributes nothing to the weighted tail sum, so the remaining tail is again zero-sum. Repeating the argument proves:
\[
\boxed{\text{all digits before the first odd bit of a zero-sum tail vanish}.}
\]
If there are \(a\) such leading zero bits, exact halving also forces \(2^a\mid H\), where \(-H\) is the incoming margin. At the first odd bit the zero-sum parity theorem allows only \(e\in\{0,2\}\). Thus inverse-freezing tails begin with an exact halving prelude, followed by either exact odd propagation or a downward double wrap—not by upward activation.




### Inverse-freezing ignition law

The stripping argument determines the first nonzero digit of every zero-sum tail. Until that digit, zero bits are forced to emit \(0\), while odd bits may emit either \(0\) or \(2\). If an odd bit emits \(0\), the remaining tail is still zero-sum and the argument repeats. Consequently the first nonzero digit, if one exists, must occur on an odd bit and must be
\[
\boxed{e_j=2.}
\]
A solitary nonzero digit cannot cancel, so there is a following position. Reducing the weighted zero-sum identity modulo \(4\) after factoring out \(2^j\) shows that the next digit is odd:
\[
\boxed{e_{j+1}\equiv1\pmod2.}
\]
In particular, if the following bit is zero then necessarily \(e_{j+1}=-1\); if it is odd then \(e_{j+1}\in\{-1,1\}\). Thus inverse-freezing carry episodes ignite with a downward double wrap and an immediate odd parity correction, explaining the ubiquitous \((2,-1)\) chains as a modular theorem rather than an empirical pattern.




### Universal upper margin bound

The fractional carrier has a universal one-sided bound. For any rotation of a positive-\(D\) necklace,
\[
z=x-y<D.
\]
Indeed, multiplying by \(2^k\) and using \(y=(3^dx+q)/2^k\) gives the equivalent inequality
\[
x<2^k+\frac qD,
\]
which is immediate because \(x\le2^k\) is the least positive modular realizer and \(q/D>0\). Hence every descending positive margin lies strictly below the defect scale:
\[
\boxed{z/D<1.}
\]
In the certified small-correction regime, negative margins are also tiny compared with \(D\), so the full cyclic fractional carrier is confined to the unit interval \((-1,1)\). The return map is therefore a bounded piecewise-affine beta-transformation-like dynamical system rather than an unbounded arithmetic orbit.




### Beta-branch interval constraints

Once the fractional carrier is confined to the unit interval, the admissible digit branches acquire simple geometric constraints. Write \(c=z/D\).

On a zero bit:
\[
e=0\Rightarrow c'\in(0,1/2),\qquad
e=-1\Rightarrow c'\in(1/2,1).
\]

On an odd bit, requiring \(c'\in(0,1)\) gives simple interval restrictions:

- \(e=-1\): \(0<c<1/3\);
- \(e=0\): \(0<c<2/3\);
- \(e=1\): \(1/3<c<1\);
- \(e=2\): \(2/3<c\).

Thus the return map is a time-inhomogeneous beta-transformation controlled by the coefficient-positive bit sequence, with overlapping branch regions
\[
(0,1/3),\quad(1/3,2/3),\quad(2/3,1).
\]
The phase dashboard plots these branches explicitly. This is a promising alien-mathematics connection: kneading theory and renormalization of piecewise-affine interval maps may apply to the remaining cyclic quantization problem.




### Centered realizer displacement

The fractional carrier has an exact realizer-floor interpretation. Let
\[
R_t=\frac{q_t}{D},\qquad u_t=x_t-R_t.
\]
Then the endpoint identity gives
\[
\boxed{\frac{z_t}{D}=\frac{u_t}{2^k}.}
\]
Consequently
\[
z_t>0\iff x_t>R_t,
\]
so descent of a rotation is exactly positivity of its centered displacement. The unnormalized displacements satisfy the simpler half-modulus recurrence
\[
\boxed{u_{t+1}=\frac{3^{b_t}u_t-e_t2^k}{2}.}
\]
After division by \(2^k\), this is the same fractional beta-map recurrence. Thus the entire realizer-floor problem is the sign problem for a cyclic beta-expansion centered at the correction reference orbit. This identity is implemented as `centered_realizer_displacements` in `cst_wrap.py`.




### Terminal beta-threshold geometry

The isolated modular terminal branch has a simple beta-transformation interpretation. Its exact margin formula is
\[
z_p=\frac{e_pD-2^{E+1}G}{3},\qquad e_p\in\{1,2\}.
\]
In normalized form,
\[
\boxed{c_p=\frac{e_p}{3}-\frac{2^{E+1}G}{3D}.}
\]
Thus the terminal odd state lies exponentially close to, but strictly below, the exact beta-branch threshold \(e_p/3\). The downward digit \(e_p\) then crosses the unit-interval boundary into the tiny negative terminal margin
\[
c_{p+1}=-\frac{2^EG}{D}.
\]
The return-map dashboard therefore marks vertical threshold lines at \(1/3\) and \(2/3\) and outlines the final odd transition. In the exact-inverse branch \(e_p=0\), no such modular boundary crossing occurs. This geometric formulation makes the remaining obstruction precise: coefficient-positive lattice dynamics must somehow generate an exponentially close approach to a rational beta threshold at exactly the terminal odd position.




### Sign-hysteresis law

The beta return map has a rigid sign-transition structure. Assume the orbit is confined to the unit interval.

A positive-to-negative crossing can occur only on an odd bit through a downward digit:
\[
\boxed{
(e,c)=(1,\,<1/3)\quad\text{or}\quad(2,\,<2/3).
}
\]
All zero-bit transitions preserve or lift the sign, while odd digits \(-1,0\) cannot cross downward from positive to negative.

Conversely, a negative-to-positive exit requires the upward digit
\[
\boxed{e=-1.}
\]
For the tiny negative margins relevant to counterexamples, that exit lands near modulus scale \(1/2\):
\[
c'\approx
\begin{cases}
1/2,&b=0,\
1/2,&b=1,
\end{cases}
\]
with only lower-order corrections. Thus the counterexample odometer is a hysteresis loop: positive states approach a rational threshold \(e/3\), cross into a tiny negative interval, then undergo a mandatory upward reset to modulus scale. The remaining proof problem is to show that coefficient-positive lattice dynamics cannot close such a loop cyclically with the required tiny negative boundary state.




### Reverse modular rigidity theorem

The backward beta automaton explains why reverse enumeration collapses to at most two margin states. Inverting the margin recurrence gives
\[
z_t=\frac{2z_{t+1}+e_tD}{3^{b_t}}.
\]
Modulo \(D\), the digit term vanishes:
\[
\boxed{z_t\equiv2\,3^{-b_t}z_{t+1}\pmod D.}
\]
Thus the backward margin residue is completely independent of the wrap digits. Inside the unit interval \((-D,D)\), each residue has at most two representatives: \(r\) and \(r-D\). Reverse digit paths may proliferate through carry chains, but their initial margins collapse into these one or two sign representatives. This is exactly the phenomenon observed in the champion suffix benchmarks, where paired normalized states sum to zero after shifting by \(1\), equivalently differ by \(D\). The remaining counterexample question is therefore not the existence of the modular orbit but the **sign-selection problem** for these two representatives.




### Correction-orbit minimum theorem

The wrap-free correction reference orbit has a strict initial minimum. Unrolling its affine recurrence gives
\[
R_t=A_tR_0+B_t,
\qquad
A_t=\frac{3^{w_t}}{2^t},
\]
where \(B_t\ge0\) is the affine correction contribution. For a coefficient-positive first-crossing word, \(A_t\ge1\) at every proper prefix. Since the first bit is odd, the affine contribution is strictly positive there and remains so. Therefore
\[
\boxed{R_t>R_0\qquad(1\le t<k).}
\]
Thus the correction orbit returns to its unique minimum only at the cyclic boundary. This is the reference-orbit analogue of the ordinary stopping-time survival bridge. It is implemented as `correction_reference_minimum_gaps` in `cst_wrap.py` and validated on generated first-crossing words.

For a hypothetical non-descender, \(x_0<R_0\). Hence the original integer seed lies strictly below the unique minimum of the entire correction reference orbit. This is a strong geometric normalization of the realizer-floor obstruction.




### Harmful rotations are negative beta states

The correction-orbit minimum theorem has an immediate sign consequence for necklace-minimal counterexamples. Suppose \(x_0<R_0\) and a rotation is harmful in the realizer sense \(x_t<x_0\). Since \(R_t>R_0\) for every proper rotation,
\[
x_t<x_0<R_0<R_t,
\]
and therefore
\[
\boxed{x_t<R_t.}
\]
Equivalently, every harmful rotation is itself a non-descending negative beta state. Thus harmful rotations cannot be arbitrary modular accidents: they must lie in the rare negative region of the beta return map. This links inverse freezing directly to the sign-hysteresis law. In particular, a harmful inverse-frozen suffix begins at a negative state created by a downward threshold crossing, while its zero-sum tail cannot begin at the first upward activation.




### Negative ignition obstruction

There is a second, sharper use of unit-interval confinement. At a negative margin \(z<0\), the downward double wrap digit \(e=2\) on an odd bit is geometrically impossible. Indeed
\[
z'=\frac{3z-2D}{2}<-D.
\]
Thus, whenever all fractional cyclic carriers are confined to \((-D,D)\), a negative state cannot fire the ignition digit required of a nonzero zero-sum tail.

The required confinement has an exact separation certificate. The affine correction generated by any length-\(k\) bit sequence is at most the all-odd correction, so
\[
\frac{q}{2^k}\le \left(\frac32\right)^k-1.
\]
Consequently every negative margin satisfies
\[
0<-z=y-x<\frac{q}{2^k}<\left(\frac32\right)^k.
\]
If
\[
\boxed{D2^k>3^k,}
\]
equivalently \(D>(3/2)^k\), then every negative margin has magnitude below \(D\). Since positive margins satisfy \(z<D\) universally, the entire fractional carrier orbit is then confined to the open unit interval. This integer separation inequality holds at layers \(3\) and \(5\) through \(10000\) in the audit range, with only the tiny layers \(2,4\) failing; linear-forms separation gives the same overwhelming asymptotic regime.

Now suppose a zero-sum inverse-freezing tail begins at a negative margin. Before its first nonzero digit, all digits vanish and the margin remains negative. The inverse-freezing ignition theorem says that the first nonzero digit must be \(e=2\) on an odd bit. But the preceding paragraph shows that such a digit would force the next margin below \(-D\), contradicting unit-interval confinement. Therefore
\[
\boxed{
\text{a zero-sum inverse-freezing tail beginning at a negative margin has all wrap digits zero}.
}
\]

This has a sharp harmful-branch consequence. In any hypothetical non-descender, every harmful rotation is a negative beta state. If inverse freezing begins there in the separation-certified regime, its tail must be digit-zero. Consequently the intermediate least realizers along that tail are not merely congruent to the accelerated iterates: they are exactly the accelerated iterates, with no half-modulus correction. Thus harmful inverse freezing is restricted to a completely wrap-free terminal segment. Inverse freezing already implies endpoint merger; the new force of the obstruction is that every intermediate modular representative is dynamically exact. This sharply strengthens the valley-amplification problem: the smaller harmful seed must descend below itself and then recover along a terminal segment whose cyclic realizers undergo no modular correction at all.




### Information contraction and the positive-margin phase boundary

The lattice coefficient admits a concise information-theoretic interpretation. Define the entropy-like potential
\[
\mathcal H_t=t-w_t\log_2 3=-\log_2 A_t.
\]
A zero bit dissipates one unit of this potential, while an odd bit injects \(\log_2 3\). Coefficient positivity is exactly the statement that \(\mathcal H_t\le0\) at every proper prefix, with the first positive value occurring only at the terminal crossing. Thus the first-crossing condition is an exact entropy budget, not merely a metaphor: the counterexample must use accumulated odd-bit information injections without allowing the dyadic budget to become positive early.

The inverse Petri-net viewpoint has a parallel exact realization in the reverse beta automaton. Backward digit branching is the microscopic inverse dynamics, while the normalized margin is the macroscopic state. Champion terminal-suffix measurements in `data/cst-inverse-branching-entropy.json` show positive inverse branching entropy per step, typically \(0.2\)–\(0.35\) bits, yet the backward modular-rigidity theorem confines the initial margin to at most two sign representatives. Thus microscopic inverse entropy proliferates while macroscopic boundary-state entropy remains bounded by one bit. This is a rigorous discrete analogue of future-space contraction.

A parallel census now reveals a sharp phase boundary. The scan `data/cst-negative-beta-census-1-24.json` covers \(81{,}118\) lattice-admissible first-crossing words through length \(24\), including all rotation margins. Negative beta states occur only at lengths \(5\) and \(8\), exactly the non-separation-certified small cases in this range. There are only five such words, six negative rotation states total, and the maximum circular negative run is two. In every separation-certified word scanned, every rotation margin is strictly positive.

This motivates the sharp positive-margin problem:
\[
\boxed{
\begin{gathered}
\text{If a coefficient-positive first-crossing word satisfies }D2^k>3^k,\
\text{does every cyclic rotation satisfy }z_t=x_t-y_t>0?
\end{gathered}}
\]
An affirmative answer would imply the Canonical Descent Property throughout the certified asymptotic regime, with the tiny non-certified layers handled finitely. It is stronger than the necklace-minimal reduction but is now a precise phase-transition conjecture supported by the beta-map entropy collapse, inverse branching contraction, and the complete lattice census through length \(24\). It remains unproved.

**Length-\(27\) correction.** The phase boundary is in fact false already at length \(27\). The extended exact census `data/cst-negative-beta-census-25-27.json` scans all \(312{,}455\) first-crossing words of length \(27\). Although they are separation-certified, \(25\) words have at least one negative cyclic beta rotation state, with \(50\) negative rotation states in total. The minimum margin is \(-26\), the maximum circular negative run length is \(5\), and no negative state occurs at the initial rotation. Thus length \(27\) is the first observed separation-certified layer in which the strong positive-margin property fails.

The detailed artifact `data/cst-negative-beta-detail-27.json` records every negative rotation, margin, realizer, endpoint, and forward-lift datum. The \(25\) negative words belong to \(25\) distinct cyclic necklaces; none is a cyclic rotation of the exceptional renewal word `110110111111001111000101010`, although all have the same critical weight \(17\). Their negative margins are small (every one lies between \(-1\) and \(-26\)) and occur only in later rotations, predominantly rotations \(13\)–\(24\). This is precisely the sign-hysteresis regime predicted by the beta-threshold geometry, but the hoped-for universal exclusion is false. A decisive admissibility restriction now appears: **none of the \(50\) negative rotation words is coefficient-positive**. Every one fails the proper-prefix lattice condition by position \(12\) or earlier. Thus these negative states are not eligible first-crossing counterexample rotations. The correct refined problem is therefore not positivity of every arbitrary rotation; it is to prove that coefficient-positive rotations cannot occupy the negative beta region. The initial realizer remains positive-margin in every observed case.

This correction is important rather than merely negative evidence: it separates the strong positive-margin phase boundary from the weaker necklaces/minimality properties that may still suffice for descent. The length-\(26\) census remains completely positive (\(108{,}950\) words, minimum margin \(76\)), so the transition at length \(27\) is sharp in the current range. Length \(28\) has no first-crossing lattice words; length \(29\) is again completely positive across all \(663{,}535\) separation-certified words, with minimum margin \(45\) (`data/cst-negative-beta-census-28-30.json`). Thus negative beta states are intermittent rather than monotone: their occurrence at length \(27\) is a genuine arithmetic phenomenon, not the onset of a uniform failure regime. The next nonzero lattice length is even stronger evidence for that intermittency: length \(31\) has \(1{,}900{,}470\) separation-certified first-crossing words and again no negative rotation state at all, with minimum margin \(50\) (`data/cst-negative-beta-census-31.json`).

A dependency-free Rust streaming scanner (`cst_negative_beta_fast.rs`) now reproduces the Python census exactly at lengths \(24\), \(27\), and \(32\), while reducing the length-\(32\) scan from about \(59\) seconds in Python to about \(0.2\) seconds on 56 threads. It computes every cyclic rotation margin in \(O(k)\) per word without materializing the word population. The consolidated scan through length \(38\) is:

\[
\begin{array}{c|c|c|c}
k&\text{first-crossing words}&\text{negative-beta words}&\min\text{ margin}\hline
32&5{,}936{,}673&0&19\
34&13{,}472{,}296&0&121\
35&39{,}993{,}895&0&4\
37&87{,}986{,}917&0&31
\end{array}
\]

Lengths \(33,36,38\) have no first-crossing lattice words. Thus the length-\(27\) negative family remains an isolated phenomenon through nearly \(142\) million additional separation-certified words, although the length-\(35\) minimum margin \(4\) shows that the positive boundary is genuinely narrow (`data/cst-negative-beta-fast-census-33-38.json`).

The same Rust scan extends the clean range much farther:

\[
\begin{array}{c|c|c|c}
k&\text{first-crossing words}&\text{negative-beta words}&\min\text{ margin}\hline
39&257{,}978{,}502&0&83\
40&820{,}236{,}724&0&33\
42&1{,}899{,}474{,}678&0&42\
43&5{,}723{,}030{,}586&0&11
\end{array}
\]

Length \(41\) has no first-crossing lattice words. Hence, apart from the exceptional length-\(27\) family, no negative beta rotation occurs in more than \(8.70\) billion additional separation-certified words through length \(43\) (`data/cst-negative-beta-fast-census-39-43.json`). Rust and C++ are essentially tied for this integer/DFS workload, with Rust about \(10\%\) faster in the length-\(35\) benchmark on this machine; Rust is now the production scanner because of its memory-safe thread handling.




### Alternating collapse-suffix theorem

The cellular-automaton viewpoint yields an exact local binary law. For odd \(x\),
\[
v_2(3x+1)\ge r
\quad\Longleftrightarrow\quad
x\equiv-3^{-1}\pmod{2^r}.
\]
The least-significant binary digits of the 2-adic residue \(-1/3\) are alternating:
\[
\ldots010101.
\]
Consequently an odd accelerated state is followed by exactly \(r-1\) zero bits precisely when its binary expansion matches this alternating suffix to length \(r\) but not length \(r+1\). Thus every dramatic collapse in the bitwise spacetime diagram is preceded by a rigid alternating binary configuration. Longer collapse cascades cost exponentially more binary information: the residue class has density \(2^{-r}\) among odd integers.

This gives a precise cellular meaning to zero runs in parity words. An odd-to-zero run of length \(E\) is simultaneously

1. dissipation of \(E\) units of lattice entropy \(\mathcal H=t-w_t\log_2 3\), and
2. an alternating-suffix residue constraint of length \(E+1\).

In particular, the nonempty terminal zero run of every coefficient-positive first-crossing word forces the final odd accelerated state into such an alternating residue class. The exact law is implemented in `cst_cellular.py` as `alternating_suffix_length` and `collapse_signature`, with regression tests establishing equality for odd integers. The spacetime visualization is `visualizations/cst-cellular-dashboard.html`.

This does not yet prove the positive-margin phase boundary, but it reframes terminal inverse preimages as fixed points of a rigid binary string transducer: they must simultaneously satisfy the alternating collapse-suffix law, the correction congruence, and cyclic necklace rotation. Searching for a forbidden self-reproducing binary configuration is therefore no longer informal; it is the same necklace-minimal sign problem in bitwise form.




### Trailing-one expansion theorem and evolutionary rediscovery

The cellular law has a complementary expansion law. If an odd integer has exactly \(r\) trailing one bits, write it uniquely as
\[
x=2^rU-1,\qquad U\ \text{odd}.
\]
Then, for every \(0\le j\le r\),
\[
\boxed{T^j(x)=2^{\,r-j}3^jU-1.}
\]
In particular the first \(r-1\) iterates remain odd, the \(r\)-th iterate is even, and the initial accelerated odd-run length is exactly the trailing-one count \(r\). Thus solid blocks of trailing ones are **expansion fuel**, exactly dual to the alternating suffixes that control collapse cascades.

Compressing one maximal odd run and the following maximal zero run gives a second exact bitwise law. If
\[
z=v_2(3^rU-1),\qquad x'=\frac{3^rU-1}{2^z},
\]
and the next odd state is written \(x'=2^{r'}U'-1\), then
\[
\boxed{3^rU-2^{\,r'+z}U'=1-2^z.}
\]
This is a rigorous run-length dynamical system on positive odd parameters \(U\). Together with the alternating collapse-suffix theorem, it compresses Collatz spacetime into alternating fuel and collapse charges.

A small genetic-programming experiment independently rediscovered the expansion-fuel invariant. Evolving low-complexity symbolic expressions for \(\log(1+\tau)\) from odd-seed bitwise features produced the four-node predictor
\[
\log(1+2r),\qquad r=\operatorname{trailingones}(x),
\]
with correlation about \(0.86\)–\(0.87\) on disjoint validation ranges, while magnitude features such as \(\log x\) and bit length had essentially zero correlation. This is not a Lyapunov proof; it is successful hypothesis discovery. The evolved expression exposed the exact trailing-one theorem above and thereby connected the evolutionary and cellular directions. Artifact: `data/cst-evolution-stopping-time.json`. Implementation: `cst_evolve.py`, `trailing_ones`, `odd_run_iterate_formula`, and `odd_run_transition` in `cst_cellular.py`.




### Parity-vector permutation theorem and an information-theoretic no-go result

Let \(\Phi_n(x)\) be the first \(n\) accelerated-orbit parity bits. Exact inversion shows that \(\Phi_n\) is a permutation of \(\mathbb Z/2^n\mathbb Z\). The induction is short: after \(n\) steps the affine coefficient is \(3^{w_n}/2^n\), and the two lifts of a residue modulo \(2^n\) change the next parity state by the odd integer \(3^{w_n}\). Hence they produce opposite next bits, so exactly one lift realizes either prescribed continuation. Consequently

\[
\boxed{\text{every finite binary word is the parity word of exactly one residue class mod }2^n.}
\]

This is an important no-go theorem for naive information-theoretic approaches. There are no forbidden finite parity configurations, and the finite parity language has maximal entropy \(1\) bit per symbol. Infinite parity sequences correspond instead to unique \(2\)-adic integers. Thus Shannon entropy, compression ratio, or symbolic complexity of parity sequences alone cannot exclude a divergent positive orbit.

The useful information measure is more specific: the bitlength of the inverse parity-code residue. For a fixed positive integer \(x\), the inverse residue modulo \(2^n\) stabilizes at \(x\) once \(2^n>x\). Therefore, if one can prove that the least inverse residues compatible with increasingly long coefficient-positive/nonconvergent prefixes grow without bound, no fixed positive integer can generate such an infinite sequence. In this exact sense, the realizer-floor program is a minimum-description-length argument. It is not a loose compression heuristic.

The first-crossing lattice language is exponentially smaller than the full parity language at finite lengths. Through length \(24\), the largest enumerated entropy-rate proxy was about \(0.652\) bits per symbol versus the maximal \(1\). But it still contains exponentially many finite words, so mere counting remains insufficient. The information bottleneck appears instead in the inverse beta automaton: microscopic inverse digit paths proliferate, while macroscopic margin states collapse to at most two modular representatives. Thus the rigorous information-theoretic problem is the growth/sign selection of inverse codes, not the existence of parity patterns.

Implementation: `cst_symbolic.py`. Artifact: `data/cst-symbolic-information-audit.json`.




### Finite witness collapse theorem and cryptographic constraint form

The cryptographic framing yields a useful exact compression of the remaining problem. For a fixed coefficient-positive first-crossing word, write the accelerated trajectory in affine form
\[
v_t=A_tx+B_t,\qquad A_t=\frac{3^{w_t}}{2^t}.
\]
Every correction term \(B_t\) is nonnegative, while coefficient positivity gives \(A_t\ge1\) for every proper prefix. Therefore every intermediate non-descent inequality \(v_t\ge x\) is automatic. The only nonautomatic constraint is the endpoint. Since
\[
y=\frac{3^dx+q}{2^k},\qquad D=2^k-3^d,
\]
endpoint non-descent is exactly
\[
\boxed{Dx\le q.}
\]
Thus a nontrivial finite coefficient-stopping witness is compressed to the scalar modular system
\[
\boxed{3^dx+q\equiv0\pmod{2^k},\qquad x>2,\qquad Dx\le q.}
\]
If \(r\) is the least positive congruence realizer, feasibility is exactly \(r\le\lfloor q/D\rfloor\). This is the precise cryptographic hidden structure: a weighted correction sum must invert modulo \(2^k\) into an anomalously small positive realizer.

Moreover, coefficient positivity is linear in prefix odd weights because
\[
3^{w_t}\ge2^t
\]
is equivalent to an integer threshold \(w_t\ge m_t\). Consequently an entire layer can be encoded simultaneously with Boolean bit variables, linear prefix constraints, a Boolean-controlled linear correction recurrence, the affine endpoint equation, and \(y\ge x\). This exact system is implemented in `cst_solver.py` as `build_layer_problem`. It uses z3 adversarially: a model would be a genuine finite witness, while UNSAT is independent confirmation that no such witness exists at that layer.

Audit results:

- scalar witness audit through length \(24\): no nontrivial witness;
- layer-wide z3 UNSAT through length \(20\) at populated layers tested;
- lengths \(21,23,24\) remained unknown under a ten-second solver timeout, illustrating the exponential difficulty of the hidden-modular-inverse problem;
- the word \(10\) has trivial witness \(x=1,y=1\), excluded by \(x>2\).

Artifact: `data/cst-smt-witness-audit.json`.

The solver does not replace the proof. Its value is conceptual compression: all trajectory constraints collapse to one hidden modular inequality. Automated reasoning can certify finite layers, but the asymptotic proof must explain why lattice-admissible correction sums cannot produce small modular inverse realizers.




### Mixed-adic sign amplification

The \(2\)-adic viewpoint gives a precise amplification of the finite witness inequality. From
\[
2^ky=3^dx+q,\qquad D=2^k-3^d
\]
follows the exact identity
\[
\boxed{q-Dx=2^k(y-x).}
\]
Consequently the integer \(q-Dx\) is always divisible by \(2^k\). If a coefficient-stopping witness is non-descending, then either \(q-Dx=0\), corresponding to a cyclic endpoint, or
\[
\boxed{q-Dx\ge2^k.}
\]
There is no small positive violation. The remaining sign problem is therefore mixed-adic in a precise sense: \(q-Dx\) is forced to be \(2\)-adically small—indeed divisible by \(2^k\)—while the desired theorem is an Archimedean sign statement \(q-Dx<0\).

Equivalently,
\[
Dx-q=2^k(x-y),
\]
so positive margin is not merely positive modularly; every nonzero descent margin is amplified by the full layer modulus \(2^k\). This explains why finite parity information is invisible in ordinary magnitude: the parity-vector permutation is a \(2\)-adic phenomenon, while descent is an Archimedean ordering phenomenon. A successful proof must bridge those two topologies. This is the exact mixed-adic form of the positive-margin phase-boundary problem.




### Full-cycle charge contraction

The conserved margin charge has an especially simple end-of-word transformation. If
\[
2^ky=3^dx+q,\qquad D=2^k-3^d,
\]
then exact elimination gives
\[
\boxed{Dy-q=\frac{3^d}{2^k}(Dx-q).}
\]
Thus, in charge coordinates, a full coefficient-crossing word is a pure contraction by the final coefficient \(\rho=3^d/2^k<1\), with no additive forcing term. Equivalently,
\[
2^k(Dy-q)=3^d(Dx-q).
\]
The sign of the charge therefore cannot change across a full word: negative remains negative, positive remains positive, and zero remains cyclic. This is the exact topological contraction structure of the beta-margin system.

The consequence is double-edged. Simple contraction cannot by itself exclude negative states, because a negative charge survives while shrinking toward zero. However it reduces the remaining question to the initial selection of the sign at coefficient-crossing regeneration. If lattice and necklace constraints force the regenerated charge to be positive, then the compact margin dynamics cannot sustain a negative invariant section. Regression implementation: `full_cycle_charge_contraction_defect` in `cst_rotation.py`.




### Run-level Diophantine inverse equation

The run-transition algebra compresses the hidden modular-inverse problem into a chain of two-power/three-power equations. If an odd state \(x=2^aU-1\), with \(U\) odd, is followed by an odd run of length \(a\), a zero run of length \(z\), and then \(x'=2^{a'}U'-1\), exact arithmetic gives
\[
\boxed{2^{\,a'+z}U'-3^aU=2^z-1.}
\]
In the common sharp collapse case \(z=1\), this becomes
\[
\boxed{2^{\,a'+1}U'-3^aU=1.}
\]
Imposing the essential oddness of \(U'\) sharpens this to an exact inverse congruence. With \(m=a'+z\),
\[
\boxed{U\equiv3^{-a}\bigl(2^m-(2^z-1)\bigr)\pmod{2^{m+1}}.}
\]
For sharp collapses \(z=1\),
\[
\boxed{U\equiv3^{-a}(2^{a'+1}-1)\pmod{2^{a'+2}}.}
\]
Thus every run transition is not merely a Diophantine equation but a generalized alternating inverse-residue condition. These congruences are the local building blocks of the inverse tree. Champion crossings are dominated by sharp transitions: in the first high-champion probes, roughly \(51\%\)–\(69\%\) of odd runs have \(z=1\). Artifact: `data/cst-run-transition-champions.json`; implementation: `run_transition_inverse_residue` in `cst_cellular.py`.

This is a concrete bridge between the cellular automaton and the cryptographic witness formulation. Coefficient-positive lattice words force long chains of such equations; the positive odd parameters \(U\) are inverse-code variables whose size controls the realizer floor.




### End-to-end run correction decomposition

The terminal boundary can now be incorporated exactly. Write a coefficient-positive first-crossing word in maximal runs as
\[
1^{a_0}0^{z_0}1^{a_1}0^{z_1}\cdots1^{a_r}0^{z_r}.
\]
Compose only the interior transitions \(i<r\), producing integers \(C,M\) through the affine \(U\)-chain. Then the full correction term has the exact decomposition
\[
\boxed{q=3^d+2^{a_0}\bigl(3^{a_r}C-2^M\bigr).}
\]
Thus the entire correction is separated into:

1. the base power \(3^d\);
2. an initial trailing-one amplification \(2^{a_0}\);
3. a signed terminal/interior part \(3^{a_r}C-2^M\).

The sign and magnitude of the terminal/interior part are therefore arithmetic shadows of the whole run grammar. This is a compact exact bridge between binary cellular structure, inverse-residue chains, and the scalar witness inequality \(Dx\le q\). Implementation: `run_correction_decomposition` in `cst_cellular.py`; regression tests compare it with necklace corrections.




### Defect perturbation of inverse realizers

The inverse parity series gives a direct connection between positional defects and realizer bits:
\[
x\equiv-\sum_{i=1}^d\frac{2^{\alpha_i}}{3^i}\pmod{2^k}.
\]
Relative to the zero-defect roof \(\beta_i=\kappa(i-1)\), write \(\delta_i=\beta_i-\alpha_i\). Then
\[
\boxed{
x_{\rm actual}-x_{\rm roof}
\equiv
\sum_{\delta_i>0}
\frac{2^{\alpha_i}(2^{\delta_i}-1)}{3^i}
\pmod{2^k}.
}
\]
Every defect monomial is divisible by \(2^{\alpha_i}\). Thus defects form a triangular carry system: late defects cannot alter low inverse bits directly, while cancellation of high bits requires binary carry propagation across dyadic blocks. A small realizer is therefore not merely a small modular inverse; it is a high-cancellation binary carry configuration in this defect series. This connects the Christoffel defect expansion directly to the cellular-automaton obstruction. Implementation: `cst_inverse_defects.py`.




### Cryptographic carry frontier

The inverse-defect analysis yields a coarse but powerful two-sided quantity. Let
\[
C=\operatorname{bitlength}(x_{\rm roof})-\operatorname{bitlength}(x)
\]
be inverse bitlength cancellation, and let
\[
C_{\rm need}=\operatorname{bitlength}(x_{\rm roof})-\operatorname{bitlength}(\lfloor q/D\rfloor).
\]
A witness must at least satisfy \(C\ge C_{\rm need}\); otherwise \(x\) is already too long in binary to be below the correction floor. Define the clearance
\[
\boxed{\Delta_{\rm carry}=C_{\rm need}-C.}
\]
Positive clearance rules out a witness by bitlength alone; zero is inconclusive because bitlength is coarse. Finite scans through length \(16\) have positive minimum clearance outside the trivial length-\(2\) case, and high champions have growing clearance:
\[
\begin{array}{c|c|c|c}
n&C&C_{\rm need}&\Delta_{\rm carry}\ \hline
40&52&57&5\
93&130&141&11\
146&208&223&15\
199&288&307&19\
252&368&390&22\
305&449&471&22
\end{array}
\]
Thus inverse cancellation does grow, but correction-roof requirements grow faster along the champion extremal line. Artifacts: `data/cst-carry-frontier-2-16.json`, `data/cst-defect-carry-scan-16.json`, and the extended parallel frontier `data/cst-defect-efficiency-frontier-18-21.json` (minimum clearance 7,7,5 at lengths 18,20,21); implementation: `carry_frontier_data` in `cst_inverse_defects.py`.

The later semigroup scan exposed a sharper finite near-frontier at length \(27\): `110110111111001111000101010` has \(C=19\), \(C_{\rm need}=20\), and clearance \(1\). This does not contradict the champion trend, but it shows that low-clearance exceptional layers exist and that a proof cannot rely on a monotone length-\(24\) finite pattern. Notably, this word ends with the length-\(24\) high-risk word `110111111001111000101010`; the longer word is exactly `110` concatenated with that suffix. This suggests a renewal/lift grammar rather than isolated exceptional words.




### Exact positive-lift concatenation law

Concatenating completed first-crossing blocks directly is impossible: the first block already has terminal coefficient below one, so the concatenation crosses early. The correct renewal operation is to prepend a positive expansion lift. Let \(B\) be a coefficient-positive first-crossing word with final coefficient \(\rho_B<1\), and let \(P\) be a binary prefix whose every prefix coefficient is at least one. If its final coefficient \(C_P\ge1\) satisfies

\[
\boxed{C_P\rho_B<1,}
\]

then the concatenation \(PB\) is again a coefficient-positive first-crossing word. Indeed, coefficients inside \(P\) are positive by assumption; coefficients inside the suffix \(B\) are multiplied by \(C_P\ge1\); and the final coefficient is \(C_P\rho_B<1\). This is an exact renewal grammar for lattice words.

The example above is the simplest case: \(P=110\) has coefficient \(9/8\), and prepending it to the length-\(24\) high-risk word produces the length-\(27\) low-clearance word. Continued-fraction convergent blocks give much smaller positive lifts, but the positive lift must itself be coefficient-positive. The central inverse-cancellation problem can therefore be reformulated dynamically:

\[
\boxed{\text{can positive uplift blocks be arranged without diluting terminal inverse cancellation?}}
\]

Solid uplift prefixes empirically destroy cancellation and push the realizer toward the modulus top. This is another exact form of the same complementarity: the expansion needed to postpone coefficient crossing is in tension with the carry cancellation needed for a small inverse realizer.


The inverse lift of a concatenation can be written exactly. Let \(P\) have length \(l\) and weight \(w\), least realizer \(x_P\), and endpoint \(v_P\). Let \(B\) have length \(m\) and least realizer \(x_B\). Every realizer of the concatenation \(PB\) has the form

\[
x=x_P+2^l a.
\]

After the prefix, the state is

\[
v=v_P+3^w a.
\]

For the suffix to realize \(B\), this state must be congruent to \(x_B\pmod{2^m}\). Therefore

\[
\boxed{
a\equiv3^{-w}(x_B-v_P)\pmod{2^m},
\qquad
x_{PB}=x_P+2^l a.
}
\]

The concatenation correction is likewise exact:

\[
\boxed{q_{PB}=3^{\operatorname{wt}(B)}q_P+2^{\operatorname{len}(P)}q_B.}
\]

Thus renewal is a hidden-number problem in one integer \(a\). A small concatenated realizer requires the uplift endpoint \(v_P\) to be \(2\)-adically close to the suffix realizer \(x_B\). For the exceptional length-\(27\) word, \(P=110\), \(x_P=3\), \(v_P=4\), \(x_B=283\), and the suffix lift is only

\[
a=31\quad\text{in}\quad\mathbb Z/2^{24}\mathbb Z,
\]

giving \(x_{PB}=3+8\cdot31=251\). This is the precise arithmetic source of the anomalous cancellation. Random coefficient-positive uplifts at the next compatible continued-fraction scale do not show comparable lift smallness in initial probes; instead their lifts occupy a positive fraction of the suffix modulus. The uplift-renewal obstruction is therefore now explicit:

\[
\boxed{\text{coefficient-positive uplift endpoints must avoid small }2\text{-adic neighborhoods of suffix realizers}.}
\]

Implementation and regression tests: `cst_concat.py`, `tests/test_cst_concat.py`.


### Exhaustive first renewal frontier

The first nontrivial continued-fraction uplift after the length-\(27\) near-frontier is the positive block scale \((l,w)=(38,24)\). It has coefficient

\[
C_P=\frac{3^{24}}{2^{38}}\approx1.027472668,
\]

small enough that \(C_P\rho_B<1\). Every coefficient-positive uplift of this scale was enumerated exactly: \(257{,}978{,}502\) positive prefixes. The parallel artifact is `data/cst-uplift-renewal-scan-38-24.json`, implementation `cst_uplift_scan_parallel.cpp`.

The exhaustive result is a sharp two-dimensional obstruction:

\[
\begin{array}{c|c|c|c}
\text{extremal object}&x_P&a&x_{PB}\hline
\text{smallest prefix realizer}&671&10{,}545{,}453&2.8987\times10^{18}\text{smallest concatenated realizer}&29{,}391{,}525{,}423&0&29{,}391{,}525{,}423\text{smallest positive lift }(a=3)&246{,}250{,}492{,}155&3&1.0709\times10^{12}
\end{array}
\]

There are exactly three zero-lift uplifts. The best one has correction floor \(365\) but concatenated realizer \(29{,}391{,}525{,}423\), so

\[
x/\lfloor q/D\rfloor=80{,}524{,}700,
\qquad
\Delta_{\rm carry}=26.
\]

Thus one positive renewal step dilutes the length-\(27\) near-frontier from clearance \(1\) to clearance at least \(26\) in this exhaustive scale. More importantly, the scan separates the obstruction into two independent conditions: small suffix lift \(a\) and small prefix realizer \(x_P\). Either can occur separately, but the exhaustive frontier found no jointly small pair.

A useful structural interpretation is that positive uplift blocks are stripped lattice words. If \(P\) is coefficient-positive and \(1\le C_P<2\), then \(P0\) is a coefficient-positive first-crossing word; conversely, deleting one terminal zero from any first-crossing word gives such a positive prefix. This explains the exact count coincidence with the layer-\(23\) lattice census. The realizer transition across the appended zero is also exact. If \(v_P\) is the endpoint state after \(P\), then

\[
\boxed{
x_{P0}=x_P+(v_P\bmod2)\,2^{\operatorname{len}(P)}.
}
\]

Thus uplift realizers are not a new genus of object: they are one inverse bit away from ordinary lattice realizers. Renewal is therefore a self-similar inverse problem, not merely a concatenation heuristic.


### Exact renewal renormalization

The concatenation laws simplify further in normalized memory coordinates. Let the positive uplift \(P\) have length \(l\), weight \(w\), overcritical coefficient

\[
C=\frac{3^w}{2^l}>1,
\]

correction \(q_P\), and normalized memory \(M_P=q_P/3^w\). The affine endpoint after \(P\) is exactly

\[
\boxed{v_P=C(x+M_P).}
\]

If the following suffix \(B\) has length \(m\) and least realizer \(x_B\), write the intermediate state as

\[
v_P=x_B+t2^m.
\]

Since \(x_B\in[1,2^m]\) and \(v_P>0\), the wrap quotient satisfies \(t\ge0\). Substitution eliminates the inverse lift completely:

\[
\boxed{
x_{PB}=\frac{x_B+t2^m}{C}-M_P.
}
\]

Thus renewal has a sharp trichotomy-free dichotomy:

1. **Exact regeneration, \(t=0\):** the orbit literally enters the least suffix realizer, and
   \[
   x_{PB}=\frac{x_B}{C}-M_P.
   \]
2. **Modular wrap, \(t\ge1\):** immediately
   \[
   x_{PB}\ge\frac{2^m+1}{C}-M_P,
   \]
   an exponentially large lower bound in the suffix length.

Consequently, once the candidate realizer is below that exponential scale, only exact regeneration remains. This is a rigorous modular-repulsion reduction, independent of any unproved inverse-cancellation conjecture.

Exact regeneration has a dual ternary obstruction. The exact affine collision equation is

\[
3^wx_{PB}=2^lx_B-q_P.
\]

Modulo \(3^w\), the unknown \(x_{PB}\) disappears:

\[
\boxed{
x_B\equiv q_P2^{-l}\pmod{3^w}.
}
\]

The right side is exactly the numerical-semigroup endpoint residue \(Y_P\). Therefore, whenever \(x_B<3^w\), exact regeneration requires the exact hit

\[
\boxed{x_B=Y_P.}
\]

Thus small-seed renewal is a mixed-adic fixed-point problem: a binary inverse realizer of the suffix must exactly equal a ternary inverse endpoint residue of the uplift.


#### Positional corrections are injective

The correction \(q_P\) is not a lossy hash of the uplift positions; it is a complete positional encoding. If the one-positions are

\[
0=\alpha_1<\alpha_2<\cdots<\alpha_w,
\qquad
q=\sum_{i=1}^w3^{\,w-i}2^{\alpha_i},
\]

then the positions can be recovered one at a time by binary valuation. Indeed, after subtracting the previously recovered terms,

\[
R_i=3^{\,w-i}2^{\alpha_i}
+\sum_{j>i}3^{\,w-j}2^{\alpha_j}
=2^{\alpha_i}\left(3^{\,w-i}
+\sum_{j>i}3^{\,w-j}2^{\alpha_j-\alpha_i}\right).
\]

The bracket is odd because its first term is odd and every later term is even. Therefore

\[
\boxed{\alpha_i=v_2(R_i),}
\]

and \(q\) determines the entire position vector. Implementations: `correction_from_positions` and `decode_correction_positions`; the scale-\((19,12)\) regression test exhaustively verifies injectivity for all \(2{,}652\) positive strips.

Coefficient positivity also gives a uniform memory envelope. At the position of the \(i\)-th one,

\[
2^{\alpha_i+1}<3^i,
\qquad\text{hence}\qquad
\frac{2^{\alpha_i}}{3^i}<\frac12.
\]

Therefore

\[
\boxed{M_P=\frac q{3^w}<\frac w2.}
\]

Since positional corrections are injective, all nonzero endpoint-residue multiplicities are linearly bounded: for any fixed residue modulo \(3^w\), its possible positive corrections form one arithmetic progression inside an interval of length less than \((w/2)3^w\), so

\[
\boxed{
\operatorname{mult}(Y)\le \left\lfloor\frac w2\right\rfloor+1.
}
\]

This is a rigorous structural multiplicity cap, independent of any randomness heuristic. At scale \((19,12)\) the actual endpoint-residue map is even injective: all \(2{,}652\) residues are distinct, much stronger than the cap \(7\). The cap also shows that exact-target renewal decomposes into only \(O(w)\) possible wrap quotients rather than an exponential number of independent modular events.


Collision rigidity is stronger than the numerical cap suggests. Suppose two distinct strips of the same scale have corrections \(q_1,q_2\) with the same endpoint residue. Since multiplication by \(2^{-l}\) permutes residues,

\[
q_1-q_2=K3^w.
\]

Both corrections are odd, so \(K\) is even, while the memory envelope gives

\[
2\le |K|<\frac w2.
\]

Let \(r\) be the first index at which the two positional vectors differ, and write the smaller of the two \(r\)-th positions as \(\alpha\). Every term before \(r\) cancels, the first differing term has exact binary valuation \(\alpha\), and every later term is divisible by a higher power of two. Therefore

\[
\boxed{\alpha=v_2(K).}
\]

But \(0\ne|K|<w/2\), so \(v_2(K)=O(\log w)\). Hence colliding positional vectors must already diverge within the first \(O(\log w)\) odd positions:

\[
\boxed{r\le v_2(K)+1=O(\log w).}
\]

This is a powerful finite-type constraint: modular collisions cannot originate in the long terminal tail; they are forced into the highly constrained early lattice prefix. It gives a concrete route toward proving injectivity or much stronger multiplicity bounds at large scales.


The injectivity evidence is already much stronger than the uniform model predicts. For every minimal overcritical scale through length \(21\), all endpoint residues are distinct (`data/cst-endpoint-residue-injectivity-small.json`). The census includes

\[
\begin{array}{c|c|c|c}
(l,w)&N&\text{max multiplicity}&N^2/(2\,3^w)\\hline
(15,10)&476&1&1.9185\
(16,11)&961&1&2.6067\
(18,12)&2652&1&6.6170\
(19,12)&2652&1&6.6170\
(20,13)&8045&1&20.2977\
(21,14)&17637&1&32.5179
\end{array}
\]

The final column is the expected collision excess for uniform independent residues. Observing zero collisions through length \(21\) is therefore not a random coincidence. Part of the small-scale phenomenon has a simple explanation: through scale \((19,12)\), the total width of the memory interval is less than \(2\), so no nonzero even wrap quotient \(K\) can fit. But injectivity persists at lengths \(20\) and \(21\), where the memory width exceeds \(2\). This motivated the natural injectivity conjecture, but the exhaustive scale-\((38,24)\) collision scan disproves it. The scan `cst_collision_scan38.cpp` examined every one of the \(257{,}978{,}502\) positive strips by partitioning residues exactly and sorting each partition. The result is

\[
\boxed{
267\ \text{collision pairs},\qquad \text{maximum multiplicity }2.
}
\]

Artifacts: `data/cst-endpoint-collision-scan-38-24.json` and `data/cst-endpoint-collision-analysis-38-24.json`.

The collisions are nevertheless extraordinarily rigid. Every one of the \(267\) pairs has the same collision type:

\[
q_{\rm high}-q_{\rm low}=4\cdot3^{24},
\]

and in every pair the positional vectors first differ at the third odd position, where the smaller position is exactly \(2\). Thus the valuation law is sharp:

\[
v_2(4)=2.
\]

The lower-memory member ranges over approximately

\[
1.0052\le M_{\rm low}\le1.7405,
\]

while the higher-memory member is exactly four integer units higher:

\[
M_{\rm high}=M_{\rm low}+4.
\]

This is far sparser and more constrained than the uniform model. Uniform independent residues would predict approximately

\[
\frac{N^2}{2\,3^{24}}\approx117{,}822
\]

collision pairs, whereas exactly \(267\) occur—about \(0.23\%\) of the random expectation. Hence endpoint residues are emphatically not uniform at the collision level, but the simple injectivity conjecture is false. The correct refined problem is:

\[
\boxed{
\text{classify the finite collision channels and prove bounded multiplicity in each channel.}
}
\]

At scale \((38,24)\) there is effectively one channel: memory translation by \(4\), seeded by divergence at the third odd position. Understanding whether higher scales admit finitely many such channels, or a growing but controllable hierarchy, is now central to the endpoint-residue program.


The onset census makes this channel structure sharper (`cst_collision_scan_generic.cpp`; consolidated artifact `data/cst-endpoint-collision-channel-census.json`):

\[
\begin{array}{c|c|c|c|c}
(l,w)&N&\text{collision pairs}&\text{max mult.}&\text{memory width}\\hline
(31,20)&5{,}936{,}673&0&1&3.95929\
(32,21)&13{,}472{,}296&0&1&4.16448\
(34,22)&39{,}993{,}895&5&2&4.43815\
(35,23)&87{,}986{,}917&20&2&4.62059\
(37,24)&257{,}978{,}502&267&2&4.86387\
(38,24)&257{,}978{,}502&267&2&4.86387
\end{array}
\]

Thus residue collision onset is not explained merely by the memory width crossing \(4\): width \(4.164\) at weight \(21\) still gives zero collisions. When collisions do appear, however, every observed pair remains in the same \(K=4\), first-difference-\((3,2)\), memory-floor-\((1,5)\) channel.

A further order-theoretic law emerged after decoding every collision pair. If the lower-memory positional vector is \((a_i)\) and the higher-memory vector is \((b_i)\), then in every observed pair

\[
\boxed{b_i\ge a_i\quad\text{for every }i.}
\]

Hence these collisions are not sign-changing modular cancellations. They are exact integer defect-cost identities. Writing \(d_i=b_i-a_i\ge0\), the collision equation becomes

\[
\boxed{
\sum_{i=1}^w\frac{2^{a_i}(2^{d_i}-1)}{3^i}=4
}
\]

or, integrally,

\[
\boxed{
\sum_{i=1}^w3^{\,w-i}2^{a_i}(2^{d_i}-1)=4\cdot3^w.
}
\]

Before the knapsack interpretation, the positional decoder yielded an even more consequential fixed-target algorithm. Exact target renewal requires

\[
Y_P\equiv x\pmod{3^w}
\quad\Longleftrightarrow\quad
q\equiv x2^l\pmod{3^w}.
\]

Hence every possible correction lies in the single arithmetic progression

\[
q=r+t3^w,\qquad r\equiv x2^l\pmod{3^w}.
\]

The universal memory envelope \(0<M<w/2\) leaves only \(O(w)\) possible wrap quotients \(t\). Each candidate can be decoded losslessly by the binary-valuation positional decoder and checked for coefficient positivity. Therefore fixed-target exact renewal no longer requires enumerating the astronomical number of positive strips at a scale: it is an \(O(w)\)-candidate exact arithmetic audit (`target_uplift_candidates` and `fixed_target_exact_renewal_audit`).

This immediately validates the known exceptional congruences: target \(319\) is hit by `110` with inverse seed \(283\), and by `110110` with inverse seed \(251\); target \(283\) is hit by `110` with inverse seed \(251\). Much more importantly, the audit through uplift length \(1000\) gives

\[
\begin{array}{c|c|c|c}
\text{target}&\text{compatible scales}\le1000&\text{hits}&\text{small hits}\\hline
319&250&2&2\
283&143&1&1\
251&35&0&0
\end{array}
\]

(`data/cst-fixed-target-renewal-audit-1000.json`). Thus the exceptional chain is exactly terminal in every coefficient-compatible uplift scale through length \(1000\). In particular, the near-critical scales \(84,103,122,168,\ldots,989\) are all audited exactly rather than by exhaustive strip enumeration. For the terminal target \(251\), the same exact audit has been extended through uplift length \(10000\) using the parallel scanner `cst_fixed_target_scan.py`: all \(351\) coefficient-compatible scales are negative (`data/cst-fixed-target-renewal-audit-w27-10000.json`).

This is a major change in the computational epistemology of the renewal problem: fixed-target hidden-number instances are small arithmetic-progression decoding problems. The remaining asymptotic difficulty is to prove what the audit keeps showing—that the decoded positional vectors fail positivity or the inverse-seed inequalities for small exceptional targets.


The same decoder also makes exact endpoint-residue floor scans possible without enumerating all positive strips (`cst_endpoint_floor_scan.py`). Validation at scale \((38,24)\) reproduces the known exhaustive hit \(692\). New exact scans give

\[
\begin{array}{c|c|c|c|c}
(l,w)&\text{scan bound}&Y_{\min}&\text{hits below bound}&\text{mult. at }Y_{\min}\\hline
(84,53)&100000&93317&1&1\
(103,65)&300000&91535&11&1\
(122,77)&500000&57925&4&1
\end{array}
\]

with artifacts `data/cst-endpoint-floor-scan-84-53.json`, `data/cst-endpoint-floor-scan-103-65.json`, and `data/cst-endpoint-floor-scan-122-77.json`. The uniform-scale normalized floors are approximately

\[
5.40,\qquad 2.01,\qquad 0.50,
\]

so these larger-scale floors continue to fluctuate like order statistics rather than showing monotone repulsion. The important spectral fact is different: every low-frontier hit found here has multiplicity one, while the observed collision channel at smaller scales lives far above the dynamically relevant residues.

A fast sixty-four-bit positional prefix filter exposes another rigid obstruction. Coefficient positivity bounds the first forty decoded positions strongly enough that their binary valuations are visible modulo \(2^{64}\). For target \(251\), every candidate fails this prefix filter outright at every compatible scale from length \(84\) through \(672\). At larger lengths a few wrap quotients survive the prefix filter—in arithmetic-looking clusters—but then fail the exact trailing-residue or positivity conditions. Thus the fixed-target decoder behaves like a mixed-radix automaton: finite prefix certificates eliminate most scales, while deeper scales require increasingly precise trailing-carry constraints.


There is also a simpler and stronger finite-seed completion of the fixed-target argument. Exact regeneration always satisfies

\[
x'=\frac{x}{C_P}-M_P<\frac{x}{C_P}<x,
\]

and the first bit of a positive uplift is necessarily \(1\). Hence the inverse seed is one of the finitely many odd integers \(1,3,\ldots,x-2\). Each such seed has a first coefficient-failure time; after that time it can never again be the initial segment of a coefficient-positive uplift, because the intermediate prefix inequality has already failed. Therefore scanning the finite positive prefixes of all smaller odd seeds is a complete variable-uplift exact-renewal audit, with no length cutoff (`fixed_target_renewal_audit`).

For the exceptional terminal target \(251\), the largest positive prefix among all smaller odd seeds has length only \(58\). After imposing the exact coefficient-compatibility inequality

\[
C_P<1+\delta_{27}=1.03931824834385566,
\]

precisely one positive uplift prefix survives:

\[
239\quad\xrightarrow{\texttt{1111011111000101010}}\quad244,
\qquad
C_P-1=\frac{7153}{524288}=0.013643264770507812.
\]

It hits the endpoint shadow \(244\), not the required target \(251\). Consequently

\[
\boxed{
\text{the exceptional endpoint-}244
\text{ exact renewal chain is terminal at }251
}
\]

as a coefficient-positive first-crossing renewal chain. This is a finite exact certificate, not a length-bounded computational heuristic (`data/cst-exceptional-chain-terminal-certificate.json`). Moreover, the certificate is independently checkable seed by seed: `data/cst-w27-terminal-seed-certificate.json` records the first coefficient failure of every odd seed below \(251\), and `verify_fixed_target_seed_certificate` validates the parity bits, strict prefix positivity, failure inequality, endpoint calculations, and resulting empty hit list.

The same unrestricted finite-seed audit recovers precisely the compatible chain hits

\[
251\xrightarrow{110}283,\qquad
251\xrightarrow{110110}319,\qquad
283\xrightarrow{110}319,
\]

and gives terminal certificates for other low-clearance frontier words:

\[
\begin{array}{c|c|c|c}
\text{word prefix}&x&\text{compatible positive prefixes}&\text{exact hits}\\hline
\texttt{1101110110110100}&603&13&0\
\texttt{1101111010101100}&1179&26&0\
\texttt{110111101111011001110000}&667&100&0\
\texttt{110110111111001111000101010}&251&1&0
\end{array}
\]

(`data/cst-frontier-variable-renewal-terminal-certificates.json`). Thus exact uplift renewal is now decidable target-by-target through finite inverse-seed certificates. The remaining asymptotic problem is to turn these finite certificates into uniform bounds as the target realizer grows.

This is a positive knapsack/carry identity in the original triangular defect currency. At scale \((38,24)\), the first eight defect increments always begin

\[
(d_1,\ldots,d_8)=(0,0,1,1,2,2,2\text{ or }3,3\text{ or }4),
\]

with positions \(2,5,8\) differing in every pair. The collision-channel problem is therefore now precise: classify positive defect increment vectors whose weighted cost is exactly an integer. This is much more algebraic and much less random than the original endpoint-residue collision problem.


#### Counting budget and order statistics

The same data also impose a crucial honesty check on the spectral-gap interpretation. Along critical overcritical scales, \(w/l\to1/\log_2 3\) and \(\log_2(3^w)/l\to1\). Even before imposing positivity, the number of binary strings of weight \(w\) is at most

\[
\binom lw=2^{h_2(w/l)l+o(l)},
\qquad
h_2(1/\log_2 3)\approx0.9499555.
\]

Consequently the total residue-scanning budget relative to the ternary modulus satisfies the exponential upper estimate

\[
\frac{\binom lw}{3^w}\lesssim 2^{-(0.0500445+o(1))l}.
\]

Positive strips are only a subset, so the number of opportunities for a specified target residue decreases exponentially. The observed small-scale ratios already show this decay:

\[
\begin{array}{c|c|c|c|c}
(l,w)&N&N/3^w&Y_{\min}&NY_{\min}/3^w\\hline
(3,2)&1&0.1111111&4&0.444444\
(11,7)&30&0.0137174&167&2.290809\
(19,12)&2652&0.0049902&244&1.217610\
(38,24)&257978502&0.0009134&692&0.632091
\end{array}
\]

Under a uniform-residue model, \(NY_{\min}/3^w\) is the normalized minimum order statistic and should have mean approximately \(1\). The observed values are indeed order-one. Thus the endpoint-residue floors are consistent with random order statistics; they are not yet evidence of a deterministic repulsion law. The genuine theorem needed is sharper: either prove distribution/m multiplicity bounds strong enough to convert the exponentially small counting budget into target exclusion, or find structural correlations that beat the uniform model. This is currently the central hidden-number problem.

The geometry also renormalizes exactly. If the suffix has normalized memory \(M\) and normalized gap \(\delta=2^m/3^e-1\), then after prepending \(P\),

\[
\boxed{
M'=M_P+\frac MC,
\qquad
\delta'=\frac{\delta-(C-1)}{C}.
}
\]

Hence the continuous correction quotient \(F=M/\delta\) transforms as

\[
\boxed{
F'=\frac{M+CM_P}{\delta-(C-1)}.
}
\]

Positive uplift consumes critical gap. Meanwhile exact regeneration transforms the realizer by the inverse affine map \(x'=x/C-M_P\). This is the exact renewal race: inverse realizers shrink affinely while correction floors inflate as the critical gap is consumed.


The same construction applies at **every interior split** of a coefficient-positive first-crossing word, not only at continued-fraction uplift blocks. Indeed every proper prefix is automatically overcritical: its coefficient is at least one by coefficient positivity, and equality is impossible because powers of \(2\) and \(3\) are distinct. Thus, for every split \(W=PB\), the intermediate state obeys the unconditional alternative

\[
\boxed{
\text{either}\quad v=x_B
\quad\text{or}\quad
x\ge \frac{2^m+1}{C_P}-M_P.
}
\]

Here \(m\) is the suffix length. This is the **universal renewal alternative**. It is not merely a statement about specially chosen concatenations; it rigidifies every hypothetical small realizer. Under the standard linear-forms/polynomial correction-roof regime, a witness has \(x\le q/D\) bounded polynomially in the layer length, while the right side is exponential in \(m\). Therefore, for every sufficiently long suffix, a witness is forced into exact regeneration \(v=x_B\). Only a sparse terminal suffix remains modularly ambiguous. This is a simpler and sharper derivation of the inverse-freezing/terminal-tail localization phenomenon, now coupled directly to correction-memory renormalization.

Numerical audits are in `data/cst-universal-renewal-audit.json`. For the length-\(27\) near-frontier word, correction floor \(65\), all cuts through suffix length \(10\) are already forced-exact for a hypothetical witness. For champion layer \(40\), length \(65\), correction floor \(204\), cuts through suffix length \(10\) are forced-exact. The exact thresholds vary with the binary run structure, but the exponential/polynomial separation is already large. Regression implementation: `split_renewal_data` in `cst_renewal.py`.


### Endpoint conservation under exact renewal

Exact regeneration has an immediate dynamical consequence that is easy to miss in the modular algebra: if the uplifted state after \(P\) is exactly the least realizer \(x_B\), then the remainder of the trajectory is exactly the suffix trajectory. Hence

\[
\boxed{y_{PB}=y_B.}
\]

Exact renewal therefore preserves the endpoint while decreasing the initial realizer. It compresses the positive margin \(G=x-y\) without moving the endpoint itself. This is precisely a backward descent-inheritance mechanism: if the suffix realizer \(x_B\) reaches \(y_B<x_B\), and exact regeneration produces a smaller ancestor \(x'\) whose trajectory first enters \(x_B\), then that ancestor also reaches the same endpoint \(y_B\). Whenever \(x'>y_B\), this is already a strict descent certificate for \(x'\). Only when the compressed margin becomes nonpositive does inheritance fail and the ancestor remain unresolved at that coefficient horizon. The dangerous `110` chain is exactly such an endpoint-preserving inverse cascade:

\[
\begin{array}{c|c|c}
k&x&y\\hline
21&319&244\\
24&283&244\\
27&251&244
\end{array}
\qquad
G=75,39,7.
\]

For fixed endpoint \(y=244\), one `110` uplift maps the margin by

\[
\boxed{
G'\;=\;x'-y
=\frac{8x-5}{9}-244
=\frac{8G-249}{9}.
}
\]


The same calculation for a variable uplift is exact. If \(K_P=CM_P=q_P/2^l\) is the geometrically normalized uplift correction, then

\[
\boxed{
G'=\frac{G-(C-1)y-CM_P}{C}
=\frac{G-(C-1)y-K_P}{C}.
}
\]

Consequently exact renewal preserves positive descent inheritance precisely when the current margin exceeds the uplift cost

\[
\boxed{G>(C-1)y+CM_P.}
\]

If the uplift hits the fixed endpoint itself, the target margin is \(G=0\) and the new margin is strictly negative. Thus the conserved endpoint is the fatal boundary of the renewal problem: if the required suffix realizer were \(y\) rather than \(y+G\), exact regeneration would immediately destroy descent inheritance. The actual parity suffix is only entered when the uplift hits \(y+G\) exactly; the endpoint itself is therefore a nearby wrong target, not a valid suffix entry state. Regression implementations: `exact_margin_transform` and `exact_margin_congruence` in `cst_renewal.py`.


This fatal target also has a modular repulsion consequence. If the uplift endpoint residue is exactly the conserved endpoint, \(Y_P=y\), then the exact-collision congruence for the required realizer \(x_B=y+G\) becomes

\[
y+G\equiv y\pmod{3^w}
\quad\Longleftrightarrow\quad
G\equiv0\pmod{3^w}.
\]

Hence whenever \(0<G<3^w\), that uplift cannot be a safe exact continuation at all. In the exceptional scale-\((19,12)\) candidate, \(Y_P=y=244\), \(3^w=531441\), and \(G=7\), so the modular obstruction is exactly the nonzero margin \(7\). The endpoint is therefore not merely close to the required target: its residue class is separated from the safe target by the full positive margin.

Equivalently,

\[
\boxed{G'+249=\frac89(G+249).}
\]

Thus the \(9\)-adic fuel \(x+5\) is the same object as the shifted margin \(G+249\). After the second exact uplift the margin is only \(7\); the pure `110` affine map would already force a further margin negative, since \(8\cdot7-249<0\). In fact `110` is no longer coefficient-compatible at that stage. The sharpest compatible variable uplift is the scale-\((19,12)\) strip ending at \(244\); its margin cost is exactly

\[
(C-1)244+CM_P=\frac{2657205}{524288}\approx5.0682163.
\]

Hence even a hypothetical exact hit on the required target \(251\) through that strip would leave only

\[
G'=\frac{1012811}{531441}\approx1.9057826
\]

units of positive margin. So the next collision need not cross immediately, but it would consume almost all remaining integer fuel; at most one further marginal hit could possibly preserve descent inheritance. This sharpens the meaning of the failed hit \(x_B=251\): the exact integrality obstruction is all that prevents the chain from entering its terminal one-/two-collision regime.


There is also a discrete integer fuel count. Because \(x'=x/C-M_P<x\) and the endpoint is fixed, every exact renewal strictly decreases the integer margin \(G=x-y\) by at least one. Therefore an endpoint-preserving chain beginning with margin \(G\) can contain at most \(G\) further exact renewal steps before either a congruence failure or margin crossing. For \(W_{27}\) this fuel count is only

\[
\boxed{G=7.}
\]

Thus the exceptional object is not merely close in a continuous metric: it has only seven integer units of endpoint-preserving renewal fuel. This makes the exact hit\/miss problem extremely sharp, but it does not by itself exclude renewal in larger-margin words.


#### The repeated-`110` chain is a finite \(9\)-adic automaton

Repeated exact regeneration through the same uplift admits a closed affine form. For one uplift with inverse map

\[
T(x)=\frac{x}{C}-M_P,
\]

define the fixed-point displacement

\[
S=\frac{M_P}{1-1/C}=\frac{q_P}{3^w-2^l}.
\]

Then

\[
\boxed{
T^r(x)=\frac{1}{C^r}(x+S)-S
      =\frac{2^{lr}}{3^{wr}}(x+S)-S.
}
\]

For the fundamental unit-defect uplift \(110\), \(l=3,w=2,q=5\), and \(3^2-2^3=1\), so \(S=5\). Hence

\[
\boxed{
T^r(x)=\frac{8^r(x+5)}{9^r}-5.
}
\]

Because \(\gcd(8^r,9^r)=1\), the entire \(r\)-fold chain is integral exactly when

\[
\boxed{9^r\mid x+5.}
\]

Thus exact repeated `110` renewal has finite \(9\)-adic depth \(r=\max\{r:9^r\mid x+5\}\). It can never continue indefinitely for a positive integer seed. The dangerous chain is explained completely by

\[
319+5=324=4\cdot81=4\cdot9^2:
\]

therefore exactly two exact `110` uplifts are possible,

\[
319\xmapsto{T}283\xmapsto{T}251,
\]

and a third is impossible by integrality even before coefficient slack is considered. This is the first exact mixed \(2\)-adic/\(3\)-adic renewal automaton in the framework: numerator contraction by \(8^r\) competes with divisibility by \(9^r\). The same fixed-point formula applies to every uplift, but `110` is exceptional because its overcritical defect is exactly one. Regression implementation: `exact_110_repetition_depth`, `exact_110_repetition_seed`, and `repeated_exact_collision_transform`.


Repeated `110` renewal also has a coefficient clock **in the lattice-restricted model**. Since the gap recurrence is

\[
\delta_r=\Bigl(\frac89\Bigr)^r(\delta_0+1)-1,
\]

and every first-crossing suffix has \(0<\delta_0<1\), positivity requires \((8/9)^r>1/2\), hence \(r\le5\) when the suffix is itself lattice first-crossing. For the actual length-\(21\) lattice base, \(\delta_0\approx0.315387\), and this clock allows exactly two repetitions—the same point at which the \(9\)-adic divisibility fuel is exhausted. Regression implementation: `repeated_110_gap` and `max_repeated_110_by_gap`.

This bound is **not universal in the complete renewal graph**. A generalized subcritical suffix may itself have arbitrarily small coefficient, hence arbitrarily large normalized gap \(\delta_0\), allowing six or more repeated `110` blocks before final crossing. Direct centered-cofactor examples confirm this: the canonical least realizer

\[
x=1{,}572{,}859=6\cdot8^6-5
\]

follows `(110)^6` as the prefix of the coefficient-first-crossing word

`110110110110110110101011010`

and descends to endpoint \(1{,}513{,}360\). Artifact: `data/cst-repeated-110-cofactor-scan.json`. Therefore the coefficient clock is only a lattice-suffix restriction; in the full subcritical-suffix renewal problem, the \(9\)-adic divisibility fuel and margin/endpoint coupling are the primary obstructions.


For a general repeated uplift, the same calculation is best expressed without fractions. Unrolling the exact inverse recurrence gives

\[
\boxed{
3^{wr}x_r
=
2^{lr}x_0-q_PG_r,
\qquad
G_r=\frac{3^{wr}-2^{lr}}{3^w-2^l}.
}
\]

Therefore exact \(r\)-fold regeneration is possible only when the suffix realizer lies in the single nested ternary residue class

\[
\boxed{
x_0\equiv q_PG_r2^{-lr}\pmod{3^{wr}}.
}
\]

This is the general exact-renewal automaton. Deep renewal is therefore not merely a coefficient-budget phenomenon: it requires the binary inverse realizer to land in an exponentially narrow \(3\)-adic neighborhood. Small positive realizers must either hit these rigid neighborhoods exactly or renewal terminates. For `110`, the class reduces to \(x_0\equiv-5\pmod{9^r}\). Regression implementation: `repeated_exact_collision_congruence` and `repeated_exact_collision_integer_seed`.

The nested repetition congruence simplifies further, and the simplification is important. Since

\[
q_PG_r2^{-lr}
=q_P\frac{3^{wr}-2^{lr}}{(3^w-2^l)2^{lr}}
\equiv -\frac{q_P}{3^w-2^l}\pmod{3^{wr}},
\]

all repetition depths are reductions of one fixed \(3\)-adic integer

\[
\boxed{
\Xi_P=-\frac{q_P}{3^w-2^l}\in\mathbb Z_3.
}
\]

Here \(3^w-2^l\) is a positive \(3\)-adic unit because the uplift is overcritical. Therefore exact \(r\)-fold repeated renewal through the same block is equivalent to

\[
\boxed{x_0\equiv\Xi_P\pmod{3^{wr}}.}
\]

The congruence does not drift with \(r\); it simply reads off \(wr\) successive ternary digits of the single inverse-renewal constant \(\Xi_P\). Regression implementation: `repeated_exact_collision_adic_residue`.

This constant is not only modular bookkeeping: it is the exact center of the inverse affine dynamics. Write \(K_P=CM_P=q_P/2^l\). Since \(3^w-2^l=2^l(C-1)\),

\[
\Xi_P=-\frac{K_P}{C-1}.
\]

The exact inverse collision map \(x'=(x-K_P)/C\) is therefore the pure homothety

\[
\boxed{x'-\Xi_P=\frac{x-\Xi_P}{C}.}
\]

The integrality of this center is a sharp finite spectral invariant. For the all-one strip `1`$^w$ one has \(q_P=3^w-2^w\), hence \(\Xi_P=-1\). For `(110)`$^r$ one has \(\Xi_P=-5\). At the smaller continued-fraction scales the complete integer-center catalog is very sparse:

\[
\begin{array}{c|c|c|c}
(l,w)&\text{integer-center strips}&\text{center}&C-1\\hline
(3,2)&\texttt{110}&-5&0.125\
(11,7)&\texttt{11110111000}&-17&0.0678711\
(19,12)&\text{none}&-&-\
(38,24)&\text{none}&-&-
\end{array}
\]

The scale-\((38,24)\) row is exhaustive over all \(257{,}978{,}502\) positive strips (`cst_integer_center_scan.cpp`, artifact `data/cst-integer-centers-38-24.json`). Thus the clean integer-centered renewal automata available at small scales disappear at the first critical scales relevant to continuation of the exceptional chain. Rational-center strips can still exact-hit, but their repetition classes involve nontrivial \(3\)-adic digits rather than the simple integer fuel laws \(x+1\) and \(x+5\). This is a new quantitative explanation for why the small-scale `11`/`110` chain structure does not persist at scales \((19,12)\) and \((38,24)\).

Consequently, after \(r\) repetitions,

\[
\boxed{x_r-\Xi_P=\frac{2^{lr}}{3^{wr}}(x_0-\Xi_P).}
\]

The Archimedean margin cost is controlled by the same center. If the conserved endpoint is \(y\), set

\[
B=y-\Xi_P>0.
\]

Because \(x=y+G\), exact regeneration gives

\[
\boxed{
G'=\frac{G-(C-1)B}{C}
}
\]

and, for repeated use of the same uplift,

\[
\boxed{
G_r=C^{-r}(G_0+B)-B.
}
\]

Thus \(B\) is the exact margin-cost scale. A positive finite margin is always exhausted after sufficiently many mathematically continued repetitions; the only way renewal can remain safe is for the integrality congruence to fail first. For `110`, \(\Xi=-5\), so \(B=y+5=249\), \(G_0+B=324=4\cdot9^2\), and the exceptional chain is exactly the cancellation chain already isolated. Regression implementation: `uplift_renewal_center`.


The same center already explains the one-shot endpoint congruence. Indeed

\[
3^w-2^l\equiv-2^l\pmod{3^w},
\]

so

\[
\boxed{
\Xi_P=-\frac{q_P}{3^w-2^l}
\equiv q_P2^{-l}=Y_P\pmod{3^w}.
}
\]

Thus the endpoint residue is literally the modular reduction of the inverse-renewal center. Clearing the positive denominator gives the exact positive-wrap equation

\[
\boxed{
(3^w-2^l)x_0+q_P=3^wA
}
\]

for a positive integer \(A\). This equation has a decisive dynamical meaning. Expanding \(H=3^w-2^l\) gives

\[
3^w(x_0-A)=2^lx_0-q_P,
\]

so the inverse uplifted seed is simply

\[
\boxed{x'=x_0-A.}
\]

The divisibility criterion is sufficient as well as necessary. Reducing the same equality modulo \(2^l\) gives

\[
3^wx'\equiv-q_P\pmod{2^l},
\qquad
x'\equiv-q_P3^{-w}\pmod{2^l}.
\]

The right side is precisely the unique residue class whose length-\(l\) parity word is \(P\). Hence an integer solution of the positive-wrap equation automatically follows the uplift parity pattern and lands exactly on \(x_0\); no separate parity check is needed. This closes the logical loop for the exact-renewal automaton and is regression-tested by `test_exact_renewal_divisibility_implies_uplift_parity`.

Therefore \(A\) is simultaneously:

1. the positive modular-wrap quotient;
2. the exact realizer decrement;
3. the exact endpoint-margin decrement, because the endpoint is conserved.

In other words, exact renewal is a **subtractive modular automaton**. If the target margin is \(G=x_0-y\), then the next margin is just

\[
\boxed{G'=G-A.}
\]

The exceptional `110` chain makes this transparent:

\[
319+5=9\cdot36,\qquad 283+5=9\cdot32,
\]

so the two margin decrements are exactly \(75-39=36\) and \(39-7=32\). The failed next hit is the failure of \(251+5=256\) to be divisible by \(9\). This simple positive-wrap form is the cleanest mixed-adic formulation of variable exact renewal. Regression implementation: `exact_renewal_decrement`.

It also shows precisely why repetition is easier to control than the variable semigroup: for a repeated fixed block, the \(r\)-fold modulus is \(3^{wr}\) while the numerator in the congruence remains governed by the one-block correction \(q_P\), yielding the explicit exponential positive-seed floor. For a variable composite block, the correction grows with the composite length and can partially cancel the modulus; proving that this cancellation cannot produce small positive realizers is exactly the remaining hidden-number problem.

For `110`, \(q_P=5\) and \(3^w-2^l=1\), so \(\Xi_{110}=-5\) is an ordinary negative integer. Consequently every positive \(r\)-fold exact `110` seed obeys the explicit exponential floor

\[
\boxed{x_0\ge 9^r-5.}
\]

Thus pure repeated-`110` renewal is now completely explained: coefficient slack limits \(r\le5\), and even before that clock expires the least congruent seed grows exponentially in repetition depth. High-depth `110` renewal is therefore intrinsically large-seed behavior, not a small-frontier mechanism. This is the first complete endpoint-residue floor in the renewal program, albeit for a fixed repeated block rather than the variable semigroup.

The centered form gives an exact two-ended parametrization. Write

\[
x_0+5=9^r u.
\]

Then the homothety implies

\[
x_r+5=8^r u,
\]

so every exact \(r\)-fold `110` collision has the form

\[
\boxed{x_0=9^r u-5,\qquad x_r=8^r u-5}
\]

for a positive even integer \(u\). The exceptional chain is simply \(r=2,u=4\):

\[
319=4\cdot9^2-5,
\qquad
251=4\cdot8^2-5.
\]

The unique depth-\(6\) example at length \(24\) is the same cofactor family one octave deeper:

\[
2125759=4\cdot9^6-5.
\]

Thus high-depth `110` renewal is governed by positive even cofactors \(u\) in an exact scaling family. There are no additional binary restrictions for the pure repeated strip: if \(u\) is positive and even, induction gives the intermediate states

\[
x_j=9^j8^{r-j}u-5,
\]

so the inverse seed \(8^ru-5\) automatically follows `(110)^r` and ends at \(9^ru-5\). The real restrictions arise only when this repeated strip must be coupled to a coefficient-crossing suffix with small realizer, positive margin, and remaining critical gap. In other words, pure repeated parity generation is easy; renewing it into the dangerous low-clearance lattice frontier is hard. Regression implementations: `repeated_110_centered_pair` and `repeated_110_centered_state`.


There is also a simpler one-sided realizer floor. If exact regeneration through \(P\) occurs, the uplifted seed \(x'\) is itself a positive realizer of the uplift prefix and satisfies \(x'<x_B\). Hence exact regeneration is impossible whenever \(x_B\) is below the minimum positive-uplift realizer at that scale. A direct inverse scan of all odd seeds up to \(251\) at all 35 gap-compatible scales through length \(1000\) found small uplift realizers only at scale \((19,12)\), where the minimum is \(239\); none exist at \((38,24),(84,53),(103,65),(122,77),(168,106),(187,118)\). Thus, through that range, scale \((19,12)\) is the sole possible exact-renewal route from realizer \(251\). The unique small seed there is \(239\), whose endpoint is \(244\), not \(251\); equivalently the exact-hit congruence fails. This is a direct variable-uplift exclusion certificate, independent of uplift choice order. Artifact: `data/cst-variable-renewal-exclusion-251.json`. Artifact: `data/cst-uplift-small-realizers-to-251.json`; reproducible scanner: `cst_uplift_small_scan.py`.

This certificate can now be made free of any artificial uplift-length cutoff. Exact regeneration into \(251\) requires an odd uplifted seed \(x'<251\). For each fixed odd seed, once its initial coefficient-positive prefix fails, no longer initial uplift can use that seed. Direct exact computation shows that every odd seed below \(251\) fails coefficient positivity by length \(59\); the maximum positive prefix length is \(58\), attained by seed \(27\). Therefore only finitely many fixed-seed uplift prefixes need be inspected. After imposing the actual critical coefficient budget of \(W_{27}\),

\[
C<1+\delta_{27}=1.0393182483438557,
\]

exactly one candidate survives:

\[
239\xrightarrow[\ ]{1111011111000101010}244.
\]

It misses the required endpoint \(251\), so no exact variable-uplift continuation of \(W_{27}\) exists at any length. Without the coefficient-budget filter there are abstract exact hits, notably \(167\xrightarrow{1}251\) and a length-\(12\) hit from \(155\), but their uplift coefficients are far too large for the remaining gap. Thus the termination is caused jointly by coefficient slack exhaustion and modular-neighborhood avoidance. Artifact: `data/cst-fixed-target-renewal-audit-251.json`; implementation: `fixed_target_renewal_audit`.


The failed scale-\((19,12)\) hit has an additional spectral-gap interpretation. Among all \(2{,}652\) positive strips of that scale, the least endpoint residue is exactly the fatal fixed endpoint \(244\), and the next smallest endpoint residue is \(325\). Thus the entire interval

\[
245,246,\ldots,324
\]

is empty. In particular the required realizer \(251\) is not merely missed by one arithmetic accident; it lies in an \(81\)-wide void above the least residue. The residue \(244\) occurs for exactly one strip. Artifact: `data/cst-uplift-endpoint-spectrum-19-12.json`. At scale \((38,24)\), the exhaustive spectrum below \(1024\) consists only of the singleton residue \(692\), again with multiplicity one (`data/cst-uplift-endpoint-residues-38-24.json`). Hence the bottom of the endpoint-residue spectrum is extremely sparse and does not cluster around the conserved endpoint \(244\) or the required target \(251\).


#### Joint memory\/endpoint-residue frontier

Endpoint smallness is not free in correction memory. At scale \((19,12)\), the exact memory-increasing\/residue-decreasing Pareto hull ends with

\[
1111011111000101010:\qquad
M=\frac{911873}{531441}\approx1.71585,\quad Y=244.
\]

The minimum-memory strip at that scale is instead the dense terminal-zero strip with \(M\approx0.99229\) but residue \(70582\). Thus reaching the bottom residue costs memory

\[
\Delta M\approx0.72356.
\]

The new exhaustive scale-\((38,24)\) memory scan (`cst_memory_residue_scan.cpp`, all \(257{,}978{,}502\) strips) gives the same phenomenon. Its minimum-memory strip is `11111111111111111111111100000000000000` with

\[
M_{\min}=\frac{282412759265}{282429536481}\approx0.9999406,
\]

while the minimum-residue strip has

\[
M(Y_{\min})=\frac{705292626497}{282429536481}\approx2.4972339,
\qquad Y_{\min}=692.
\]

Hence the bottom-residue memory premium is

\[
\Delta M\approx1.4972934.
\]

The small-scale trend is strikingly linear:

\[
\begin{array}{c|c|c|c|c|c}
(l,w)&M_{\min}&Y_{\min}&M(Y_{\min})&\Delta M&\Delta M/w\\hline
(11,7)&0.9414723&167&1.3859168&0.4444444&0.0634921\\
(19,12)&0.9922927&244&1.7158499&0.7235573&0.0602964\\
(38,24)&0.9999406&692&2.4972339&1.4972934&0.0623872
\end{array}
\]

The ratio \(\Delta M/w\) remains in the narrow range \(0.060\)–\(0.064\). However, this premium relative to the minimum-memory strip must be interpreted carefully. The bulk memory distribution itself drifts upward. Exact/exhaustive means are

\[
\begin{array}{c|c|c|c}
(l,w)&\operatorname{mean}M&M(Y_{\min})-\operatorname{mean}M\\hline
(11,7)&1.2955037&+0.0904130\
(19,12)&1.7658868&-0.0500369\
(38,24)&2.41847&+0.07876
\end{array}
\]

Thus the minimum endpoint residues are **memory-typical**, not memory-extreme. The apparent linear premium relative to the minimum-memory strip mostly reflects the slow upward drift of typical memory, not a special memory anomaly forced by small residues. The increments of the means are approximately \(0.47\) from weight \(7\) to \(12\) and \(0.65\) from weight \(12\) to \(24\), suggesting logarithmic rather than linear bulk growth. This is an important negative correction to any simple joint-frontier proof: memory cost is a real marginal resource, but small endpoint residues are not currently separated from the bulk by memory. The correct asymptotic question is therefore sharper and harder: prove a memory\/residue order-statistic law, not merely a linear premium over the minimum.

The binned exhaustive scale-\((38,24)\) threshold frontier makes the tradeoff quantitative:

\[
\begin{array}{c|c|c}
\text{residue threshold}&\text{best observed }Y&\text{memory cost (bin-certified range)}\\hline
\le1000&692&[2.4375,2.4973]\\
\le5000&3946&[1.4375,1.4915]\\
\le10000&5261&[1.3125,1.3309]\\
\le50000&37877&[1.1875,1.2410]
\end{array}
\]

Because the scan is exhaustive and memory bins have width \(1/16\), the lower endpoints are certified bin floors while the upper endpoints are exact memories of the displayed minimizing words. Artifacts: `data/cst-memory-residue-frontier-19-12.json`, `data/cst-memory-residue-frontier-38-24.json`, and `data/cst-memory-residue-threshold-frontier.json`.


The fixed-seed scan shows the same isolation from the inverse side. Among all odd seeds below \(251\), the closest overcritical approach to the critical coefficient is uniquely

\[
239:\qquad C-1=\frac{7153}{524288}\approx0.0136433
\]

at length \(19\). The next closest fixed-seed approach is already

\[
C-1=\frac{139}{2048}\approx0.0678711
\]

at length \(11\), far above the remaining budget \(0.0393182\). Thus the coefficient filter does not merely select one of several comparable candidates; it selects a single anomalously close inverse strip. The detailed lifetime/critical-approach table is `data/cst-fixed-seed-positive-lifetimes-251.json`. The hub endpoint \(244\) also has an incompatible length-\(30\) preimage \(223\), showing that the fatal endpoint is genuinely attracting inverse uplift structure even though those larger-coefficient edges cannot fit the remaining gap.



The first positive-uplift realizer does **not** obey a simple monotone floor. A parallel inverse scan gives

\[
\begin{array}{c|c|c|c}
(l,w)&\text{scan limit}&\text{first uplift realizer}&\text{endpoint}\\hline
(19,12)&1000&239&244\\
(38,24)&2000&671&692\\
(84,53)&10^6&93119&93317\\
(103,65)&3\cdot10^6&90111&91535\\
(122,77)&6\cdot10^6&56255&57925
\end{array}
\]

Thus all are far above \(251\), but the first realizer decreases again at scale \((122,77)\). This rules out any naive monotonicity proof. The correct asymptotic statement must instead use entropy/spacing: the number of positive strips grows more slowly than the inverse modulus, so the typical minimum realizer rises, with significant order-statistic fluctuations. Artifact: `data/cst-uplift-first-realizer-scan.json`; scanner: `cst_uplift_first_scan.cpp`.


Exact dynamic-programming strip counts convert those scans into mean-spacing data:

\[
\begin{array}{c|c|c|c}
(l,w)&2^l/C(l,w)&\text{first realizer}&\text{ratio}\\hline
(19,12)&197.7&239&1.21\\
(38,24)&1065.5&671&0.63\\
(84,53)&17233.0&93119&5.40\\
(103,65)&44900.7&90111&2.01\\
(122,77)&111964.1&56255&0.50\\
(168,106)&896259.3&1563647&1.74\\
(187,118)&2022031.3&1327743&0.66\\
(206,130)&4523862.5&>10^7&\\
(252,159)&30340999.9&>10^7&
\end{array}
\]

Here \(C(l,w)\) is the exact number of positive overcritical strips at that scale. Thus the first realizer fluctuates around mean inverse spacing but shows no collapse toward a polynomial scale. The large-scale scans used exact arbitrary-precision parity simulation with multiprocessing; artifact: `data/cst-uplift-realizer-spacing-frontier.json`; scanner: `cst_uplift_first_parallel.py`.


### Variable-uplift renewal exclusion certificates

The small-seed scan can be promoted to a target-dependent exact-renewal certificate. Exact regeneration through any uplift necessarily has uplifted seed \(x'<x_B\). Therefore it suffices to scan positive-uplift realizers below the target at every coefficient-compatible scale. For the repeated chain this gives:

\[
\begin{array}{c|c|c|c|c}
\text{target}&x_B&\text{compatible scales}&\text{small hits}&\text{exact hits}\\hline
W_{21}&319&250&69&2\\
W_{24}&283&143&44&1\\
W_{27}&251&35&1&0
\end{array}
\]

The two exact hits for \(W_{21}\) are the one-block route \(283\xrightarrow{110}319\) and the compressed two-block route \(251\xrightarrow{110110}319\). The single exact hit for \(W_{24}\) is \(251\xrightarrow{110}283\). For \(W_{27}\), the only small uplift realizer through length \(1000\) is \(239\) at scale \((19,12)\), but its endpoint is \(244\), not \(251\). Hence the exact variable-uplift renewal chain terminates unconditionally in the certified range.

The same audit was run for other lowest-clearance words through uplift length \(500\):

\[
\begin{array}{c|c|c|c}
\text{word}&x&\text{small hits}&\text{exact hits}\\hline
1101110110110100&603&13&0\\
1101111010101100&1179&26&0\\
110111111001111000101010&283&44&1\\
110111101111011001110000&667&101&0
\end{array}
\]

Nearest endpoint misses are often small—for example distance \(3\) for target \(667\)—so this is not explained by coarse random spacing. It is precisely the predicted narrow-neighborhood avoidance phenomenon. Artifacts: `data/cst-variable-renewal-chain-certificates.json`, `data/cst-variable-renewal-frontier-certificates.json`; implementation: `cst_variable_renewal.py`.


### Completion parity of uplift strips

The relationship between a positive strip \(P\) and its first-crossing completion \(P0\) is exact. If \(x_P,v_P\) are the least strip realizer and endpoint, then

\[
\boxed{
x_{P0}=x_P+(v_P\bmod2)\,2^{\operatorname{len}(P)}.
}
\]

Indeed adding \(\epsilon2^l\) to the seed changes the strip endpoint by \(\epsilon3^w\), exactly flipping its parity when needed so that the appended zero bit is valid. The completed endpoint is

\[
\boxed{
y_{P0}=\frac{v_P+(v_P\bmod2)3^w}{2}.
}
\]

Thus even-endpoint uplift strips descend directly to small lattice realizers, while odd-endpoint strips force the completion realizer above the next binary modulus. This is the exact boundary-bit mechanism behind the earlier `eps=1` observations. In particular, exact regeneration into an odd suffix realizer requires an odd uplift endpoint, hence the corresponding completed first-crossing inverse code pays a full \(2^l\) high bit. Regression implementation: `completion_realizer_data`.

The full length-\(27\) carry frontier has now been audited: all \(312,455\) first-crossing words were scanned. The minimum clearance is \(1\), attained by the unique word

`110110111111001111000101010`

with cancellation \(19\), required cancellation \(20\), and memory-loss efficiency approximately \(11.49\). No clearance-\(2\) competitor appears in the low-clearance artifact. Thus the exceptional object is not merely one example: it is the unique length-\(27\) carry-frontier minimizer. Artifact: `data/cst-defect-efficiency-frontier-27.json`.

The repeated \(110\) chain is an exact realization of this renormalization:

\[
\begin{array}{c|c|c|c|c}
k&x&M&\delta&M/\delta\\hline
21&319&1.95447&0.31539&6.197\
24&283&2.29286&0.16923&13.549\
27&251&2.59365&0.03932&65.966
\end{array}
\]

Each step is exact regeneration through \(P=110\), with \(C=9/8\) and \(M_P=5/9\). The chain stops because the remaining gap \(0.03932\) is below the uplift excess \(1/8\). The next compatible uplift scales are \((19,12)\), \((38,24)\), and then much larger continued-fraction blocks. Exhaustive/SMT checks at \((19,12)\) show no exact hit \(x_B=251\); indeed the minimum endpoint residue is \(244\), not \(251\). The exhaustive \((38,24)\) scan also has no exact collisions, although it has three modular zero-lift wrap collisions with positive quotient \(t\). Implementation: `cst_renewal.py`, `cst_renewal_smt.py`; artifacts: `data/cst-uplift-renewal-scan-19-12.json`, `data/cst-uplift-renewal-scan-38-24.json`.



### Unit-defect Archimedean/2-adic seesaw

A unit downward defect gives an exact dual perturbation. If position \(\alpha_i=p\) is moved to \(p-1\), then the correction changes by
\[
\Delta q=-3^{\,d-i}2^{p-1}.
\]
Hence normalized memory \(M=q/3^d\) changes by the rational unit
\[
\boxed{\Delta M=-\frac{2^{p-1}}{3^i}.}
\]
The inverse parity series changes by exactly the negative of the same unit in the \(2\)-adic/modular sense:
\[
\boxed{\Delta x\equiv+\frac{2^{p-1}}{3^i}\pmod{2^k}.}
\]
Thus one and the same dyadic–ternary unit controls both sides of the cryptographic seesaw: Archimedean correction memory decreases while the inverse realizer is shifted by the modular negative of that decrease. This is the exact algebraic source of the empirically observed tradeoff. Large inverse cancellation must be purchased with correction-memory loss; the proof problem is to quantify that purchase asymptotically.



## 9c. Inverse-limit exclusions and completion-population growth

Two additional finite-arithmetic results now constrain the adversarial cylinder
analysis.

### Uniform exponential completion populations

Let \((r,w)\) be any coefficient-positive state, so \(3^w\ge2^r\).  Every
suffix assembled from independent blocks

\[
11z,\qquad z\in\{0,1\},
\]

remains coefficient-positive.  The reason is purely finite power arithmetic:
the first two positions are immediate, and after a complete block

\[
3^{w+2}\ge 9\,2^r>8\,2^r=2^{r+3}.
\]

Thus every coefficient-positive cylinder of renewal depth \(n\) has at least

\[
\boxed{C_{r+n}(r,w)\ge2^{\lfloor n/3\rfloor}}
\]

positive completions (append ones for any final incomplete block).  Unique or subexponential deep cylinders are impossible.
This rules out a trivial small-population obstruction to even-mode uniform
mixing, though it proves nothing about cancellation.  Exact validation is in
`data/cst-completion-lower-bound-110.json`; the finite power arithmetic is
formally checked in `lean_cst/LeanCST/Completion.lean`.

### Critical mass on strict upper-record layers

On every certified strict upper-record layer \((k,d)\) through \((317,200)\),
the critical population is exactly the rational-Dyck chord count
\(k^{-1}inom{k}{d}\).  Its fraction of the total positive completion
population decreases along the certified rows, but too slowly to support a
simple inverse-square-root conjecture.  At length \(149\) the fraction is
\(0.18345357095344042\); at length \(317\) it is \(0.165412017762338\).  The
precise asymptotic rate of this critical mass fraction is open and is now a
central input to deciding whether population-normalized odd mixing requires
phase cancellation at all.  Exact values are in
`data/cst-critical-ratio-upper-records.json`.

### Positive critical mass on strict upper-record layers

Using Doney's published first-passage asymptotic for negative-drift random
walks, the total positive completion count has the form
\[
C_n\sim c\,e^{nH_e(
ho)}n^{-3/2}.
\]
On strict upper-record layers, Stirling's formula applied to the exact
rational-Dyck count gives the same exponential and polynomial scaling for the
critical population \(F_k\). Consequently \(F_k/C_{k-1}\) converges to a
positive constant rather than decaying to zero. The full derivation is in
`CRITICAL_MASS_ASYMPTOTIC.md`. Therefore combinatorial rarity of the critical
population cannot supply population-normalized odd-mode mixing; genuine phase
cancellation inside the critical population is necessary.

### Rigid critical cylinders obstruct naive uniform mixing

The strongest unrestricted cylinder-uniform odd-mode mixing statement is false
for an exact arithmetic reason.  If \(2^K<3^r<2^{K+1}\) and \(L=K+1\), then
the all-one prefix of length \(r\) has exactly one critical completion at
length \(L\): all subsequent bits through the parent length \(K\) must vanish,
followed by the terminal one.  Hence

\[
F_L(r,r)=1
\]

while the renewal depth is linear in \(r\).  Consequently every odd
conditional Fourier coefficient in this cylinder is a single unit-modulus
phase, so its critical-normalized magnitude is exactly \(1\).  This is
certified in `data/cst-critical-rigidity.json`, and the universal state
version in `data/cst-critical-saturation.json`.  The result rules out
unrestricted decay of the critical-normalized statistic, but it does not
refute population-normalized mixing: because completion populations grow at
least exponentially in renewal depth, a unit saturation coefficient is
exponentially small relative to the full completion population.  Determining
which normalization is required for the inverse-realizer obstruction is now an
essential open step.

### Ultimately periodic inverse limits

The inverse-limit criterion yields an unconditional low-complexity exclusion:

\[
\boxed{\text{No divergent positive Collatz trajectory has an ultimately
periodic parity word.}}
\]

Indeed, suppose a positive integer \(x\) generates a purely periodic word
\(B^\infty\), where \(B\) has length \(k\), weight \(d\), and correction \(q\).
The endpoint after one block is another positive integer generating the same
infinite parity word.  But an infinite parity word has at most one ordinary
integer realizer: two realizers are congruent modulo every \(2^L\), hence
equal.  Therefore the endpoint equals \(x\), so

\[
(2^k-3^d)x=q.
\]

If \(3^d>2^k\), the left side is negative while \(q>0\), impossible.  If
\(3^d<2^k\), the orbit is exactly periodic/bounded rather than divergent.  The
same conclusion applies after any finite preperiod.

This is not a cycle theorem and does not address nonperiodic paths.  It is
nevertheless an important inverse-limit test case: coefficient-positive
periodic continuations such as repeated `110` blocks do exist as lattice
paths, but their unique inverse limit is negative.  For example `110` has
\((k,d,q)=(3,2,5)\), hence inverse limit \(-5\).  The exact audit
`data/cst-periodic-inverse-limit.json` covers all nonempty blocks through
length \(6\), repeated eight times, with zero fixed-congruence failures.  The
integer-separatedness nucleus is formalized in `lean_cst/LeanCST/TwoAdic.lean`.

A sharper positive-path corollary follows: coefficient positivity of an
ultimately periodic word forces its period to be supercritical, and the fixed-point sign obstruction then excludes every positive-integer realizer.  Thus
no positive integer realizes any coefficient-positive ultimately periodic
infinite parity word; all remaining adversarial positive branches are
necessarily aperiodic.

The mechanical boundary survivor remains the key hard case precisely because
it is aperiodic and has no finite periodic return equation.


## 10. Artifacts

- `cst.py` — exact Python implementation of the admissible-position tree and canonical solutions.
- `cst_fast.cpp` — optimized independent implementation used for layers 18–23.
- `cst_recurrence.py` — exact child transitions, positional deficits, valuation runs, and reciprocal-product identities.
- `cst_residue_tree.py` — bit-by-bit realizer lifting, maximum-correction completion bounds, and independent reproduction of the weight-34/37 low candidates.
- `cst_one_defect.py` — exact one-defect valuation-word realizers, Bezout lifts, and dyadic-valuation exponential sums.
- `scan_one_defect.py` — targeted scanner for anomalous one-defect dyadic valuation events.
- `cst_bit_exhaustion.py` — exact bit-exhaustion carry-quotient and inverse upper-digit duality.
- `cst_history_packing.py` — incoming-gap modulo-power-of-three residues, outgoing-run CRT classes, and placement strides.
- `cst_placement.py` — exact run-compressed correction products and individual CRT-floor non-descent certificates.
- `cst_inheritance.py` — modular-inheritance laws, odd signed positional coefficients, inverse wraparounds, and defect-controlled coefficient bounds.
- `cst_two_adic_series.py` — two-adic series residues and signed positional-expansion reconstruction.
- `cst_margin.py` — descent-denominator margin residues, exact margin windows, and top-gap diagnostics.
- `cst_christoffel_margin.py` — mechanical Christoffel cofactors, exponent-sum identities, and closed-form margin congruences.
- `cst_bezout_edges.py` — coupled edge Bezout pairs and endpoint carry recurrences.
- `cst_semigroup.py` — two-generator numerical-semigroup formulation and exact \(DY>q\) certificates.
- `cst_critical_congruence.py` — exact critical-gap linear equations and recursive smaller-modulus Bezout reduction.
- `cst_defect_critical.py` — defect-expanded exact critical-gap equations, least residues, and valuation identities.
- `cst_repetition.py` — exact correction/denominator transfer factorization for non-coprime mechanical repetitions.
- `cst_small_seed_verify.py` — exact polynomial-size small-seed reduction and direct accelerated-parity verification.
- `scan_seed_parallel.py` — parallel seed scanner used to locate high-layer minimum realizers.
- `cst_word_count.py` — exact lattice-path counts of coefficient-first-crossing words and mean realizer spacing.
- `cst_cycle_count.py` — exact rational-Dyck/cycle-lemma counts on certified semiconvergent layers.
- `cst_seed_scan128.cpp` — fast 128-bit threaded scanner used to locate high-layer minimum realizers.
- `cst_uplift.py` — exact uplift race and integer margin-uplift identities.
- `cst_tail.py` — exact polarization and modular-rigidity odd-tail bounds.
- `cst_inverse_freeze.py` — inverse-freeze ceilings, tail radii, and the harmful-rotation bootstrap.
- `cst_wrap.py` — half-modulus wrap digits, cyclic margin cocycles, and inverse-freezing carry tails.
- `cst_necklace.py` — cyclic-necklace realizer minimality utilities.
- `cst_dynamics.py` — exact positional-memory forward iterates.
- `cst_memory_floor.cpp` — fast scan of minimum realizers, normalized memories, and exact size ratios through layer 23.
- `data/one-defect-scan-A20000.json` — 84-million-triple targeted scan summary.
- `data/cst-tail-localization.json` and `data/cst-tail-localization-extended.json` — exact sparse odd-tail localization bounds.
- `data/cst-uplift-dominance.json` — forward-domination summaries for low-layer minima and high champions.
- `data/cst-necklace-minimality-champions.json` — high-champion necklace-minimality data.
- `data/cst-chain-rotation-uplifts.json` — ladder-cut concatenation-lift versus endpoint-excess data.
- `data/cst-uplift-quantization.json` — exact quantization strength forcing inverse freezing at harmful tail rotations.
- `tests/test_cst.py` — structural and small-layer tests.
- `tests/test_cst_recurrence.py` — recurrence and arithmetic-identity tests.
- `tests/test_cst_residue_tree.py`, `tests/test_cst_one_defect.py` — residue-lifting and one-defect tests.
- `data/cst-layer-fast-18.json` through `data/cst-layer-fast-23.json` — aggregate layer results.
- `data/cst-cross-validation.json` — Python/C++ agreement check for layers 1–12.
- `data/cst-small-seed-stress-verification.json` — exact small-seed verification of sharp stress layers.
- `data/cst-small-seed-champions.json` — high-layer minimum-realizer scan summary and lattice-spacing comparison.
- `data/cst-word-count-spacing.json` — exact lattice-path class counts and mean modular-spacing data.
- `data/cst-cycle-exact-records.json` — exact rational-Dyck count certification on record semiconvergent layers.
- `data/cst-terminal-collapse-champions.json` — terminal inverse-collapse and dyadic-boundary data for high-layer champions.
- `literature/cst-2026/` — locally archived 2026 preprints, Lean source, verification scripts, and research repository snapshots used for the updated frontier assessment.

The current regression suite is expanded continuously; see the latest session report for the live count.

- `data/cst-separation-1-10000.json` — exact separation audit.
