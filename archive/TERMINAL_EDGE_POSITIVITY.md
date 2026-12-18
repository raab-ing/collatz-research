# Conditional Nonvanishing of the Terminal-Edge Factor

## 1. Statement proved modulo the lattice conditioned local limit theorem

Let \(R(s)\) be the limiting per-ordered-pair backward-gap count ratio from the
strict critical terminal-gap decomposition, and let \(\Psi(s)\) be the exact
terminal dyadic carry average defined in `TERMINAL_DYADIC_SUMS.md`.  Conditional
on the lattice fixed-endpoint conditioned local limit theorem of Grama--Xiao
used already for endpoint-gap convergence, the terminal-edge factor

\[
\boxed{
B_\infty=\sum_{s\ge3}(s-1)R(s)\Psi(s)
}
\]

is nonzero.  More precisely, outward-rounded interval arithmetic certifies

\[
\boxed{
|B_\infty|\ge 0.0892324171100883>0.
}
\]

The computed interval margin is

\[
[0.0892324171100883,\;0.1034353434685420].
\]

## 2. Proof structure

The first two channels are

\[
D=2R(3)\Psi(3)+3R(4)\Psi(4).
\]

The harmonic undershoot inequalities give rigorous geometric intervals for
\(R(3)\) and \(R(4)\).  Their phases are nearly orthogonal but not opposite.
Interval arithmetic certifies that the two-channel quadratic form is increasing
in both unknown weights throughout the uncertainty rectangle, so its minimum
occurs at the lower endpoints.  This gives

\[
|D|\ge 0.157631649794504
\]

using the certified lower endpoint of the interval evaluation.

For the remaining channels,

\[
T=\sum_{s\ge5}(s-1)R(s)\Psi(s),
\]

the certificate uses exact interval evaluations of \(\Psi(s)\) for
\(5\le s\le40\), the harmonic upper bound for \(R(s)\), and the trivial bound
\(|\Psi(s)|\le1\) for \(s\ge41\).  The infinite geometric series is summed in
closed form.  This gives

\[
|T|\le 0.0683992326844158.
\]

Therefore

\[
|B_\infty|\ge |D|-|T|>0.0892324171100883.
\]

## 3. What this theorem does and does not mean

This is a theorem about the **terminal-edge factor only**.  It combines:

- the endpoint residue modulo \(27\);
- the deterministic memory contribution of the final three ones;
- the exact dyadic carry reciprocity between those two quantities.

It does not yet include the pre-terminal additive memory contribution.  Hence
it is not yet a proof that the full power-of-three resonance coefficient is
nonzero.  The remaining proof must show that the pre-terminal/bulk memory
factor is nonzero and that its correlation with the terminal edge does not
cause cancellation.

## 4. Dependencies

The probabilistic input is the same external lattice conditioned local limit
theorem used in `ENDPOINT_RESONANCE_POSITIVITY.md`.  The harmonic undershoot
bounds, finite modular calculations, ninth-root identities, interval
certificate, and geometric-tail estimate are internal and machine-checked.

Artifacts:

- `cst_terminal_edge_certificate.py`
- `data/cst-terminal-edge-certificate.json`

The certificate currently reports zero failures.
