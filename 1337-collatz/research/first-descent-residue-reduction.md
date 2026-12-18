# Parity-class reduction at a coefficient crossing

Let (T:\mathbb Z_{>0}\to\mathbb Z_{>0}) be the shortcut map. Fix a length (j) and a realized binary parity word (w) with (s) odd symbols. The affine iterate is
\[
2^jT^j(n)=3^s n+B_w,
\]
with integer offset (B_w). The starts realizing (w) are exactly one residue class modulo (2^j): (n=r_w+k2^j), (k\ge0), with (r_w) the least positive representative.

If (3^s<2^j), then
\[
T^j(n)-n=\frac{B_w-(2^j-3^s)n}{2^j}.
\]
Since (2^j-3^s>0), this difference strictly decreases with (n), hence with (k). Therefore
\[
(\forall k\ge0)\ T^j(r_w+k2^j)<r_w+k2^j
\quad\Longleftrightarrow\quad T^j(r_w)<r_w.
\]
The forward implication takes (k=0); the reverse follows from strict decrease.

This is an exact finite-per-length reduction, not a proof of Collatz: the quantifier over (j) is still unbounded, and no argument shows every start lies in a class whose least representative descends. The example (T^8(7)=8) has (s=5) and coefficient (3^5/2^8=243/256<1), so coefficient crossing alone is insufficient. The remaining task is to control exceptional least representatives or force a descending block by another argument.
