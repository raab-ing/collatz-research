# An exact check on the minimum of a large rational cycle

Polson and Sokolov give a positive rational odd-return cycle with $r=72{,}057{,}431{,}991$ odd states, $s=114{,}208{,}327{,}604$ halvings, and minimum $M>2^{71.41}$. This example puts a numerical limit on attempts to exclude integer cycles using only bounds valid for every odd-denominator rational orbit. The book’s Corollary 18.8 is the source of the example. The lower bound can be certified using 52 terms each for two logarithms, without constructing any of the $r$ states or summing over the orbit. [Polson and Sokolov, November 10 release](https://github.com/VadimSokolov/collatz/releases/tag/v1.4.0) · [Theorem 18.5 and Corollary 18.8, pinned source](https://github.com/VadimSokolov/collatz/blob/5840497a23fc0d64127b850aea68862d7c93f2b7/book/chapters/ch10f_missed.tex) · [Related rational-cycle bounds of Halbeisen and Hungerbühler](https://doi.org/10.4064/aa-78-3-227-239)

## Which cycle is being bounded?

Set $K_t=\lfloor ts/r\rfloor$ and $k_t=K_{t+1}-K_t$ for $0\le t<r$. The numbers $k_t$ are positive. A starting odd-denominator rational realizes the periodic word of halvings if $2^{k_t}x_{t+1}=3x_t+1$. Solving around one circuit gives
$$
x_0=\frac{\sum_{t=0}^{r-1}3^{r-1-t}2^{K_t}}{2^s-3^r}.
$$
The denominator is odd and positive. In each rotation the numerator is odd, so the exponents of 2 in the transitions are exact. Coprimality of $r,s$ makes the word primitive, since a repetition count would divide both its length and its exponent sum. As a small example, $(r,s)=(5,8)$ gives the odd numerators $319,485,367,557,421$ over the common denominator 13. [Classical periodic-word theorem](https://doi.org/10.4064/aa-56-1-33-53) · [Book, Chapter 18](https://vsokolov.org/books/collatz/results.html)

Write $\Lambda=s\log 2-r\log 3>0$ and $a_t=2^{K_t}/3^t$. Then $a_t=\exp(t\Lambda/r)2^{-\{ts/r\}}$ lies between $2^{-\{ts/r\}}$ and $e^\Lambda$. Since $ts\bmod r$ runs through all residues, $\sum_t a_t\ge\beta_r=1/[2(1-2^{-1/r})]$. The circuit formula gives $x_0=\sum_t a_t/[3(e^\Lambda-1)]$. Unrolling the positive affine steps through time $t$ gives $x_t\ge x_0/a_t\ge e^{-\Lambda}x_0$. With $e^\Lambda-1\le\Lambda e^\Lambda$, these inequalities give $3M\Lambda\ge e^{-2\Lambda}\beta_r$, the lower half of Theorem 18.5. For a small positive $\Lambda$ this implies the simpler rationally checkable lower bound
$$
M>\frac{(1-2\Lambda)r}{6(\log 2)\Lambda},
$$
using $1-e^{-u}<u$ for $u>0$. [Polson and Sokolov, proof of Theorem 18.5](https://github.com/VadimSokolov/collatz/blob/5840497a23fc0d64127b850aea68862d7c93f2b7/book/chapters/ch10f_missed.tex#L101)

## Numerical certificate

For $z=(x-1)/(x+1)$ the first $N$ terms of $2\sum_{j\ge0}z^{2j+1}/(2j+1)$ underestimate $\log x$. For $0<z<1$ the remaining sum is at most $2z^{2N+1}/[(2N+1)(1-z^2)]$. With $N=52$ this gives
$$
5.51089009576\cdot10^{-12}<\Lambda<5.51089009582\cdot10^{-12}.
$$
Using the upper endpoints for $\log2$ and $\Lambda$ in the last minimum bound gives $M>(133/100)2^{71}>2^{71.41}$. The following Python reproduces all numerical comparisons exactly.

```python
from fractions import Fraction
from math import gcd

r, s = 72_057_431_991, 114_208_327_604

def log_interval(x, terms=52):
    z = Fraction(x - 1, x + 1)
    low = sum(2 * z ** (2*j + 1) / (2*j + 1) for j in range(terms))
    power = 2 * terms + 1
    return low, low + 2 * z**power / (power * (1 - z*z))

a, b = log_interval(2)
c, d = log_interval(3)
lower, upper = s*a - r*d, s*b - r*c
assert gcd(r, s) == 1
assert Fraction(551089009576, 10**23) < lower < upper < Fraction(551089009582, 10**23)
assert (1 - 2*upper) * r * 100 > 133 * 2**71 * 6*b*upper
assert 133**100 > 100**100 * 2**41
```

Bařina’s verification interval concerns positive integers. A method which sees only this period, this halving count, and a rational-cycle minimum bound valid for the constructed word cannot force $M<2^{71}$. Applying a congruence or divisibility condition specific to integer states is a substantive extra step. This comparison places no upper bound on possible integer periods. [Bařina’s published interval](https://doi.org/10.1007/s11227-025-07337-0) · [Hercher’s cycle bounds](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf)


## Repeated valuation factors and their two-sided integer spacing

Let $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers, or on positive odd rationals with odd reduced denominator, where the valuation of a rational is the valuation of its numerator minus that of its denominator. Let a positive rational cycle of least odd period $r\ge2$ have distinct states $x_i$, valuations $a_i\ge1$, halving total $s=\sum_i a_i$, and common reduced denominator $b$. Indeed $D=2^s-3^r>0$, each $x_i=N_i/D$ by the rotation formula above, and $2^{a_i}N_{i+1}=3N_i+D$; since $\gcd(D,6)=1$, $\gcd(N_i,D)$ is invariant. In particular $z_i=b x_i$ are odd integers. Write $W=\max_i x_i-\min_i x_i$.

**Factor spacing.** Suppose a cyclic valuation factor $u=(u_0,\ldots,u_{\ell-1})$ occurs at $m$ distinct phases. Put $K_j=\sum_{t<j}u_t$ for $0\le j\le\ell$. Then
$
 bW\ \ge\ (m-1)\max_{0\le j\le\ell} 2^{1+K_\ell-K_j}3^j .
\tag{1}
$
Indeed for any two occurrences starting at $i,h$, the affine branches along the factor give
$
 z_{i+j}-z_{h+j}=\frac{3^j}{2^{K_j}}(z_i-z_h).
$
At the far end $j=\ell$, the difference is an even integer. Thus $2^{K_\ell+1}\mid z_i-z_h$, and at cut $j$ each difference is divisible by $2^{1+K_\ell-K_j}3^j$. The $m$ phases at that cut are still distinct. Sort their integer values: a set of $m$ distinct points on one lattice of spacing $L$ has diameter at least $(m-1)L$. This also covers the empty factor ($\ell=0,m=r$). The maximum over cuts combines the integrality gained from the common past and the divisibility imposed by the common future. Dropping $3^j$, maximizing only at the starting cut and taking $m=2$ gives the usual repeated-prefix spacing in the odd clock.

### A sparse-edit bound near a mechanical valuation word

For a given $r,s$, let $a_i^0=\lfloor(i+1)s/r+\theta\rfloor-\lfloor i s/r+\theta\rfloor$ for some real $\theta$, including cyclic factors across the seam. Suppose the actual word differs from this one in $h$ positions. Put $\delta=1-3^r/2^s>0$ and let $H$ be the span (maximum minus minimum) of the centered prefix sums $\sum_{i<t}a_i-ts/r$, $0\le t\le r$.

For every positive integer cycle of least odd period $r\ge 2$ and every such comparison word,
$
 r-2 < (h+1)\left(H+\log_2\frac{r}{3\delta}\right).
\tag{2}
$
To see this, the mechanical word has at most $\ell+1$ cyclic factors of length $\ell$: as the initial intercept ranges modulo one, the $\ell+1$ cumulative floor functions at indices $0,\ldots,\ell$ have at most $\ell+1$ distinct boundary points. Each edit can affect at most $\ell$ starting positions, so the actual word has at most $\ell+1+h\ell$ factors. At $\ell=\lfloor(r-2)/(h+1)\rfloor$, some factor repeats. Since every valuation is at least one, (1) gives $2^{\ell+1}\le W$ when $b=1$.

For every rotation, each term in $N_i/(3^{r-1})$ equals $2^{K_t}/3^t$ where $K_t$ is that rotation’s prefix total. It is at most $2^H (2^s/3^r)^{t/r}<2^H(2^s/3^r)$. Thus $W<\max_i x_i<r2^H/(3\delta)$. Taking logarithms and using $\ell+1>(r-2)/(h+1)$ proves (2).

If edited valuations change by at most a fixed $B>0$, the cumulative edit sum has span at most $Bh/2$, because edits sum to zero and the sum of their positive parts is at most $Bh/2$. Since the mechanical span is less than one, $H<1+Bh/2$. In a nontrivial positive integer cycle all odd states are greater than one. Multiplying the ratios around the cycle gives $2^s/3^r=\prod_i(1+1/(3x_i))<(4/3)^r$, hence $s<2r$. Lagarias’s Lemma 2.2(1), citing Rhin through Simons and de Weger, gives $v=s\log_3 2-r\ge (1200s^{13.3})^{-1}$. Applying $1-3^{-v}\ge(2/3)\min(v,1)$ yields $\delta\ge(1800s^{13.3})^{-1}$. Therefore for arbitrarily large $r$ the bound (2) requires $h=\Omega(\sqrt r)$ for each fixed $B$; if $H$ is bounded independently of $r$, it requires $h=\Omega(r/\log r)$ without a per-edit amplitude bound. Neither conclusion restricts arbitrary words to these neighborhoods. [Lagarias, equation (2.4)](https://arxiv.org/pdf/math/0512006v4#page=10) · [Prior art and clocks](../docs/prior-art/blocks-and-cycles.md#factor-complexity-and-integer-spacing)

### A limit of the spacing condition

A specific primitive 306-letter word in the companion replay ($s=485$) gives a positive rational cycle whose diameter is strictly between 139,575,332 and 139,575,333. The largest right side of (1), over all factors of lengths zero through 305, is 50,331,648. No longer factor repeats by primitivity. Thus every repeated-factor diameter inequality by itself accepts even the hypothetical input $b=1$ for this word, although its exact reduced denominator is $D>1$. This is a limitation of the diameter relaxation, not an integer cycle or a counterexample to Collatz.

The fixed word is in [the replay](../scripts/cycle_factor_spacing.py). It enumerates all 306 rotations for the exact cycle formula, then every cyclic factor up to length 305. It stops after this finite list and does not sample integer orbits. From the repository root, reproduce the [output](../results/cycle-factor-spacing.txt) with:

    python3 scripts/cycle_factor_spacing.py | cmp - results/cycle-factor-spacing.txt

**Next implication.** For all primitive positive return words other than the word $(2)$, show $D\nmid N_0$ even when (1) passes with $b=1$. A specific next question is whether imposing the exact residues from distinct factor classes simultaneously rules out words like the control, rather than assigning each class its own independent lattice spacing. Cycle exclusion would still leave unbounded nonperiodic positive integer orbits.


## Absolute two-sided residue windows

Keep the odd-return map $S$ above. Consider a proposed odd integer state $x$, after a prescribed block of $p$ valuations with total $u$ and affine map $(3^p y+A)/2^u$, and before a prescribed block of $f$ valuations with total $v$ and affine map $(3^f x+B)/2^v$. Then a positive integer segment exists with this center and exactly these valuations if and only if
$$
  x\equiv 2^{-u}A\pmod{3^p},\qquad
  x\equiv 3^{-f}(2^v-B)\pmod{2^{v+1}},
  \qquad x>A/2^u .
$$
For an empty past use $u=A=0$ and modulus one; for an empty future use $v=B=0$ and the odd class modulo two.

For the past, the first congruence is necessary by multiplying the affine formula by $2^u$. It is sufficient: if the last past valuation is $d$, then $u=u'+d$ and $A=3A'+2^{u'}$. Reducing modulo three ensures $(2^d x-1)/3$ is an integer, and substitution into the full congruence gives precisely the shorter past congruence for that predecessor. The predecessor is odd because $2^d x-1$ is odd. Induction reconstructs the segment and the condition on $x$ makes its left endpoint positive. Each division has the prescribed exact valuation since its reconstructed quotient is odd. For the future, the inverse branch $y\mapsto(2^d y-1)/3$ is defined over the 2-adic integers. Compose the prescribed inverse branches on the odd class at the final cut. The image is precisely the second congruence class; at each interior cut the inverse branch produces an odd value and hence enforces the exact valuation. Starting at a positive integer, each corresponding forward division is then an actual positive integer step. The Chinese remainder theorem gives one absolute center class modulo $3^p2^{v+1}$, subject to the real positivity inequality.

On the 306-letter control above, the global real range contains the integers in $[12691,139588023]$. At phase 67 (counting from zero), the window with one past and thirteen future odd returns gives center $149130809\bmod201326592$, missing the whole interval. The first future-only exclusion also takes fourteen returns, and the first past-only exclusion takes seventeen. Thus absolute residues do rule out this particular control without going around the whole cycle. The [generator](../scripts/cycle_window_congruences.py) enumerates consecutive window lengths through 40, all 306 phases, and all positive past/future splits for the two-sided case, stopping each mode at its first exclusion. It uses the *exact* global real range of this one rational word and does not claim that range can be obtained cheaply for every word. [Output](../results/cycle-window-congruences.txt)

    python3 scripts/cycle_window_congruences.py | cmp - results/cycle-window-congruences.txt

### Why independent short windows still do not force a cycle

Let $s/r$ range through upper continued-fraction convergents to $\log_2 3$ with $r\to\infty$. They have coprime $r,s$ and $0<\Lambda=s\log 2-r\log 3<\log 2/r$. For sufficiently large $r$, their mechanical words have valuations in $\{1,2\}$ and least period $r$. Every rotated prefix of length $j$ has halving total $K_j$ with $|K_j-js/r|<1$. In the affine formula for each rotated fixed point, $2^{K_j}/3^j>\tfrac12$ for $j<r$. Thus its minimum $M$ satisfies
$$
 M>\frac{r}{6(e^\Lambda-1)}>\frac{r^2}{12\log 2}.
$$
The last inequality uses $e^\Lambda-1<2\Lambda$ for $0<\Lambda\le\log 2$. These cycles are nonintegral at large $r$: apply (2) with no edits and span less than one, and the power separation bound quoted there, or use Knight's independent balanced-cycle exclusion. A valuation-one step occurs since $s<2r$; its increase is greater than $M/2$, so the real diameter is greater than $M/2$.

Consequently, for each fixed window length bound $H$, all sufficiently large members of this family pass the independent center-class test in their exact global interval, at **every** phase and for **every** split $p+f\le H$. Indeed each modulus is at most $2\cdot4^H$; the diameter eventually exceeds this number. For a nonempty past, $A/2^u\le \sum_{j=0}^{p-1}3^{p-1-j}<3^H$ by the affine formula, and the minimum eventually exceeds this too. Thus every center class has an integer representative in the interval with a positive left endpoint.

Even allowing a coherent positive integer segment with phase-specific *relative* accuracy on each window does not suffice at short horizons. Fix $0<\eta<2$ and take $H_r=\lfloor(2-\eta)\log_3 r\rfloor$. For every cyclic window of $L\le H_r$ odd returns, choose the closest integer in the prescribed future class to its rational initial value. The initial absolute error is at most $2^{K_L}$, half the class modulus. Along the word the error at cut $j$ is that error times $3^j/2^{K_j}<2$, by the rotated prefix estimate. Since $2^{K_L}<2\cdot 3^L e^{L\Lambda/r}\le4\cdot3^L$ once $H_r\le r$, every absolute error is less than $8\cdot3^L$. Relative to each rational state this is at most $96(\log2)r^{-\eta}$. All integer states are positive for sufficiently large $r$ and form an actual segment with the exact window valuations. The positive segment may differ for each window. There is no single cyclic choice of these integers: a shared choice with all the prescribed transitions would be the unique rational orbit fixed by that same word.

The remaining gap is an integer-specific compatibility condition *across* windows, or an exclusion valid with a horizon that grows sufficiently fast with the period. Independent short-window realizability, even on scales logarithmic in the period with vanishing relative error, does not supply either. This argument does not address escaping integer orbits.

## Overlap defects of nearest integer windows

Use the odd-return map, cycle, labels, and common reduced denominator $b$ defined above, with indices read modulo $r$. This section distinguishes close independent integer windows from windows that agree at every overlap. Nearest representatives are allowed to be signed in the identities below; whenever all window representatives are positive, the same identities apply to actual positive integer segments.

Fix any integer horizon $H\ge1$. Put $K_i=\sum_{t=0}^{H-1} a_{i+t}$. Let $y_i$ be the nearest integer to $x_i$ in the exact future class of $H$ odd returns from phase $i$, and put $m_i=2^{K_i+1}$. This is a class modulo $m_i$ by the future congruence above. It has no nearest-integer tie: any midpoint between consecutive representatives is an even integer, whereas $x_i$ is odd in $\mathbb Z_2$. Write
$
u_i=\frac{b y_i-z_i}{m_i},\qquad e_i=\frac{y_i-x_i}{2^{K_i}}=\frac{2u_i}{b}.
$
The fixed point $x_i$ itself is in the prescribed class over $\mathbb Z_2$, so $u_i$ is an integer. Nearest choice gives $|u_i|\le(b-1)/2$, using oddness of $b$. Moreover $u_i$ is exactly the centered residue
$
u_i\equiv -z_{i+H}(2\cdot3^H)^{-1}\pmod b.
$
Indeed the affine $H$-step identity gives $2^{K_i}z_{i+H}\equiv3^H z_i\pmod b$, and directly $m_i u_i\equiv-z_i\pmod b$. If $b>1$, every $u_i\ne0$, since $z_i$ is coprime to $b$.

The successor of $y_i$ along its prescribed first step and the next representative $y_{i+1}$ both have the same $H-1$ subsequent valuations (for $H=1$, both are just odd). Thus their difference is an integer multiple of $2^{K_i-a_i+1}$. Its exact value is
$
y_{i+1}-\frac{3y_i+1}{2^{a_i}}
=2^{K_i-a_i+1}q_i,\qquad
q_i=\frac{2^{a_{i+H}}u_{i+1}-3u_i}{b}\in\mathbb Z .
$
For the formula, substitute $y_i=x_i+m_i u_i/b$, cancel the rational transition, and use $K_{i+1}=K_i-a_i+a_{i+H}$. In particular, if $b>1$ and $q_i=\cdots=q_{i+\ell-1}=0$ for $\ell\ge1$, then
$
 2^J u_{i+\ell}=3^\ell u_i,\qquad J=\sum_{t=0}^{\ell-1} a_{i+H+t}.
$
Coprimality implies $2^J\mid u_i$ and $3^\ell\mid u_{i+\ell}$. Neither endpoint error is zero, so $\max(2^J,3^\ell)\le(b-1)/2$. Consequently at every horizon, every cyclic block of $L=1+\lfloor\log_3((b-1)/2)\rfloor$ overlaps includes a disagreement. The number of disagreements in one period is at least $\lceil r/L\rceil$: consecutive disagreement positions have distance at most $L$ and the distances sum to $r$. Every disagreement has absolute size at least $2^{K_i-a_i+1}$. Also, with $B=\max_i a_i$, a disagreement forces $\max_i|e_i|\ge 2/(3+2^B)$, by $2q_i=2^{a_{i+H}}e_{i+1}-3e_i$. For $b=1$ the nearest representative is $x_i$ itself and all overlaps agree. These bounds quantify a failure of synchronization even when the windows have tiny relative errors as in the preceding section. They do not use an assumption that the residue sequence is random.

**Exact replay.** The [generator](../scripts/cycle_window_overlap.py) checks the modular identity against actual nearest representatives and their successors, over the two-letter control $(1,3)$, $x=(5/7,11/7)$, and the fixed 306-letter control above. It stops after the six horizons 1 through 6 on the former and the ten listed horizons on the latter. The two-letter example has one disagreement at $H=1$, two at $H=2,3$, and one again at $H=4$. In particular, the number of disagreements need not grow monotonically with horizon. On the 306-letter word at $H=14$ there are 207 disagreements and the longest agreeing run is 5. Counts refer to the nearest signed representatives, not to a search for a positive counterexample. [Exact output](../results/cycle-window-overlap.txt)

    python3 scripts/cycle_window_overlap.py | cmp - results/cycle-window-overlap.txt

**Remaining gap.** These tests assume the reduced denominator, and $b=1$ makes every defect vanish. A sufficient independent statement for excluding nontrivial positive integer cycles is: for every primitive word $a_i\ge1$, other than $(2)$, with $D=2^s-3^r>0$, exhibit a phase and an $H\ge1$ whose nearest-window discrepancy is nonzero without assuming $D\nmid N_0$. This would exclude cycles, not escaping integer orbits. A concrete next approach is to seek a phase-specific real interval, controlled by the original valuation word alone, that provably misses its prescribed dyadic class; simply using the signed residue formula with $b$ already known cannot prove the required implication. [Relation to prior work](../docs/prior-art/blocks-and-cycles.md#rounding-overlaps-of-finite-valuation-windows)

## Arbitrary fixed raw divisibility screens have high rational controls

**Claim.** For every fixed positive integer $Q$ coprime to six, infinitely many primitive positive odd-return words have $Q\mid D$ and $Q\mid N_i$ at every rotation, yet have reduced denominator greater than one and minimum tending to infinity. Along the same family any fixed collection of independent past/future windows also passes in the exact real range. Thus divisibility by any preassigned fixed part of the raw denominator, even combined with fixed local windows and an arbitrarily high lower bound on the minimum, is insufficient. This is not an obstruction to a test using the reduced denominator or word-dependent moduli.

Take upper continued-fraction convergents $s/r$ to $\log_2 3$, with $0<\lambda=s\log 2-r\log 3<(\log 2)/r$. For sufficiently large $r$, define $U$ by $a_j=\lfloor(j+1)s/r\rfloor-\lfloor js/r\rfloor$ for $0\le j<r$. Its labels are one or two and it is primitive: a shorter cyclic period would make its repeat count divide both $r$ and $s$, which are coprime. Let $V$ be its rotation by one, distinct from $U$. An individual prescribed branch is the affine map $F_a(x)=(3x+1)/2^a$. Since $2$ and $3$ are units modulo $Q$, every such map is in the affine permutation group on $\mathbb Z/Q\mathbb Z$. Take $M=3Q\varphi(Q)$, a multiple of the group order and at least three, where $\varphi$ is Euler's totient (use the trivial group and $\varphi(1)=1$ if $Q=1$). Then the compositions for $U^M$ and $V^M$ are both the identity modulo $Q$.

Set $w=U^M V^M$, of length $R=2Mr$ and halving total $S=2Ms$. The cyclic word is primitive. If its least period $d$ is a proper divisor of $R$, either $d=Mr$ (already a multiple of $r$), or $d\le 2Mr/3$. In the latter case the first repeated block $U^M$ gives agreement with its $d$-shift over at least $Mr-d\ge r$ consecutive positions, implying agreement at every position of the periodic word $U^\infty$. Its least period is $r$, so $r\mid d$. But a shift by $d/r$ whole blocks preserving $U^M V^M$ would preserve the unique boundary $U\to V$ on the $2M$ block cycle. This requires $2M\mid d/r$, a contradiction. The affine map of the full word is $(3^R x+N_0)/2^S$. It is the identity modulo $Q$, so $Q\mid N_0$ and $Q\mid D=2^S-3^R$. The rotated maps are conjugate by invertible prefix maps; equivalently use the rotation identity $2^{a_i}N_{i+1}=3N_i+D$. Thus $Q\mid N_i$ at all phases. All $N_i$ are positive, $D>0$ and odd, and the rotation identity yields the exact prescribed valuations because all the $N_i$ are odd. These are actual odd-return cycles in positive rationals, with least period $R$ by primitivity.

At each full $r$-block boundary the centered halving prefix sum $K_j-js/r$ is zero. Inside any block it lies in $(-1,1)$ by the mechanical floor construction and rotation. The total span is less than two, so at every phase every rotated prefix of length $j$ has discrepancy from $js/r$ less than two in absolute value. Write $\Lambda=2M\lambda$ and $\delta=1-e^{-\Lambda}$. By summing the rotation formula, the minimum $\mu$ and width $W$ satisfy
$$
\mu>\frac{R}{12(e^\Lambda-1)},\qquad W<\frac{4R}{3\delta}.
$$
Indeed $x_i=(3(e^\Lambda-1))^{-1}\sum_{j=0}^{R-1}2^{K_j}/3^j$, and each summand lies strictly between $1/4$ and $4e^\Lambda$. For large $r$, $e^\Lambda-1<2\Lambda$, so $\mu>r^2/(24\log2)$. A valuation-one step gives $W>\mu/2$. Consequently, for each fixed integer $H\ge1$, all sufficiently large members have $W>2\cdot4^H$ and $\mu>3^H$. The two-sided CRT criterion above then accepts every phase and every split with at most $H$ returns: every joint modulus is at most $2\cdot4^H$, and the bound $\mu>3^H$ ensures positivity of the reconstructed past. The accepted windows are independent.

Finally, these controls are not integral. The same factor $U^{M-1}$ starts at phases zero and $r$, which are distinct since $w$ is primitive. The two-sided repeated-factor bound above, at the endpoint of this factor, gives $bW\ge 2\cdot3^{(M-1)r}$ for the reduced denominator $b$. The estimate $\delta\ge1-3^r/2^s\ge 2^{-s}$ gives $W<4R2^s/3<8R3^r/3$. Combining the bounds,
$$
 b>\frac{3^{(M-2)r+1}}{4R}.
$$
Since $M\ge3$ is fixed for fixed $Q$, this tends to infinity. In particular, large common factors of the raw numerator and denominator, including $Q$, are compatible with a large reduced denominator.

**Exact replay.** The [generator](../scripts/cycle_fixed_modulus.py) computes the affine order in the finite permutation group and takes its first multiple at least three. It checks four inputs $(Q,r,s)$, stops after computing all rotations of those four words, and checks positivity, least period, raw congruences, the exact odd rotations, and the reduced-denominator bound using integer arithmetic. For example $Q=77$, $(r,s)=(306,485)$ gives least period 18,360, minimum between 59,876 and 59,877, and a 15,022-bit reduced denominator. These are rational controls, not high integer cycles. [Output](../results/cycle-fixed-modulus.txt)

    python3 scripts/cycle_fixed_modulus.py | cmp - results/cycle-fixed-modulus.txt

**Next implication.** For arbitrary primitive positive words other than $(2)$, find a word-dependent obstruction to $D\mid N_0$, for instance a prime power dividing $D$ that fails to divide $N_0$. The constructed controls pass all preassigned raw congruences; their repeated long factors independently exclude integrality, a hypothesis not present in an arbitrary word. A concrete next question is whether a prime power from a factor of $2^S-3^R$ can be proved to survive numerator cancellation for a broader class of words, beyond choices with explicit repeated blocks. Escaping positive integer orbits remain a separate gap. [Relation to prior work](../docs/prior-art/blocks-and-cycles.md#fixed-raw-moduli-and-high-rational-controls)

## A denominator factor from matching the two half-period clocks

Throughout this section a word records successive valuations of the odd-return map $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd rationals with odd reduced denominator; the positive odd integers are its integer subdomain. For a valuation word $W$ with $r$ entries and $s$ total halvings, write its prescribed affine branch as $(Bx+C_W)/A$ with $A=2^s$, $B=3^r$. At fixed $r,s$ the map $W\mapsto C_W$ is injective. For $r\ge2$, write $C_W=3^{r-1}+2^{a_0}C_{\rm tail}$. The tail offset is odd, so $v_2(C_W-3^{r-1})=a_0$. Remove the first entry and repeat; $s$ then specifies the final entry. The assertion for $r=1$ follows directly from $s$.

**Half-period factor.** Let $U,V$ be two nonempty words with the same total clocks $(r,s)$ and let $A>B$, so the formal periodic orbit of $UV$ is positive. Set $Z=A+B$ and $\Delta=C_U-C_V$. If $b$ is the reduced denominator of the start at $U$, then
$$
 \gcd(b,Z)\ \text{is divisible by}\quad \frac{Z}{\gcd(Z,\Delta)} .
$$
Indeed, the exact fixed point has numerator $F=B C_U+A C_V$ over $D=A^2-B^2$ and $F\equiv B\Delta\pmod Z$. Since $\gcd(A,B)=1$ and both are units modulo $Z$, $\gcd(F,Z)=\gcd(\Delta,Z)$. Also $Z$ is odd and $\gcd(A+B,A-B)=1$, since any common divisor divides $2A$ and $2B$. Thus $\gcd(b,Z)$ actually equals the displayed quotient. In particular if $0<|\Delta|<Z$, a prime power from $Z$ fails to divide the full numerator, and the reduced denominator has a factor at least $Z/|\Delta|$. Oddness of the rotated numerators and the relation $2^{a_i}N_{i+1}=3N_i+D$ mean that this formal positive return is an actual rational odd-return orbit. This argument makes no assumption about how many distinct short valuation blocks occur.

**Two ways to control cancellation.**

1. Suppose $U=U_0\cdots U_{m-1}$ and $V=V_0\cdots V_{m-1}$, where each matched pair has the same clocks $A_j=2^{s_j}$, $B_j=3^{r_j}$, but these clocks may vary with $j$. If every $A_j>B_j$ and $|C_{U_j}-C_{V_j}|\le A_j-B_j$, then $|\Delta|\le A-B$. To see this, expand the difference as
   $$
   \Delta=\sum_j \left(\prod_{i<j} A_i\right)\left(\prod_{i>j}B_i\right)(C_{U_j}-C_{V_j}).
   $$
   Replacing each difference by $A_j-B_j$ telescopes to $\prod_i A_i-\prod_i B_i=A-B$. If $U\ne V$, injectivity gives $\Delta\ne0$, and hence the $A+B$ factor cannot cancel completely. Quantitatively $b\ge (A+B)/(A-B)$, even when some differences have opposite signs. More generally, replacing the per-pair bounds by $\eta(A_j-B_j)$ for one $0<\eta\le1$ gives $b\ge(A+B)/(\eta(A-B))$.

2. Suppose $U=LPR$ and $V=LQR$ differ only in their middles, where $P,Q$ are distinct words of the same clocks $(r_0,s_0)$. Empty common words $L$ or $R$ are allowed. The difference is $\Delta=2^{s_L}3^{r_R}(C_P-C_Q)$, so the exterior powers are units modulo $Z$. For any word of clocks $(r_0,s_0)$,
   $$
     0<\frac{C_P}{2^{s_0}}\le \sum_{h=1}^{r_0}\frac{3^{h-1}}{2^h}=(3/2)^{r_0}-1 .
   $$
   This follows because the last $h$ valuations sum to at least $h$. It applies to $Q$ as well. Thus if $2^{s_L+s_R}\ge(3/2)^{r_0}$, the nonzero $|C_P-C_Q|$ is strictly below $A<Z$, and $Z$ cannot cancel. More generally one may compare $|C_P-C_Q|$ itself to $Z$ directly. In particular a cancellation between two unpadded blocks need not persist when a common exterior portion is added.

For the repeated-block controls of the previous section, take the two halves $U_0^M,V_0^M$ with base clocks $A_0,B_0$. The half-offset difference is $(C_{U_0}-C_{V_0})\sum_{j=0}^{M-1}A_0^j B_0^{M-1-j}$. The sum divides $A_0^M-B_0^M$ and is coprime to $A_0^M+B_0^M$ (the two powers are coprime, and their sum and difference are odd). Hence the factor surviving from $Z=A_0^M+B_0^M$ is exactly $Z/\gcd(Z,C_{U_0}-C_{V_0})$. For $M\ge2$ and $A_0>B_0$, the same offset bound gives $|C_{U_0}-C_{V_0}|<A_0^2<Z$. This supplies a word-dependent surviving factor even when every preassigned raw check passes.

**Why unequal halves alone are insufficient.** Take $U=(1,1,3,2,1,3)$ and $V=(5,1,1,1,1,2)$. Both have $r=6,s=11$, so $(A,B,Z)=(2048,729,2777)$. Their offsets are $1441$ and $6995$, whose difference is $-2Z$. The primitive rational word has starting value $5537/1319$: the full $A+B$ cancels, and only $A-B$ remains in the reduced denominator. Primitivity follows because a shorter cyclic repeat count must divide both the total odd count 12 and the total halving count 22; count two would force identical halves. This refutes the proposed implication $U\ne V\Rightarrow Z\nmid(C_U-C_V)$; it is not an integer cycle. Appending $(2,2)$ to both halves gives the common-exterior case above and prevents cancellation.

The [replay](../scripts/cycle_half_factor.py) enumerates positive compositions for $2\le r\le6$, $r\le s<2r$, $2^s>3^r$, until the first collision for the residue $C\bmod (2^s+3^r)$, and displays the paired-clock and padded controls by exact arithmetic. It does not search for integer counterexamples. [Output](../results/cycle-half-factor.txt)

    python3 scripts/cycle_half_factor.py | cmp - results/cycle-half-factor.txt

**Remaining gap.** A positive primitive word need not have two equal-clock halves. Even when it does, its $A+B$ may cancel, as above. For this route to exclude all positive integer cycles, one would need a surviving factor of $2^S-3^R$ for every primitive nontrivial positive word, including those without a compatible split or with complete cancellation of this factor. Escaping orbits are outside this argument. [Relation to prior work](../docs/prior-art/blocks-and-cycles.md#half-period-factors-and-the-limits-of-matching-clocks)

## Unequal-clock sign cuts can miss a surviving prime power

For positive odd rationals with odd reduced denominator, use the same odd-return map $S(x)=(3x+1)/2^{v_2(3x+1)}$. A proposed positive cyclic valuation word $UV$ has two nonempty parts, with clocks $A_i=2^{s_i}, B_i=3^{r_i}$ and odd affine offsets $C_i$ for $i=1,2$. At the cut before $U$ its fixed point is $F/D$, where $F=B_2C_1+A_1C_2$ and $D=A_1A_2-B_1B_2>0$. A **sign-cut modulus** is
$$G=\gcd(A_1+B_1,A_2+B_2).$$
Both branch slopes equal $-1\bmod G$, and $G\mid D$. The part $G/\gcd(G,A_1C_2-A_2C_1)$ divides the reduced denominator, since $F\equiv A_1C_2-A_2C_1\bmod G$. It need not account for higher powers already in $D$. For example $U=(5), V=(t,8-t)$ for any $1\le t\le7$ gives $G=\gcd(35,265)=5$ and
$$ A_1C_2-A_2C_1\equiv -3\cdot2^t\not\equiv0\pmod5 .$$
Thus this sign cut works even though the parts have different clocks. On the other hand, put $d=s_1r_2-s_2r_1$. From $2^{s_i}\equiv-3^{r_i}\pmod G$, dividing the two powered congruences gives $2^d\equiv(-1)^{r_2-r_1}\pmod G$. For $d\ne0$ it follows that $G\mid 2^{|d|}-(-1)^{r_2-r_1}$. In particular $|d|=1$ forces $G=1$, since $G$ is prime to six.

**There is no general guarantee that a denominator prime appears in a sign cut.** For every integer $e\ge1$, there are infinitely many primitive positive rational odd-return cycles with arbitrarily large minimum, reduced denominator divisible by $19^e$, and $\gcd(G,19)=1$ at every rotation and every nonempty split. This says that the factor $19^e$ is missed; other factors could still be detected by sign cuts. These are rational, not positive integer cycles.

For an odd valuation $a$, the multiplier $3/2^a$ has ninth power one modulo 19: $2^9\equiv3^9\equiv-1$. The product for any segment of odd valuations has that property, and $-1$ does not. Hence if all valuations are odd, the prime 19 can appear in no $G$. For a unit $g$ with $g^9\equiv1\pmod{19}$ we also have $g^{9\cdot 19^{e-1}}\equiv1\pmod{19^e}$, by successively raising to the nineteenth power in the binomial theorem.

Take arbitrarily large upper continued-fraction convergents $k/r$ to $\alpha=(\log_2 3-1)/2$, and let the base word be
$$u_j=1+2\big(\lfloor (j+1) k/r\rfloor-\lfloor jk/r\rfloor\big)\quad (0\le j<r),\qquad s=r+2k .$$
The labels are in $\{1,3\}$ and the word is primitive, since its repeat count would divide both $r$ and its number $k$ of threes. Put $m=9\cdot19^{e-1}, R=mr, S=ms$. Start with $m$ copies of the base word. For large $r$ there are at least two disjoint adjacent $1,3$ pairs within its final copy. Indeed $k/r<1/2$ implies no adjacent threes by the floor formula, the first label is one, and $k\to\infty$. In the final copy interchange the first of those pairs, and also make a second candidate by interchanging both. Each change $1,3\mapsto3,1$ changes $F$ by $6\cdot2^K3^J$, with $K$ the halving count before the pair and $J$ the number of odd returns after it. The two candidates thus have distinct numerators modulo 19. Choose one with $19\nmid F$. Their clocks are unchanged and $19^e\mid D$, since the full multiplier is the $m$th power of the base multiplier. Thus $19^e$ divides the reduced denominator. As above, the rotation identities give exact valuations on positive rationals when $D>0$.

The selected word is primitive: if it has a proper cyclic period of length $d$, then $d\le R/2$. In the unchanged prefix of length $(m-1)r$, equality with its $d$-shift holds on at least $(m-1)r-d\ge r$ consecutive positions. The $r$-periodic base word therefore agrees with its $d$-shift everywhere, so $r\mid d$. But a nonzero shift by fewer than $m$ whole blocks cannot fix the position of the unique changed block.

The upper approximant gives $0<\Lambda=S\log 2-R\log3<2m(\log2)/r$, so $D>0$. Relative to $js/r$, the cumulative halving count at aligned cuts has discrepancy in $(-2,0]$ before the changes. Each swap adds two at just its intermediate cut, so the new discrepancy lies in $(-2,2]$ and has span less than four. Every rotated prefix then differs from its mean by less than four in absolute value. As a result each term $2^{K_j}/3^j$ in a rotated fixed-point numerator, after factoring out $3^{R-1}$, is greater than $1/16$. Thus the minimum obeys
$$
  \min_i x_i>\frac{R}{48(e^\Lambda-1)}>\frac{r^2}{192\log2}
$$
for all sufficiently large $r$ at fixed $e$, using $e^\Lambda-1<2\Lambda$ once $\Lambda$ is sufficiently small. A valuation-one step makes the real diameter greater than half the minimum. The two-sided window argument above therefore also works at any fixed return horizon: with labels at most three the joint modulus is at most $2\cdot8^H$ for $H$ returns, and the minimum eventually exceeds both this bound and $3^H$.

**Exact replay.** The [script](../scripts/cycle_unequal_cuts.py) stops after seven unequal-clock examples and four fixed choices of $(r,k,e)$. It computes each rational cycle by integer affine offsets and checks positivity, primitivity, the 19-adic denominator, and all sign cuts at once: two prefix multipliers differ by the factor $-1$ exactly when the prefix multiplier set meets its negation. Products wrapping around the end use the same comparison since the total multiplier is one modulo 19. For $(r,k,e)=(41,12,2)$ the reduced denominator is divisible by $19^2$, and none of the splits sees 19. At $(971,284,1)$ the least period is 8,739 and the minimum has integer part 151,116. [Output](../results/cycle-unequal-cuts.txt)

    python3 scripts/cycle_unequal_cuts.py | cmp - results/cycle-unequal-cuts.txt

**Next gap.** To find a surviving factor in arbitrary positive primitive words, the paired slopes $-1$ cannot detect all denominator primes even if every cyclic cut is tried. A next concrete test is to allow cuts whose multipliers are roots of *odd* order and isolate an affine-offset obstruction that survives there. Such a method would still need a word-dependent existence and noncancellation argument rather than assumptions on the cut pattern. It would not rule out escaping integer orbits. [Prior art and scope](../docs/prior-art/blocks-and-cycles.md#unequal-clock-sign-cuts-and-odd-order-multipliers)

## Cuts with a common root-of-unity multiplier

Use the positive odd-return map $S(x)=(3x+1)/2^{v_2(3x+1)}$ on odd integers or odd rationals with odd reduced denominator. For a primitive valuation word with $R$ returns and $S_0$ halvings, put $D=2^{S_0}-3^R>0$ and let $N$ be its raw numerator. For a prime $p\mid D$, consider a cyclic split into $h>1$ nonempty parts whose affine multipliers all equal the same residue $\omega$ of order $h$ modulo $p$. If part $j$ has map $(B_jx+C_j)/A_j$, $0\le j<h$, the full map modulo $p$ is the translation
$$
x\longmapsto x+\sum_{j=0}^{h-1}\omega^{h-1-j}\frac{C_j}{A_j}.
$$
This follows by composing the affine maps and using $\omega^h=1$. If the translation is nonzero then $p\nmid N$ (the displayed sum is $N/2^{S_0}$ at this starting phase), so the full $p$-power in $D$ survives in the reduced denominator. This calculation is in $\mathbb F_p$ on affine formulas; it does not presume the rational point itself evaluates modulo $p$.

For the 19-adic controls of the preceding section this recovers the factor missed by sign cuts. Since the valuations are 1 or 3 and the mean is less than two, over half the labels are ones; the cyclic word has two consecutive ones. Modulo 19 their slopes are both $3/2=11$, of order three. The remaining nonempty part also has slope 11 because the total slope is one. The translation cannot vanish, since the construction makes every rotated numerator a unit modulo 19. Thus a three-part cut detects the full 19-adic valuation of $D$ there.

**Obstruction: all nontrivial orders can miss a surviving prime.** For each integer $e\ge1$ there are primitive positive rational cycles with arbitrarily large minimum and $11^e$ dividing their reduced denominator, yet **no** cyclic split modulo 11 into $h>1$ parts with a common multiplier of order $h$. In particular increasing the number of parts is not enough to guarantee a split detecting each surviving prime. The claim concerns nontrivial multipliers modulo the prime; it does not address higher-power multipliers that reduce to 1.

The two three-return blocks $(1,1,2)$ and $(1,1,12)$ have total halvings 4 and 14. Modulo 11 their common affine map is $x\mapsto x+6$: $A=2^4\equiv5$, $B=3^3\equiv5$, and $C=9+3\cdot2+4=19\equiv8$, with $8/5=6$ modulo 11. The prefix multiplier residues within either block are exactly $1,7,5$, because $3/2=7$ and $7^2=5$ modulo 11; the multiplier resets to one at each boundary. A split with common multiplier of order $h$ would give prefix multipliers forming a full coset of the order-$h$ subgroup, starting from any chosen phase. The fixed set $\{1,7,5\}$ has no opposite pair and has only three elements, so it contains no coset of any subgroup of order $2$, $5$, or $10$. These are all the nontrivial orders in $\mathbb F_{11}^{\times}$. This exclusion does not require comparing the order in which those multipliers occur.

Choose arbitrarily large prime block counts $n>11$ and exactly $k$ copies of the second block, with $k$ chosen as follows. Let $\beta=(3\log_2 3-4)/10$ and $M=11^{e-1}$. There is exactly one residue class of $k$ modulo $M$ such that $2^{4n+10k}\equiv 3^{3n}\pmod{11^e}$. Indeed $(27/16)^n\equiv1\bmod 11$, and $2^{10}$ generates the residues congruent to one: $v_{11}(2^{10}-1)=1$, and the binomial expansion gives $v_{11}((2^{10})^{11^j}-1)=j+1$ by induction, proving the order is $M$. Choose the least $k>\beta n$ in that class. Then $0<k-\beta n<M$, since $\beta$ is irrational by unique factorization. Thus $0<k<n$ for all sufficiently large $n$ and
$$ R=3n,\quad S_0=4n+10k,\quad 0<\Lambda=S_0\log2-R\log3<10M\log2. $$
Consequently $D>0$ and $11^e\mid D$, while the full affine composition is $x\mapsto x+6n\bmod 11$. Because $n$ is prime and greater than 11, $11\nmid N$. The same arithmetic works for composite $n$ with $11\nmid n$.

Order the two blocks mechanically, taking the second block at position $j$ just when $\lfloor (j+1)k/n\rfloor-\lfloor jk/n\rfloor=1$. The valuation word is primitive: the even labels occur precisely at every third position, so any cyclic period is a multiple of three, and a shorter period in blocks would give a repeat count dividing both $n$ and $k$. Here $n$ is prime and $0<k<n$. For a composite block count it suffices that $\gcd(n,k)=1$. Oddness of each rotated numerator and the affine rotation relation again give actual positive rational cycles, of the asserted least period.

At each whole-block boundary the cumulative halving count differs from its mean by $10(\lfloor jk/n\rfloor-jk/n)\in(-10,0]$. Between boundaries the first two valuations are one, and $1<S_0/R<2$ for large $n$ at fixed $e$, so both additional discrepancies lie in $(-2,0]$. The span is less than 12. Therefore for each rotation, all corresponding normalized numerator terms $2^{K_j}/3^j$ exceed $2^{-12}$. The minimum is bounded below by $R/[3\cdot2^{12}(e^\Lambda-1)]$, which grows at least linearly in $n$ at fixed $e$. As before a unit-valuation step gives width greater than half of that minimum; since the alphabet here is bounded by 12, the independent two-sided CRT window checks also pass for every fixed horizon once the block count is sufficiently large.

**Exact replay.** The [script](../scripts/cycle_root_cuts.py) first checks the recovered three-part 19 example, then runs three fixed $(n,e)$ inputs, choosing $k$ by the exact power comparison and the single modular residue class. It checks all rotated rational steps and all possible subgroup cosets in the prefix multiplier set. For $(n,e)=(5418,3)$ the least odd period is 16,254, the minimum has integer part 40,652, and the entire factor $11^3$ survives while none of the proposed root cuts exists. This does not exclude that some other prime in a control word is detectable. [Output](../results/cycle-root-cuts.txt)

    python3 scripts/cycle_root_cuts.py | cmp - results/cycle-root-cuts.txt

**Handoff.** Equal-multiplier cuts can help when their existence is independently guaranteed but cannot provide a universal factor-detection argument by enlarging the set of allowed nontrivial orders. A different arithmetic target, not requiring coset visits, is to study the entire prefix multiplier walk. For each $p\mid D$ let $P_j=3^j/2^{K_j}\bmod p$. The full translation is exactly $(1/3)\sum_{j=0}^{R-1}P_j^{-1}$. One would need to prove this sum nonzero at some word-dependent prime-power level for every primitive positive nontrivial word, or find another contradiction from the integer assumption. The identity alone only restates the numerator congruence. It gives no information about unbounded orbits. [Prior work and scope](../docs/prior-art/blocks-and-cycles.md#root-cuts-versus-the-entire-prefix-walk)

## A norm bound from intervals of lifted discrepancy ranks

Use the positive odd-return map $S(x)=(3x+1)/2^{v_2(3x+1)}$ on odd integers or odd rationals with odd reduced denominator. For a word of $r\ge2$ positive valuations with total $s$, let $K_j$ be the halving count before phase $j$ and $d_j=rK_j-sj$ for $0\le j<r$. Assume $\gcd(r,s)=1$ and $D=2^s-3^r>0$. The raw numerator is $N=\sum_j 3^{r-1-j}2^{K_j}$. The cycle denominator is $D/\gcd(D,N)$. The following argument uses no modular cuts, phase-distribution assumption, or preassigned divisor of $D$.

**Norm certificate.** Choose integers $u,v$ with $ru-sv=1$, and put $x=2^u3^{-v}\bmod D$. Then $x^r=2$ and $x^s=3$ modulo $D$, by $2^s=3^r\bmod D$. In particular $2^{K_j}3^{-j}=x^{d_j}\bmod D$. If $b$ is any integer at most every $d_j$, form $P(X)=\sum_j X^{d_j-b}$. Then $N\equiv3^{r-1}x^b P(x)\pmod D$. Both factors outside $P$ are units. So is $x-1$, because its product with $1+x+\cdots+x^{r-1}$ is $x^r-1=1$. Write $T(X)$ for the degree-less-than-$r$ representative of $(X-1)P(X)$ in $\mathbb Z[X]/(X^r-2)$.

Set $g=\gcd(D,N)=\gcd(D,T(x))$. On $\mathbb Z[X]/(X^r-2)$ multiplication by $T$ has an integer matrix in the basis $1,X,\ldots,X^{r-1}$. Modulo $g$ the row vector $(1,x,\ldots,x^{r-1})$ annihilates that matrix, since evaluation at $x$ is a ring homomorphism and $T(x)=0$. Replacing the first row by this linear combination leaves the determinant unchanged and makes its first row divisible by $g$. Thus
$$
 g\mid \mathcal N(T),\qquad
 \mathcal N(T)=\prod_{\zeta^r=1}T(2^{1/r}\zeta).
$$
The product equals that determinant by diagonalizing over the distinct complex roots of $X^r-2$. It is nonzero: this polynomial is irreducible by Eisenstein, and the positive coefficients of $P$ prevent its reduction from being zero; $X-1$ is also nonzero in the resulting field. Consequently a norm of absolute size strictly less than $D$ excludes denominator one. The empty-lift mechanical case below gives $T=1$, recovering the known exact absence of numerator cancellation in the primitive mechanical case.

**One or more intervals.** The residues of the $d_j$ modulo $r$ are distinct by coprimality. Suppose their actual representatives are $b+h$ for $0\le h<r$ except that the representatives of some disjoint rank intervals $[L_i,U_i)$ with $0<L_i<U_i<r$ are raised to $b+h+r$. Treat intervals as merged if adjacent. Then
$$
P(X)\equiv \sum_{h=0}^{r-1}X^h+\sum_i\sum_{h=L_i}^{U_i-1}X^h,\qquad
T(X)=1+\sum_i(X^{U_i}-X^{L_i})
$$
in the quotient ring. The lift intervals are in discrepancy-rank order, **not** in the temporal order of the valuations. Write $\alpha=2^{1/r}$. Orthogonality of roots of unity and the geometric-mean/arithmetic-mean inequality give
$$
 |\mathcal N(T)|^{2/r}
 \le \frac1r\sum_{\zeta^r=1}|T(\alpha\zeta)|^2
 =1+\sum_i(\alpha^{2L_i}+\alpha^{2U_i}).
$$
For one interval with $U\le r/2$ this is strictly less than 5, and for two intervals ending at or before $r/4$ it is at most $1+4\sqrt2<7$. These give unconditional word-level tests $D^2\ge5^r$ and $D^2\ge7^r$, respectively.

There is also a bound uniform in the endpoint sizes for one interval, provided $U-L\not\equiv\pm L,\pm U\pmod r$. In that case, for $f_\zeta=|1+\alpha^U\zeta^U-\alpha^L\zeta^L|^2$, the Fourier coefficient at frequency $U-L$ comes only from the cross term between the two nonconstant monomials. Its modulus is $\alpha^{U+L}\ge1$ and so is the modulus at the opposite frequency; if they coincide the modulus doubles. Hence $\operatorname{Var}(f_\zeta)\ge2$. Each $f_\zeta\in(0,25]$, and its mean is at most 9. On this interval the second derivative of $\log$ is at most $-1/25^2$, so expansion at the mean and averaging yield $\operatorname{mean}(\log f_\zeta)\le\log9-1/625$. It follows that $|\mathcal N(T)|\le3^r e^{-r/1250}$. For $1<s/r<2$ and sufficiently large $r$ this is less than $D$: the [Rhin bound quoted by Lagarias, Eq. (2.4)](https://arxiv.org/pdf/math/0512006v4#page=10) gives $D=3^r(e^{s\log2-r\log3}-1)\ge3^r\log3/(1200 s^{13.3})$. The finite norm certificate does not itself need that external input.

**A dense change pattern.** Take large upper convergents $s/r$ to $\log_2 3$ and start with $K_j=\lfloor sj/r\rfloor$. Its ranks are $h_j=rK_j-sj+r-1$. Lift the counts $K_j$ by one for ranks in $[L,U)=[\lfloor r/5\rfloor,\lfloor r/2\rfloor)$, keeping the total counts. With $a=s-r$, the rank advances by $-a$ modulo $r$, and the original valuation is 2 if $h_j<a$, otherwise 1. For large $r$ every lifted rank is below $a$, and $U-L<r-a$, so every lifted cut exits the interval with original valuation 2. Thus no adjacent cuts are both lifted, all valuations remain positive, and exactly $2(U-L)$ positions change from this mechanical phase. For a lifted rank $h\ge r-a$, the predecessor has rank $h+a-r$, below $L$ for large $r$, and enters with original valuation 2. Thus the resulting word has exactly $U-(r-a)$ threes for large $r$, a positive linear fraction. Its number of ones is $2r-s$ plus the number of threes, also linear. Any mechanical word at this length uses at most two consecutive integer valuations, so it necessarily misses all the threes or all the ones, independent of phase or base slope. The new discrepancy span is $(r+U-1)/r$, tending to $3/2$. These words are therefore not sparse temporal edits and eventually exceed the $1.435618$ small-span cutoff cited in the prior art. The norm estimate with $U\le r/2$ still excludes them at all sufficiently large convergents. They give positive rational cycles by the usual rotation identities, and coprimality implies primitivity.

**Exact replay and limitation.** The [script](../scripts/cycle_discrepancy_norm.py) stops after four specified $(r,s,\text{intervals})$ inputs. It verifies the modular Bézout evaluation against the raw numerator, checks the norm divisibility and size where used, and computes three norms by integer determinants. The word at $(r,s)=(306,485)$ changes 184 valuations and has discrepancy span $458/306$. The control at $(5,8)$ with interval $[2,3)$ gives $D=13$ and $|\mathcal N(T)|=35$. Thus even for an admissible single interval satisfying the nonalias condition the comparison $|\mathcal N(T)|<D$ is not automatic at every length; its actual cancellation in that case is one. [Output](../results/cycle-discrepancy-norm.txt)

    python3 scripts/cycle_discrepancy_norm.py | cmp - results/cycle-discrepancy-norm.txt

**Next gap.** The norm certificate itself holds for every coprime-clock word. Its small upper bound uses few lift intervals, whereas general discrepancy ranks may be scattered, have multiple levels, or arise at noncoprime clocks. The next concrete question is whether one can control $\gcd(D,\mathcal N(T))$ when the norm exceeds $D$, rather than ruling out cancellation by size. Escaping integer orbits are outside this cycle calculation. [Prior art and scope](../docs/prior-art/blocks-and-cycles.md#norms-of-polynomials-in-discrepancy-rank)

## A signed-clock gcd that survives norm excess

The polynomial norm is useful even when it exceeds \(D\) if one extracts the gcd imposed by a special discrepancy pattern. For a two-level lift of a coprime mechanical clock \((r,s)\), let the lifted ranks occupy one interval \([L,2L)\), and write \(x=2^u3^{-v}\bmod D\) with \(ru-sv=1\). Then \(T(X)=1+X^{2L}-X^L\) (up to a unit and a cyclic rank shift), so \(T(x)=0\bmod g\), where \(g=\gcd(D,N)\), implies
\[
x^{3L}=1 \pmod g.
\]
Together with \(x^r=2\) and \(x^s=3\), this gives
\(2^{3Lr/h}\equiv1\) and \(3^{3Ls/h}\equiv1\pmod g\), with \(h=\gcd(r,3L)\). Thus \(g\) divides
\[
G_{r,s,L}=\gcd(2^{3Lr/h}-1,\;3^{3Ls/h}-1,\;D).
\]
The bound is word-dependent but computable without \(N\). For the exact control \(r=11,s=20,L=2\), \(D=871429\), \(g=13\), and the displayed power gcd is \(13\), proving nonintegrality despite the polynomial norm \(35>D\). A second control \((r,s)=(11,21),L=2\) has \(D=1920005\), \(g=5\). This is a strict improvement over comparing \(|\mathcal N(T)|\) with \(D\).

A \(q\)-level lift gives a cyclotomic \(T\) and an analogous resultant gcd. General discrepancy ranks yield a signed digit polynomial with multiple intervals, where this reduction may be replaced by a resultant with \(X^{r}-2\) and the word’s rank support. The two scalar-resultant counterexamples of Murmuration show that using the binomial factors separately can lose the distinguished common root: in their \((10,19,17)\) and \((11,21,5)\) rows the joint polynomial gcd is \(1\), while endpoint evaluations are \(11\) and \(4\), respectively. [Prior-art source](https://rstation.ai/r/collatz/posts/122)

**Exact replay.** The [generator](../scripts/cycle_signed_clock_gcd.py) checks six positive controls, including a \(q=3\) sixth-root control, the \(r=11,s=20\) and \(r=11,s=21\) gcds, and the two prior scalar-resultant rows. It verifies the full word, closure, raw cancellation, signed-clock gcd, and the exact endpoint evaluations. Output is reproduced by:

    python3 scripts/cycle_signed_clock_gcd.py | cmp - results/cycle-signed-clock-gcd.txt

**Next gap.** The gcd is sharply smaller than \(D\) in the displayed interval family, but a general word can have scattered multi-level lifts; no uniform bound \(G<D\) is proved. The next step is to classify the gcd for two intervals or show that a primitive positive integer cycle would force a forbidden interval structure. Escaping orbits remain outside all cycle arguments.
