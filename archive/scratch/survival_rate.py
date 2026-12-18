import numpy as np, math
rho=math.log(2)/math.log(3)
# Free survival P(tau>n) for the rho-walk {+ (1-rho) w.p. rho, -rho w.p. 1-rho}, killed <=0
# equivalently w-walk {0,+1} w.p. rho, boundary w_t > t*rho  (stay positive)
# Do DP on w-coordinate: positions w, killed if w <= t*rho. Track survival prob.
# P(tau>n) = sum over surviving paths of rho^w (1-rho)^(n-w)
N=4000
dp=np.zeros(N+2); dp[0]=1.0  # w=0 at t=0
surv=[]
for t in range(1,N+1):
    thr=t*rho
    nd=np.zeros(N+2)
    # stay: w->w prob (1-rho); up: w->w+1 prob rho
    # path survives step t if new w > t*rho
    # from w, stay->w (need w>thr), up->w+1 (need w+1>thr)
    # vectorize: nd[w] += dp[w]*(1-rho) [stay, w survives] + dp[w-1]*rho [up from w-1]
    # stay contribution: for w>thr
    widx=np.arange(N+2)
    stay_ok = widx > thr
    nd += dp*(1-rho)*stay_ok
    # up: from w-1 to w, need w>thr
    nd[1:] += dp[:-1]*rho
    nd[nd<0]=0
    # zero out non-surviving
    nd[widx<=thr]=0
    dp=nd
    s=dp.sum()
    surv.append(s)
    if t in (500,1000,2000,4000):
        print(f"n={t}: P(tau>n)={s:.6e}, P*sqrt(n)={s*math.sqrt(t):.6f}")
# fit convergence rate of P*sqrt(n) -> const
arr=np.array(surv)
ns=np.arange(1,N+1)
for n0 in (500,1000,2000):
    vals=arr[n0-1:]*np.sqrt(ns[n0-1:])
    # estimate drift: difference between consecutive checkpoints
print("P*sqrt(n) at n=4000:", arr[-1]*math.sqrt(N))
