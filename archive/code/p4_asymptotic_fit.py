# Fit asymptotic coefficients of c_p^{(j)} = (W^p)_{j,1}.
# Model: c_p ~ p^{-3/2} * sum_{k>=0} e_k / p^k   (e_k algebraic, from GF Puiseux)
# Equivalently c_p * p^{3/2} = e0 + e1/p + e2/p^2 + ...
# We fit on a window [PLO,PHI] and report e_k for each j, plus the
# combination that gives b_p's amplitude.
import numpy as np
import sys

f = sys.argv[1] if len(sys.argv) > 1 else 'p4_cseq.npy'
PLO = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
PHI = int(sys.argv[3]) if len(sys.argv) > 3 else 40000
NCOR = int(sys.argv[4]) if len(sys.argv) > 4 else 8

seq = np.load(f)  # (PMAX+1, JMAX+1)
ps = np.arange(PLO, PHI + 1)
print('fit window p in [%d,%d], ncor=%d' % (PLO, PHI, NCOR))

# For each j, fit c_p*p^{3/2} = sum_k e_k p^{-k}
E = {}
for j in range(seq.shape[1]):
    y = seq[ps, j] * ps**1.5
    # weighted least squares on basis p^{-k}
    A = np.vstack([ps.astype(float)**(-k) for k in range(NCOR)]).T
    # solve A e = y  (may be ill-conditioned; use lstsq)
    e, res, rank, sv = np.linalg.lstsq(A, y, rcond=None)
    E[j] = e
    # residual
    pred = A @ e
    print(f'j={j}: e0={e[0]:.10e} e1={e[1]:.10e} e2={e[2]:.10e} maxres={np.max(np.abs(pred-y)):.2e}')

# Reconstruct b_p asymptotic: b_p = c_p^{(1)} + Y01 * sum_j V_j c_{p-1}^{(j)}
# Y01 = 1+3rho/4 ; V_j = v_j/729 ; v=(-224,-320,-240,-96,-16)
# c_{p-1}^{(j)} ~ (p-1)^{-3/2} sum e_k^{(j)} (p-1)^{-k}
# Expand (p-1)^{-3/2-k} = p^{-3/2-k} (1-1/p)^{-3/2-k} ~ p^{-3/2-k} sum_m binom...
# Simpler: numerically combine using the FITTED sequences? Instead, directly
# note b_p ~ p^{-5/2} A0. We can get A0 from e-coefficients:
# Leading p^{-3/2} coeff of b_p must vanish; p^{-5/2} coeff = A0.
# Let's just verify cancellation and extract A0 numerically from E.
rho = -0.1058925430250177153307918784
Y01 = 1 + 0.75 * rho
v = np.array([-224, -320, -240, -96, -16], dtype=float) / 729.0
# c_{p-1} expansion: c_{p-1}^{(j)} = (p-1)^{-3/2} * S_j(p-1), S_j(q)=sum e_k q^{-k}
# (p-1)^{-3/2} = p^{-3/2}(1 + (3/2)/p + (15/8)/p^2 + (35/16)/p^3 + ...)
# We want coefficient of p^{-5/2} in b_p. Contribute from:
#   c_p^{(1)}: p^{-3/2}*e_k^{(1)} p^{-k} -> p^{-5/2} when k=1 -> e1[1]
#   c_{p-1}^{(j)} term: expand fully.
# Do it numerically: build b_p series coefficient via combining e's with shift.
# Represent each sequence's contribution to b_p at order p^{-5/2}.
# For c_p^{(1)}: coeff of p^{-5/2} = e_1^{(1)}  (since p^{-3/2}*e1/p = e1 p^{-5/2})
# For c_{p-1}^{(j)}: c_{p-1}= (p-1)^{-3/2} sum_k e_k (p-1)^{-k}
#   = p^{-3/2} (1-1/p)^{-3/2} sum_k e_k p^{-k}(1-1/p)^{-k}
# Expand to order p^{-5/2}: need terms giving p^{-3/2}*p^{-1}=p^{-5/2}
#   (1-1/p)^{-3/2}=1+(3/2)p^{-1}+O(p^{-2}); (1-1/p)^{-k}=1+k p^{-1}+O(p^{-2})
#   sum_k e_k p^{-k}(1+k p^{-1}) = e0 + (e1+e0)p^{-1}? no:
#     k=0: e0*(1+0)= e0 ; contributes p^0
#     k=1: e1 p^{-1}(1+ p^{-1}) -> e1 p^{-1}+e1 p^{-2}
#     so sum = e0 + e1 p^{-1} + O(p^{-2})  [the k p^{-1} corrections are p^{-2}]
#   times (1-1/p)^{-3/2}=1+(3/2)p^{-1}+...:
#   = [e0 + e1 p^{-1}] * [1 + (3/2)p^{-1}] * p^{-3/2}
#   = p^{-3/2}[ e0 + (e1 + (3/2)e0) p^{-1} + ...]
#   coeff of p^{-5/2} = e1 + (3/2) e0   ... wait need also from e0*(3/2 p^{-1}) = (3/2)e0 p^{-1}
#   and e1 p^{-1}*1 = e1 p^{-1}. So p^{-1} coeff inside = e1 + 1.5 e0.
#   Thus c_{p-1}^{(j)} contributes to p^{-5/2}: e1^{(j)} + 1.5 e0^{(j)}.
A0_num = E[1][1] + Y01 * sum(v[j] * (E[j][1] + 1.5 * E[j][0]) for j in range(5))
print('numerical A0 from e-fit:', A0_num)
print('compare A0=-2.7678780899761170376485')
# Also report the p^{-3/2} coefficient (should be ~0):
lead = E[1][0] + Y01 * sum(v[j] * (E[j][0] + 0) for j in range(5))
# careful: c_{p-1} p^{-3/2} coeff = e0 (leading). c_p^{(1)} p^{-3/2} coeff=e0[1].
lead = E[1][0] + Y01 * sum(v[j] * E[j][0] for j in range(5))
print('p^{-3/2} coefficient of b_p (should vanish):', lead)
