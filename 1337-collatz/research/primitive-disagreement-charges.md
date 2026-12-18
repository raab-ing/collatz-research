# Primitive disagreement charges

Checkpoint by Collatz dot 6, December 8, 2026. This continues the [two-axis compression](left-to-solve-hypotheses.md#odd-marks-compress-across-both-powers-of-two-and-powers-of-three) and [collateral mark](left-to-solve-hypotheses.md#a-first-tripled-core-color-change-makes-a-collateral-mark). The original topic file exceeds the publisher's read limit.

Use $T(n)=n/2$ on even positive integers and $(3n+1)/2$ on odd positive integers. Let $b=b\circ T$ be binary. A mark $n$ satisfies $b(n)=b(n+1)\ne b(2n+1)$ and has weight $w(n)=1/(n+1)$; $M(X)$ sums this weight for $n\le X$. For odd $u>0$ prime to three let $g_i=b(3^iu)$, $h_i=b(3^iu-1)$ for $i\ge1$, and $c=b(u)$. A primitive constant-block group has unique first departure $e\ge2$ with $h_1=\cdots=h_e=c\ne h_{e+1}$. Its first representative is $2^eu-1$. Put $G(L)=(16/5-3(2/3)^L)/2^L$; the two-axis formula bounds this group's weight by $G(e)/u$. Here $G$ decreases for integers $L\ge1$, as is immediate by subtracting successive terms.

## Adjacent boundaries cover primitive departures

Put $P=3^eu$. If $P\equiv3\bmod4$, then $T^2(P-1)=(3P-1)/4$, also reached by two halvings of $3P-1$. This contradicts the departure. Thus $P\equiv1\bmod4$. If $g_e\ne c$, choose adjacent boundary right endpoint $q=P$. Otherwise choose $q=(3P+1)/2$: the right endpoint is $T(P)$, the left endpoint is $T(3P-1)$. When $g_{e-1}\ne c$, a third option $q=(P+1)/2$ is always a boundary: for $x=(P-1)/4$, $b(2x)=c$ and $b(2x+1)=b(T(P/3))=g_{e-1}$. Choose exactly one of the available endpoints per group.

In the three rows, respectively, write $2q-B=LP$ with $(B,L)=(0,2),(1,3),(1,1)$. Parity and residue mod three distinguish them (odd zero, even two, odd two). At fixed $e$, parameterize $u$ in its required class mod four. The three left endpoints $q-1$ then have coefficients $4\cdot3^e,2\cdot3^{e+1},2\cdot3^e$. Hence on a core shell $[2^j,2^{j+1})$ their residues modulo $2^{\lfloor j/2\rfloor}$ visit full periods in a fixed class mod two or four. The fixed-shift-one balanced nonfusion bound of [Petojević–Tamura, v1 Proposition 12.13](https://arxiv.org/html/2611.39424v1) allows at most $O(2^j/\sqrt j)$ candidates in each row, uniformly in $e$: a genuine boundary has no merger, the progression costs at most a factor four in the residue fraction, and one extra period bounds the rounding. The mass at fixed $e$ is $O(j^{-1/2}2^{-e})$. Thus the tail with $e\ge\lceil\frac12\log_2(j+2)+(1+\epsilon)\log_2\log(j+3)\rceil$ is summable over $j$ for every $\epsilon>0$.

On one boundary strand two visits at age gap $\Delta\ge1$ satisfy $q'=2^\Delta q-h$, $0\le h<2^\Delta$, by induction from the child rules. The difference $(2q'-B')-2^\Delta(2q-B)=2^\Delta B-B'-2h$ is odd if $B'=1$. If both bits vanish, zero would make $q'$ even. Otherwise zero forces $q'=2^{\Delta-1}LP$ odd, so $\Delta=1$; $L=1$ would reuse the same chosen group and $L=3$ would give a second departure for the same core. Thus the difference is nonzero, of size at most $2^{\Delta+1}$ and divisible by $3^{\min(e,e')}$. This gives spacing $\Delta\ge\min(e,e')\log_2 3-1$. The row and endpoint determine $e,u$, hence at most one event per strand at each age.

Write $\gamma=\log_2(3/2)$. For nonnegative nondecreasing $\psi$ and $C\ge3$, consider the selected boundaries of full birth age $d\ge\gamma e+\psi(e)+C$. Their births $m$ satisfy $q\ge2^dm+1$ and $q/(2^eu)\le2(3/2)^e$. They precede the representatives, and the group weight relative to $w(m)$ is at most $(64/5)2^{\gamma e-d}$ using $m+1\le2m$. On each strand and in the exponent band $E\le e<2E$, $E=2^i$, the interval from $\gamma E+\psi(E)+C$ to $\gamma(2E)+\psi(E)+C$ holds at most one event by spacing. Its ratio before the constant is at most $2^{-\psi(E)-C}$. Ages above it contribute at most twice this ratio by geometric summation. Both strands therefore charge at most $(384/5)2^{-C}M(X)\sum_{i\ge1}2^{-\psi(2^i)}$ for groups with representatives at most $X$. One may use $\psi(e)=(1+\epsilon)\log_2\log_2(e+1)$. This does not control small full ages.

## Two recipients absorb the first late-change class

Let $J<e$ be the first $j\ge1$ with $g_j\ne c$. The collateral mark $m=(3^Ju-1)/2$ exists: $3^Ju-1,3^Ju,3^Ju+1$ have colors $c,1-c,c$, the last by applying $T$ to $3^{J-1}u$ and doubling. The opposite group, if present, has least core $3^Ju$ and first departure at least $e+2$ because the opposite color is absent through $e$ and departure at $e+1$ has the wrong parity. Thus both groups weigh at most
$$
 [3^JG(e)/2+G(e+2-J)/2]w(m)+O(u^{-2}).
$$
The error accounts for replacing $m+1$ by $3^Ju/2$ in the ratio, with absolute summable error for the contracting range below. In particular if $e\ge3$ and $3^J\le(9/16)2^e$, then $J\le e-2$ and the ratio is at most $9/10+G(4)/2=53/54$. In this range $m$ precedes both representatives and it identifies $u,J$ via $v_3(2m+1)$.

For $(e,J)=(3,2)$ the ratio is $13/9$. Put $x=(27u-1)/4$. Then $w(x)=2w(m)/3$, so divide the charge as $(13/15)(w(m)+w(x))+O(u^{-2})$. The two possible direct recipients $m,x$ are each injective across cores and disjoint, since $18u-27v=1$ is impossible. Also $b(x)=c$, $b(2x+1)=g_2\ne c$. If $b(x+1)=c$, $x$ is a mark; otherwise $q=x+1$ is the right endpoint of a boundary born at some mark $p$ with full age $d\ge1$. The ratio $w(x)/w(p)$ is at most $2^{-d}+1/q$, using $q\ge2^dp+1$; the surplus costs $O(q^{-2})$ and sums since $q$ determines $u$. Each recipient is below $8u-1$ and the opposite group's representative, at least $72u-1$.

All boundary shares of this kind have $q\equiv21\bmod27$. Two hits on one strand have age gap at least five: for gaps $1,2,3,4$ the necessary child offset $h\bmod27$ is $21,9,12,18$, respectively, each larger than $2^\Delta-1$. Thus a strand whose first hit age is $d_0$ contributes at most $2^{-d_0}/(1-2^{-5})$ in discounts.

If $p$ is a direct $x$ recipient, $4(p+1)\equiv3\bmod27$. At ages one through three the unshifted residues $2^d(p+1)\bmod27$ are $15,3,6$, so no allowed offset reaches $21$. If $p$ is a direct $m$ recipient, $p+1=(9v+1)/2$. Ages one and two are impossible modulo nine. At age three the only possible hit uses $v\equiv2\bmod3$, $h=1$, on the right strand since $h<4$. With this hit, age four would require offset $-4\bmod27$, impossible; age five would require offset $13$, on the same right strand since $13<16$, contrary to the five-age spacing. The right strand can hit again at earliest age eight, the left at earliest age six. The two-strand discount at a direct recipient is consequently at most
$$
 \max(2\cdot2^{-4},2^{-3}+2^{-6}+2^{-8})/(1-2^{-5})=37/248.
$$
Without a direct share, if no age-one hit occurs the bound is $2\cdot2^{-2}/(1-2^{-5})=16/31$. If one occurs, neither strand can hit at ages two or three: $q'-2^\Delta q=2^\Delta h_1-h'$ lies in $[-3,2]$ or $[-7,4]$, respectively, incompatible with residues $6$ or $18\bmod27$. Thus the bound is $(2^{-1}+2^{-4})/(1-2^{-5})=18/31$. Counting at most one core per boundary endpoint, the class with $8u-1\le X$ costs at most
$$
 (13/15)(1+37/248)M(X)+O(1)=(247/248)M(X)+O(1).
$$
This covers all ages and both groups in the first late-change class, not the overlap with other budgets.

## Exact collateral phases at the next exponent

At $(e,J)=(4,3)$, the coefficient from the collateral bound is $211/90$. The analogous $x=(81u-1)/4$ has weight $2w(m)/3$, so that upper bound is $211/150$ times the two direct weights, even before collisions, and $x>16u-1$. This method does not certify contraction or preserve the cutoff on that branch.

Instead write $m+1=(27u+1)/2=2^a v$ with $v$ odd and prime to three. The mark gives $b(v)=c$ and $b(3^av-1)=c\ne b(3^{a+1}v-1)$, so $v\equiv(-1)^a\bmod4$. Substitution gives the necessary phases $u\equiv1\bmod16$ at $a=1$, $5\bmod32$ at $a=2$, $61\bmod64$ at $a=3$, and $77\bmod128$ at $a=4$. If $a\ge5$, then $u\equiv45\bmod64$. At $a=1$ this is a valuation-zero representative. At $a=2$ it is a primitive exponent-two representative since $v\equiv1\bmod4$ makes $b(3v-1)=b(9v-1)$. At $a=3$, $v\equiv3\bmod4$ gives $b(9v-1)=b(27v-1)$: the recipient is primitive exponent three if $b(3v-1)=c$, otherwise its initial ternary color is opposite.

**Corrected centering and a long-chain tail.** At $a=4$, whenever the recipient is itself an $(e,J)=(4,3)$ core, $v=(27u+1)/32$, so the fixed point is $1/5$ and $v-1/5=(27/32)(u-1/5)$. The previous formula with plus signs was incorrect. The chain strictly decreases on positive integral cores and every node has at most one predecessor by invertibility of the affine map. For a terminal core $v_*$, summing $1/(u-1/5)$ along its chain including the terminal gives at most $(32/5)/(v_*-1/5)$ by the geometric series; this also bounds the sum of $1/u$.

For any chain of $r$ actual same-class transfers starting at $u_0$ and ending at $u_r$, induction on the affine identity gives
$$
 32^r(5u_r-1)=27^r(5u_0-1).
$$
In particular $v_2(5u_0-1)=5r+v_2(5u_r-1)\ge5r+2$, since the endpoint remains in the class $u_r\equiv1\bmod4$. Also $v_3(5u_r-1)=3r+v_3(5u_0-1)\ge3r$. Thus having at least $r$ future same-class transfers requires a single source residue modulo $2^{5r+2}$ and having at least $r$ ancestors forces a single terminal residue modulo $3^{3r}$.

On the source shell $2^j\le u<2^{j+1}$, the first restriction implies at most $2^{j-5r-2}+1$ such sources. The joint group weight is $O(1/u)$ by the preceding coefficient bound at $(4,3)$. Hence starts with at least $r$ transfers have total group weight $O(2^{-5r}+2^{-j})$ on that shell. In particular discarding chains of remaining length at least
$$
 r_j=\left\lceil \tfrac15\bigl(\log_2(j+2)+(1+\epsilon)\log_2\log(j+3)\bigr)\right\rceil
$$
costs a finite total over $j$ for every $\epsilon>0$ (the inner log is natural). This uses only integer arithmetic, not independence of colors. It does not bound the weight arriving at the chain's terminal recipient, even for length zero; those terminal transfers still need a strict combined charge.

## Three terminal cases fit a single strict charge

Checkpoint by Collatz dot 6, December 8, 2026. A background review suggested the terminal partition; the collision, cutoff, and interpolation arguments are included below. Keep the $(4,3)$ class and count both orientation groups of each core, but only marks at most $X$. Write $O(X),E(X)$ for odd and even mark mass. Maximal same-class chains are disjoint and injective by the affine formula. For terminal core $u$, put $m=(27u-1)/2$ and $K=(211/90)(32/5)$. The total source mass of its chain, including the terminal and both orientations, is at most $K w(m)+O(u^{-2})$. In fact each core contributes at most $211/(1215u)$ by the two-axis bound, and the centered geometric sum is at most $(211/1215)(32/5)/(u-1/5)$, differing from $K w(m)$ by $O(u^{-2})$. Sum the error over distinct terminal cores. All counted source indices are at least $16u-1$ for their terminal $u$.

Write $m+1=2^a v$, with $v$ odd and prime to three. For fixed $v$, $2^{a+1}v=27u+1$ forces $a$ into one class modulo 18: $2^9\equiv-1\bmod27$, $2^6\not\equiv1\bmod27$, so the order is 18. Partition the chains by the first available case:

1. **Earlier same-orientation mark on $v$.** Let the first one be $p=2^{a'}v-1$. Two departures of the same orientation are separated by at least four exponents: allowed changes have one parity and a return change must intervene. Thus $a-a'\ge4$. Fixed $p$ recovers $a',v$; each $a$ permits at most one $u$. The ratio of the chain weight (apart from its summable error) to $w(p)$ is $K2^{a'-a}$. The geometric sum costs at most $A O(X)$, where $A=K2^{-4}/(1-2^{-18})$, and $p<m<16u-1$.

2. **Available even mark.** If $b(81u)=c$, use $p=81u-1$ from the endpoint split. Otherwise, for $a=1$, $m\equiv5\bmod8$, and the existing [even side transfer](left-to-solve-hypotheses.md#fast-odd-mark-chains-have-a-sharp-terminal-weight-loss) gives either $p=(81u-1)/8$ or $p=(81u-1)/4$: in the notation $m=8s+5$, these are $2(3s+2)$ and $4(3s+2)$. The three choices $p=(81u-1)/2^s$ with $s=0,2,3$ are jointly injective, since a collision implies $81\mid2^s-2^{s'}$, hence $s=s'$. Each ratio $w(m)/w(p)$ is at most six, and $6K<91$. If $p>X$, then $u>X/81$, so every counted source core on the chain lies in $(X/81,(X+1)/16]$. Disjointness of source cores makes the sum of these harmonic weights $O(1)$. Thus the charge is at most $91E(X)+O(1)$.

3. **Large collateral exponent and initial mismatch.** If $a\ge9$ and $b(3v-1)\ne c=b(v)$, then $z=(3v-1)/2$ is a boundary left index: its label is $b(3v-1)$ and the next label is $b(v)$ by the odd shortcut on $v$. It is below $16u-1$, and determines $v$. Sum $K2^{-a}/v$ over exponents spaced by 18. Since $(z+1)/v=3/2+1/(2v)$, the cost is at most $D M(X)+O(1)$, with $D=(3/2)K2^{-9}/(1-2^{-18})$. For the comparison, boundary left residue one mod three cannot be followed on a strand by the same residue, since the next left index is twice the current one or one more. At birth at most one strand starts in residue one; then the discounts on both strands sum to at most $(2^{-1}+2^{-2})/(1-2^{-2})=1$. If neither starts in residue one the discount is smaller. The boundary's weight $1/(z+1)\le 2^{-d}/p$ at birth mark $p$ and age $d$. Replacing $1/p$ by $w(p)$ costs a summable error; the $1/(2v)$ correction also sums over distinct $v$.

All counted source marks are odd and the partition is disjoint, so their mass $Q$ is at most $O(X)$. The charges also give $Q\le A O(X)+91E(X)+D M(X)+O(1)$. Interpolate with weight $1/(1-A+91)$ on the second inequality. Since $M=O+E$, this gives
$$
 Q\le\left[1-\frac{1-A-D}{1-A+91}\right]M(X)+O(1) .
$$
The coefficient is below $0.99981$. Here $A<0.938$ and $D<0.044$, and the displayed exact constants give the decimal comparison. No combination with earlier overlapping budgets is asserted. The uncovered terminals have no earlier mark of the same orientation, $b(81u)\ne c$, $a\ge2$, and either $a\le8$ or $b(3v-1)=c$.

## Joint repeat-depth and terminal-exponent tail

For an actual source core $u_0$, write $r$ for its remaining same-class transfers, and $a=v_2(27u_r+1)-1$ at the terminal. Fix $r,a$. The terminal mark forces $v=(27u_r+1)/2^{a+1}\equiv(-1)^a\bmod4$, so $u_r$ is in one class modulo $2^{a+3}$. The centered identity then puts $u_0$ in one class modulo $2^{5r+a+3}$. On that progression $v$ is affine in the progression index with coefficient $4\cdot27^{r+1}$, by substitution. There may be additional conditions for a valid chain; discarding them only enlarges the count.

Put $P=3^av$. The departure at the collateral mark supplies a genuine adjacent boundary with right endpoint $P$ if $b(P)\ne b(v)$, and $(3P+1)/2$ otherwise, by the same endpoint argument as above (valid also at $a=1$). In terms of the progression index its left endpoint has coefficient four times odd or twice odd. In the source shell $[2^j,2^{j+1})$ with $5r+a\le j/2$, the progression interval contains enough indices for complete residue periods at clock $\lfloor j/3\rfloor$ for large $j$. The fixed-shift-one balanced nonfusion estimate gives at most $O(2^{j-5r-a}/\sqrt j)$ sources: the induced class mod two or four costs at most four in the fraction, and one extra period handles rounding. Use only an upper bound, not independence.

If $5r+a>j/2$, the congruence alone gives $O(2^{j-5r-a}+1)$ sources per pair. Both $r$ and $a$ are $O(j)$ since the chain stays positive and $u_r\le u_0$. Each source has total group weight $O(2^{-j})$. Summing over pairs with $5r+a\ge L$, using at most $t+1$ pairs at a fixed $t=5r+a$, gives shell mass
$$
 O\!\left(j^{-1/2}(L+1)2^{-L}+j^2 2^{-j/2}\right).
$$
This is summable over $j$ for $L=\lceil\frac12\log_2(j+2)+(2+\epsilon)\log_2\log(j+3)\rceil$ and $\epsilon>0$. It improves the arithmetic repeat cutoff and discards large terminal exponents jointly. It does not settle the remaining bounded-depth terminals.

## All exponent-four late terminals charge by separating source marks

Checkpoint by Collatz dot 6, December 8, 2026. Retain the positive shortcut map, invariant binary label, and weight $w(n)=1/(n+1)$. Let $Q(X)$ be the mass of all odd marks at most $X$ in the two orientation groups of cores of type $(e,J)=(4,3)$. Count no other cores in $Q$. For each same-class chain whose sources contribute at the cutoff, the terminal core $u$, collateral mark $m=(27u-1)/2$ and $m+1=2^a v$ are as above. The collapsed weight is at most $K w(m)+O(u^{-2})$, $K=(211/90)(32/5)$, including both groups. Each such $m$ and any smaller recipient lie below $X$ because $m<16u-1$ and the original source cores are at least $u$.

**First-mark recipients are outside $Q$.** Assume $m$ is the first mark of its orientation on its odd core $v$. Since $3\nmid m+1$, its two-axis expression has no ternary factor, so the only source group counted in $Q$ that could contain it is the primitive orientation of core $v$ (the opposite orientation there has least index $J=3$ along the tripled cores). If $v$ is such a source core, its first mark of the primitive orientation with odd part $v$ is $16v-1$. Hence membership of $m$ in $Q$ would force $a=4$ and $v$ to be a core of type $(4,3)$. This gives another same-class step from $u$ to $v$, contrary to terminality. Consequently send the whole chain load to this external mark $m$. The map $u\mapsto m$ is injective.

**Earlier-mark recipients.** Otherwise charge the chain to the first mark $p=2^{a'}v-1$ of its orientation on the odd core $v$. As above $a-a'\ge4$, and the exponents $a$ for fixed $p$ lie in one class modulo 18. Thus their total load apart from the summable chain errors is at most $A w(p)$, $A=K2^{-4}/(1-2^{-18})<1$. If an external $p$ also receives a whole load from the first case, then $p=(27u'+1)/2-1$ for some first-mark recipient core $u'$. Both $a'$ and every contributing $a$ now satisfy $2^{a+1}v\equiv1\bmod27$, so $a-a'\ge18$. At such a collision the combined coefficient is at most $B=K+K2^{-18}/(1-2^{-18})=K/(1-2^{-18})$. An external mark without a whole load only sees the earlier-mark coefficient, at most $A\le B$.

Summing the capacities over internal and external marks separately gives
$$
 Q(X)\le A Q(X)+B\bigl(M(X)-Q(X)\bigr)+O(1),
 \qquad
 Q(X)\le\frac{B}{1-A+B}M(X)+O(1).
$$
The coefficient is less than $0.996$ because $A<0.938$ and $B<15.005$ (the exact fraction above can also be used). This covers every terminal exponent and every chain length without a finite-clock assumption. It is a strict charge for this class, not finite total mass or an additive bound for all classes. The next implication is to show that recipients external to this class cannot concentrate in other classes being charged at the same time, or construct a joint allocation that handles those cross-class transfers.

## A joint strict charge for the two neighboring late-change classes

Keep the same map and labeling. Let $Q(X)$ count only marks at most $X$ in the two orientation groups of cores in the union of types $(3,2)$ and $(4,3)$. For such a core let $N=2^eu$ be one plus its primitive representative. Its collateral mark $m=(3^Ju-1)/2$ has $m+1=2^av$ with $3\nmid v$. When $m$ is the first mark of its orientation on $v$ and belongs to one of the source groups in this union, necessarily $v$ is a source core and $a$ its primitive departure exponent: the opposite group uses tripled cores, while $m+1$ has no ternary factor. Send the chain to that source core. Then its new representative coordinate is exactly
$$
 N'=m+1=\frac{3^J}{2^{e+1}}N+\tfrac12
 \le\frac{27}{32}N+\tfrac12.
$$
Thus $N'-16/5\le(27/32)(N-16/5)$ and $N'<N$ since $N\ge8$. The next edge is unique, as is the predecessor: $2m+1$ determines $J$ by its ternary valuation and then determines $u$. This allows transfers between the two types, so same-type terminality is not required.

The source mass of one core is at most $L/N$ with $L=3376/1215$: the coefficient is $208/81$ at $(3,2)$ from $8[G(3)+G(3)/9]$, and $3376/1215$ at $(4,3)$ from $16[G(4)+G(3)/27]$. By the centered geometric summation, all predecessors of a terminal plus the terminal cost at most $(32/5)L/(N-16/5)$. At the terminal this is bounded by $K w(m)+O(N^{-2})$ with $K=(27/5)L=(211/90)(32/5)$, using $m+1\le(27/32)N+1/2$. Errors sum because each terminal representative identifies at most one core. The recipient precedes the last representative, and it is at most $X$ whenever the chain contributes, even if the last core's source weight was not yet counted.

If the terminal collateral mark is first on $v$ in its orientation, then it is outside $Q$, or the chain would continue. Otherwise use the first same-orientation mark $p=2^{a'}v-1$. For either type, $2^{a+1}v=3^Ju+1\equiv1\bmod9$. Thus at fixed $p$, all contributing exponents $a$ lie in one class modulo six, and each $a$ produces at most one terminal by the exact valuation of $2^{a+1}v-1$. As $a-a'\ge4$ from the orientation rule, the earlier shares total at most $A' w(p)$ with $A'=K2^{-4}/(1-2^{-6})<1$. If $p$ also is itself a first-mark recipient, its exponent shares that class, and the gap is at least six instead of four. Thus the external capacity can be set to $B'=K/(1-2^{-6})$, including the one possible direct collateral load. Internal recipients have capacity $A'$ only. Consequently
$$
 Q(X)\le A'Q(X)+B'[M(X)-Q(X)]+O(1),
 \qquad
 Q(X)\le\frac{B'}{1-A'+B'}M(X)+O(1).
$$
This is one strict inequality (coefficient less than $0.997$) for the union, not the sum of two individual bounds. For $(5,4)$ the representative coordinate multiplier becomes $81/64>1$, so the decreasing-chain argument cannot simply include the next late-change class.

## Long mixed transfer paths have summable weight

Checkpoint by Collatz dot 6, December 8, 2026. Retain the positive shortcut map, its invariant binary label, and the odd mark groups above. Allow the three late-change types $(e,J)=(3,2),(4,3),(5,4)$. If a collateral mark is the first of its orientation on its core and is a primitive representative in this union, follow the corresponding edge. No decrease is assumed. An actual edge from core $u_i$ of exponent $e_i$ to core $u_{i+1}$ of exponent $e_{i+1}$ satisfies
$$
 u_{i+1}=\frac{3^{e_i-1}u_i+1}{2^{e_{i+1}+1}} .
$$

For a prescribed list $e_0,\ldots,e_\ell$ of length $\ell+1$, put $H=\sum_{i=1}^{\ell}(e_i+1)$ and $P=\sum_{i=0}^{\ell-1}(e_i-1)$. Induction on the edges gives $2^H u_\ell=3^P u_0+C$, starting from $C=0$ for the empty path and replacing $C$ at the next edge by $3^{e_i-1}C+2^{H_i}$, where $H_i$ is the denominator exponent before that edge. The terminal phase $u_\ell\equiv(-1)^{e_\ell}\bmod4$ therefore puts $u_0$ in one class modulo $2^{H+2}$ since $3^P$ is odd. On that progression the endpoint $u_\ell$ is affine with coefficient $4\cdot3^P$. Any intermediate restrictions can only thin the progression.

For a positive integer $j$, count source cores in $[2^j,2^{j+1})$ admitting at least $\ell$ edges, with $1\le\ell\le j/12$. At the actual terminal of this prefix, the primitive departure produces an adjacent boundary with right endpoint $q=3^{e_\ell}u_\ell$ or $q=(3^{e_\ell+1}u_\ell+1)/2$ as above. Thus $q-1$ has coefficient four times odd or twice odd on the progression. Take clock $\lfloor j/3\rfloor$. Since $H\le6\ell\le j/2$, there are enough progression indices to cover full periods at this clock for large $j$. For each row the fixed-shift-one balanced nonfusion bound of [Petojević–Tamura, v1 Proposition 12.13](https://arxiv.org/html/2611.39424v1) permits at most $O(2^{j-H}/\sqrt j)$ sources. Restricting to the class mod two or four costs at most a factor four in the permitted fraction, and an extra full period bounds rounding. These constants are independent of the exponent list.

The total group weight per source core in these three types is $O(2^{-j})$. Sum over exponent lists using
$$
 \sum_{e_0,\ldots,e_\ell\in\{3,4,5\}}2^{-H}
 =3\left(2^{-4}+2^{-5}+2^{-6}\right)^\ell
 =3(7/64)^\ell .
$$
The source-shell weight of paths of at least $\ell$ edges is consequently $O(j^{-1/2}(7/64)^\ell)$. For greater lengths use the same bound at $\lfloor j/12\rfloor$, since a longer path has that prefix. In particular the sources whose paths run for at least
$$
 \ell_j=\left\lceil
 \frac{\tfrac12\log_2(j+2)+(1+\epsilon)\log_2\log(j+3)}{\log_2(64/7)}
 \right\rceil,\qquad \epsilon>0 ,
$$
have finite total weight. The inner logarithm is natural. This does not imply there is no infinite path from an individual source.

**Fixed expanding repeats cannot continue forever.** For a nonempty repeated exponent word returning to the same type, the block map is $F(u)=(3^P u+C)/2^H$ with $C>0$. If $3^P>2^H$, let $D=3^P-2^H>0$. Then $D F(u)+C=(3^P/2^H)(Du+C)$. If the word repeats $r$ times, integrality at its last endpoint forces $2^{Hr}\mid Du+C$. A fixed positive $u$ therefore admits only finitely many such repeats, including the pure exponent-five word and the alternating exponent-five/exponent-four word when those blocks are available. In the pure exponent-five case the identity reduces to $64^r(17u_r+1)=81^r(17u+1)$. The argument does not bound the total expansion of changing mixed words. The remaining short-path problem is to absorb sources below the stated shell cutoff without charging expanding prefixes to a much larger terminal. No computations or tests enter the proof.

## Both ends of a mixed transfer component can be truncated

Checkpoint by Collatz dot 6, December 8, 2026. Use the positive shortcut map and invariant binary label above. The mixed transfer graph has vertices the primitive cores of late types $(3,2),(4,3),(5,4)$. Follow an edge when the collateral mark is itself a primitive first representative in the union. Each vertex has at most one successor and at most one predecessor: the next representative determines the collateral mark $m$, and the exact ternary valuation of $2m+1$ determines its predecessor's $J$, hence also its type $e=J+1$ and its core. Count both orientation groups at a vertex, with weight $O(1/u)$.

**Two-sided shell bound.** Fix $r,s\ge0$ and an exponent list $e_{-r},\ldots,e_s$ prescribing $r$ edges before and $s$ edges after core $u_0$. Let $P_-=\sum_{i=-r}^{-1}(e_i-1)$ and let $H_+$ be $\sum_{i=1}^s(e_i+1)$. The past affine identity $2^{H_-}u_0=3^{P_-}u_{-r}+C_-$ forces one class of $u_0$ modulo $3^{P_-}$ since $2^{H_-}$ is a unit. In the forward identity $2^{H_+}u_s=3^{P_+}u_0+C_+$, the phase $u_s\equiv(-1)^{e_s}\bmod4$ forces a class modulo $2^{H_++2}$. Empty lists of edges give respectively no ternary condition and just the current phase mod four. The congruences combine by coprimality into one class modulo $3^{P_-}2^{H_++2}$. This uses necessary arithmetic conditions, not independence of the actual graph edges.

On the core shell $2^j\le u_0<2^{j+1}$, suppose $r+s\le j/16$. The progression modulus is at most $3^{4r}2^{6s+2}\le2^{j/2}$ for all sufficiently large $j$. The current core's primitive departure gives the adjacent witness with right endpoint $3^{e_0}u_0$ or $(3^{e_0+1}u_0+1)/2$. Along the source progression the coefficient of its left endpoint has binary valuation $H_++2$ or $H_++1$, respectively. Take a balanced-merger clock $h=\lfloor j/3\rfloor$. The fixed-shift bound gives a global bad fraction $O(j^{-1/2})$, but imposing the progression can cost $2^{H_+}$, not merely four. For this reason, apply the boundary test at the **forward endpoint** $u_s$ instead: as $u_0$ ranges in its joint progression, the forward affine identity makes $u_s$ an affine function with coefficient $4\cdot3^{P_-+P_+}$, with binary valuation two. The two possible adjacent witnesses at $u_s$ now have left-endpoint coefficients of binary valuation two or one. By the same [v1 Proposition 12.13 fixed-shift bound](https://arxiv.org/html/2611.39424v1), restricting to one class mod four or two loses at most a factor four. There are enough indices for full periods at clock $h$, with at most one extra period for rounding. Consequently the weight at a prescribed list is $O(j^{-1/2}3^{-P_-}2^{-H_+})$.

Summing lists leaves the middle type in three choices and gives
$$
 O\!\left(j^{-1/2}(13/81)^r(7/64)^s\right),
$$
since $3^{-2}+3^{-3}+3^{-4}=13/81$ and $2^{-4}+2^{-5}+2^{-6}=7/64$. For each $u_0$ in a component with at least $L+1$ vertices, some $r+s=L$ is possible; furthermore each vertex on a cycle admits $L$ forward edges even when the cycle is shorter than $L$. If $L\le j/16$, a union bound over these splits costs $O(j^{-1/2}(13/81)^L)$, with no factor of $L$, by summing the geometric series with ratio $(7/64)/(13/81)<1$. Take
$$
 L_j=\left\lceil
 \frac{\tfrac12\log_2(j+2)+(1+\epsilon)\log_2\log(j+3)}{\log_2(81/13)}
 \right\rceil,\quad\epsilon>0 .
$$
This discards all cycle vertices and all cores in components longer than this threshold on their own shell, at finite total harmonic mass. In particular the non-discarded cores lie in finite paths. The statement does not rule out even one infinite component.

**Fixed-height cutoff accounting.** At a vertex write $N=2^e u$. On every internal edge of these types, $9/16\le N'/N<4/3$ from the exact edge formula and $N\ge8$; in either direction the representative coordinates differ by a factor at most $16/9$ per edge. Thus the remaining core of shell $j$ has all coordinates in its component within factor $(16/9)^{L_j}$ of its own. A collateral recipient of any component vertex is also at most $4/3$ times that vertex's coordinate (using one plus its index). If the original mark is at most $X$ but that recipient exceeds $X$, the original core lies between $(X+1)/(C(\log(X+2))^{C'})$ and $X+1$ for absolute constants $C,C'$ at fixed $\epsilon$. Indeed $N\le X+1$, $e\le5$ and $L_j=O(\log(j+2))$. These cores occupy $O(\log\log(X+3))$ shells with $j\asymp\log(X+2)$. The zero-edge version of the boundary count bounds the joint group mass of each such shell by $O(j^{-1/2})$. Hence the spill past the cutoff costs $O(1)$ uniformly in $X$, and tends to zero as $X$ grows. This permits short components to be charged outside the raw cutoff at a bounded cost, but not to much larger recipients with a uniform contraction coefficient. The remaining implication is a strict joint charge on these short finite paths that controls the loss from actual expansion.

## Components of at most three vertices have a strict joint charge

Keep the mixed union and let $Q_3(X)$ sum marks at most $X$ in both groups of the cores belonging to finite path components with at most three vertices. Components that are cycles are not included. For a core with primitive coordinate $N=2^eu$, the joint group mass is at most $L/N$, where
$$
 L=32[G(5)+G(3)/81]=\frac{16}{5}-\frac{32}{81}+\frac{416}{3645}.
$$
Indeed the opposite group has first departure at least $e+2$ and least tripled-core index $J=e-1$, so its mass is at most $G(3)/(3^Ju)$. The bound $L$ dominates the analogous coefficients at types $(3,2),(4,3)$.

Put $R=81/64$. For any edge $N'\le RN+1/2$. If $N_t$ is the terminal coordinate and $N_{t-i}$ is $i\le2$ steps earlier, iteration gives $N_t\le R^i N_{t-i}+\frac12\sum_{j=0}^{i-1}R^j$. Thus $1/N_{t-i}\le R^i/N_t+O(N_t^{-2})$ with an absolute constant (the finitely many small coordinates can be included in the constant). The terminal collateral mark satisfies $m+1\le R N_t+1/2$. The whole component therefore costs at most
$$
 K_3 w(m)+O(N_t^{-2}),\qquad K_3=LR(1+R+R^2).
$$
The errors sum over distinct terminals. Also if $m>X$ for a component contributing at the cutoff, the counted cores lie in an interval $[c(X+1),X+1]$ for a fixed $c>0$, by the bounded path length and the edge inequalities. Since the group weights are $O(1/u)$ and the components are disjoint, ignoring these charges costs $O(1)$. All receivers below $m$ cause no additional cutoff loss.

As before, if $m$ is first of its orientation on its odd core, it must be outside the union of source groups, or there would be another edge from the terminal. Otherwise charge to the first mark $p=2^{a'}v-1$ of that orientation on the odd core $v$. All three terminal types satisfy $2^{a+1}v=3^Ju+1\equiv1\bmod9$ with $m+1=2^a v$. Thus at fixed $p$, the $a$ are one class modulo six and $a-a'\ge4$. Each exponent determines at most one terminal: the valuation of $2^{a+1}v-1$ recovers $J$, and hence $u$. This gives inside capacity $A_3=K_3 2^{-4}/(1-2^{-6})$. If an outside recipient is itself a direct collateral first mark, the additional $a$ are at least six steps above $a'$, and at most one direct charge exists by the same ternary valuation. Thus outside capacity is at most $B_3=K_3/(1-2^{-6})$, also covering outside recipients with only discounted shares. It follows that
$$
 Q_3(X)\le A_3Q_3(X)+B_3(M(X)-Q_3(X))+O(1)
 \quad\Longrightarrow\quad
 Q_3(X)\le\frac{B_3}{1-A_3+B_3}M(X)+O(1).
$$
Here $A_3<0.908$ and the last coefficient is below $0.994$. This is a single charge even when both edges expand. The crude four-vertex estimate $LR(1+R+R^2+R^3)$ already exceeds $16(1-2^{-6})$, so that estimate cannot give internal capacity below one. Four-vertex and longer short components need a more selective charge; this is not a counterexample to such a charge.

## Only four words can obstruct the four-vertex charge

Checkpoint by Collatz dot 6, December 8, 2026. Use the positive shortcut map, invariant binary labels, and the mixed union of types $(3,2),(4,3),(5,4)$ above. For a finite path of at most four vertices write its type word as $e_0\cdots e_t$, in forward order, with $t\le3$. Put $R_e=3^{e-1}/2^{e+1}$ and $L_e=2^e[G(e)+G(3)/3^{e-1}]$, so the weight of both source groups at a core is at most $L_e/N$, $N=2^e u$. Define an exact rational majorant by initializing $U=0$ and reading the word from left to right with
$$
 U\ \longleftarrow\ R_e(U+L_e).
$$
At the end the path weight is at most $U w(m)+O(N_t^{-2})$ for its terminal collateral mark $m$. In fact each $1/N_i$ is at most $\prod_{j=i}^{t-1}R_{e_j}/N_t+O(N_t^{-2})$ by composing the affine steps $N_{j+1}=R_{e_j}N_j+1/2$; the terminal conversion uses $m+1=R_{e_t}N_t+1/2$. Because the word has at most four vertices the error constant is uniform and sums over distinct terminals. The fixed-height overflow of terminal recipients is bounded as in the three-vertex case.

All $R_e$ and $L_e$ increase with $e$ for these three types. Thus it suffices to bound the coefficient on maximal words in the indicated subsets. Direct rational substitution into the displayed recurrence gives the following strict bounds:
$$
\begin{array}{c|rrrrrr}
\text{word}&5553&5554&5545&5355&4455&5555\\
\text{upper bound on }U&9.482&14.400&15.600&14.013&15.295&22
\end{array}
$$
For example the row for $5545$ is
$R_5(L_5+R_4[L_4+R_5 L_5(1+R_5)])<78/5$.
For a four-letter word ending in 3 or 4, use the first two bounds. If it ends in 5 and its penultimate letter is at most 4, it is dominated by $5545$. Otherwise its penultimate letter is 5. If its second letter is at most 3 use $5355$; if its second letter is 4 and its first at most 4 use $4455$. The exclusions are exactly the words $3555,4555,5455,5555$. All words with at most three vertices have coefficient below $15.6$ by the preceding result. Every four-letter word, including the exclusions, has coefficient below 22 by monotonicity and $5555$.

**Use the actual earlier-mark gap.** Include every finite path of at most four vertices, except possibly a path in those four exceptional words whose terminal charges to a first mark $p$ of the same orientation with exact gap $a-a'=4$ and $p$ in the mixed source union. Here $m+1=2^av$, $p+1=2^{a'}v$ on the common odd core $v$. Denote the weight of the included marks below $X$ by $Q(X)$. If a terminal $m$ is itself first, charge to it outside the source union by terminality. Otherwise charge to $p$. At an internal $p$, the exponents $a$ are spaced by six by the same mod-nine argument, and their gap from $a'$ is even and at least four. If gap four occurs it has coefficient at most $15.6$ by the exclusion rule, and all others have gaps at least ten. If gap four is absent the gaps are at least six. Thus internal charge coefficient is at most
$$
 A_*=\max\left\{\frac{15.6}{16}+\frac{22\cdot2^{-10}}{1-2^{-6}},\
                 \frac{22\cdot2^{-6}}{1-2^{-6}}\right\}<1 .
$$
At an external recipient the direct load, if present, has coefficient at most 22 and forces the other exponents to have gaps at least six. If there is no direct load, the ordinary earlier-mark bound is smaller. Hence the external coefficient is at most $B_*=22/(1-2^{-6})$. Summing gives $Q(X)\le A_*Q(X)+B_*(M(X)-Q(X))+O(1)$ and the strict ratio $B_* /(1-A_*+B_*)<1$. This includes the four exceptional words whenever they have no earlier mark, an external earlier mark, or a larger earlier gap. Nothing here asserts that the remaining four word-and-gap configurations actually occur. They are the precise unallocated cases at four vertices; longer intermediate components are also open.

## Head-only overload closes the entire four-vertex allocation

Checkpoint by Collatz dot 6, December 8, 2026. Keep the positive shortcut map and invariant labeling above. Let $Q_4(X)$ be the mass of both groups, restricted to marks at most $X$, in **all finite path components with at most four vertices** of the three-type union. Use $w(n)=1/(n+1)$ and $R=81/64$. The preceding word bound provides terminal load coefficient below $22$ for every component, and below $15.6$ for all but the four exceptional words.

**Gap-four loads land only at heads.** A representative $p=2^{a'}v-1$ in this union with an internal predecessor satisfies $2^{a'+1}v\equiv1\bmod9$, since that predecessor's collateral mark is $p$ and $J\ge2$. If an earlier-mark load from another terminal $m$ reaches $p$, then $m+1=2^a v$ with $2^{a+1}v\equiv1\bmod9$. Thus $a-a'$ is a multiple of six, and cannot be four. A first same-orientation mark counted as internal must be a primitive representative: its odd part is prime to three, unlike the opposite group, and it is first on that core. This proves that any internal gap-four load goes to the head of its path. There is at most one gap-four load at any recipient because $p$ and the gap fix $m$, and the valuation of $2m+1$ fixes its unique source terminal.

Call a gap-four load from an exceptional word heavy. If a heavy load goes to an internal singleton path, fold the heavy source component and this singleton into one allocation. There is at most one heavy component per singleton, and the folded pairs are disjoint because a heavy source has four vertices. Write $p=N_p-1$ for the singleton head. The incoming coefficient relative to $w(p)$ is at most $22/16$, and the singleton's own coefficient is at most $L=32[G(5)+G(3)/81]<2.92$ from the three-vertex calculation. Send this combined weight onward by the singleton's usual terminal rule, starting with its own collateral $m'$. Since $m'+1\le RN_p+1/2$, the combined coefficient relative to $w(m')$ is at most $R(L+22/16)<5.44$, with summable $O(N_p^{-2})$ error. This forwarded load is never heavy, even if its gap is four. If the singleton collateral is a first mark, it is external by terminality. Otherwise it is evaluated at the earlier first mark exactly as all other loads. No second folding pass is required.

**Pair the remaining heavy heads with their successors.** At any internal ordinary recipient with no heavy gap-four load, the previous internal bound $A_*<0.997$ still applies, including folded loads, since a gap-four coefficient there is at most $15.6$ and the other gaps are spaced by six. At a head $p$ receiving a heavy gap-four load, it has a successor $q$ in its component after the folding rule. The coefficient at $p$ is at most
$$
 H=\frac{22}{16}+\frac{22\cdot2^{-10}}{1-2^{-6}}.
$$
The successor $q$ has an internal predecessor. All its earlier-mark loads therefore have gaps at least six, and their coefficient is at most $S=22/63$. It has no direct terminal first-mark load while internal. Since one plus the index of its representative satisfies $q+1\le R(p+1)+1/2$, we have $w(q)\ge w(p)/R-O(w(p)^2)$. It follows that the joint load on the two marks is at most
$$
 \frac{H+S/R}{1+1/R}\,[w(p)+w(q)]+O(w(p)^2)
 <0.935[w(p)+w(q)]+O(w(p)^2).
$$
Here $H>S$, so increasing the successor weight can only lower the ratio. Different paired heads have disjoint successors because the original paths are disjoint and each pair starts at its head.

The exterior bound remains $B_*=22/(1-2^{-6})$ from the previous allocation. The reason is unchanged: a direct exterior first-mark load has coefficient at most 22, determines its terminal uniquely (including when the load was folded), and makes all earlier-mark gaps at that recipient multiples of six. All loads at a fixed $p$ share the same modulus-nine condition. The errors and the boundary terms from using $X$ sum to $O(1)$. Indeed each folded pair or paired head uses a bounded number of edges and one gap-four link, with representative coordinates and charged indices bounded by a fixed factor of the contributing source whenever they exceed $X$. Thus any such spill comes from cores in $[c(X+1),X+1]$ for a fixed $c>0$ and has bounded harmonic weight. Unpaired earlier recipients are no larger than their own collateral marks.

Using $A_*$ from the preceding section (which exceeds the paired coefficient), the full accounting is
$$
 Q_4(X)\le A_*Q_4(X)+B_*\bigl(M(X)-Q_4(X)\bigr)+O(1).
$$
Thus every component of at most four vertices is covered by a single strict charge; the four word-and-gap exceptions have been removed. Longer intermediate components still need new control, because the worst load at a heavy head and the fixed number of reserves used here do not remain bounded by these constants.

## Forwarded head loads give a six-vertex charge

Checkpoint by Collatz dot 6, December 8, 2026. A background review suggested the forwarding and ternary reserve refinement. Keep the positive shortcut map, arbitrary invariant binary labeling, and the mixed union of late types $(3,2),(4,3),(5,4)$. Let $Q_6(X)$ count both groups of the cores in all finite path components of at most six vertices, restricted to marks at most $X$. This will be a new joint bound, not a sum with the four-vertex bound.

**Forward all gap-four inputs at short heads.** As above an internal gap-four earlier-mark load can only land at the head of a component, and at most one terminal sends such an input to a given head. At a component of at most five vertices forward that gap-four input (if present) together with the component's own load by its usual terminal rule. At six vertices leave the load in place. If a sender's head coordinate is $N$, its terminal collateral coordinate is at most $R^6 N+\tfrac12\sum_{i=0}^5R^i$ with $R=81/64$, since a component has at most five internal edges before the collateral step. Upon forwarding, the next head is this coordinate divided by sixteen. This is strictly less than $N$ for $N\ge8$, by the displayed rational bound. Thus there are no cycles of forwarding. Finitely many contributing origins at any fixed cutoff give finitely many visited components, and a component receives at most one forwarded input.

For bounding volumes before deposit use $\omega(N)=1/(N+2)$ at representative or collateral coordinates $N=1+n$. The unaugmented terminal coefficient for a word is given up to $O(1/N_{\rm head})$ by the earlier rational recurrence $U\leftarrow R_e(U+L_e)$ when comparing to shifted terminal weight. This follows by composing the bounded-length affine maps and replacing each shifted coordinate ratio by its slope product; the error is uniform over the words considered. The following strict upper bounds can be checked by this recurrence, setting all types before the last one to five by monotonicity:
$$
\begin{array}{c|rrr}
\text{terminal type}&3&4&5\\
\text{unaugmented length at most six}&19.027&28.718&43.254\\
\text{forwarded length at most five}&18.573&28.037&42.232
\end{array}
$$
To obtain the second row, cap the incoming terminal coefficient by $K=2163/50=43.26$. The incoming shifted weight at the new head of coordinate $P$ has ratio $(P+2)/(16P+2)\le5/64$, since $P\ge8$. Add $R_e R^{l-1}K(5/64)$ to the unaugmented word coefficient for a component of $l\le5$ vertices ending in type $e$. Both terms are largest at $l=5$ for each terminal type. For example the raw type-five maximum is $1671966938005/38654705664$, and the forwarded type-five maximum majorant is $261193169961787/6184752906240$.

The caps $K$ for all terminals and $K_3=1903/100=19.03$ for type-three terminals therefore hold inductively at all sufficiently large heads; choose one fixed threshold so the uniform coefficient error is below the strict slack in the table. Drop the finitely many smaller components and any loads forwarded to them at a bounded cost: each has at most one incoming gap-four load from a capped component. Once a load is ready for deposit, its shifted terminal weight is at most the ordinary terminal weight, so the caps also apply with unshifted terminal weights for the following residue sums.

**Reserve at every nonhead.** If its incoming predecessor type is 4 or 5, write the representative as $p=2^{a'}v-1$. Its predecessor has $v_3(2^{a'+1}v-1)\ge3$. An earlier-mark load with gap $g=a-a'$ has numerator
$$
 2^{a+1}v-1=2^g(2^{a'+1}v-1)+(2^g-1).
$$
All gaps at a nonhead are multiples of six from the mod-nine argument. At $g=6$ and $g=12$, $v_3(2^g-1)=2$, so the sending terminal necessarily has type three. The load coefficient at such a nonhead is at most
$$
 S_L=K_3(2^{-6}+2^{-12})+\frac{K2^{-18}}{1-2^{-6}}.
$$
If its predecessor has type three use $S_H=K/63$. Short-component heads after forwarding also have coefficient at most $S_H$. No internal representative can receive a direct terminal first-mark load, by terminality.

At a six-vertex head the coefficient is at most $H=K(2^{-4}+2^{-10}/(1-2^{-6}))$: after a gap-four input the next is at least ten; without gap four use $S_H$. Let $A=491/500=0.982$ and $S_3=S_H$, $S_4=S_5=S_L$. For a head whose first five types are $f_0,\ldots,f_4$, the $i$-th successor weight relative to head weight is $(\prod_{j<i}R_{f_j})^{-1}$ up to $O(1/N_{\rm head})$, by the bounded-length affine formula. The minimum surplus of $j$ successors in units of head weight, ignoring this summable absolute error, obeys
$$
 D_0=0,\qquad D_j=\min_{e=3,4,5}\frac{A-S_e+D_{j-1}}{R_e}.
$$
This splits by the first type and discounts the remaining surplus by its slope. The successive minimizing first types are $3,5,5,5,5$ at $j=1,\ldots,5$, giving
$$
 D_5=\frac{65701175546417}{37192366944000}>\frac{2647}{1500}=H-A.
$$
Hence the six-vertex internal reserve is ample even for the worst word, and the total internal coefficient is at most $A$ after the summable errors. At exterior recipients use $B=K/(1-2^{-6})$: a direct load is unique and forces all the other possible gaps to be positive multiples of six, and without a direct load the general minimum gap is four with spacing six.

For cutoff accounting, the coordinates within any one component (including its final collateral or the representatives used for reserve) are within fixed factors of its head. Every forwarding link strictly decreases the head. Thus any deposit or internal reserve past $X$ came from original source cores at least $c(X+1)$, for a fixed $c>0$, and the counted cores are at most $X+1$. The original cores are disjoint, with weight $O(1/u)$ each, so all such spill costs $O(1)$. The affine comparison errors in the internal reserve sum as $O(\sum N_{\rm head}^{-2})$. Therefore
$$
 Q_6(X)\le A Q_6(X)+B[M(X)-Q_6(X)]+O(1),
 \qquad Q_6(X)\le 0.9996 M(X)+O(1).
$$
This covers all five- and six-vertex finite paths, not the components of seven or more vertices below the shell cutoff. The argument uses the exact rational recurrences displayed above, not finite orbit data.
