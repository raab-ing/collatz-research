# The determinant of a generalized modular Collatz graph

Karras and de Weger’s January 2026 preprint gives the determinant of the classical modular shortcut graph and proposes a formula for odd multipliers $p$ in Theorem 3. In the latter formula a prime may divide both $N$ and $p-1$ even though $p$ is not congruent to 1 modulo $N$. This case changes the cycle count. For $(p,q,N)=(7,1,9)$ the displayed formula gives $32$ while the determinant is $2$. [January preprint, Theorem 3](https://arxiv.org/pdf/2601.15463v1#page=22)

For odd $N$ coprime to $pq$, each residue has two outgoing edges, obtained from its even and odd lifts modulo $2N$. They define the permutations $E(x)=x/2$ and $O(x)=(px+q)/2$ modulo $N$. An adjacency entry counts both edges when they coincide. Factoring out $E$ reduces the calculation to its permutation sign times $\det(I+P_\rho)$ for $\rho=O\circ E^{-1}$. A cycle of length $k$ in $\rho$ contributes $1-(-1)^k$. Thus one even length makes the determinant zero, while in the all-odd case its magnitude is $2^{\#\text{cycles}}$. [Karras and de Weger, Theorem 1](https://arxiv.org/html/2601.15463v1#S2.SS7)

## A counterexample to the separate generalized Theorem 3

Section 2.9 allows $T_{p,q}(x)=(px+q)/2$ on odd inputs, $x/2$ on even inputs. Its Theorem 3 assumes odd $N$ coprime to odd $p,q$, $p\ge3$. Outside the case $p\equiv1\pmod N$ it uses $K_{p,N}=\sum_{d\mid N}\varphi(d)/\operatorname{ord}_d(p)$. The reduction from the classical proof can fail when $p-1$ shares a proper nontrivial factor with $N$. [Printed Theorem 3, §2.9](https://arxiv.org/pdf/2601.15463v1#page=22)

Take $p=7$, $q=1$, $N=9$. The orders at $d=1,3,9$ are $1,1,3$, giving $K_{7,9}=1+2+2=5$ and the printed formula predicts $+32$. The two branch permutations are $x\mapsto5x$ and $x\mapsto5-x$ modulo 9. The relative permutation $\rho(x)=7x+5$ is the single cycle
$$
(0,5,4,6,2,1,3,8,7).
$$
Thus $I+P_\rho$ has determinant 2. The halving permutation has disjoint cycles $(0),(1,5,7,8,4,2),(3,6)$ and has positive sign. The adjacency determinant is **$+2$**. This is a counterexample to v1’s generalized formula. Classical Theorem 2 has $p-1=2$, which is invertible at every odd modulus. [Definitions and Theorems 1 and 3](https://arxiv.org/html/2601.15463v1#S2.SS9)

**A corrected cycle count, derived here.** For odd $N$ coprime to $pq$, split $N=AB$ where $A$ contains the full powers of precisely those primes dividing both $N$ and $p-1$. Then $B$ is coprime to $p-1$ and $A$ to $B$. Put $c=q/2$ in the residue ring. On $B$, the bijection $x\mapsto (p-1)x+c$ conjugates $\rho(x)=px+c$ to multiplication by $p$. Each divisor $d\mid B$ thus contributes $\varphi(d)/k_d$ cycles of length $k_d=\operatorname{ord}_d(p)$. On each prime power $r^a\mid A$, $(p-1)x+c$ is a unit and
$$
 \rho^j(x)-x=((p-1)x+c)\frac{p^j-1}{p-1}.
$$
For these odd $r$, the lifting-the-exponent identity gives $v_r((p^j-1)/(p-1))=v_r(j)$. Every point has period $r^a$ modulo $r^a$ and hence period $A$ modulo $A$. In particular there is one $A$-cycle. Under the Chinese remainder theorem, its product with a $k_d$-cycle has $\gcd(A,k_d)$ cycles of length $\operatorname{lcm}(A,k_d)$. The corrected count is
$$
 K'=\sum_{d\mid B}\frac{\varphi(d)}{k_d}\gcd(A,k_d).
$$
Here $A$ is odd. If any $k_d$ is even the determinant vanishes. Otherwise its magnitude is $2^{K'}$, with the sign of the halving permutation as above. When $p-1$ is invertible modulo $N$, $A=1$ recovers the proposed formula. When $p\equiv1\pmod N$, $A=N$ gives one cycle. The full-period congruential component is also a special case of the classical Hull–Dobell criterion. [Karras–de Weger’s two-permutation determinant, Theorem 1](https://arxiv.org/pdf/2601.15463v1#page=15) · [Hull and Dobell, *Random Number Generators*](https://doi.org/10.1137/1004061)

As an arithmetic check, we built the adjacency matrices directly and evaluated their determinants by Gaussian elimination over the rationals. The comparison used all odd $3\le N\le29$, odd $3\le p\le15$ and $q\in\{-1,1,3\}$ subject to $\gcd(N,pq)=1$. All 204 determinants agreed with the formula above. The counterexample and the derivation apply independently of this finite calculation.

For the classical odd multiplier $p=3$, $p-1=2$ is coprime to every odd modulus, so the additional affine cycles accounted for above do not appear. The open positive-integer question concerns which infinite modular paths come from a single positive start. [Finite returns and their lifts](modular-returns.md)
