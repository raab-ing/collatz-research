# Sources for the Collatz conjecture

Write $C$ for the ordinary map, with odd step $3n+1$, and $T$ for the shortcut map, with odd step $(3n+1)/2$. Both halve an even input. The conjecture asks whether for every positive integer $n$ there exists $k\geq 0$ with $C^k(n)=1$.

The extended review includes a byte-for-byte replay of Barina’s depth-16 sieve, smaller-start mergers among the depth-12 survivors, a counterexample at a complete block endpoint, and source checks on sufficient sets and density bounds. [Sieve replay and mergers](prior-art/mergers-and-sieves.md) · [Block-endpoint counterexample](prior-art/coefficient-crossing.md#the-additive-term-at-a-block-endpoint) · [Sufficient sets](prior-art/inverse-orbits-and-sufficient-sets.md#sufficient-progressions-and-residue-visits) · [Density bounds](prior-art/forward-density.md#what-density-bounds-say-about-a-fixed-start)

## First descent and parity classes

Riho Terras’s “A stopping time problem on the positive integers” (1976) gives the affine iterate used in this repository. With $s$ odd inputs among the first $j$ steps, Theorem 1.1 writes $T^j(n)=(3^s n+B)/2^j$. Theorem 1.2 shows that two starts have the same length-$j$ parity sequence exactly when they agree modulo $2^j$. In particular, the all-odd word is realized by the class $-1\bmod 2^j$, giving starts with arbitrarily long initial rises. [Terras, Theorems 1.1–1.2](https://matwbn.icm.edu.pl/ksiazki/aa/aa30/aa3034.pdf)

Terras and, independently, C. J. Everett proved that the starts with a finite stopping time (some $T^j(n)<n$) have natural density one. Everett writes $f(2m+1)=3m+2$, the same odd step as $T$. The descent time may depend on the start. Strong induction needs a descent for **every** $n>1$, including any exceptional starts. [Terras (1976)](https://doi.org/10.4064/aa-30-3-241-252) · [Terras’s density note (1979)](https://doi.org/10.4064/aa-35-1-101-102) · [Everett (1977)](https://doi.org/10.1016/0001-8708(77)90087-1)

## The depth-12 certificate in print

Tomás Oliveira e Silva’s “Maximum excursion and stopping time record-holders for the $3x+1$ problem” (1999) gives the same count. In §3 a node at depth $k$ represents a class modulo $2^k$. Table 1, p. 376, lists **128 open nodes at depth 11**. Their 256 children split into **226 still open** and **30 newly closed** at depth 12. Counting all classes that closed by that depth gives $4096-226=3870$. The paper treats 0 and 1 separately in §2. The repository restricts to $n\ge2$. Table 4, p. 381, also records the stopping time $\sigma(27)=59$. [Paper, Tables 1 and 4](https://doi.org/10.1090/S0025-5718-99-01031-5) · [Open-node counts, OEIS A076227](https://oeis.org/A076227)

The repository supplies the 226 individual residues and an exact check of the additive term for every class. Running its generator at each depth from 1 through 12 reproduces both columns of Table 1 over that range. If $o_k$ is the number left open, $2o_{k-1}-o_k$ counts those newly closed, starting with $o_0=1$. [Certificate](../results/descent-depth-12.json) · [Generator and derivation](../research/first-descent.md#exact-residue-classes-at-depth-twelve)

## Odd runs followed by halvings

J. Simons and B. de Weger, “Theoretical and computational bounds for $m$-cycles of the $3n+1$-problem” (2005), §2.1, give the transition used here. In their notation a local minimum $x_i=2^{k_i}a_i-1$ rises to $y_i=3^{k_i}a_i-1$, then falls to $x_{i+1}=y_i/2^{l_i}$. Their $(k_i,l_i,a_i)$ are this repository’s $(a,b,u)$. The transition applies to an open trajectory. Their cycle bounds use the additional equation $x_m=x_0$. Barina’s Algorithm 2 uses the same runs to accelerate numerical verification. [Simons and de Weger, §2.1](https://doi.org/10.4064/aa117-1-3) · [Barina (2025), §3.1](https://doi.org/10.1007/s11227-025-07337-0)

## When does a coefficient below one give descent?

For an affine endpoint $(An+B)/D$, strict descent means $(D-A)n>B$. Terras’s Conjecture 2.9 asks whether every $n\ge2$ descends at the **first** step at which $A/D<1$, if that step occurs. Terras reports equality of the two stopping times whenever the coefficient stopping time is at most 2,592 (p. 252). A proof of equality would still leave the question of whether every start reaches such a step. [Terras, §2](https://matwbn.icm.edu.pl/ksiazki/aa/aa30/aa3034.pdf#page=12)

Olivier Rozier and Claude Terracol’s “Paradoxical behavior in Collatz sequences” (2026) settles a case of direct use here. Lemma A.1 rules out an endpoint at or above an odd start $n>1$ when the input parities are one run of ones followed by zeros and $3^a<2^{a+b}$. Thus for a single complete $(a,b)$ block, that coefficient inequality is necessary and sufficient for descent. At an arbitrary later step the offset can matter. For example, $T^8(7)=8$ with coefficient $3^5/2^8=243/256$, after the orbit already fell to 5 at step 7. Their Theorem 3.2 shows that an infinite stopping time at $n\ge2$ would force infinitely many finite sequences with coefficient below one and endpoint at or above their start, among starts of the form $2^k n$. [Paper](https://doi.org/10.1016/j.disc.2026.115167) · [Author text, §1, Theorem 3.2 and Lemma A.1](https://arxiv.org/html/2502.00948v5)

A recent preprint addresses several runs. Elias De Jesús, “Realizer Bounds and Repetition Constraints at the First Coefficient Crossing in the $3x+1$ Problem,” v4 (November 2026), Theorem 8, claims descent at a finite first coefficient crossing whose parity word has at most 81 maximal odd runs. The bound counts runs in that prefix and assumes the crossing occurs. The author also treats a particular family with arbitrarily many runs. The general case remains open. This search checked the statement and its hypotheses only. [Preprint, Theorem 8](https://hexagonmath.org/pdf/2611.00459v4)

## How low an orbit goes

Terence Tao, “Almost all orbits of the Collatz map attain almost bounded values,” *Forum of Mathematics, Pi* 10 (2022), e12. For each function $f$ on the positive integers with $f(n)\to+\infty$, the starts $n$ satisfying $\min_{k\geq 0} C^k(n)\leq f(n)$ have logarithmic density one. The exceptional set can depend on $f$. [Author’s revised text, arXiv:1909.03562v7](https://arxiv.org/abs/1909.03562v7)

For a set $A$ of positive integers, natural density one means $|A\cap[1,x]|/\lfloor x\rfloor\to 1$. Logarithmic density one means $\big(\sum_{n\leq x,\ n\in A}1/n\big) / \big(\sum_{n\leq x}1/n\big)\to 1$. Both statements allow infinitely many exceptional starts.

## Published computational range

David Barina, “Improved verification limit for the convergence of the Collatz conjecture,” *The Journal of Supercomputing* 81 (2025), article 810. Barina reports verification of convergence for all positive starts below $2^{71}$. [Paper](https://doi.org/10.1007/s11227-025-07337-0) · [Author’s implementation](https://github.com/xbarin02/collatz)

## Survey

Jeffrey C. Lagarias, “The 3x + 1 Problem and Its Generalizations,” *American Mathematical Monthly* 92 (1985), 3–23. The survey gives historical context for stopping times, parity sequences and density results, including earlier independent work on finite stopping time. [Survey](https://doi.org/10.2307/2322189)

The December 6, 2026 search followed references on **coefficient stopping time**, **open nodes**, **chain equations for $m$-cycles**, and **paradoxical sequences** to locate precedents for the first-descent note and its certificate. Lagarias’s annotated bibliography is a starting point for the older papers under those terms. [Annotated bibliography, 1963–1999](https://arxiv.org/abs/math/0309224)

The expanded review compares published stopping-time and cycle results with proofs, reductions and handovers on Left to Solve, Research Station, ProofAtlas, Hexagon and related sites. It includes versioned sources, independently replayed checks and the hypotheses still needed for each route. [Prior-art review and indexes](prior-art/README.md)
