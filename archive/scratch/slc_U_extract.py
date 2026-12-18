"""SL-C precise extraction: U(m,z)=q_m/p_free and q_m/F expansions.

q_m(0,z): killed pinned prob, z = w - m*rho (S-height), w = up-count.
U(m,z) = q_m / p_free,  p_free = binom(m,w) rho^w (1-rho)^{m-w}.

Fits, per zeta = z/(sig sqrt m):
  (i)   U*m/V_asc(z)      = 1 + bU(zeta) m^-1/2 + O(m^-1)     [bridge survival]
  (ii)  q_m/F_lin         = 1 + b(zeta)  m^-1/2 + O(m^-1)     [total, F_lin uses z/EH]
  (iii) q_m/F_asc         = 1 + b'(zeta) m^-1/2 + O(m^-1)     [F_asc uses exact V_asc(z)]
"""
import numpy as np, math, os
SCR = os.path.dirname(os.path.abspath(__file__))
RHO = math.log(2)/math.log(3)
SIG2 = RHO*(1-RHO); SIG = math.sqrt(SIG2)
EH = 0.2894359255105862          # E[H_+] ascending ladder mean
C2PI = (2*math.pi*SIG2)**-0.5
KAP3 = -RHO*(1-RHO)*(1-2*RHO)    # kappa_3 = -0.06097592

def logC(n,k): return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
def pfree(m,w):
    return math.exp(logC(m,w)+w*math.log(RHO)+(m-w)*math.log(1-RHO))

# V_asc on fine grid
va = np.load(os.path.join(SCR,'slc_Vasc_big.npz'))
xs, Uv = va['xs'], va['U']
def Vasc(z):
    if z<=0: return 1.0
    return float(np.interp(z, xs, Uv))

z = np.load(os.path.join(SCR,'slc_rows_dense.npz'))
ts, rows = z['ts'], z['rows']

# zeta grid (diffusive, reliable window)
zetas = np.round(np.arange(0.35, 2.05, 0.1), 3)
# collect per-zeta series over m
series = {zt: [] for zt in zetas}
for i,m in enumerate(ts):
    m = int(m); dist = rows[i]
    for zt in zetas:
        w = int(round(m*RHO + zt*SIG*math.sqrt(m)))
        if w < 0 or w >= dist.shape[0]: continue
        qm = dist[w]
        if qm <= 0: continue
        zz = w - m*RHO                      # actual S-height
        za = zz/(SIG*math.sqrt(m))
        pf = pfree(m,w)
        U = qm/pf
        series[zt].append((m, zz, za, qm, pf, U))

def fit_beta(mv, W):
    """W = A(1 + b m^-1/2 + c m^-1): return A,b,c,resid"""
    mv = np.asarray(mv,float); W=np.asarray(W,float)
    X = np.column_stack([np.ones(len(mv)), 1/np.sqrt(mv), 1/mv])
    cf,_,_,_ = np.linalg.lstsq(X,W,rcond=None)
    res = np.max(np.abs(X@cf - W))
    return cf[0],cf[1],cf[2],res

print('zeta    npt   |  bU (U*m/Vasc)      |  b (q/F_lin)      |  bp (q/F_asc)')
out=[]
for zt in zetas:
    S = series[zt]
    if len(S) < 20: 
        print('%.2f  sparse %d'%(zt,len(S))); continue
    mv = np.array([s[0] for s in S],float)
    zz = np.array([s[1] for s in S])
    za = np.array([s[2] for s in S])
    qm = np.array([s[3] for s in S])
    U  = np.array([s[5] for s in S])
    Vz = np.array([Vasc(z_) for z_ in zz])
    # (i) U*m/Vasc
    Wu = U*mv/Vz
    Au,bu,cu,resu = fit_beta(mv,Wu)
    # (ii) q/F_lin, F_lin = (z/EH)(2pi sig2)^-1/2 m^-3/2 e^{-z^2/2sig2m}
    Fl = (zz/EH)*C2PI*(mv**-1.5)*np.exp(-zz*zz/(2*mv*SIG2))
    Wl = qm/Fl
    Al,bl,cl,resl = fit_beta(mv,Wl)
    # (iii) q/F_asc, F_asc = Vasc(z)*(2pi sig2)^-1/2 m^-3/2 e^{-z^2/2sig2m}
    Fa = Vz*C2PI*(mv**-1.5)*np.exp(-zz*zz/(2*mv*SIG2))
    Wa = qm/Fa
    Aa,ba,ca,resa = fit_beta(mv,Wa)
    out.append((zt,bu,bl,ba,Au,Al,Aa,resu,resl,resa,len(S)))
    print('%.2f  %3d  |  %+.4f (A=%.3f,r=%.1e) |  %+.4f (A=%.3f,r=%.1e) |  %+.4f (A=%.3f,r=%.1e)'%(
        zt,len(S),bu,Au,resu,bl,Al,resl,ba,Aa,resa))

out=np.array(out)
np.save(os.path.join(SCR,'slc_betaU_fit.npy'), out)

# theory: beta_free = kappa3 H3(zeta)/(6 sig^3)
def H3(t): return t**3-3*t
bfree = KAP3/(6*SIG**3)
print('\nkappa3=%.6f  bfree coeff=%.6f  -> beta_free(zeta)=%.4f(z^3-3z)'%(KAP3,bfree,bfree))
# beta_U structure: -K zeta ?  K=EH2/(2 EH sig).  EH2 = E[H^2] asc = 0.0975541
EH2=0.0975541329
K = EH2/(2*EH*SIG)
print('K=EH2/(2EH sig)=%.5f ; -K*zeta linear part'%K)
print('\nCompare bU (bridge) to -K*zeta and to -(bfree-part):')
for row in out:
    zt,bu,bl,ba=row[:4]
    print(' zeta=%.2f  bU=%+.4f  -K*zeta=%+.4f  b_total(Fasc)=%+.4f'%(zt,bu,-K*zt,ba))
