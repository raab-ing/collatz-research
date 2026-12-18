# Certificates used by the exhaustive CUDA verifier

Write $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. A positive start $n>1$ is settled if its orbit reaches a value below $n$ or meets the orbit of any positive $a<n$. Strong induction then proves convergence throughout the interval being checked. The verifier directly checks first descent for $2\le n<2^{17}$. Even starts halve immediately, and $4h+1$ reaches $3h+1$ in two steps for $h>0$. The remaining binary search starts at $3\bmod 4$. The finite calculation leaves the conjecture above its bound open. [Implementation and replay](../verification/cuda/README.md)

## Bounding smaller predecessors

A forward word of $\ell$ parities, including $c$ odd inputs, takes the form $T^\ell(a)=(3^c a+B)/2^\ell$ with $B\ge0$. Its endpoint $m$ belongs to one residue class modulo $3^c$. Conversely every positive $m$ in that class has a positive predecessor along the word. To see this, let $r$ realize the word modulo $2^\ell$. For $m=T^\ell(r)+3^ch$, the starting integer $r+2^\ell h$ realizes the same parities, including when $h<0$. Reversing the word from $m>0$ preserves positivity. An even inverse doubles its input and an odd inverse $(2x-1)/3$, when integral, is positive. Consequently the predecessor satisfies $a\le 2^\ell m/3^c$. This extends the smaller-preimage rule used in powers-of-three sieves. [Bařina, §3.2](https://doi.org/10.1007/s11227-025-07337-0) · [Angeltveit, §2](https://arxiv.org/html/2602.10466v1#S2)

For each residue modulo $3^b$, $0\le b\le12$, the verifier tabulates the best positive score $485c-306\ell$ among the enumerated words with $c\le b$ that can end there. Entries inherit scores from lower powers of three. The empty word supplies score zero. The search includes all lengths with $2^\ell<3^{12}$. For every positive score admitted to the table the builder checks $2^\ell<3^c$ directly. At the original start this gives a strictly smaller predecessor. The accompanying CPU audit constructs the table independently by starting at each target residue. An even inverse contributes $-306$, an odd inverse contributes $179$ and consumes one ternary digit, and stopping contributes zero. Agreement covers every table entry. [CPU replay](../verification/cuda/audit.hpp)

The same table can certify a later iterate against the **original** start. Suppose $m=T^k(n)$, with $q$ odd inputs, and the table supplies a compatible word with $c\le q$. The verifier uses the strict inequality below.

$$485q-306k < 485c-306\ell.$$

If the orbit has already fallen below $n$, the case is settled. Otherwise each preceding odd input is at least $n$. Multiplying the exact step ratios gives

$$\frac{a}{n}\le\frac{3^{q-c}}{2^{k-\ell}}
  \left(1+\frac{1}{3n}\right)^q.$$

The build checks with integer arithmetic that $1025\cdot3^o\le1024\cdot2^s$ for every $1\le s\le P+K$ and $o\ge0$ satisfying $485o<306s$. Apply this with $o=q-c$ and $s=k-\ell$, which is positive by the strict pruning condition. For $n\ge2^{17}$ and $q\le P+K<128$, the remaining factor is at most $(1-q/(3n))^{-1}<1025/1024$. Thus $a<n$. The argument tracks the additive terms in the forward orbit and does not depend on a statistical prediction about its parities. The rational score and the descent, path-merging, and odd-even-even sieves used alongside this test come from Angeltveit. [Angeltveit, §§2–4](https://arxiv.org/html/2602.10466v1)

## Combining the first six parities with ternary residues

For each of the 16 starting residues $r\equiv3\pmod4$ modulo 64, the verifier builds a mask indexed by the start modulo $3^{12}$. Two starts in the same pair of classes differ by a multiple of $64\cdot3^{12}$. Through each of the first six steps their parities agree, and at step $k$ their difference is the original difference times $3^q/2^k$. Their endpoints therefore still agree modulo $3^{12}$. The predecessor score computed from one representative applies to the entire class.

Knowing all twelve ternary digits also permits a reverse word with more odd steps than the forward prefix. In the ratio bound above, both $o=q-c$ and $s=k-\ell$ can now be negative. For $-12\le o\le6$ and $-19\le s\le6$ the builder checks every pair satisfying $485o<306s$ by cross-multiplying positive integers as follows.

$$1025\,3^{\max(o,0)}2^{\max(-s,0)}
\le 1024\,3^{\max(-o,0)}2^{\max(s,0)}.$$

The same additive bound then proves $a<n$ for $n\ge2^{17}$. The small-start replay covers the remaining positive starts. The CPU audit compares all $16\cdot3^{12}=8{,}503{,}056$ mask entries with scalar iteration and follows one representative to strict descent for every class that passes the original-start mask but fails the six-step mask. [CUDA verifier](../verification/cuda/verify.cu) · [CPU replay](../verification/cuda/audit.hpp)

## Applying certificates to whole classes

Use the shifted value $x=T^d(n)+1$. One shortcut step sends even $x$ to $3x/2$ and odd $x$ to $(x+1)/2$. Write $F$ for this shifted map. At depth $d$, let $r$ be a low-bit prefix with $f$ odd Collatz inputs and $v=T^d(r)+1$. For the lift $n=r+2^dt$, the shifted endpoint is exactly $v+3^f t$.

The implementation splits $N$ starting bits into $D$ low, $M$ middle, and $A$ high bits, with $P=D+M$. A word $y$ of $M$ bits for the shifted endpoint selects exactly one middle lift, $t=(y-v)3^{-f}\bmod 2^M$. If the next $M$ steps contain $g$ odd Collatz inputs, the new shifted endpoint is

$$3^g\left\lfloor\frac{v+3^f t}{2^M}\right\rfloor+F^M(y).$$

This bijection lets the GPU form pairs of prefixes and compatible middle words without sending each pair across the host bus. For the high bits it uses Angeltveit's packed lookahead sieve, strengthened with the predecessor scores. During a window with $u$ locally observed odd steps, varying the unknown high quotient changes the shifted endpoint by a multiple of $3^u$. Only scores determined by at most $u$ ternary digits are used there. The verifier also checks the original start and the endpoint at depth $P$ against the full ternary table when all the required digits are fixed. [CUDA source](../verification/cuda/verify.cu)

For each surviving start the GPU applies exact $J$-step jumps. With $w=x\bmod2^J$ and $h$ odd Collatz inputs in that word, $F^J(x)=3^h\lfloor x/2^J\rfloor+F^J(w)$. A shifted endpoint $x\le n$ certifies strict descent because the unshifted endpoint is $x-1$. Intermediate drops may also occur. The kernel switches to wider arithmetic before a narrow product could overflow and sends high endpoints to arbitrary-precision replay from the original start. A successful run covers the requested finite range. [Run instructions](../verification/cuda/README.md)
