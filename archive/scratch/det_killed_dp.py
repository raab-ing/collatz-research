"""det_killed_dp.py — fast killed-pinned DP for ballotPosWeight C(L,m).

C(L,m) = #{w-paths t=1..L, w_0=0, Delta in {0,1}, w_t > t*rho, w_L = m}.
Killed-pinned prob  q_L(m) = C(L,m) * rho^m (1-rho)^{L-m}.

We DP the up-count j_t (=w_t) under the rho-walk, killing j_t <= t*rho.
Window: surviving mass has S_t = j_t - t*rho = O(sqrt t); we keep
j_t in [ceil(t*rho), ceil(t*rho)+W_t], W_t = A + B*sqrt(t), verified vs full DP.
"""
import math, os
import numpy as np

RHO = math.log(2)/math.log(3)
ALPHA = 1.0/RHO
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2
LOGMU = math.log(MU)
UC = RHO/(1-RHO)
LOGUC = math.log(UC)

_SCR = os.path.dirname(os.path.abspath(__file__))
_v = np.load(os.path.join(_SCR,'V_renewal_grid.npy'))
_VX, _VY = _v[0], _v[1]
def V_asc(x):
    return float(np.interp(x, _VX, _VY))

def ballot_dp_full(L, mmax=None, rho=RHO):
    """Full-width killed DP. Returns dist array over j=0..L at time L
    (dist[j] = P(survive to L, j_L = j)). O(L^2) memory-light, numpy."""
    if mmax is None: mmax=L
    dist=np.zeros(L+2); dist[0]=1.0
    omr=1.0-rho
    for t in range(1,L+1):
        nd=np.zeros(t+2)
        # new[j] = rho*old[j-1] + omr*old[j]
        nd[1:t+1]=rho*dist[0:t]+omr*dist[1:t+1]
        nd[0]=omr*dist[0]
        nd[t+1]=rho*dist[t]  # up-step from j=t -> j=t+1 (only relevant if t+1<=L)
        b=int(math.floor(t*rho))+1   # need j >= floor(t rho)+1  (j > t rho)
        if b>0: nd[:min(b,t+2)]=0.0
        dist=nd
    return dist

def ballot_dp_window(L, jcap, A=60.0, B=9.0, rho=RHO):
    """Windowed killed DP. jcap = max up-count to track (endpoints <= jcap).
    At time t keep j in [jlo_t, jhi_t]:
       jlo_t = floor(t*rho)+1  (survival)
       jhi_t = min(jcap, jlo_t + W_t),  W_t = A + B*sqrt(t)
    dist stored as offset array aligned to jlo_t..jhi_t.
    Returns dict/array over absolute j at time L (size jcap+1, zeros elsewhere).
    """
    omr=1.0-rho
    # t=0: j=0. We'll start loop t=1.
    # Represent dist over absolute j but only window slice via dict of arrays is messy;
    # use full array of size jcap+2 but only compute window -> still O(L*jcap) worst.
    # Instead keep a compact array with running offset.
    # Simpler: keep full-size array but restrict writes to window (numpy still O(jcap) per step).
    # For speed use compact window arrays.
    dist=None  # will be np.array over j indices [jlo..jhi] with base offset
    base=0
    for t in range(1,L+1):
        jlo=int(math.floor(t*rho))+1
        if jlo<1: jlo=1
        Wt=A+B*math.sqrt(t)
        jhi=min(jcap, int(math.ceil(jlo+Wt-1)))
        if jhi<jlo:
            jhi=jlo
        new=np.zeros(jhi-jlo+1)
        if dist is not None:
            # old covers [base, base+len-1]; new[j] = rho*old[j-1]+omr*old[j]
            # gather old values for j in [jlo-1, jhi] -> indices (j-1-base), (j-base)
            # build old padded array over [jlo-1, jhi]
            olo=jlo-1; ohi=jhi
            oval=np.zeros(ohi-olo+1)
            s0=max(base,olo); s1=min(base+len(dist)-1,ohi)
            if s1>=s0:
                oval[s0-olo:s1-olo+1]=dist[s0-base:s1-base+1]
            # now oval[k] corresponds to old j = olo+k = jlo-1+k
            # new[j] for j=jlo..jhi: rho*old[j-1] + omr*old[j]
            # old[j-1] -> oval index (j-1)-(jlo-1)=j-jlo ; old[j]->oval index j-jlo+1
            jj=np.arange(jlo,jhi+1)
            idx_up=jj-jlo          # old[j-1]
            idx_dn=jj-jlo+1        # old[j]
            new=rho*oval[idx_up]+omr*oval[idx_dn]
        else:
            # t=1: only j=1 reachable (up from 0) if 1>rho -> yes; also j=0 killed (0>rho false)
            # new[j]=rho*old[j-1]+omr*old[j], old={0:1}
            # jlo for t=1: floor(rho)+1=1
            for k,j in enumerate(range(jlo,jhi+1)):
                val=0.0
                if j-1==0: val+=rho*1.0
                if j==0: val+=omr*1.0
                new[k]=val
        dist=new; base=jlo
        # enforce survival already via jlo
    # expand to absolute array size jcap+1
    out=np.zeros(jcap+1)
    if dist is not None:
        for k in range(len(dist)):
            j=base+k
            if 0<=j<=jcap: out[j]=dist[k]
    return out

def logC_from_q(L, m, q):
    """C = q / (rho^m (1-rho)^{L-m}); return log C."""
    return math.log(q) - m*math.log(RHO) - (L-m)*math.log(1.0-RHO)

if __name__=='__main__':
    # verify windowed vs full on moderate L
    for (k,d,s) in [(233,147,3),(5755,3631,3),(8917,5626,5)]:
        L=k-1-s; m=d-2
        dist=ballot_dp_full(L)
        q_full=dist[m]
        # windowed
        dw=ballot_dp_window(L, jcap=m+5, A=60,B=9)
        q_win=dw[m]
        C_full=q_full # times weight -> compare C via logC
        lC_full=logC_from_q(L,m,q_full)
        lC_win =logC_from_q(L,m,q_win) if q_win>0 else float('nan')
        print(f"k={k} L={L} m={m}: q_full={q_full:.6e} q_win={q_win:.6e} "
              f"logC_full={lC_full:.6f} logC_win={lC_win:.6f} diff={lC_full-lC_win:.2e}")
