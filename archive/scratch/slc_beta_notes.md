# SL-C numerical extraction (parent-agent verification)

Script: scratch/slc_extract.py ; output scratch/slc_beta_out.txt
DP: killed_pinned_dp run_dp, x=0 start, m=800..6000 step 400 (14 pts), zeta grid.

q_m(0,J), J=round(m*rho+zeta*sig*sqrt(m)), z=J-m*rho (actual h,a coset).
Normalized W=q_m/F_leading, F_leading=V_desc(0)*(z/E[H+])*(2 pi sig2)^-1/2*m^-3/2*exp(-z^2/2 sig2 m).
Fit W=A[1+b m^-1/2 + c m^-1].

RESULT: SL-C CONFIRMED numerically.
  A ~ 1.00 (normalization V_desc(0)=1, 1/E[H+]=3.4566 correct).
  beta(zeta)=b decreases with zeta: 3.97,1.84,0.62,0.60,0.46,0.09,-0.03 @ zeta=0.15..1.2.
  Structure ~ 0.35/zeta (renewal c_+ correction, V_+=z/E[H+]+c_+, c_+=0.5824)
           + Edgeworth skewness ~ (kappa_3/(6 sig^3)) H_3(zeta) term.
  res3 ~ 1e-4 (large zeta) to 7e-3 (zeta=0.15, boundary) -> O(m^-1) remainder clean.

This validates the SL-C statement q_m=F[1+beta(zeta)m^-1/2+O(m^-1)] and supplies
empirical beta(zeta). Rigorous proof delegated to subagent a38185eb.
