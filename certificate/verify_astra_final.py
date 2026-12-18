"""eq(27) pure combinatorial test on synthetic words + min_r k^{3/2} correction test."""
import random, math
from math import gcd

def P_word(w):
    q=sum(w); total=0; l=0
    for t in range(len(w)):
        if w[t]==1: l+=1; total += 2**t * 3**(q-l)
    return total,q

print('--- eq(27) on synthetic words: D(rot) =?= 3^b/2 D mod Delta ---')
random.seed(1)
ok=0; tot=0
for trial in range(300):
    k=random.randint(5,30)
    q=random.randint(1,k-1)
    pos=random.sample(range(k),q)
    w=[1 if t in pos else 0 for t in range(k)]
    Delta=2**k-3**q
    if Delta<=0 or Delta%2==0: continue
    tot+=1
    inv2k=pow(2,-k,Delta)
    P,_=P_word(w); D=(inv2k*P)%Delta
    wr=w[1:]+w[:1]; b=w[0]
    Pr,_=P_word(wr); Dr=(inv2k*Pr)%Delta
    inv2=(Delta+1)//2
    pred=(pow(3,b,Delta)*inv2*D)%Delta
    if Dr==pred: ok+=1
print(f'  eq27 holds: {ok}/{tot}')

print()
print('--- min_r growth: exponential vs exponential*k^{3/2} ---')
# record data from STAR_MINR / scans: (N, min_r) record transitions
recs = [(27, 41), (33, 67), (41, 109), (49, 165), (57, 281), (63, 385), (71, 705), (79, 1655),
        (89, 2971), (101, 6493), (113, 16561), (129, 40841), (149, 92927), (173, 626331),
        (203, 1371359), (233, 3267071), (265, 6635509), (292, 26716671), (318, 38631091),
        (349, 55047773), (376, 217740015), (407, 374406907), (447, 12235060455), (547, 898696369947)]
# fit log2 min_r = c*N vs log2 min_r = c*N + 1.5*log2(N) + c0 -- compare residuals
import numpy as np
N = np.array([r[0] for r in recs], float)
Y = np.array([math.log2(r[1]) for r in recs], float)
# model A: pure exponential
A1 = np.vstack([N, np.ones_like(N)]).T
cA, resA, *_ = np.linalg.lstsq(A1, Y, rcond=None)
predA = A1@cA; ssA = np.sum((Y-predA)**2)
# model B: exponential + 1.5 log2 N term
B1 = np.vstack([N, 1.5*np.log2(N), np.ones_like(N)]).T
cB, resB, *_ = np.linalg.lstsq(B1, Y, rcond=None)
predB = B1@cB; ssB = np.sum((Y-predB)**2)
print(f'  pure exp:       slope={cA[0]:.4f} const={cA[1]:.2f} SSE={ssA:.2f}')
print(f'  exp*k^1.5:      slope={cB[0]:.4f} const={cB[1]:.2f} SSE={ssB:.2f}  (coeff of log-term fixed 1.5)')
# free the log exponent
B2 = np.vstack([N, np.log2(N), np.ones_like(N)]).T
cB2, *_ = np.linalg.lstsq(B2, Y, rcond=None)
predB2 = B2@cB2; ssB2 = np.sum((Y-predB2)**2)
print(f'  exp*k^t free t: slope={cB2[0]:.4f} t={cB2[1]:.3f} SSE={ssB2:.2f}')
print(f'  GPT prediction: polynomial factor k^{3/2} (t=1.5) from M_k ~ k^{{-3/2}} e^{{H k}} cone count')
