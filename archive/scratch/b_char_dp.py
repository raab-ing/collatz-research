"""Bridge characteristic E[F_S] = D_S/C for twist restricted to time set S.

rho-measure forward DP with complex twist accumulator (same as scanner).
S given as predicate on departure time t (0-indexed step t -> t+1).
Returns E[F_S] for the pinned bridge (uniform over positive paths to w0).
"""
import numpy as np, math, sys

ALPHA=math.log2(3.0); rho=1.0/ALPHA; TWOPI=2*math.pi

def minw_arr(n):
    m=np.zeros(n+2,dtype=np.int64); t=np.arange(n+2)
    m[1:]=np.floor(t[1:]/ALPHA).astype(np.int64)+1
    return m

def char_dp(n, wn, twist_mask):
    """twist_mask[t] True -> apply a(H_t) on up-step departing time t."""
    mw=minw_arr(n); W=wn+2
    cnt=np.zeros(W); re=np.zeros(W); im=np.zeros(W)
    cnt[0]=1.0; re[0]=1.0
    for t in range(1,n+1):
        ncnt=np.zeros(W); nre=np.zeros(W); nim=np.zeros(W)
        posln2=(t-1)*math.log(2.0)  # departure time pos = t-1
        # vectorized over w
        w=np.arange(W)
        valid=(w>=mw[t])
        # stay: w -> w (no twist)
        ncnt+=np.where(valid,cnt*(1-rho),0.0)
        nre+=np.where(valid,re*(1-rho),0.0)
        nim+=np.where(valid,im*(1-rho),0.0)
        # up: w -> w+1 with twist if mask[t-1]
        # new index w+1 gets cnt[w]*rho*phase
        src=slice(0,W-1); dst=slice(1,W)
        if twist_mask[t-1]:
            H=ALPHA*w[:-1]-(t-1)
            ang=-TWOPI*np.exp(-H*math.log(2.0))/27.0
            ca=np.cos(ang); sa=np.sin(ang)
            fr=re[:-1]*ca-im[:-1]*sa
            fi=re[:-1]*sa+im[:-1]*ca
            ncnt[1:]+=cnt[:-1]*rho
            nre[1:]+=fr*rho
            nim[1:]+=fi*rho
        else:
            ncnt[1:]+=cnt[:-1]*rho
            nre[1:]+=re[:-1]*rho
            nim[1:]+=im[:-1]*rho
        # apply validity to up-targets: target w+1 must be >= mw[t]
        bad=(np.arange(1,W)<mw[t])
        ncnt[1:][bad]=0.0; nre[1:][bad]=0.0; nim[1:][bad]=0.0
        cnt,re,im=ncnt,nre,nim
    C=cnt[wn]; D=re[wn]+1j*im[wn]
    return D/C

if __name__=='__main__':
    n=int(sys.argv[1]); wn=int(sys.argv[2])
    mode=sys.argv[3] if len(sys.argv)>3 else 'all'
    if mode=='all':
        mask=[True]*n
    elif mode.startswith('edge'):
        T=int(mode[4:])
        mask=[(t<T or t>=n-T) for t in range(n)]
    elif mode.startswith('mid'):
        T=int(mode[3:])
        mask=[(T<=t<n-T) for t in range(n)]
    val=char_dp(n,wn,mask)
    print(f'n={n} w0={wn} mode={mode}: E[F_S]={val:.6f}  |.|={abs(val):.4f} arg/pi={math.atan2(val.imag,val.real)/math.pi:.4f}')
