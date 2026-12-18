"""Route A assembly: compute S(gamma), C, and certificate margin from validated inputs.

Inputs:
  scratch/cf_records_all.json      - all CF record lengths (validated vs brute force to 302k)
  scratch/twist_Ls_Ks.json         - L_s limits + empirical K_s per s
  data/cst-harmonic-ratios-exact.json - harmonic ratios for weights
  cst_scan_extend.py               - psi_exact, weights formula

Outputs: S(gamma) table, C estimate, C_max(gamma), margin verdict.
"""
import json, math, cmath, sys

ALPHA = math.log2(3.0)
rho = 1.0 / ALPHA
K_J = 301994  # deepest computed record length

def psi_exact(s):
    modulus = 2**(s+1); inv27 = pow(27, -1, modulus); total = 0j
    for g2 in range(1, s):
        residue = ((2**s + 3*2**g2 + 9) * inv27) % modulus
        total += cmath.exp(-2j*math.pi*residue/modulus)
    return total/(s-1)

def weights():
    ratios = json.load(open('data/cst-harmonic-ratios-exact.json'))
    w = {}
    for s in range(3, 16):
        R = rho**2 * (1-rho)**(s-2) * ratios[str(s)]
        w[s] = (s-1) * R * psi_exact(s)
    return w

def record_lengths():
    return sorted(json.load(open('scratch/cf_records_all.json')))

def S_gamma(gamma, kJ=K_J):
    """Sum_{records k>kJ} k^{-gamma}.  Records grow ~exponentially so tail converges."""
    recs = [k for k in record_lengths() if k > kJ]
    return sum(k**(-gamma) for k in recs), len(recs)

def main():
    w = weights()
    sum_abs_w = sum(abs(w[s]) for s in w)
    print(f'sum|w_s| = {sum_abs_w:.6f}')

    # empirical K_s and L_s (complex)
    LsKs = json.load(open('scratch/twist_Ls_Ks.json'))
    Ks_abs = {int(s): math.hypot(v['Ks_re'], v['Ks_im']) for s, v in LsKs.items()}
    C_emp = sum(abs(w[s]) * Ks_abs[s] for s in w if s in Ks_abs)
    print(f'empirical C = sum|w_s||K_s| = {C_emp:.3f}')
    Ainf_re = sum((w[s]*complex(LsKs[str(s)]['Ls_re'],LsKs[str(s)]['Ls_im'])).real for s in w if str(s) in LsKs)
    Ainf_im = sum((w[s]*complex(LsKs[str(s)]['Ls_re'],LsKs[str(s)]['Ls_im'])).imag for s in w if str(s) in LsKs)
    print(f'A_inf from sum w_s L_s = ({Ainf_re:.5f},{Ainf_im:.5f})  |A_inf|={math.hypot(Ainf_re,Ainf_im):.6f}')

    # gamma landscape
    print('\n gamma      S(gamma)      nrec   C_max(slack=0.032)  C_max(slack=0.049)')
    for g in [1.0, 0.9, 0.8, 0.7, 0.6, 0.55, 0.5, 0.45, 0.4, 0.3, 0.25, 0.125]:
        S, n = S_gamma(g)
        cmax32 = 0.032/(2*S) if S>0 else float('inf')
        cmax49 = 0.049/(2*S) if S>0 else float('inf')
        print(f'  {g:5.3f}  {S:12.4e}  {n:5d}   {cmax32:12.4e}      {cmax49:12.4e}')

if __name__ == '__main__':
    main()
