"""Verify upper bound u_n(x) <= P(T_{B(x)}>n) ~ B*q_n, and the identity
u_n(x) = P(T_{M(x)}>n)  (survival iff height-crossing epoch time > n).

Inter-arrival law: tau = T_1 first descending ladder epoch,
P(tau=t) = q_{t-1}-q_t,  P(tau>t)=q_t (q from killed DP, x=0).
T_B = sum of B iid tau  ->  P(T_B>n) by B-fold convolution (FFT) or MC.
"""
import math, numpy as np, sys, time

ALPHA=math.log2(3.0); rho=1.0/ALPHA

def killed_q(N):
    q=np.empty(N+1); q[0]=1.0
    dist=np.array([1.0])
    for t in range(1,N+1):
        nd=np.empty(t+1)
        nd[0]=(1-rho)*dist[0]
        nd[1:t]=rho*dist[0:t-1]+(1-rho)*dist[1:t]
        nd[t]=rho*dist[t-1]
        b=int(math.floor(t*rho))+1
        if b>0: nd[:b]=0.0
        dist=nd; q[t]=dist.sum()
    return q

def tau_pmf(q, N):
    """P(tau=t) for t=1..N from q (P(tau>t)=q_t). Returns pmf[1..N], tail=q_N."""
    pmf=np.zeros(N+1)
    pmf[1:]=q[:-1]-q[1:]   # q_{t-1}-q_t
    # mass beyond N: q_N (P(tau>N)=q_N)
    return pmf, q[N]

def conv_pow_tail(pmf, B, N, tail_mass):
    """P(T_B > N) where T_B=sum of B iid tau, tau pmf on 1..N-1 + tail.
    Compute distribution of T_B on 0..N via repeated FFT convolution,
    treating 'tail' (tau>N) as absorbing -> contributes to T_B>N always.
    Simpler: MC-free approach - compute pmf of T_B truncated, add tail prob.
    Here: exact convolution of the pmf part; any draw with a tail component
    gives T_B = (finite part) + (>=1 tail draws each >N-1)... approximate by
    noting tail draws are huge (>N) so T_B>N iff >=1 tail draw OR finite sum>N.
    """
    # pmf array index = tau value (1..N); include index N. Values tau>N are
    # the 'tail' mass q_N (each such draw forces T_B>N for B>=1).
    f=pmf[:N+1].copy()
    f[0]=0.0
    # normalize: sum f = 1 - q_N = P(tau<=N-1)... actually pmf sums to 1-q_N
    p_tail=tail_mass
    # T_B>N probability = 1 - P(all B draws <=N-1 AND sum<=N)
    # = 1 - P(T_B^{finite} <= N) where T_B^{finite} uses pmf conditioned? No:
    # draws are iid with P(tau<=N-1)=1-p_tail. T_B>N iff (>=1 tail draw) or
    # (all finite and sum>N).  >=1 tail draw prob = 1-(1-p_tail)^B.
    # all-finite-and-sum>N: convolution of f/(1-p_tail) B times, times (1-p_tail)^B.
    # But 'finite' pmf f is unnormalized (sums to 1-p_tail).
    # conv of unnormalized f B times gives P(T_B=t, all finite) directly.
    nfft=1
    while nfft < 4*N: nfft*=2
    F=np.fft.rfft(f,nfft)
    FB=F**B
    conv=np.fft.irfft(FB,nfft)[:N+1]
    p_finite_le_N=float(conv[:N+1].sum())   # P(T_B<=N, all draws finite)
    # P(T_B<=N) = p_finite_le_N  (tail draws => T_B>N since each tail>N-1>=N/2... 
    # careful: tail draw tau>N means tau>=N+1? P(tau>N)=q_N => tau>N i.e. tau>=N+1.
    # Actually P(tau>t)=q_t so P(tau>N)=q_N, tail values >N. A single tail draw
    # gives T_B > N. Multiple also. So T_B<=N requires ALL draws finite(<=N) AND sum<=N.
    # 'finite' here means tau<=N-1? pmf defined t=1..N-1 via q_{t-1}-q_t, plus
    # P(tau=N)=q_{N-1}-q_N included at index N. Let me include index N.
    return 1.0 - p_finite_le_N

if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 60000
    t0=time.time()
    q=killed_q(N)
    print('q done',round(time.time()-t0,1))
    pmf,ptail=tau_pmf(q,N)
    print(f'pmf sum={pmf.sum():.6f} (should=1-q_N={1-q[N]:.6f}) tail q_N={ptail:.3e}')
    # check a few P(T_B>n) vs B*q_n
    c=math.exp(0.16793)/math.sqrt(math.pi)
    for B in [5,10,25,50,100]:
        ptb=conv_pow_tail(pmf,B,N,ptail)
        print(f'B={B:4d}: P(T_B>{N})={ptb:.5e}   B*q_N={B*q[N]:.5e}  ratio={ptb/(B*q[N]):.4f}')
