# A disciplined attack on the Collatz conjecture

**Status.** The Collatz conjecture is still an open problem. This workspace does **not** contain a proof of the full conjecture, and the computational certificates here must not be interpreted as one. What they do provide is a rigorous reduction of the problem, exact partial proofs for large explicit unions of congruence classes, and a reproducible framework for testing possible proof ideas.

## 1. Statement and normalization

The standard Collatz map is

\[
C(n)=
\begin{cases}
n/2, & n\equiv 0 \pmod 2,\\
3n+1, & n\equiv 1 \pmod 2.
\end{cases}
\]

Because \(3n+1\) is always even when \(n\) is odd, it is convenient to use the accelerated map

\[
T(n)=
\begin{cases}
n/2, & n\equiv 0 \pmod 2,\\
(3n+1)/2, & n\equiv 1 \pmod 2.
\end{cases}
\]

For odd \(n\), \(T(n)=C^2(n)\), while the skipped intermediate value \(3n+1\ge4\) is never \(1\) or \(2\). Hence the accelerated orbit is a subsequence of the standard orbit and hits the terminal loop exactly when the standard orbit does. Its cycle

\[
1 \leftrightarrow 2
\]

corresponds to the standard cycle \(1\to4\to2\to1\). Thus the conjecture is equivalent to:

> **Conjecture.** For every positive integer \(n\), some iterate \(T^k(n)\) lies in \(\{1,2\}\).

## 2. The fundamental descent reduction

Direct induction on \(n\) appears impossible because Collatz orbits can rise before they fall. There is, nevertheless, an exact reduction to a descent statement.

> **Theorem 1.** The Collatz conjecture is equivalent to the following assertion:
>
> **(D)** For every \(n\notin\{1,2\}\), there is some \(k\ge1\) such that
> \[
> T^k(n)<n.
> \]

**Proof.** If the conjecture is true, then every \(n>2\) eventually reaches \(1<n\), so (D) holds.

Conversely, suppose (D) holds. We prove by strong induction that every positive integer reaches \(\{1,2\}\). The cases \(n=1,2\) are immediate. Let \(n>2\), and assume every positive integer smaller than \(n\) reaches \(\{1,2\}\). By (D), choose \(k\) with \(m=T^k(n)<n\). By the induction hypothesis, the orbit of \(m\) reaches \(\{1,2\}\). Since the orbit of \(n\) passes through \(m\), it also reaches \(\{1,2\}\). ∎

Therefore a proof need not show convergence all at once. It is enough to prove that every nontrivial starting value eventually drops below itself.

## 3. What a counterexample would have to look like

A failing orbit has only two possible forms.

> **Theorem 2.** If the conjecture fails, then at least one of the following exists:
>
> 1. a periodic cycle disjoint from \(\{1,2\}\); or
> 2. an orbit that diverges to infinity.

**Proof.** If an orbit repeats a value, determinism of \(T\) makes it periodic from that point onward. If it never repeats, then for every finite bound \(B\), it can visit the finite set \(\{1,\dots,B\}\) only finitely many times; otherwise one of those finitely many values would occur twice. Hence every finite bound is eventually escaped permanently, which is exactly divergence to infinity. ∎

So the full problem splits into two hard tasks:

- exclude every nontrivial cycle;
- exclude every divergent orbit.

The second task is generally regarded as the deeper obstruction.

## 4. Elementary congruence proofs

Some infinite classes can be proved directly.

### 4.1 Even numbers

If \(n\) is even, then

\[
T(n)=\frac n2<n.
\]

Thus half of all positive integers satisfy the descent criterion immediately.

### 4.2 Numbers congruent to \(1\bmod 4\)

Write \(n=4q+1\). Then

\[
T(n)=6q+2,\qquad T^2(n)=3q+1.
\]

For \(q\ge1\),

\[
3q+1<4q+1=n.
\]

The remaining case \(q=0\) is \(n=1\), already in the trivial cycle. Hence every \(n>1\) congruent to \(1\pmod4\) descends.

### 4.3 Numbers congruent to \(3\bmod 16\)

Write \(n=16q+3\). Then

\[
\begin{aligned}
T(n)&=24q+5,\\
T^2(n)&=36q+8,\\
T^3(n)&=18q+4,\\
T^4(n)&=9q+2.
\end{aligned}
\]

Since

\[
n-T^4(n)=(16q+3)-(9q+2)=7q+1>0,
\]

every \(n\equiv3\pmod{16}\) descends.

These examples are the first nodes of a much larger congruence-tree argument.

## 5. Parity words and affine descent certificates

Write the parity word of an accelerated orbit as

\[
\omega_i(n)=T^i(n)\bmod 2\in\{0,1\},
\]

where \(1\) means odd and \(0\) means even.

Suppose a word \(w=(w_0,\dots,w_{m-1})\) contains \(a\) ones. Along that word, the accelerated iteration has the exact affine form

\[
T^m(n)=\frac{3^a n+b_w}{2^m}.
\tag{1}
\]

The coefficient \(b_w\) is determined by the recurrence

\[
b_{i+1}=
\begin{cases}
b_i, & w_i=0,\\
3b_i+2^i, & w_i=1,
\end{cases}
\qquad b_0=0.
\tag{2}
\]

Equivalently, if the odd positions are \(i_1<\cdots<i_a\), then

\[
b_w=\sum_{j=1}^{a}3^{\,a-j}2^{i_j}.
\tag{3}
\]

### 5.1 Why residues modulo \(2^m\) determine the first \(m\) parity bits

If two positive integers are congruent modulo \(2^r\) and have the same parity, then after one accelerated step their images are congruent modulo \(2^{r-1}\). Indeed, their difference is divisible by \(2^r\); halving either directly or inside \((3x+1)/2\) leaves a difference divisible by \(2^{r-1}\).

Consequently, starting congruence modulo \(2^m\) determines the next \(m\) parity bits. Moreover, the correspondence between residues modulo \(2^m\) and length-\(m\) parity words is bijective. One way to see this is that the two lifts of a residue class from modulus \(2^{m-1}\) to modulus \(2^m\) have opposite next parities: their states differ by a power of three, hence by an odd integer.

### 5.2 The contraction criterion

Suppose the affine segment in (1) satisfies

\[
3^a<2^m.
\tag{4}
\]

Then

\[
T^m(n)<n
\]

exactly when

\[
b_w<(2^m-3^a)n.
\]

Thus every integer

\[
n>\frac{b_w}{2^m-3^a}
\]

in that residue class descends after \(m\) accelerated steps. The finite set of smaller positive members of the class can be checked directly.

This gives a machine-checkable local proof scheme:

1. choose a residue class modulo \(2^m\);
2. compute its parity word and affine coefficients;
3. verify \(3^a<2^m\);
4. separately verify that the finitely many positive class members below the threshold
   \[
   \left\lfloor\frac{b_w}{2^m-3^a}\right\rfloor+1
   \]
   either enter the trivial cycle or have a directly computed descent.

## 6. The adaptive congruence-tree sieve

The residue classes form a binary tree:

- depth \(1\): even and odd integers;
- depth \(2\): classes modulo \(4\);
- depth \(3\): classes modulo \(8\);
- and so on.

If a node is certified, its descendants do not need to be examined: apart possibly from the already-convergent value \(1\), every member already has a proved descent. If it is not certified, split it into its two children and continue.

The implementation in `collatz.py` generates this tree exactly. It does not use floating-point arithmetic. The affine coefficients are propagated by the recurrence in Section 5, and the implementation is checked against independent brute-force iteration in `verification/tests/test_collatz.py`.

### 6.1 Reproducible output

Run:

```powershell
python -m unittest discover -s tests -v
python collatz.py certify 26 --json data/adaptive-sieve-depth26.json --certificates-jsonl-gz data/adaptive-sieve-depth26-certificates.jsonl.gz
python verify_certificates.py data/adaptive-sieve-depth26-certificates.jsonl.gz --summary data/adaptive-sieve-depth26.json
```

At depth \(26\), the run in this workspace produced:

| quantity | value |
|---|---:|
| tree nodes visited | 2,454,885 |
| certified congruence nodes | 190,069 |
| certified density | \(33{,}035{,}745/33{,}554{,}432 \approx 0.9845419228\) |
| uncertified frontier density | \(\approx 0.0154580772\) |
| frontier nodes at depth 26 | 1,037,374 |
| small exception checks required | 1 |
| largest computed threshold | 25 |

The certified nodes are disjoint arithmetic progressions, so their natural densities add. The independent checker `verify_certificates.py` recomputes every coefficient, exception list, overlap-freeness condition, and total density from the gzip-compressed certificate file. Therefore the computation gives the following rigorous finite modular theorem:

> **Theorem 3 (computer-generated finite certificate).** There is an explicit union of 190,069 congruence classes modulo powers of two, of exact total natural density \(33{,}035{,}745/33{,}554{,}432\approx0.9845419228\), such that every positive integer \(n\) in that union either is \(1\) or has some accelerated iterate strictly smaller than itself.

This is not a new qualitative result: much stronger density theorems are known, as discussed below. Its value is that the proof mechanism is elementary, exact, reproducible, and extendable.

The measured growth of the sieve in this workspace is:

| depth | certified density | uncertified frontier density |
|---:|---:|---:|
| 8 | 0.925781250 | 0.074218750 |
| 10 | 0.937500000 | 0.062500000 |
| 12 | 0.944824219 | 0.055175781 |
| 14 | 0.955200195 | 0.044799805 |
| 16 | 0.967742920 | 0.032257080 |
| 18 | 0.971408844 | 0.028591156 |
| 20 | 0.973937988 | 0.026062012 |
| 22 | 0.977774143 | 0.022225857 |
| 24 | 0.982918441 | 0.017081559 |
| 26 | 0.984541923 | 0.015458077 |

The raw data are in `verification/data/sieve-growth.csv`.

## 7. Why this sieve does not prove the conjecture

The contraction condition is

\[
\frac{a}{m}<\frac{\log 2}{\log 3}\approx0.6309297536.
\]

If parity bits behaved like independent fair coin flips, their long-run odd proportion would be \(1/2\), comfortably below \(0.6309\). This is the basic probabilistic reason Collatz orbits are expected to descend.

But the heuristic is not a proof. A counterexample would not be a random input; it would be precisely an input whose parity path avoids the contracting regions often enough. Several distinct gaps remain.

### 7.1 Density one is not all

Even if the uncertified frontier density tends to zero, a density-zero subset of the positive integers can still be infinite. One integer lying on one exceptional path is enough to refute the universal statement.

### 7.2 Descent cannot be iterated naively on exceptional sets

Suppose almost all integers \(n\) descend below \(x^\theta\), and almost all integers below \(x^\theta\) descend still further. These statements do not automatically compose. The first orbit may land preferentially in the sparse exceptional set of the second statement.

Tao's work addresses this composition problem in the almost-all setting using more invariant measures, but the same issue is fatal when trying to pass from “almost all” to “all.”

### 7.3 The parity bits are dynamically correlated

The fair-coin model ignores deterministic correlations. The entire difficulty is that a putative divergent orbit or nontrivial cycle could have a highly nonrandom parity word.

There is also a 2-adic obstruction. Every finite binary word occurs as the initial parity word of some positive integer. Consequently an infinite binary path determines a compatible sequence of congruence classes, hence a 2-adic integer. Most such 2-adic initial values are not ordinary positive integers. Probabilistic statements about parity paths therefore describe the ambient 2-adic dynamics much more naturally than they describe the thin subset \(\mathbb Z_{>0}\). This is one reason the random model is persuasive heuristically but very difficult to convert into a theorem about every integer.

### 7.4 The coefficient stopping time obstruction

Define the ordinary stopping time

\[
\chi(n)=\min\{k\ge1:T^k(n)<n\},
\]

and the coefficient stopping time

\[
\tau(n)=\min\{k\ge1:3^{a_k(n)}<2^k\},
\]

where \(a_k(n)\) is the number of odd entries in the first \(k\) parity bits of \(n\); both are infinite if no such \(k\) exists. If \(T^k(n)<n\), then the nonnegative additive coefficient \(b\) in (1) forces \(3^{a_k(n)}<2^k\). Consequently,

\[
\tau(n)\le\chi(n).
\]

The gap between them is exactly the correction-term problem quantified by the threshold \(b/(2^m-3^a)\). Terras and Garner conjectured that in fact

\[
\tau(n)=\chi(n)\qquad(n\ge2),
\tag{6}
\]

but this remains open. If (6) were proved, nontrivial cycles would be impossible: for the minimum element of such a cycle, \(\chi\) would be infinite, while the cycle fixed-point equation would force contraction over one full cycle and hence make \(\tau\) finite. Divergence would still remain possible, however, since both stopping times could be infinite together.

Thus the conjecture can be decomposed into two distinct missing statements:

\[
\boxed{\text{correction terms never delay first descent}}
\]

and

\[
\boxed{\text{every orbit eventually reaches a contracting coefficient}.}
\]

The first is the coefficient stopping time problem; the second is a problem about infinite parity paths. This decomposition is a reformulation, not a solution.

The focused follow-up document [`archive/CST_ATTACK.md`](archive/CST_ATTACK.md) develops this branch in detail. It reformulates the coefficient stopping time conjecture as a canonical descent sign condition and verifies that condition through coefficient-stopping layer 23.

As a consistency check, `collatz.py` found no violation of \(\tau(n)=\chi(n)\) for \(2\le n<1{,}000{,}000\) (`verification/data/coefficient-vs-ordinary-stopping-times.json`). This is not new evidence of research-grade strength — much larger checks exist in the literature — but it independently exercises the exact arithmetic in this workspace.

## 8. The cycle obstruction

Cycles have strong algebraic constraints. Suppose a hypothetical accelerated cycle has period \(m\), and over one period its parity word contains \(a\) odd positions. Starting at a cycle element \(n\), equation (1) gives

\[
n=\frac{3^a n+b_w}{2^m},
\]

so

\[
(2^m-3^a)n=b_w.
\tag{5}
\]

In particular:

- \(2^m>3^a\);
- \(2^m-3^a\) must divide \(b_w\);
- the resulting positive integer must actually lie in the residue class whose first \(m\) parities are \(w\);
- the same condition must hold for every cyclic rotation of the word.

For the trivial accelerated cycle \(1\leftrightarrow2\), the word \(10\) gives

\[
(2^2-3)\cdot1=1,
\]

as expected.

Equation (5) is powerful but far from sufficient. The coefficient \(b_w\) depends on the exact positions of the odd steps, and the number of words grows exponentially. Deep work on this problem uses continued fractions, Diophantine approximation, and lower bounds for nonzero linear forms in logarithms. Those methods exclude short cycles but do not exclude all possible cycles.

## 9. Relationship to the strongest known results

The present elementary framework is consistent with, but much weaker than, the best known results.

1. **Terras and Everett.** For almost all positive integers \(N\) in natural density,
   \[
   \operatorname{Col}_{\min}(N)<N.
   \]

2. **Korec.** For every \(\theta>\log3/\log4\approx0.7924\), almost all \(N\) satisfy
   \[
   \operatorname{Col}_{\min}(N)<N^\theta.
   \]

3. **Tao (published 2022).** For every function \(f(N)\to\infty\), however slowly,
   \[
   \operatorname{Col}_{\min}(N)<f(N)
   \]
   for almost all \(N\) in logarithmic density. This permits extraordinarily slow-growing functions such as \(\log\log\log\log N\). The result still says nothing definitive about any individual exceptional integer.

4. **Barina (2025).** Computation has verified convergence for every starting value up to \(2^{71}\). This is evidence and eliminates small counterexamples, but it is not a proof for all integers.

References:

- Riho Terras, “A stopping time problem on the positive integers,” *Acta Arithmetica* 30 (1976), 241–252. <https://doi.org/10.4064/aa-30-3-241-252>
- J. C. Lagarias, “The \(3x+1\) problem and its generalizations,” including the discussion of stopping time and coefficient stopping time. <https://www.cecm.sfu.ca/organics/papers/lagarias/paper/html/node4.html> and <https://www.cecm.sfu.ca/organics/papers/lagarias/paper/html/node5.html>
- Terence Tao, “Almost all orbits of the Collatz map attain almost bounded values,” *Forum of Mathematics, Pi* 10 (2022). <https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/almost-all-orbits-of-the-collatz-map-attain-almost-bounded-values/1008CC2DF91AF87F66D190C5E01C907F>
- Tao's explanatory article: <https://terrytao.wordpress.com/2019/09/10/almost-all-collatz-orbits-attain-almost-bounded-values/>
- David Barina, “Improved verification limit for the convergence of the Collatz conjecture,” *The Journal of Supercomputing* 81, 810 (2025). <https://link.springer.com/article/10.1007/s11227-025-07337-0>

## 10. A realistic research program

A credible attack should not begin by claiming a full proof. It should try to prove increasingly strong statements while making every logical gap explicit.

### Track A: sharpen the congruence sieve

Concrete questions:

1. Does the frontier density in the adaptive sieve decay exponentially in depth, or only polynomially?
2. Is the largest small-exception threshold along first-certified nodes uniformly bounded? In the even-depth runs from \(8\) through \(26\) here it remained \(25\), but that empirical observation is not yet a theorem.
3. Can the sieve be combined with moduli other than powers of two, especially powers of three, without losing exact control?
4. Can the certificate generation be formally verified in Lean, Coq, or Isabelle?

Even strong positive answers would not solve Collatz, but they could produce cleaner partial theorems and expose the exact exceptional structure.

### Track B: attack nontrivial cycles

Concrete questions:

1. Can congruence constraints modulo higher powers of two and three prune the exponential word search enough to extend cycle lower bounds?
2. Can equation (5) be combined with continued fraction constraints on \(m/a\) more effectively?
3. Can existing verification to \(2^{71}\) be converted into stronger lower bounds on the length or minimum element of a nontrivial cycle?

This is the more finite-looking half of the problem, although still extremely difficult.

### Track C: attack divergence

A divergent orbit must forever avoid usable contraction certificates. More precisely, for every time \(t\) and every block length \(m\), the length-\(m\) future parity word from \(x_t\) must either fail the contraction inequality \(3^a<2^m\) or have affine descent threshold greater than \(x_t\); otherwise the orbit descends. This suggests studying divergence as a symbolic-dynamics problem rather than only as a size problem.

The central difficulty is to prove that no integer orbit can remain in the exceptional zero-density part of the parity tree forever. That statement is essentially the whole problem, but it is a useful reformulation.

### Track D: understand why simple Lyapunov methods fail

A Lyapunov or rank function would prove convergence by decreasing along every orbit. If the conjecture is true, such a function exists trivially: one can use the first hitting time to the trivial cycle. That definition is circular, however, because it already assumes the hitting time is finite. A useful Lyapunov proof would need an independently constructible regular function. The obstruction is that parity-dependent multiplicative effects do not align cleanly with ordinary monotone functions of size.

## 11. Bottom line

The exact reduction worth remembering is:

\[
\boxed{\text{It suffices to prove that every }n>2\text{ eventually has }T^k(n)<n.}
\]

The congruence tree proves this for a large explicit set of integers and shows why random behavior strongly favors descent. The missing proof must rule out both of the following nonrandom possibilities:

\[
\boxed{\text{a nontrivial finite cycle}}
\qquad\text{or}\qquad
\boxed{\text{an infinite orbit confined forever to exceptional contraction behavior}.}
\]

Those are exactly the difficulties that have kept the Collatz conjecture open. Any claimed proof should be tested first against whether it genuinely closes those two gaps.
