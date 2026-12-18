import numpy as np, math, time, sys
rho=1.0/math.log2(3.0); q_up=rho; q_stay=1-rho
T=int(sys.argv[1]) if len(sys.argv)>1 else 600000
T0=int(sys.argv[2]) if len(sys.argv)>2 else 300000
dist=np.array([1.0]); S1=S2=M=0.0
tail=[]  # (t, flux, h, h2contrib)
t0=time.time()
for t in range(0,T):
    Mt=int(math.floor(t*rho)); M2=int(math.floor((t+1)*rho))
    nd=np.zeros(M2+1); ms=min(M2,Mt)
    nd[:ms+1]+=q_stay*dist[:ms+1]
    mu=min(M2,Mt+1); nd[1:mu+1]+=q_up*dist[:mu]
    if M2==Mt:
        flux=q_up*dist[Mt]
        if flux>0:
            h=(Mt+1)-(t+1)*rho
            S1+=flux*h; S2+=flux*h*h; M+=flux
            if t+1>T0: tail.append((t+1,flux,h))
    dist=nd
    if (t+1)%100000==0: print('t=%d S1=%.8f S2=%.8f unabs=%.3e %.0fs'%(t+1,S1,S2,dist.sum(),time.time()-t0),flush=True)
np.save('audit_tail.npy',np.array(tail))
print('done T=%d S1=%.8f S2=%.8f tailpts=%d'%(T,S1,S2,len(tail)))
