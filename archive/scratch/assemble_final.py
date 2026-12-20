"""FINAL Route-A assembly: given rigorous per-s rate bounds, compute C and the
certificate verdict.

Certificate requirement (single-point tail):
    |A(k) - A_inf| <= C * k^{-gamma}  for all records k >= k_0
    =>  |A_inf - A(k_last)| <= C * k_last^{-gamma}  <  slack = 0.049
where A_inf = sum_s w_s L_s,  C = sum_s |w_s| K_s  (if bound is K_s k^{-gamma}).

INPUT  scratch/rate_bounds.json :
    {"gamma": 1.0,
     "K": {"3": K3, "4": K4, ...},          # per-s constants, bound |Phi-L_s|<=K_s k^-gamma
     "note": "..."}
OR a more general per-s bound function is handled by editing BOUND(s,k) below.

This script computes C, the tail bound, and PASS/FAIL vs slack.  It is the
mechanical endpoint of Route A once a rate proof supplies K_s (or bound fns).
"""
import json, math, cmath, sys, os

ALPHA = math.log2(3.0); rho = 1.0/ALPHA
K_LAST = 301994
SLACK = 0.049

def psi_exact(s):
    mod=2**(s+1); inv27=pow(27,-1,mod); tot=0j
    for g2 in range(1,s):
        res=((2**s+3*2**g2+9)*inv27)%mod
        tot+=cmath.exp(-2j*math.pi*res/mod)
    return tot/(s-1)

def weights():
    ratios=json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'certificate', 'data', 'cst-harmonic-ratios-exact.json')))
    w={}
    for s in range(3,16):
        R=rho**2*(1-rho)**(s-2)*ratios[str(s)]
        w[s]=(s-1)*R*psi_exact(s)
    return w

def bound_phi_minus_Ls(s,k,gamma,K):
    """Rigorous bound |Phi_{k,s}-L_s|.  Default power-law K_s k^-gamma.
    EDIT HERE if the rate proof gives a different functional form."""
    return K[s]*k**(-gamma)

def main(path='scratch/rate_bounds.json'):
    b=json.load(open(path))
    gamma=b['gamma']; K={int(s):v for s,v in b['K'].items()}
    w=weights()
    # C = sum |w_s| K_s
    C=sum(abs(w[s])*K[s] for s in w if s in K)
    tail=C*K_LAST**(-gamma)
    # also report the actual measured gap for reference
    print('gamma =',gamma)
    print('C = sum|w_s|K_s = %.4f'%C)
    print('|A_inf - A(k_last)| <= C*k_last^-gamma = %.4e  (k_last=%d)'%(tail,K_LAST))
    print('slack =',SLACK)
    print('MARGIN = %.1f x'%(SLACK/tail) if tail>0 else 'inf')
    print('VERDICT:', 'PASS' if tail<SLACK else 'FAIL')
    # per-s contribution breakdown
    print('\nper-s |w_s|*K_s contributions:')
    for s in sorted(w):
        if s in K:
            print('  s=%2d  |w_s|=%.5f  K_s=%.3g  contrib=%.4f'%(s,abs(w[s]),K[s],abs(w[s])*K[s]))
    return tail<SLACK

if __name__=='__main__':
    main(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rate_bounds.json'))
