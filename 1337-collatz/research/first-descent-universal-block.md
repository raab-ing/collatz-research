# Universal threshold after one rising odd block

Use (T(x)=x/2) for even (x) and (T(x)=(3x+1)/2) for odd (x). Let (a,b\ge1), (u\ge1) odd, and (n=2^a u-1). The first (a) steps are odd and give (T^a(n)=3^a u-1). If this state is divisible by (2^b), the next (b) steps are halvings and end at (y=(3^a u-1)/2^b).

## Exact criterion

Direct subtraction gives
\[
2^b(n-y)=(2^{a+b}-3^a)u-(2^b-1)=:D_{a,b}(u).
\]
Thus (y<n) exactly when (D_{a,b}(u)>0). Define
\[
b_*(a)=\min\{b\ge1:2^{a+b}-3^a-2^b+1>0\}.
\]
For (b\ge b_*(a)), (D_{a,b}(1)>0) and (2^{a+b}-3^a>0), so (D_{a,b}(u)=D_{a,b}(1)+(u-1)(2^{a+b}-3^a)>0) for every odd (u\ge1). Hence every legal complete ((a,b)) block descends uniformly in its cofactor. The first values for (a=1,\ldots,12) are (2,2,2,3,3,4,5,5,6,6,7,8), and the defining inequalities give (b_*(a)=a\log_2(3/2)+O(1)).

## Remaining implication

This proves only a complete rising odd block followed by pure halvings. The next parity can be odd, and later mixed suffixes carry several affine offsets. The open step is to obtain an analogous start-dependent inequality for mixed suffixes, or to prove every hypothetical non-descending orbit eventually realizes a pure block covered above. A coefficient crossing alone does not handle those offsets.

## Mixed-suffix affine criterion (new exact reduction)

Let \(a\ge1\), let \(u\ge1\) be odd, and put \(n=2^a u-1\), so the first \(a\) shortcut steps are odd and reach \(z=3^a u-1\). For any realized suffix parity word \(v\) of length \(t\ge0\), with \(s\) odd symbols and Terras offset \(B_v\),
\[
 T^t(z)=\frac{3^s z+B_v}{2^t}=\frac{3^{a+s}u+(B_v-3^s)}{2^t}.
\]
Therefore
\[
2^t(n-T^{a+t}(n))=(2^{a+t}-3^{a+s})u+(3^s-B_v-2^t). \tag{MS}
\]
Writing \(P=2^{a+t}-3^{a+s}\) and \(Q=3^s-B_v-2^t\), (MS) gives an exact start-dependent descent test: for every legal \(u\) in this suffix class, descent holds precisely when \(Pu+Q>0\). If \(P>0\), all legal cofactors above the threshold \(u>-Q/P\) descend; uniform descent over all odd \(u\ge1\) would additionally require \(P+Q>0\). If \(P\le0\), no coefficient argument can force descent for arbitrarily large cofactors.

This isolates the remaining obstruction more sharply than the pure-block lemma: mixed suffixes can have \(P>0\) but \(Q\le-P\), so their least legal cofactor may fail while sufficiently large representatives descend. The missing global implication is still to prove that every hypothetical non-descending orbit eventually enters a suffix class whose legal least cofactor lies above this affine threshold, or else to force a pure block with \(b\ge b_*(a)\). The criterion itself does not supply that implication.
