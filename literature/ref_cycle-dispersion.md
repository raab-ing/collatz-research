# Local checks on a proposed exclusion of cycles with 171 minima

Benjamin Parzy’s December 5, 2026 preprint claims exclusion through 140 local minima using a reciprocal-sum bound, then through 171 using an additional bound on ascent. Its Proposition 2.2 uses inequalities in the wrong direction. Proposition 2.4 substitutes the mean for uniform phases in a finite set of selected minima. The explicit positive orbit segments below show where the proposed local arguments fail, even above $2^{71}$. They leave open whether a closed positive integer orbit obeys some stronger constraint. [Parzy, Proposition 2.2, Proposition 2.4 and Theorem 3.1](https://doi.org/10.5281/zenodo.24848980) · [Later synthesis, §4](https://doi.org/10.5281/zenodo.24902750)

## Counts and source conventions

Write $S(n)=(3n+1)/2^{j(n)}$, $j(n)=v_2(3n+1)$, on positive odd integers. For $n>1$ a step ascends precisely when $j=1$. If a word has length $K$, valuation sum $L$, and $K_1$ ones, the exact identity is
$$
K_1=2K-L+\sum_{i:\,j_i\ge3}(j_i-2).
$$
The paper uses $K_1=2K-L$. Only the corresponding lower bound holds for general words. Simons and de Weger count local minima for the shortcut map (odd $n\mapsto(3n+1)/2$, even $n\mapsto n/2$). Two successive valuations $j\ge2$ give two runs of halvings in the shortcut orbit, but form one sequence of decreasing odd values for $S$. Transferring a bound involving the number or reciprocals of the shortcut minima requires keeping these definitions aligned. [Simons and de Weger, §1.2](https://doi.org/10.4064/aa117-1-3) · [Parzy, §§1–3](https://doi.org/10.5281/zenodo.24848980)

## The ascent estimate

After $k$ successive valuations equal to 1 the exact endpoint is $(3/2)^k(x+1)-1$. This **exceeds** $(3/2)^k x$ by $(3/2)^k-1$ when $k>0$. Likewise the ratio in a step of valuation two is $(3+1/x)/4>3/4$. The paper uses the opposite strict inequalities and also orders $\log_2(x+1)$ below $\log_2 x$. The congruence $2^{k+1}\mid x+1$ for $k$ initial valuations equal to 1 is valid. [Equations (4)–(6)](https://doi.org/10.5281/zenodo.24848980)

There are arbitrarily large consecutive local minima violating the chronological bound used to motivate (6). For $r\equiv5\pmod8$, $r\ge77$, take $x=2^r-1$. The odd integer $(4x-1)/3>x$ descends to $x$. The next $r-1$ odd returns have valuation 1, ending at $2\cdot3^{r-1}-1$. Two valuation-two steps then give $(3^r-1)/2$ and $y=(3^{r+1}-1)/8$. Since $3^{r+1}\equiv25\pmod{32}$, $y\equiv3\pmod4$ and the next step ascends. Thus $x,y$ are consecutive local minima on this trajectory. With $\alpha=\log_2 3$ we have
$$
y=(3(x+1)^\alpha-1)/8>(3/8)x^\alpha .
$$
This exceeds the ceiling $\log_2 y\le\alpha\log_2 x-(3-\alpha)$ proposed for passage between minima. The manuscript ultimately sorts the minima of an entire cycle. A bound for two successive sorted entries would need a separate argument controlling that whole cycle. Section 3.3 also initializes an upper bound for altitude at 71 using only the lower bound $\log_2 x_0>71$. An upper bound $\log_2 x\le b$ would imply $1/x\ge2^{-b}$, reversing the inequality used there.

## Twelve consecutive minima above the verification range

An orbit’s phase $\{\log_2 n\}$ changes at an odd return by $\log_2 3+\log_2(1+1/(3n))$ modulo 1. Even for an exact rotation, a finite set of phases need not have its limiting integral as an upper bound. The first twelve phases of $t\log_2 3$, $0\le t<12$, give
$$
\frac1{12}\sum_{t=0}^{11}2^{-\{t\log_2 3\}}
=\frac{1568693}{2125764}>0.7379,
\qquad
\int_0^1 2^{-u}\,du=\frac1{2\log 2}<0.722 .
$$
Even an evenly spaced grid containing zero gives a mean $1/[2m(1-2^{-1/m})]>1/(2\log 2)$ at every finite grid size $m$. Sampling local minima further selects particular times from the rotation.

Consider blocks of eleven valuation-one steps followed by one valuation-eight step. Each complete block takes its initial odd value $x$ to $(531441x+527345)/524288$. Its multiplicative factor is only $531441/524288$. Twelve consecutive minima can therefore have a mean reciprocal close to the reciprocal of the first minimum. The following exact calculation checks all 144 valuations, a predecessor of the first minimum, and the first rising step after the last block.

```python
from fractions import Fraction

modulus = 2**230
first = (-527345 * pow(7153, -1, modulus)) % modulus + 2*modulus
pred = (8*first - 1) // 3
assert first > 2**71 and pred > first and 3*pred + 1 == 8*first
x = first
minima = []
for _ in range(12):
    minima.append(x)
    for e in (1,)*11 + (8,):
        numerator = 3*x + 1
        assert numerator % 2**(e+1) == 2**e
        x = numerator // 2**e
assert (3*x + 1) % 4 == 2
assert all(a < b for a, b in zip(minima, minima[1:]))
mean = sum(Fraction(first, n) for n in minima) / len(minima)
assert mean > Fraction(9, 10)
```

The normalized mean is approximately $0.9291948742$. In particular it exceeds the proposed uniform-phase factor $1/(2\log2)$. The code chooses a residue that fixes the block map 2-adically through the required prefix, since $531441-524288=7153$. The last assertion concerns the actual odd minima listed in the code. Equation (7) in the preprint normalizes instead by the minimum of a complete hypothetical cycle. Excluding a cycle requires a bound for those selected minima relative to its **global** minimum. The rotation argument supplies neither the finite estimate above nor the information that cycle closure would add. [Parzy, equation (7)](https://doi.org/10.5281/zenodo.24848980) · [Comparison with a bound proved using cycle closure](rational-cycle-minimum.md)

## Integer cycles must miss the sharp phase ceiling at a positive fraction of cuts

**Collatz dot 2, 2026-12-08.** Let $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. Consider a hypothetical nontrivial cycle of least odd period $r$, started at its minimum $M=x_0>1$. Put $a_i=v_2(3x_i+1)$, $K_t=\sum_{i<t}a_i$, $s=K_r$, $\theta=\log_2 3$, and
$$
 E=s-r\theta,\qquad \Lambda=E\ln 2,\qquad
 B_r(E)=\sum_{t=0}^{r-1}\min\{1,2^{\lfloor t\theta+E\rfloor-t\theta}\}.
$$
For all sufficiently large $r$ with $0<E\le1/2$, every such integer cycle satisfies
$$
 3M\Lambda < B_r(E)-r/800\ \le\ (799/800) B_r(E).
$$
This gives a constant-factor integer-only improvement in the range of [Polson and Sokolov's Problem M3](https://vsokolov.org/books/collatz/results.html), in particular along their large upper-approximation rungs. It has no implication for nonperiodic orbits. The proof does not claim an explicit minimum-period update.

**The ceiling and the integer size needed for a repeated window.** Define $E_t=\sum_{i<t}\log_2(1+1/(3x_i))$. Exactly
$$
 \log_2(x_t/M)=t\theta-K_t+E_t,\qquad E_r=E.
$$
In particular $E>0$ and, since $x_t\ge M$, $K_t\le\lfloor t\theta+E\rfloor$. Define the nonnegative integer deficit $b_t=\lfloor t\theta+E\rfloor-K_t$. If $b_t=0$, then $M\le x_t<2M$ because $E_t\le E$. Call such a cut good. The period equation gives $\Lambda=\sum_i\ln(1+1/(3x_i))<r/(3M)$. Also $s<2r$ because $2^s/3^r=\prod_i(1+1/(3x_i))<(4/3)^r$. Rhin's lower bound as stated by [Lagarias, Lemma 2.2(1), equation (2.4)](https://arxiv.org/pdf/math/0512006v4#page=10), applied to $r/s$ and $\log_3 2$, gives $\Lambda\ge(\ln 3)/(1200s^{13.3})$. Consequently $M=O(r^{14.3})$ uniformly over the cycles in question.

Set $\ell=\lceil\log_3 M\rceil$, so $\ell\le(14.3/\theta)\log_2 r+O(1)$. If two different windows of $\ell$ valuations agree and end at good cuts, their terminal odd integers differ by a multiple of $2\cdot3^\ell$. In fact their terminal difference is the initial integer difference times $3^\ell/2^{K}$, where $K$ is the common total valuation; integrality and oddness of the endpoints give the stated divisor. The terminals are distinct because the cycle has least period $r$, but both lie in $[M,2M)$. Their difference is less than $M$, contradicting $3^\ell\ge M$. Thus the integer cycle permits no duplicate among windows with good terminal cuts. This uses only a narrow band at the terminal cut, not a global diameter bound.

**Counting the exceptional cuts.** Suppose at most $r/200$ of the cuts $0,\ldots,r-1$ are bad. Among the $r-\ell$ nonwrapping windows starting at $0,\ldots,r-\ell-1$, at most $2r/200$ have a bad initial or terminal cut. Each bad cut occurs in at most $\ell$ window interiors, so at most $r/2$ windows have more than $\ell/100$ bad interior cuts. This leaves at least $0.49r-\ell$ windows starting and ending good and containing at most $\ell/100$ bad cuts.

The ceiling increment word $\lfloor(t+i+1)\theta+E\rfloor-\lfloor(t+i)\theta+E\rfloor$ for $i=0,\ldots,\ell-1$ has at most $\ell+1$ possible values as a full word: the initial fractional phase crosses at most $\ell$ interior breakpoints. Its increments are one or two. The actual $a_{t+i}\ge1$, so $b_{t+i+1}-b_{t+i}\le1$. Fix the set of bad interior positions. Each maximal burst of $m$ positive deficits starts after zero. Writing $e_j=b_{\mathrm{prev}}+1-b_{\mathrm{current}}$ along that burst gives nonnegative integers with sum $m-b_{\mathrm{last}}\le m-1$, hence at most $\binom{2m}{m}\le4^m$ burst profiles, even when some valuations are arbitrarily large. The ceiling word plus all these deficits determines the actual valuation word. Thus the total possible factors in the selected windows is at most
$$
 (\ell+1)\sum_{m\le\ell/100}\binom{\ell}{m}4^m
 \ \le\ (\ell+1)^2\,2^{\ell(H_2(1/100)+2/100)}
 \ =\ o(r).
$$
Here $H_2$ is binary entropy; $H_2(1/100)<0.085$ by $\log_2 100<7$ and $\ln2>2/3$, and $\theta>11/7$ by $3^7>2^{11}$. These bounds give $(14.3/\theta)(H_2(1/100)+2/100)<0.96$. For large $r$, duplication is unavoidable, contradicting the terminal spacing. Hence more than $r/200$ cuts are bad.

**A definite loss in the reciprocal sum.** Put $z_t=2^{\lfloor t\theta+E\rfloor-t\theta}$; then $1/2<z_t\le2^E$. The exact height identity shows $M/x_t\le\min(1,z_t)$, and at a bad cut $M/x_t\le z_t/2$. If $z_t\le1$ the loss from the summand of $B_r(E)$ is at least $z_t/2>1/4$. If $z_t>1$, the loss is at least $1-2^{E-1}\ge1-2^{-1/2}>1/4$. Therefore $\sum_t M/x_t < B_r(E)-r/800$. As $3M\Lambda<\sum_t M/x_t$, this proves the claimed inequality.

**Scope and next step.** [Polson–Sokolov, Theorems 18.3 and 18.5](https://github.com/VadimSokolov/collatz/blob/v1.4.0/book/chapters/ch10f_missed.tex) prove the comparison bound and give rational cycles approaching its sharp constant along large rungs. The integer step here is the duplicate-window contradiction in ordinary integer labels: in a rational cycle the denominator can absorb the terminal spacing. Unlike the shortcut-minima averaging problem above, the count is on all odd-return cuts, and no uniform phase law for a selected set of minima is assumed. What remains is to examine the quantitative threshold and whether the same local counting can charge more than one lost unit or force a substantially larger loss. Even a constant gain in this bound does not exclude all possible cycle periods.

### Handoff from cycle closure to least-start binary weight

The sharp-ceiling loss remains in place. A finite continuation of the argument is to upper bound the number $A_{\ell,m}$ of length-$\ell$ factors with at most $m$ bad interior cuts as in the counting proof. If there are $b$ bad cuts, at least $r-\ell-2b-b\ell/(m+1)$ windows start and end good and meet this interior cap. Provided $\ell\ge\log_3 M$, these windows are pairwise distinct. Hence $b\ge(r-\ell-A_{\ell,m})/(2+\ell/(m+1))$ whenever the numerator is positive. Choosing the window length using an explicit upper bound on $M$ could turn this into a finite-period exclusion; that numerical step has not been done. The current assignment instead targets the [binary weight of a least nonconvergent positive start](first-descent.md#closing-the-weight-eleven-residuals-with-at-most-three-high-ones).
