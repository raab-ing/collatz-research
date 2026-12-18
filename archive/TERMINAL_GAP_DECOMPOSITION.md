# Exact Terminal Backward-Gap Decomposition

## Statement

Let \((k,d)\) be a strict upper-record layer and let \(F_k\) be its critical
population.  Consider critical terminal-one words of length \(k\) and weight
\(d+1\).  Write the positions of the final three ones as

\[
p_3<p_2<p_1=k-1
\]

and define the backward gaps

\[
g_1=p_1-p_2,\qquad g_2=p_2-p_3,\qquad s=g_1+g_2=p_1-p_3.
\]

Let \(C^+_m(w)\) denote the number of coefficient-positive binary words of
length \(m\) and exact weight \(w\).  Then, for every positive ordered pair
\((g_1,g_2)\),

\[
\boxed{
N_k(g_1,g_2)=C^+_{\,k-1-s}(d-2),
\qquad s=g_1+g_2.
}
\]

In particular, the joint backward-gap count depends only on the sum of the
two gaps, not on their order or individual split.

Since there are \(s-1\) ordered positive pairs with sum \(s\),

\[
\boxed{
F_k=\sum_{s\ge3}(s-1)\,C^+_{\,k-1-s}(d-2).
}
\]

## Proof

Because the full critical word is coefficient-positive, the prefix strictly
before the antepenultimate one is positive and has length \(k-1-s\) and weight
\(d-2\).  This gives the forward direction.

Conversely, start with any positive word \(U\) of length \(k-1-s\) and weight
\(d-2\).  Append:

1. one antepenultimate one;
2. \(g_2-1\) zeros;
3. one penultimate one;
4. \(g_1-1\) zeros;
5. the terminal one.

The positions of the last three ones then have the prescribed gaps.  It remains
to check coefficient positivity of the appended suffix.  Write
\(\alpha=\log_2 3\) and let

\[
\epsilon=k-d\alpha.
\]

On a strict upper-record layer, \(0<\epsilon<1\).  At the antepenultimate one
the weight is \(d-1\) and the position is at most \(k-s\).  Its exponent margin
is at least

\[
(d-1)\alpha-(k-s)=s-\alpha-\epsilon
\ge 3-\alpha-1>0.
\]

Before the penultimate one the weight is still \(d-1\), and the latest possible
zero position is \(k-2\).  The worst margin is therefore

\[
(d-1)\alpha-(k-2)=\epsilon+2-\alpha>0.
\]

After the penultimate one the weight is even larger, and the terminal weight
\(d+1\) is positive because

\[
k=d\alpha+\epsilon<(d+1)\alpha.
\]

Thus every arrangement is coefficient-positive.  The construction is inverse
to deletion of the suffix beginning at the antepenultimate one, proving the
exact bijection.

## Exact validation

The partition identity is validated exactly through the strict layers

\[
k=5,8,27,46,65,149,233,317,401,485.
\]

Artifact: `data/cst-terminal-gap-decomposition.json`, schema
`cst-terminal-gap-decomposition/v1`; zero failures.

## Consequence for endpoint residues modulo \(27\)

Recall

\[
z\equiv2^{-1}+3\,2^{-(g_1+1)}+9\,2^{-(g_1+g_2+1)}\pmod{27}.
\]

Because each ordered pair of sum \(s\) has the same count, the endpoint
distribution is exactly

\[
\boxed{
\Pr[z\equiv r]
=
\frac1{F_k}
\sum_{s\ge3}
C^+_{\,k-1-s}(d-2)\,
\#\{1\le g_1<s:
z(g_1,s-g_1)\equiv r\pmod{27}\}.
}
\]

Thus the two-dimensional terminal-gap problem has been reduced exactly to the
one-dimensional asymptotics of shortened positive-prefix counts

\[
R(s)=\lim \frac{C^+_{\,k-1-s}(d-2)}{F_k}
\]

along strict upper-record layers, if those limits exist.

## Numerically stable fixed-sum ratios

Exact evaluation gives convergence evidence for the first ratios:

\[
\begin{array}{c|ccccc}
s&L=65&L=149&L=233&L=401&L=485\ \hline
3&0.14557372&0.13924891&0.13756212&0.13632963&0.13603621\
4&0.09799975&0.09464920&0.09373962&0.09307080&0.09291106\
5&0.05042579&0.05004948&0.04991711&0.04981197&0.04978590\
6&0.02298961&0.02385927&0.02406440&0.02420706&0.02424012\
7&0.00946096&0.01049747&0.01076212&0.01095204&0.01099682\
8&0.00360954&0.00438298&0.00459094&0.00474294&0.00477912\
9&0.00128789&0.00175640&0.00188979&0.00198918&0.00201307\
10&0.00043129&0.00068004&0.00075585&0.00081365&0.00082770
\end{array}
\]

The small-\(s\) values appear to converge to positive limits.  The finite tail
is not geometric: coefficients of the shortened positive-prefix counts carry
the correct conditioned-meander boundary effects.

## Large-layer exact values through \(k=2593\)

Using the decomposition, the endpoint distribution and fixed-sum ratios were
computed exactly at the strict layer \((2593,1636)\).  The first ratios are

\[
\begin{array}{c|c}
s&C^+_{2592-s}(1634)/F_{2593}\ \hline
3&0.134906206770\
4&0.092293973544\
5&0.049681740319\
6&0.024364181342\
7&0.011167610007\
8&0.004918339704\
9&0.002105861242\
10&0.000882842843\
11&0.000364247909\
12&0.000148372871\
13&0.000059805116\
14&0.000023893992\
15&0.000009474815
\end{array}
\]

The endpoint proportions modulo \(27\) at lengths \(485,1539,2593\) are:

\[
\begin{array}{c|ccc}
z\bmod27&k=485&k=1539&k=2593\ \hline
2&0.187487774&0.187521386&0.187527375\
8&0.093746096&0.094252833&0.094346813\
11&0.043625206&0.044193584&0.044299358\
17&0.325544772&0.324705089&0.324548951\
20&0.207430004&0.206945085&0.206855263\
26&0.142166146&0.142382023&0.142422239
\end{array}
\]

The endpoint-only first factor is therefore

\[
\begin{array}{c|c}
k&|\mathbb E e^{2\pi iz/27}|\ \hline
485&0.278822867888\
1539&0.276971356732\
2593&0.276627767264
\end{array}
\]

This is strong evidence for a positive limiting endpoint-residue Fourier
coefficient.  The remaining proof problem is the local limit theorem for
positive exact-weight meanders at bounded boundary heights.
