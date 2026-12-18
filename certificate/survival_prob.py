import math, numpy as np, sys, time

alpha = math.log2(3.0); rho = 1.0/alpha
# u_t = #up-steps, u_{t+1}=u_t+1 wp rho, u_t wp 1-rho.
# survive iff u_t >= ceil(t*rho)  (H_t = u*alpha - t > 0)
# P(tau>n) = sum of unnormalized dist at step n.

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
t0 = time.time()
# dist indexed by u, size grows; use full range 0..t
# P_surv[t] recorded
out = open('data/survival_prob.txt', 'w')
dist = np.zeros(2, dtype=np.float64); dist[0] = 1.0  # t=0, u=0
# boundary at t: b_t = ceil(t*rho). u must be >= b_t.
rec = []
for t in range(1, N+1):
    # transition
    new = np.empty(t+1, dtype=np.float64)
    new[0] = (1-rho)*dist[0]
    new[1:t] = rho*dist[0:t-1] + (1-rho)*dist[1:t]
    new[t] = rho*dist[t-1]
    # apply boundary: keep u >= ceil(t*rho)
    b = int(math.ceil(t*rho - 1e-12))
    if b > 0:
        new[:b] = 0.0
    ps = new.sum()
    dist = new
    if t % 500 == 0 or t < 20:
        rec.append((t, ps))
        out.write(f"{t} {ps:.10e}\n"); out.flush()
out.close()
print(f"done N={N} in {time.time()-t0:.1f}s")
# fit tail
arr = np.array(rec)
for i in range(len(arr)-8, len(arr)):
    t, p = arr[i]
    print(f"n={int(t)} P={p:.6e} P*sqrt(n)={p*math.sqrt(t):.4f} P*n^0.5ratio")
