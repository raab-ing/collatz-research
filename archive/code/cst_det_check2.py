import numpy as np, math, time, sys, json

mu = 1.9311390062938603; t_c = 1.0/mu
P, Q = 19, 12
H   = int(sys.argv[1]) if len(sys.argv)>1 else 36
M   = int(sys.argv[2]) if len(sys.argv)>2 else 1600
N   = int(sys.argv[3]) if len(sys.argv)>3 else 40000
F   = list(range(1, H+7)); nf=len(F)
w   = {j: np.exp(-2j*np.pi*(2.0**(-j/Q))/27.0) for j in range(0,H)}
U = np.zeros((M+2,nf))
for s,j in enumerate(F): U[j,s]=1.0
S = U.copy()
chk = N//2
dets=[]
t0=time.time()
for n in range(1,N+1):
    NU=np.zeros((M+2,nf))
    NU[1:M-11]+=U[13:M+1]
    NU[8:M+1] +=U[1:M-6]
    U=NU/mu; S+=U
    if n==chk:
        G=np.array([[S[i,F.index(j)] for j in F] for i in F])
        D=np.zeros((nf,nf),dtype=complex)
        for j in range(1,H):
            if j+7 in F and j in F: D[F.index(j+7),F.index(j)]=t_c*(w[j]-1)
        dets.append(np.linalg.det(np.eye(nf)-G@D))
G=np.array([[S[i,F.index(j)] for j in F] for i in F])
D=np.zeros((nf,nf),dtype=complex)
for j in range(1,H):
    if j+7 in F and j in F: D[F.index(j+7),F.index(j)]=t_c*(w[j]-1)
det=np.linalg.det(np.eye(nf)-G@D)
print('H=%d M=%d N=%d  det(N/2)=%s  det(N)=%s  |det|=%.4f  (%.0fs)'%(
    H,M,N,dets[0],det,abs(det),time.time()-t0))
