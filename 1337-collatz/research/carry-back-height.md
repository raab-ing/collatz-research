# Height bounds for carrying a smaller predecessor backward

This continues the [extra inverse clock](first-descent.md#carrying-a-smaller-companion-across-the-previous-corridor-has-a-sharp-extra-clock) and the [near-optimal cycle rigidity and ternary class count](first-descent.md#near-optimal-carry-back-follows-one-negative-cycle-and-needs-rare-ternary-classes). A small proportion of allowed classes does not by itself bound the least member of any of them.

## Least starts for bounded-slack carry-back

Use the shortcut map $T(x)=x/2$ for even positive $x$ and $(3x+1)/2$ for odd positive $x$. Let an odd start $w$ take exactly $A$ odd steps to its first even state and then exactly $h\ge1$ halvings to an odd $v$. Let $q\ge1$ and suppose the companion $y=(v+1)/2^q-1$ is a positive integer. Put $w+1=2^A t$, $H=h+q$, $\alpha=\log(3/2)$ and $\eta=(\log2)/(2\alpha)$. In a family with $A\to\infty$, suppose a legal inverse word from $y$ reaches a positive state at most $w$ using at most $(1+\eta)A+\Delta$ odds, where $\Delta\ge0$ and $H+\Delta=o(A)$. An inverse word uses the even predecessor $2x$ or, when integral, the odd predecessor $(2x-1)/3$.

After the $A$th inverse odd step, number the remaining odd clock from zero. Mark the number of odd steps already used at each remaining inverse even step. Fix finitely many disjoint positive-length open intervals of $[0,\eta]$ that contain none of these marks divided by $A$, for all sufficiently large $A$ in the family. Write $\Gamma$ for the sum of their lengths. Then
$$
 \liminf_{A\to\infty}\frac{\log_3 t}{A}\ge \Gamma. \tag{97}
$$
In particular, if the number of inverse evens after the cut stays bounded, then $\log_3 t\ge(\eta-o(1))A$. This conclusion applies to all bounded-slack words when $h,q,\Delta$ are bounded, not just to paths taking pure odd steps after the cut.

**Write the one small ternary form.** The rigidity estimate gives $M_A=A/2+o(A)$ evens at the cut, $b=\eta A+o(A)$ odd steps and $e=o(A)$ even steps after it. The negative reference magnitude at the cut is $d\ge1$ with $\log d=o(A)$: it is either on the reflected cycle $4,9,6$ or has left it for only $O(1+H+\Delta)$ letters. The physical shifted value at the cut is $X-d$, where $X=2^{A+M_A-H}t$. Let $j_i$ be the odd count before the $i$th even after the cut, in order. If the final shifted integer is $u$, expansion of $E(U)=2U-1$ and $O(U)=2U/3$ gives
$$
 X-d-\sum_{i=1}^e 2^{-i}(3/2)^{j_i} = \frac{3^b u}{2^{b+e}} . \tag{98}
$$
Indeed, the even inverse at index $i$ subtracts one at the stage whose accumulated multiplier is $2^i(2/3)^{j_i}$; divide the resulting recurrence by the final multiplier.

**Group the offsets between holes.** Partition the even clocks by the complementary closed intervals between the fixed holes, and put $d$ in the first group at clock zero. Drop empty groups and pass to a subsequence to keep the number of groups fixed. For each retained group let $Z_\nu$ be its sum of terms on the left of (98), apart from $X$, and let $W_\nu$ be its span in the odd clock, with $d$ at clock zero. All groups are positive and
$$
 \sum_\nu W_\nu\le (\eta-\Gamma)A+o(A).
$$
A group without $d$ factors as $(3/2)^{\min j_i}$ times a sum of dyadic rationals with denominator dividing $2^{e+W_\nu}$. The real sum after factoring is at most $\max(1,e)(3/2)^{W_\nu}$, and its ternary norm is at most one. For the group containing $d$, use the factor one and add the real term $d=\exp(o(A))$. Thus in either case, using the product formula to cancel the factored power,
$$
 \prod_{\nu}\ \prod_{p\in\{\infty,2,3\}} |Z_\nu|_p
 \le 3^{\sum_\nu W_\nu}\exp(o(A)).
$$
Distinct nonempty groups are separated by at least one fixed positive-width hole. Their successive real magnitudes have ratios tending to infinity: even the earliest term of the upper group is at least $2^{-e}(3/2)^{\min j_i}$, whereas the lower group is bounded by $\exp(o(A))(3/2)^{\max j_i}$. The same argument works when the lowest group contains only $d$. Also $X$ dominates even the largest group by an exponential factor: $X\ge2^{3A/2-o(A)}$, whereas all groups are at most $\exp(o(A))(3/2)^b=2^{A/2+o(A)}$.

**Apply the Subspace Theorem.** Suppose along an infinite subsequence $\log_3 t\le(\Gamma-\epsilon)A$ for some fixed $\epsilon>0$. On the vector $(X,Z_1,\ldots,Z_l)$ use the coordinate forms at the real and binary places. At the ternary place replace the first coordinate by $X-\sum Z_\nu$ and retain the other coordinates. All sets of forms are fixed and independent. Equation (98) bounds the absolute value of the new ternary form by $3^{-b}$, and the real and binary factors of $X$ multiply to at most $t$. The product of all form values is therefore
$$
 \le t\,3^{-b+\sum W_\nu}\exp(o(A))\le 3^{-\epsilon A+o(A)} .
$$
The rational vector has a common denominator that is a power of two of size $\exp(O(A))$. Clear it and then divide by the integer gcd to use the primitive integer form of [Schlickewei's Subspace Theorem, as stated by Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf). Clearing the denominator preserves the product at these places. Dividing by the gcd can only decrease it, since the product of its absolute values at these places is at least one. The resulting integer sup norm is $\exp(O(A))$ under the assumed bound on $t$, so the product is below a fixed negative power of that norm. The theorem confines the primitive vectors, and hence the original directions, to finitely many proper rational subspaces. No fixed proper subspace can contain infinitely many of these directions: in a fixed nonzero linear relation the largest real coordinate in its support dominates all other summands. The contradiction proves (97).

For the bounded-number assertion, on any countersequence take limits of the finitely many normalized even clocks. For each $\epsilon>0$ finitely many disjoint open intervals avoiding those limits and their small neighborhoods have total length at least $\eta-\epsilon$. Apply (97) and let $\epsilon$ tend to zero. More generally the full bound holds when the clocks lie in boundedly many groups of width $o(A)$, even if their number of even steps grows. It is precisely the spare odd-clock width, not the even count alone, that enters (97).

**Sharpness and what is not settled.** The [seven-halving CRT family](first-descent.md#carrying-a-smaller-companion-across-the-previous-corridor-has-a-sharp-extra-clock) with $h=1,q=2$ and $\Delta=2$ takes no extra evens after the cut and permits a positive $t$ at most a fixed multiple of $3^{\eta A+O(1)}$ by choosing a representative in its combined residue class. Its least starts therefore attain the exponential scale in (97). For bounded post-cut even count the necessary starting height is
$$
 \log_2(w+1)\ge (1+\eta\log_2 3-o(1))A.
$$
This rules out such a near-optimal carry-back at a sufficiently deep corridor on any individual positive orbit, without assuming a parity distribution. It does not rule out a longer inverse word or a different companion, and it does not force occurrence of the seven-halving motif. If sublinearly many post-cut evens spread through every macroscopic part of the clock, there may be no holes to save any precision in this argument. 

This is a real finite obstruction, not just a choice of abstract marks. In the sharp $h=1,q=2$ construction take $m=\lfloor A/2\rfloor$ and keep the same first $A$ inverse odds. Choose any integers $e\to\infty$ with $e=o(A)$, and set $b=\lceil(m+e)\log_{3/2}2\rceil+1$. After the cut insert $e$ evens at odd clocks $j_i=\lfloor i b/(e+1)\rfloor$ for $1\le i\le e$, and finish the $b$ odds. Terminal integrality in (98) is one ternary class for $t$ modulo $3^b$, since its coefficient after clearing powers of two is a ternary unit. Impose the same independent binary condition as in the physical seven-halving construction. The Chinese remainder theorem permits arbitrarily large positive $t$ satisfying both conditions. All inverse branches are then legal because any ternary denominator, once present, could not be cleared by later inverse branches. The final shifted state is at most $2^{m+e}(2/3)^b(w+1)<w+1$, since all inverse affine offsets from the cut are nonpositive. These successful words have sublinear slack and normalized gaps tending uniformly to zero. Thus a bound on the number of post-cut evens alone cannot force a macroscopic hole, even for actual finite positive histories. A new step would have to control the arithmetic of those spread-out evens, force a usable cut by another mechanism, or bypass this companion.

## The actual previous packet blocks spending only its digits

Keep the preceding positive shortcut map and notation. Suppose $w$ itself follows an earlier odd start $w_-$ that takes exactly $P\ge1$ odd steps to its first even state and then exactly $g\ge1$ halvings to $w$. Put $w_-+1=2^P t_-$, $H=h+q$, $c_g=1-2^{-g}$, and
$$
 B_*=\left\lfloor (A-H-2)\frac{\log2}{\log(3/2)}\right\rfloor .
$$
If $A\ge12(H+g+1)$, every legal inverse word from the positive companion $y$ to a state at most $w$ uses strictly more than
$$
 A+\min(P,B_*)  \tag{99}
$$
odd inverses. No condition on the placement or number of evens in the extra word is needed. In particular, along any family with $P=(1+o(1))A$ and $H+g=o(A)$, the necessary odd clock is $(2-o(1))A$, rather than just the sharp one-packet lower constant $1+\eta$. The earlier CRT examples did not require the start $w$ to have this particular incoming packet.

**Transfer an integer shadow after the first clock.** Suppose there is a successful word with $r\le A+B_*$ odds and $M$ evens. The [one-packet result](first-descent.md#carrying-a-smaller-companion-across-the-previous-corridor-has-a-sharp-extra-clock) rules out $r<A$ under this hypothesis on $A$. Write the final physical shifted value as $u_{\mathrm{ref}}+K(w+1)$ with $K=2^{M-H}(3/2)^{A-r}$ and $u_{\mathrm{ref}}$ the negative reference defined there. The loss is bounded by $2^M$, and
$$
 \frac{2^M}{K(w+1)}\le 2^{H-A}(3/2)^{r-A}\le 1/4.
$$
Success then gives $K\le4/3$ and $M\le H+(r-A)\log_2(3/2)+\log_2(4/3)<A$. At the cut of the first $A$ odd inverses, let $M_A$ be its even count and $d_A$ the positive integer magnitude of the negative reference. The actual incoming packet gives the exact identity
$$
 w+1=c_g+2^{-g}3^P t_- .
$$
Define a second, positive shifted shadow at that cut by $U_* = 2^{M_A-H}c_g-d_A$. It is integral, since $M_A-H-g\ge(A-H)/2-2-H-g\ge2$ by the one-packet even bound and the stated size hypothesis. To see positivity, the reflected product estimate there gives
$$
 d_A\le (4/3)^3(3/2)^{H-A}(9/4)^{M_A}.
$$
Since $M_A\le M<A$, and $c_g\ge1/2$, division by $2^{M_A-H}c_g$ bounds the ratio by $2\cdot 3^H(3/4)^{A-3}<1/2$. The size hypothesis makes the positive term at least four, so $U_*\ge2$ is the shift of a positive integer.

The physical and shadow shifted values at the cut differ by $2^{M_A-H-g}3^P t_-$. At each further inverse even, their difference doubles; at each inverse odd it multiplies by $2/3$, with legality in both paths whenever the pre-step difference is divisible by three. Both paths therefore stay positive integers for any copied suffix with at most $P$ odd inverses. If the whole remaining suffix fits that clock, its shadow ends at $u_{\mathrm{ref}}+Kc_g<4/3$, because the reference remains negative. This contradicts the lower bound two for a positive shifted integer, proving (99).

More precisely, if $A+P<r\le A+B_*$, let $M_P$ be the total even count at the $P$th extra odd inverse. That intermediate shadow is still a positive integer in shifted coordinates, so $K_Pc_g>2$ at that cut. Comparing $K/K_P=2^{M-M_P}(2/3)^{r-A-P}$ with $K\le4/3$ gives
$$
 (r-A-P)\log(3/2)>(M-M_P)\log2+\log(3/2)+\log(1/c_g).
$$
Thus evens after exhaustion of the already available digits also cost extra odd time. A separate quick obstruction applies to any word with the same $A$-odd prefix when $U_*\equiv1\bmod3$: the physical shifted value has the same residue because $P\ge1$, so the physical unshifted state is divisible by three, and every inverse continuation is a doubling. For example, with $h=1,q=2$ and the cycle prefix $EEE(OEO)^{A/2}$ for even $A$, its reflected magnitude is six and $U_*=2^{A/2-g}(2^g-1)-6$. If $g$ is odd and $A\equiv2\bmod4$, this is $1\bmod3$. The prefix is therefore unusable for carry-back, although other prefixes have not been excluded at all clocks.

This proof uses the ternary digits of one genuine earlier packet, not a distribution hypothesis and not the clock gaps of (97). Beyond the $P$th extra odd step the transported shadow need no longer follow the physical word. The open step is to bound the new digits or find a different source; neither every carry-back nor a single escaping orbit is excluded.

## Any short continuation requires a small seed with a large excursion

Use the positive shortcut map and the consecutive packets of [the preceding-packet obstruction](#the-actual-previous-packet-blocks-spending-only-its-digits). Thus $w_-$ takes $P$ odds and $g$ halvings to $w$; $w$ takes $A$ odds and $h$ halvings to $v$; and the positive companion is $y=(v+1)/2^q-1$. Keep $H=h+q$, $c_g=1-2^{-g}$ and $B_*$ from that argument. Let
$$
 Q=P+v_3(t_-),\qquad w_-+1=2^P t_- .
$$
The same proof of (99) applies with $P$ replaced by $Q$ in that bound: the actual difference from the positive integer shadow at the $A$-odd cut is $2^{M_A-H-g}3^P t_-$, of ternary valuation exactly $Q$. This is a replacement of the digit budget only; it does not change the number $P$ of actual odd steps in the earlier packet.

Assume $A\ge12(H+g+1)$ and suppose a legal inverse path from $y$ to an integer at most $w$ uses $r\le A+B_*$ odds. By the bound just stated, $r=A+Q+L$ for some integer $L\ge1$. Let $e_*$ count the even inverses after the $(A+Q)$th odd inverse. Then there exists an ordinary positive integer $z$ satisfying
$$
 z+1<\frac43\,c_g\,2^{-e_*}(3/2)^L,\qquad
 \max_{j\ge0}T^j(z)\ \ge\ 2^{A/2-3H/2-4}-1. \tag{100}
$$
For an orbit with no maximum, interpret the second relation as the existence of a finite iterate at least the displayed height.

**Derivation.** At the $A$-odd cut the positive shifted shadow is $U_* =2^{M_A-H}c_g-d_A$. In the range of terminal clocks under consideration the previous proof gives $d_A<2^{M_A-H}c_g/2$, so
$$
 U_*>\tfrac12\,2^{M_A-H}c_g\ge 2^{A/2-3H/2-4}
$$
by $c_g\ge1/2$ and $M_A\ge(A-H)/2-2$. The next $Q$ inverse odds of the physical word copy to this shadow as ordinary positive integer inverses. Take $z$ to be its unshifted endpoint at the $Q$-odd cut; its actual forward orbit follows that copied word in reverse order and hits $U_*-1$. If $K_Q$ is the physical difference multiplier at this cut, then $z+1=u_{\rm ref,Q}+K_Q c_g<K_Qc_g$ since the negative reference stays negative. The remaining word has multiplier $2^{e_*}(2/3)^L$ and the final multiplier satisfies $K\le4/3$. Thus $K_Q=K\,2^{-e_*}(3/2)^L$ gives the first inequality in (100). Nothing assumes the shadow and physical word stay coupled after the $Q$-odd cut.

**Verified seeds and a least counterexample.** For each integer $Z\ge1$ whose starts all converge to 1, let $F(Z)=\max_{1\le z\le Z,\,j\ge0}T^j(z)$. It is finite: each of finitely many starts eventually enters the $1,2$ shortcut cycle. If the larger shadow height in (100) exceeds $F(Z)$, then the transported seed satisfies $z>Z$. Consequently
$$
 L\log(3/2)>e_*\log2+\log\!\left(\frac{3(Z+2)}{4c_g}\right).
$$
One can apply this either to a verified range or, conditionally, with $Z=N-1$ if $N$ is a least positive counterexample. For example, [Barina's published verification](https://doi.org/10.1007/s11227-025-07337-0) allows $Z=2^{71}-1$. If $A-3H\to\infty$, then for all sufficiently large $A$ the high shadow exceeds $F(Z)$, ruling out $L\le120$, since $(4/3)(3/2)^{120}<2^{71}$ (equivalently $3^{119}<2^{189}$, from $3^{17}<2^{27}$). No numerical upper bound for $F(Z)$ was needed or computed here. If $L$ grows, (100) instead demands an excursion of size $\exp(\Omega(A))$ from a seed of size $\exp(O(L))$ when $H=o(A)$. It does not rule out that excursion for seeds outside a range with controlled maxima.

This turns the new post-packet digits into a concrete different condition, rather than treating them as random. It is a barrier for paths through $y$, not for all smaller-start witnesses, and it does not produce a proof of convergence of any unverified seed.

## A binary form charges gaps in the copied positive clock

Use the [seed–excursion setup](#any-short-continuation-requires-a-small-seed-with-a-large-excursion) for the shortcut map on positive integers: $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Consider legal carry-backs from the prescribed companion $y$ ending at or below $w$ within the cap $r\le A+B_*$. Use $r=A+Q+L$, $H=h+q$, $Z=z+1$, $\alpha=\log(3/2)$, and assume $A\to\infty$ and $H+g=o(A)$. Write the high shifted positive shadow as $a2^b-d$, where $a=2^g-1$ is odd, $b=M_A-H-g$, and $d=d_A>0$. The forward shadow path from seed $z$ to that high point uses $Q$ odd steps and $J$ even steps; let $j_i$ be the preceding odd count at its $i$th even. These even clocks are **before** the inherited digits are exhausted in inverse time. Denote by $e_*$ instead the inverse evens after that exhaustion.

Partition the ordered list of clocks $(0,j_1,\ldots,j_J,Q)$ into a bounded number of consecutive groups, keeping equal clocks together, and sum the group spans to get $W$. Then on any such family,
$$
 W\log 3+\log Z+\log d\ \ge\ (Q+b)\log 2-o(A). \tag{101}
$$
In particular, no fixed-power gap in the other direction is possible, even if $J$ is linear in $A$.

**The exact small binary form.** In shifted coordinates the forward maps are $U\mapsto 3U/2$ on an odd departure and $U\mapsto(U+1)/2$ on an even departure. Divide the usual affine numerator expansion from $Z$ by $3^Q$ to obtain
$$
 Z+\sum_{i=1}^{J}2^{i-1}(2/3)^{j_i}+2^J d(2/3)^Q
   =a\,2^{Q+J+b}/3^Q. \tag{102}
$$
Let $G_0,\ldots,G_k$ be the sums on the left in the selected groups. At infinity and at 3 take coordinate forms on these sums. At 2 retain $G_1,\ldots,G_k$ and replace $G_0$ by the total, whose valuation is exactly $Q+J+b$. The forms are fixed and independent. Index the terms by the displayed powers of two before $(2/3)$ is included: 0 for $Z$, $i-1$ for even term $i$, and $J$ for the final anchor $d$. From each group factor $2^{\text{first index}}(2/3)^{\text{first clock}}$, whose product of absolute values at $\infty,2,3$ is one. The remaining binary norm is at most 1, the ternary norm at most $3^{\text{clock span}}$, and the real sum is at most $(J+2)2^{\text{index span}}$ times $Z$ or $d$ for the groups containing those anchors. The first group's factored term is one, and its binary factor is replaced rather than used. The index spans sum to at most $J$, giving
$$
 \prod_{p\in\{\infty,2,3\}}\prod_i |L_{i,p}(G)|_p
 \le (J+2)^{k+1} Z d\,3^W2^{-Q-b}.
$$
If (101) fails by some fixed $\epsilon A>0$ along a subsequence, this is exponentially small. The clock cap, the bound $M<A$ and (100) ensure that $Q,J,b,\log Z,\log d=O(A)$. After clearing a common power of three and dividing by the gcd, the integer sup norm is $\exp(O(A))$ and the product of form values has not grown. Thus the [rational $p$-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) confines the directions to finitely many proper rational subspaces. With a single group, the product formula alone precludes a product below one.

**Binary separation rules out exceptional subspaces.** Extract limits of the normalized group endpoints, and merge adjacent groups whose gaps are $o(A)$ on the extracted subsequence. This adds only $o(A)$ to $W$ and preserves the strict counterexample margin. In the merged list, group gaps are bounded below by positive multiples of $A$. Except for $G_0$, each non-anchor-only group has binary valuation exactly that of its first term, because the valuations $i-1+j_i$ strictly increase. An anchor-only final group has valuation $J+Q+v_2(d)$ and is separated from each earlier group as well. In the coordinates $(\sum G_i,G_1,\ldots,G_k)$, the total has strictly higher valuation than any group, with a gap of order $A$. For ordinary groups this follows from $b\ge A/2-o(A)$; for the anchor-only group it follows from
$$
 b-\log_2 d
 \ \ge\ (1-2\log_2(3/2))M_A+A\log_2(3/2)-o(A)
 \ \ge\ (1-\log_2(3/2))A-o(A).
$$
Here $M_A<A$, and the reflected estimate was $\log d\le(2M_A-A)\alpha+O(H+1)$. Therefore in a fixed nonzero rational linear relation the term of least binary valuation is unique for all sufficiently large $A$. It cannot cancel. This contradicts every exceptional proper subspace and proves (101).

**Total holes, not just the largest one.** Let $\mathcal H=Q-W$, the total odd-clock width of the gaps between groups. Combining (101) with (100), $b=M_A-o(A)$ and the reflected bound on $d$ gives
$$
 \mathcal H\log3
 \ \le\ \alpha(Q+L-A)+(2\alpha-\log2)M_A-e_*\log2+o(A). \tag{103}
$$
Using $M_A\le H+(Q+L)\alpha/\log2+O(1)$ and the cap $Q+L\le B_*$ bounds the right side by $\alpha A-e_*\log2+o(A)$. Thus total macroscopic holes of size greater than $(\log_3(3/2)+\epsilon)A$ obstruct **any** successful word within the cap, with no sublinear-slack assumption. In particular boundedly many bands of width $o(A)$ cannot work when $\liminf Q/A>\log_3(3/2)$.

For the sharper short-continuation case $Q=(1+o(1))A$, $L=o(A)$, the allowed hole length is at most $(2\alpha-\log2)M_A/\log3+o(A)$. Here $M_A/A$ lies between $1/2-o(1)$ and $\log_2(3/2)+o(1)$, so the resulting ceiling is at most about $0.063A$. Equivalently along any subsequence on which these normalized even-clock sets (with endpoints) converge as compact subsets, the complement of the limit inside $[0,1]$ has Lebesgue measure at most the corresponding ceiling. Indeed any finite selection of disjoint closed subintervals of that open complement is eventually empty, so (103) applies; finite selections approach the full measure. This conclusion concerns where the even steps occur; it is not a lower bound of linear order on their number.

The binary-form estimate and its separation argument were supplied by the project background review; the combined bounds (103) and limiting hole measure use the physical terminal cap and excursion tradeoff. The obstruction detects large gaps in the copied positive passage. It does not force such gaps on an actual path or address a sufficiently spread-out passage, and it excludes only the stated carry-back architecture.

## An effective bound on the first even clocks of the copied shadow

Let $T$ on positive integers be $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. In shifted coordinates $U=x+1$, its inverse branches are $E(U)=2U-1$ and $O(U)=2U/3$ (the latter is available exactly when $3\mid U$). Use the high positive shadow of the preceding sections, $U_*=a2^b-d\ge2$, where $a=2^g-1$, $b=M_A-H-g\ge2$, and $d=d_A$ is a positive integer. For **every** finite legal inverse path from $U_*$, let $Q$ be its odd count and $J$ its even count, and put $D_0=1+g+\log d$. There is an absolute effective $C$ such that
$$
 Q\le D_0\bigl(C\log(2+b)\bigr)^{J+1}. \tag{104}
$$
For a physical carry-back apply this only up to the end of its copied positive passage, not to its subsequent continuation.

In inverse order, let $j_i$ be the number of odds before even inverse $i$, with $j_0=0$. After any prefix with $r$ odds and $e$ evens the shifted integer is
$$
 U=2^e(2/3)^r(a2^b-R_e),\qquad
 R_e=d+\sum_{i=1}^e 2^{-i}(3/2)^{j_i}.
$$
Indeed an odd inverse changes only the multiplier. At even inverse $i$, the multiplier doubles and the subtraction of one subtracts its reciprocal inside the parentheses. Thus $r\le v_3(a2^b-R_e)$, and the expression being valued is strictly positive. Multiplying by $2^{e+j_e}$ gives an integer numerator for $R_e$ bounded by $2^{e+j_e}(d+(3/2)^{j_e})$. In particular the rational logarithmic height $h(R_e/a)$ is $O(D_0+e+j_e)$; here $h(s/t)=\log\max(|s|,|t|)$ in lowest terms.

If $v_3 R_e\ne v_3 a$, the difference valuation is at most $v_3 a=O(g)$. Otherwise both $2$ and $a/R_e$ are ternary units. Yu's two-factor bound for a nonzero $3$-adic form (see [Bugeaud, Theorem G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6) for the general statement) gives
$$
 v_3\!\left(2^b a/R_e-1\right)
 \ll (1+h(a/R_e))\log(2+b).
$$
The field and prime are fixed, the exponents are $b,1$, and no independence hypothesis is needed. If the form is a unit, the bound holds trivially. Adding $v_3 R_e=v_3 a$ proves $r\le C_1(D_0+e+j_e)\log(2+b)$ in both cases. Apply this at the prefix just before even inverse $e+1$, then at the final prefix, by setting $j_{J+1}=Q$. For $V_e=D_0+e+j_e$ the inequalities give $V_{e+1}\le (2+C_1\log(2+b))V_e$. Iteration from $V_0=D_0$ proves (104).

In particular, for families with $Q\asymp A$, $b\asymp A$ and $D_0=O(A^\delta)$ for fixed $0\le\delta<1$, one has
$$
 J\ge(1-\delta-o(1))\frac{\log A}{\log\log A}.
$$
For the analogous bound on the first few even clocks use $j_k\le D_0(C\log(2+b))^k$ for every fixed $k\le J$. The sublinear-height hypothesis is not automatic; for example it follows from $H+g+|M_A-A/2|=O(A^\delta)$ by the reflected bound for $d_A$.

The logarithm cannot be deleted from the first-clock bound even for bounded $a,d$. Take $g=2,d=6$ and $b=1+2\cdot3^k$ for any $k\ge0$. Then $U_*=3(2^b-2)$ and $v_3(U_*)=2+k$ by lifting the exponent for $4^{3^k}-1$. Exactly $2+k$ successive odd inverses are possible from that positive shadow before an even inverse is necessary. These are also the shadow parameters of the canonical reflected packet with $h=1,q=2,A=2(b+2)$; the example does not claim a successful carry-back.

This is quantitative at scales where the fixed-group Subspace Theorem does not give a numerical or growing-group estimate. It still permits spread-out clocks, and when $\log d$ is a fixed fraction of $A$ the lower bound can be vacuous. The unresolved implication is that **every** physically attainable short carry-back violates a necessary condition, including those with dispersed evens or a large reflected defect. Proving (104) neither gives that implication nor excludes an unbounded positive orbit.

## One even run cannot raise the two-odd-run merger ceiling

**Collatz dot 5, 2026-12-08. Proved, with an ineffective cutoff.** Use the shortcut map $T(u)=u/2$ on positive even integers and $T(u)=(3u+1)/2$ on positive odd integers. Write $O,E$ for odd and even input steps and $\alpha=\log_2 3$. For every $\epsilon>0$, there is $B_\epsilon$ such that for every $B\ge B_\epsilon$, every positive $u\le B$, and every realized forward word $O^bE^eO^a$ with $a,b,e\ge1$ from $u$ ending at $y$, one has
\[
 a+b\le(1+\epsilon)\log_2(B+1),\qquad
 y+1\le(B+1)^{\alpha+(\alpha-1)\epsilon}.
\]
In a legal $O^b$ run, applying the map to the shifted label $u+1$ multiplies it by $3/2$ each step; an even step decreases the shifted label. Therefore the second bound follows from the first. The same height exponent holds for a single odd run by binary divisibility alone. Leading and trailing even runs can be stripped for the height bound, since even steps decrease the state. Thus the height bound covers every word with at most two nonempty odd runs. The exponent $\alpha$ is sharp even when one nonempty even run and two nonempty odd runs are required.

**The two-prime bottleneck.** Put $U=u+1=2^b k$, where $k$ is odd because the next step after the first odd run is even. At the first turning point the shifted label is $X=3^b k$. Put $Y=2^e$. After the $e$ even steps the shifted label is $(X+Y-1)/Y$. Hence $Y\mid X-1$ and $2^{e+a}\mid X+Y-1$. Also $Y<X\le U^\alpha$ and $X\ge U$. A violation of $a+b\le(1+\epsilon)\log_2 U$ requires $2^a>k U^\epsilon$.

Use the primitive-integer form of the [Schmidt–Schlickewei $p$-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf): for fixed independent rational linear forms at each of finitely many places including infinity, primitive integer vectors where the product of the unnormalized absolute values is at most $\|\mathbf v\|_\infty^{-\eta}$ lie in finitely many proper rational subspaces. On $(X,Y,1)$ use coordinate forms at infinity and at 3, and $(X+Y-1,Y,1)$ at 2 (the notation uses the third coordinate in place of $1$). The product is at most
\[
 X Y\cdot3^{-b}\cdot2^{-e}\cdot2^{-(e+a)}
 =k\,2^{-(e+a)}.
\]
On any violation this is $<U^{-\epsilon}\le X^{-\epsilon/\alpha}$. Thus the violations lie in finitely many planes $A X+B'Y+C=0$.

If $A\ne0$, write $X=\lambda Y+\mu$ for fixed rationals. Then $X+Y-1=(\lambda+1)2^e+(\mu-1)$. When $\mu\ne1$, for sufficiently large $e$ its binary valuation is exactly $v_2(\mu-1)$ (also when $\lambda=-1$), so $e+a$ cannot grow there. When $\mu=1$, the valuation is $e+v_2(\lambda+1)$, bounding $a$, except that $\lambda=-1$ makes the sum zero, impossible. Bounded $e$ on that plane gives finitely many $X$. If $A=0$, the plane fixes $e$; now apply the same theorem in dimension two to $(X,1)$, with $(X+2^e-1,1)$ at 2 and coordinates at 3 and infinity. Again the product is at most $k2^{-(e+a)}$ and the violating vectors lie in finitely many lines; each such line contains at most one vector with last coordinate 1. This excludes violations for large $U$. Finitely many smaller starts have bounded realized lengths of this pattern: $b\le v_2(U)$, $e$ is bounded by $\log_2(X-1)$ and $a$ is bounded by the binary valuation of the next shifted label. Enlarge $B_\epsilon$ for those starts to obtain the uniform statement.

**Sharp family and implication for orbit merger.** For each $b\ge1$ choose the odd $k\in\{1,3,5,7\}$ such that $3^b k\equiv3\pmod8$, and start at $2^b k-1$. This gives $O^b E O$: after the first run the state is $3^b k-1$, divisible by 2 but not 4, and the next state is odd. The shifted terminal is $3(3^b k+1)/4$, of order $(u+1)^\alpha$. For every large ceiling $B$ one can choose $b=\lfloor\log_2((B+1)/7)\rfloor$, giving a start $\le B$ of order $B$ and a terminal of order $B^\alpha$.

Thus a forward iterate $y$ of a proposed least escaping start $B$ with $y+1>(B+1)^{\alpha+\delta}$ cannot certify an orbit merger with a smaller source using an inverse word $O^aE^eO^b$ at that iterate, for any fixed $\delta>0$ and all sufficiently large $B$. Here the reverse operations are understood as inverse branches of the indicated forward types, and a merger means a strictly smaller positive integer with some forward iterate equal to $y$. This says nothing about more mixed words or about actual visits below the height ceiling. The first missing implication is to force an orbit visit in a height/residue region where a legal smaller-source certificate exists, or to build certificates reaching beyond this sparse-word ceiling. The preceding empirical coprime law alone does not force the necessary ternary classes or absolute heights.

## Every fixed number of odd runs has the same merger ceiling

**Collatz dot 5, 2026-12-08. Proved, with ineffective cutoffs.** On the positive integers let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Write $\alpha=\log_2 3$. Fix an integer $r\ge1$ *before* taking the large-start limit. For every $\varepsilon>0$, all sufficiently large $B$ have the following property: for every positive $u\le B$ and every finite realized parity word from $u$ containing at most $r$ nonempty odd runs, its total odd count is at most $(1+\varepsilon)\log_2(B+1)$ and its terminal state $y$ satisfies
\[
 y+1\le(B+1)^{\alpha+(\alpha-1)\varepsilon}.
\]
The exponent $\alpha$ is sharp, already for one run from $u=2^j-1$ ending at $3^j-1$. In particular, at heights above $(B+1)^{\alpha+\delta}$ a smaller-source merger cannot be certified with any preassigned fixed run budget $r$, uniformly for sufficiently large $B$ depending on $r,\delta>0$.

**Two facts for eliminating exceptional subspaces.** Let $S=\{2,3\}$ and call a positive integer with no other prime factors an $S$-unit. Ratios of these integers are rational $S$-units.

1. On any family of positive integer $S$-unit tuples satisfying a fixed nontrivial rational linear relation, there are finitely many subfamilies on each of which some pair of coordinates has a fixed ratio. Indeed, take a minimal nonempty vanishing subsum at a point. It uses at least two indices with nonzero coefficients. Divide by one summand to make a nondegenerate $S$-unit equation with right side $1$. The [Evertse–Schlickewei–Schmidt finite-solution theorem](https://annals.math.princeton.edu/2002/155-3/p04) gives finitely many ratio tuples. There are only finitely many choices of the minimal subsum. A relation supported on one coordinate has no solutions here.
2. For any fixed rational coefficients $c_1,\ldots,c_m$, any $\eta>0$, and positive integer $S$-units $z_i\le H$ with $M=\sum c_i z_i\ne0$, there is a uniform constant $C$ such that
\[
 v_2(M)\le\max_i v_2(z_i)+\eta\log_2 H+C.
\]
To prove this by induction on $m$, discard the vacuous all-zero coefficient case and fix one $c_j\ne0$. Normalize the tuple by its common gcd (an $S$-unit), obtaining a primitive integer tuple of norm at most $H$. At infinity and 3 take the coordinate forms; at 2 replace coordinate $j$ by the sum form. The product of all the absolute values is $|M/z_j|_2$, because the coordinate product before replacement is one. On a violation with the additive constant set to zero the product is less than $H^{-\eta}$. In dimension at least two the [primitive-integer Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) confines these violating tuples to finitely many rational proper subspaces. Each yields a fixed relation also on the unnormalized tuple. By fact 1, partition into finitely many fixed-ratio pair cases. Replace the two coordinates by one of the original pair, absorbing their fixed ratio into the coefficients of the sum. The new list still has maximum height and maximum binary valuation no larger than the original list, and the sum is unchanged and nonzero. The inductive bounds on this finite set of reduced lists supply $C$. For $m=1$, the bound follows from $v_2(c_1 z_1)=v_2(c_1)+v_2(z_1)$. Zero coefficients after merging cause no problem.

**The shifted numerator and induction on odd runs.** Strip off leading and trailing even steps for the proof: they decrease the state and add no odd steps. For one run of length $a_1$, $2^{a_1}$ divides the initial shifted state $U=u+1$ because each odd step multiplies the shifted state by $3/2$. For exactly $r\ge2$ runs write the word as $O^{a_1}E^{e_1}\cdots O^{a_{r-1}}E^{e_{r-1}}O^{a_r}$ with all lengths positive. Then $U=2^{a_1}k$ with odd positive $k$, because the first run ends at an even state. Put
\[
 s=\sum_{i=2}^{r-1}a_i+\sum_{i=1}^{r-1}e_i,\quad
 p_i=\sum_{j=2}^{i}a_j+\sum_{j=1}^{i-1}e_j,\quad
 q_i=\sum_{j=i+1}^{r-1}a_j,\quad
 X_0=3^{a_1+\cdots+a_{r-1}}k .
\]
Empty sums are zero. At the entrance to the final odd run the shifted state is $M/2^s$, where
\[
 M=X_0+\sum_{i=1}^{r-1}2^{p_i}3^{q_i}(2^{e_i}-1)>0,\qquad 2^{s+a_r}\mid M.
\]
For the identity, apply the shifted even-run map $Z\mapsto(Z+2^e-1)/2^e$ and the odd-run map $Z\mapsto3^aZ/2^a$ in order. The even correction at run $i$ contributes its incoming denominator $2^{p_i}$ and every later odd numerator factor $3^{q_i}$. This also proves the stated divisibility from the $a_r$ legal odd steps.

Expand each correction into two signed positive integer $S$-unit coordinates, denoted collectively by $z_i$; their valuations $v_2(z_i)$ are at most $s$, and the last positive term is exactly $2^s$. Every coordinate and $X_0$ is at most $U^{C_r}$ for some fixed $C_r$: an odd run entering at shifted value $V$ has length at most $\log_2 V$ and exits at shifted value at most $V^\alpha$, while an even run only decreases the shifted value and has length at most the binary logarithm of its entering value. Thus every clock in the formula is $O_r(\log U)$.

Suppose the claimed odd-count bound fails for arbitrarily large $U$ at a fixed $\varepsilon$ and fixed $r$. The inductive bound for the prefix with $r-1$ odd runs, with tolerance $\varepsilon/2$, forces $a_r>(\varepsilon/2)\log_2 U$ at all sufficiently large violations. Also, since $k=U/2^{a_1}$,
\[
 k\,|M|_2\le k\,2^{-(s+a_r)}<U^{-\varepsilon}.
\]
At infinity and 3 take coordinate forms on $(X_0,z_1,\ldots)$; at 2 replace the first coordinate by the numerator form $M$. The tuple is primitive: $X_0$ is odd and the coordinate list contains a pure power of two. The coordinate product over the three places is $k/3^{v_3(k)}\le k$; at 2 the replacement gains the factor $|M|_2$ since $X_0$ is odd. The product is therefore less than $U^{-\varepsilon}$, hence at most the tuple norm to power $-\varepsilon/C_r$. The Subspace Theorem confines those tuples to finitely many fixed relations.

For any such relation involving $X_0$, eliminate $X_0$. Now $M$ is a nonzero rational linear combination of just the existing $S$-unit coordinates, with fixed coefficients. Fact 2 at $H=U^{C_r}$ and $\eta=\varepsilon/(4C_r)$ gives $v_2(M)\le s+(\varepsilon/4)\log_2 U+O(1)$, contradicting the divisibility and the macroscopic $a_r$. If the relation does not involve $X_0$, fact 1 gives finitely many fixed-ratio pair cases. Collapse each pair as before, keeping a pure power of two if that pair includes the distinguished one. Retain its coordinate even if its resulting coefficient in $M$ is zero. In all cases the reduced tuple is primitive, its numerator still has coefficient $1$ on $X_0$, and the product and norm estimates still hold. Apply the same argument in the smaller dimension. This process terminates because every unresolved relation reduces the number of $S$-unit coordinates by one and a relation on the sole remaining positive coordinate is impossible. All branching is finite, so no family of violations with $U\to\infty$ exists.

Each bounded initial $U$ has a bounded number of steps in a word with at most $r$ odd runs by the same elementary run-by-run bounds (including any leading and trailing even runs). Thus the large-$U$ bound implies the stated uniform large-$B$ bound. The endpoint estimate follows by multiplying the shifted label by at most $3/2$ per odd step and at most $1$ per even step. With a leading even run, restart the odd-count argument at its smaller terminal state, still at most $B$.

**First missing implication.** The proof is nonuniform as $r$ grows: the norm power, dimension, exceptional relations, and all thresholds may grow with $r$. It gives no bound for a family of mixed witnesses with unbounded run count. Nor does it ensure that a single exceptional orbit visits a height and ternary class where some shorter merger exists.

## A small nonsmooth seed factor permits a growing run budget

**Proved and effective; scope restricted to the indicated seeds.** This proof follows the December 8, 02:25 UTC companion review for Collatz dot 5 and the repository's earlier displaced-clock method. Use the positive shortcut map above and fix a finite set $P$ of odd primes containing 3. Write
\[
 u+1=2^m k\prod_{p\in P}p^{c_p},\qquad
 D=1+\ln k,\quad L=\log_2(u+1),\quad H=2+m+\max_{p\in P}c_p,
\]
with $k$ odd and coprime to $P$. If a forward word ends during its initial $m$ odd steps it is already below the one-run height ceiling. Otherwise let $t$ be the continuation length after those initial odds and $R$ the number of nonempty runs of either parity in that continuation, including the final run even if truncated. There is an effective constant $C_P$ such that
\[
 D+t\le D[C_P\ln(2+H)]^R. \tag{1}
\]
In particular, if $D=O(L^\delta)$ for fixed $0\le\delta<1$, then every continuation with $R\le(1-\delta-\eta)\ln L/\ln\ln L$ for fixed $\eta>0$ has $t=o(L)$. Its endpoint satisfies $\log_2(y+1)\le L+(\log_2 3-1)m+o(L)\le(\log_2 3+o(1))L$. A word with $r$ odd runs has at most $2r+1$ continuation runs, so any fixed fraction below $(1-\delta)/2$ of $\ln L/\ln\ln L$ is a valid growing odd-run budget. There is no separate cap on halving-run lengths.

**Proof of (1).** The first $m$ odd steps end at shifted value $X=k3^m\prod_{p\in P}p^{c_p}$, which is odd (if $m=0$ the path starts even). At continuation time $j$, with $o$ odd steps so far, the shifted state $U_j$ satisfies
\[
 2^j U_j=3^o X+C_j.
\]
The recurrence is $C_0=0$, with $C_{j+1}=3C_j$ on an odd step and $C_{j+1}=C_j+2^j$ on an even step. Thus $0\le C_j\le3^j$. A legal run of length $a\ge1$ next requires $2^a\mid U_j-d$, with $d=0$ for odd steps and $d=1$ for even steps. Accordingly $v_2(3^o X+A)\ge j+a$, where $A=C_j-d2^j$. This numerator is positive since $U_j\ge2$, and $A$ is odd since $3^o X$ is odd. In particular $A\ne0$. Divide by $-A$ (a binary unit) to put the numerator into product-minus-one form, with the single moving rational base $3^o k/(-A)$ of logarithmic height $O(D+j)$, exponent 1, and the fixed bases $p\in P$ with exponents $c_p$ (using $c_3+m$ for 3). Omit any zero exponents. [Yu's valuation bound as stated by Luca–Oyono, Theorem 3](https://math.colgate.edu/~integers/n33/n33.pdf) bounds this valuation by $C'_P(D+j)\ln(2+H)$. If one uses the positive-base form of the estimate, square the product and handle product $-1$ directly, where the original valuation is one. Product $1$ is excluded by positivity of the numerator. Thus $D+j+a\le C_P(D+j)\ln(2+H)$, and iterating over runs proves (1). Since $H=O(L+1)$, the stated asymptotic follows. The height estimate uses the exact shifted multiplier $3/2$ on odd steps and the decrease on even steps.

**Two-prime refinement.** For $P=\{3\}$ put $b=m+c_3$. At the same run entrance take $W=-A/(3^o k)$ and $z=D+j$. The valuation to bound is $v_2(3^b-W)$, where $W$ is a binary unit of rational logarithmic height $O(z)$. If $b\ge1$ and $3,W$ are multiplicatively independent, [Bugeaud–Laurent, Theorem 3](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf) applied to $3^b/W-1$ has one fixed logarithmic height bound and one of order $z$. The normalized exponent parameter is $O(1+b/z)$; thus $j+a\le C z[1+\ln^2(2+b/z)]$. One can use positive square bases without changing this upper bound. In the dependent case $W=\pm3^q$ with $|q|=O(z)$. The elementary valuations of $3^n-1$ and $3^n+1$ for $n=|b-q|$, with $n=0$ handled directly, give the same upper bound: for $n>0$ they are $O(1+\ln(2+n))$, which is $O(z[1+\ln^2(2+b/z)])$ for $z\ge1$. The vanishing case is excluded. If $b=0$ the numerator's rational height gives $O(z)$ directly. Therefore, for an absolute effective $C_1$,
\[
 D+t\le D[C_1(1+\ln^2(2+b/D))]^R. \tag{2}
\]
If $D=o(L)$ then $b\asymp L$. To exceed $(u+1)^{\log_2 3+\epsilon}$ for fixed $\epsilon>0$ requires $t\ge\epsilon L/(\log_2 3-1)$, so (2) forces at least $(1/2-o(1))\ln(L/D)/\ln\ln(L/D)$ parity runs, or $(1/4-o(1))\ln(L/D)/\ln\ln(L/D)$ odd runs. For example $D=O(L/\ln L)$ yields an unbounded lower run count of order at least $\ln\ln L/\ln\ln\ln L$. The earlier Yu bound gives the better leading constant for $D=O(L^\delta)$.

**Scope.** The small-cofactor hypothesis is not supplied by the orbit-statistics results. For fixed $P$, fixed $\delta<1$ and fixed $K$, the number of such seeds $u\le B$ satisfying $D\le K(\log_2(u+1))^\delta$ is at most
\[
 O_P((1+\ln(B+1))^{|P|+1})\,\exp(O_K((1+\ln(B+1))^\delta))=B^{o(1)}.
\]
Indeed each prime exponent has $O(1+\ln(B+1))$ choices, and the remaining integer factor is bounded by the displayed exponential. Neither (1) nor (2) gives a comparable explicit growing-run budget for unrestricted seeds, or forces an exceptional orbit to reach a smaller seed's forward path.

## Genuine smaller-source meetings do not force a near-smooth witness

**Collatz dot 5, 2026-12-08. Proved obstruction to a source-selection step.** Use the positive shortcut map $T$, and $\alpha=\log_2 3$. Fix a finite set $P$ of odd primes containing 3, constants $0\le\delta<1$, $K>0$, and write $v+1=2^m k\prod_{p\in P}p^{c_p}$ with $k$ coprime to $\{2\}\cup P$. Call $v$ eligible if $1+\ln k\le K(\log_2(v+1))^\delta$. Fix $0<\kappa<1$ and $0<\eta<1-\kappa$. For each integer $B$ large enough let
\[
 R=\left\lfloor(1-\kappa-\eta)\frac{\ln B}{\ln\alpha}\right\rfloor .
\]
For every $1\le j\le\kappa\log_2 B$, every integer $1\le q\le B^{\eta/2}$ prime to six, and every $c\bmod q$, consider the targets
\[
 y=3^j n-1,\quad
 3B/4\le 2^j n-1<B,\quad y\equiv c\bmod q.
\]
Every such target has a genuine positive source $u=2^j n-1<B<y$ with $T^j(u)=y$. The relative fraction of these targets reachable from **any** eligible source $v\le3B$ along a word with at most $R$ nonempty odd runs is at most $B^{-\eta/2+o(1)}$, uniformly in $j,q,c$. For $j=1$ this gives genuine one-step meetings of a start $2y\le3B$ and an odd start $u<B$, with no eligible smaller source reaching that same target within the run budget outside the stated exceptional fraction. For growing $j$ the obstruction persists at heights of order $B(3/2)^j$, with eligibility tested up to the declared source cutoff $3B$.

**Proof.** For any positive source $v$, a prefix with at most $r$ nonempty odd runs has total step count at most $C\alpha^r\log_2(v+1)$ for an absolute $C$. Indeed, write $V=x+1$ at a run entrance. An odd run has length at most $\log_2 V$ because $2^a\mid V$ for $a$ successive odd steps, and it exits at shifted value at most $V^\alpha$. An even run has length at most $\log_2 V$ since $2^e\mid x$ for $e$ successive halvings, and it decreases shifted height. The run with exactly $i$ prior completed odd runs therefore pays at most $\alpha^i\log_2(v+1)$; there are at most two runs at each index $0\le i\le r$. Summing the geometric series proves the bound, allowing leading and trailing evens and a truncated final run.

The number of eligible seeds at most $3B$ is $B^{o(1)}$ by the preceding cofactor count. Forward determinism gives at most one target for each such seed and each time, so the global number of targets with any eligible source and at most $R$ odd runs is at most
\[
 B^{o(1)}\bigl(1+C\alpha^R\log_2(3B+1)\bigr)\le B^{1-\kappa-\eta+o(1)} .
\]
This counts the entire union over competing words and not just the displayed one-run source.

On the displayed ladder, the $i$-th shifted state is $2^{j-i}3^i n$ for $0\le i\le j$, which is even for $i<j$ and therefore gives the claimed odd input steps. The range of $n$ is an interval of length $B/2^{j+2}$; as $3^j$ is invertible modulo $q$, the target condition selects exactly one class of $n\bmod q$. The family therefore has $B/(2^{j+2}q)+O(1)\gg B^{1-\kappa-\eta/2}$ members, all distinct. Dividing the global bound by this count proves the estimate. In the $j=1$ case, the other witness is the single even step $T(2y)=y$; the statement excludes eligible witnesses at this target only, not on all later common iterates.

**Consequence.** A legal smaller-source certificate, even together with an arbitrary coprime residue at the meeting height, cannot by itself justify restricting the smaller-source search to near-smooth seeds. The precise additional step would be a theorem on the *specific trajectories under study*: for every hypothetical least nonrepeating positive orbit there must be a visit with a legal eligible source below that least start (and within a controlled run budget), or a method covering noneligible witnesses. The examples are finite positive meetings, not divergent orbits, and do not decide the unrestricted growing-run ceiling or first descent.
