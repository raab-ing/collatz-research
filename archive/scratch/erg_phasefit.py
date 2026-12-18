"""erg_phasefit.py — test mu_v = M({alpha v}) + C({alpha v})/v + o(1/v).

Extract M(phi), C(phi) by phase-binning on upper-half v range; then compute
the predicted log-m coefficient  mean_phi[ C(phi)/(g(phi)+M(phi)) ]  and the
Birkhoff discrepancy of A(phi)=log(g(phi)+M(phi)).
"""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)
LOGLAM = 1.0436328  # approx; refine below

def letter_at_phase(phi):
    # g_v = floor(alpha v)-floor(alpha(v-1)); as function of phase {alpha v}?
    # g_v=2 iff frac(alpha v) < frac(alpha(v-1)) i.e. wraps; equivalently
    # {alpha v} in [0, alpha-1)?? derive: g_v=2 iff floor(av)-floor(a(v-1))=2
    # iff {a(v-1)} + a >= 2 i.e. {a(v-1)} >= 2-a = 0.41504.
    # {a(v-1)} = {av - a} = {av} - a mod 1 = {av} + (1-a) mod 1... careful.
    # {a(v-1)} = frac(av - a) = frac({av} - a) = {av} - a + 1 if {av}<a else {av}-a
    # g=2 iff {a(v-1)} >= 2-a.  {a(v-1)}>=2-a iff {av}-a+1>=2-a (when {av}<a)
    #   -> {av}>=1 -> never; or {av}-a>=2-a (when {av}>=a) -> {av}>=2 -> never?
    # hmm let me just brute force numerically instead.
    return None


def main():
    m = 400000
    mu = np.load(f"mu_sturm_{m}_3.npy")
    g = np.load(f"gword_{m}_3.npy")
    # use v in [m/4, m] for fitting (asymptotic regime)
    vlo, vhi = m//4, m
    vv = np.arange(vlo, vhi+1)
    muv = mu[vlo:vhi+1]
    gv = np.array([g[v-1] if v-1 < len(g) else 0 for v in vv])
    # try both phase conventions
    for pname, ph in [("{a v}", (ALPHA*vv)%1.0), ("{a(v-1)}", (ALPHA*(vv-1))%1.0)]:
        NB = 400
        edges = np.linspace(0,1,NB+1)
        ind = np.digitize(ph, edges)-1
        M = np.full(NB, np.nan); C = np.full(NB, np.nan); CNT=np.zeros(NB)
        for b in range(NB):
            mask = ind==b
            CNT[b]=mask.sum()
            if mask.sum()>10:
                M[b]=muv[mask].mean()
                # C: mean of (mu - M)*v over bin ~ C(phi); iterate once
                r = muv[mask]-M[b]
                C[b]=np.mean(r*vv[mask])
        # iterate C with updated M? do 2 passes
        for it in range(2):
            for b in range(NB):
                mask=ind==b
                if mask.sum()>10 and np.isfinite(M[b]):
                    r = muv[mask]-M[b]
                    C[b]=np.mean(r*vv[mask])
                    # refine M: mean of mu - C/v
                    M[b]=np.mean(muv[mask]-C[b]/vv[mask])
        # predicted coefficient: mean over circle of C/(g+M); need g(phi)
        # g as function of phase {a v}: compute empirically per bin
        Gbar = np.full(NB,np.nan)
        for b in range(NB):
            mask=ind==b
            if mask.sum()>10:
                Gbar[b]=gv[mask].mean()
        valid = np.isfinite(M)&np.isfinite(C)&(CNT>10)
        # circle average of C/(g+M): weight by bin (uniform in phi)
        phi = C[valid]/(Gbar[valid]+M[valid])
        coef = np.nanmean(phi)
        print(f"phase={pname}: NBins valid={valid.sum()}  mean C/(g+M) = {coef:.4f}")
        print(f"   mean M={np.nanmean(M):.4f}  mean C={np.nanmean(C):.4f}  std C={np.nanstd(C):.4f}")
        # residual after M+C/v: std
        resid=[]
        for b in range(NB):
            mask=ind==b
            if mask.sum()>10 and np.isfinite(M[b]):
                resid.append(muv[mask]-M[b]-C[b]/vv[mask])
        resid=np.concatenate(resid)
        print(f"   resid std after M+C/v: {resid.std():.5f}  (raw mu std {muv.std():.4f})")
    np.save(f"phasefit_{m}.npy", {'M':M,'C':C,'G':Gbar,'edges':edges})

if __name__=='__main__':
    main()
