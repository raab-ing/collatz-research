# Twisted kernel D(L,w0) asymptotic — THE CRUX (agent e7cb7071)

## §0 COBBOUNDARY REDUCTION (verified pathwise in repo coboundary.py)
4Y - 3T = 3 - 3*2^{-H_L},  H_L = alpha*w0 - L (pinned constant)
=> T = (4Y - c')/3,  c' = 3 - 3*2^{-H_L}
=> D/C = E[e^{-i(pi/18)T}] = e^{i(pi/18)c'/3} * E[e^{-i(2pi/27) Y}]
where Y = sum_{up-steps} 2^{p-1}/3^{w_{p-1}} = EDGE-LOCAL additive functional
(twist on up-steps only, weight e^{-i theta 2^{-H}}, theta=2pi/27).
Position-local twist -> edge-local twist x explicit pinned phase. Simplifies all routes.

## RECOMMENDED ROUTE: defect/truncation + local-time tails
Y = Y_{<=m} + Y_{>m}, m=floor(L/2).
- Bound E[Y_{>m}] = O(m^{-1/2}) UNIFORMLY in d/k  <- KEY LEMMA (tail-contact bound)
- Y_{<=m}: split paths at m, untwisted C asymptotic on both halves, h-transform
  factor 1+O(m^{-1/2}) -> E[e^{-i theta Y_{<=m}}] = E_inf + O(m^{-1/2})
=> D/C -> L_s at O(L^{-1/2}) = gamma 0.5. Empirical gamma~1 has slack.

## KEY TECHNICAL LEMMA (uniform tail-contact bound)
E_{L,w0}[ sum_{p=m}^L 2^{p-1}/3^{w_{p-1}} 1{up at p} ] <= C0 * m^{-1/2}
for all CF records, m<=L/2. Proven by summing untwisted two-sided local bounds
C(p,w)*C~(L-p,w0-w)/C(L,w0) over boundary strip H_p=O(1) — all explicit binomials.
Boundary-contact prob at position p under pinned ensemble = O(p^{-1/2}) (p<<L)
and O((L-p)^{-1/2}) near end -> tail sum O(m^{-1/2}).

## Secondary lemma
Pinned-to-free h-transform comparison on [0,m] with O(m^{-1/2}) error uniform
in w in boundary strip.

## Effective-rate literature
- Berry-Esseen conditioned walks: arXiv:2412.08502 rate n^{-1/2}.
- Grama-Xiao meander Berry-Esseen; DTW 2401.09929 expansions.
- Durrett-Iglehart functionals of meander (existence of T_inf).
- Roynette-Yor penalisation (Brownian analogue).

## FEASIBILITY: moderate-to-good
Math is standard-shaped (meander local-time tails); difficulty is UNIFORMITY
over CF records (boundary w_p>p*rho approximated rationally -> every bound must
be record-independent: bookkeeping burden, not conceptual barrier).
Resolvent route more elegant but LESS effective; defect route keeps constants explicit.

## BOTTOM LINE — the WHOLE proof reduces to ONE effective lemma:
UNTWISTED pinned count asymptotic, uniform over CF records:
  C(L,w0) = c(r) zeta^{-L} L^{-3/2} (1 + O(L^{-1/2})),  zeta=rho^rho(1-rho)^{1-rho}
with c(r), remainder effective+uniform in d/k->rho. Everything else
(twisted via defect expansion, ratio, assembly) follows + bookkeeping.
