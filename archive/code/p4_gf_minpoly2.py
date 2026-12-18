# Reconstruct P(w,y) for G_What(1,1;w)=sum_p c_p^{(1)} (Dprod w)^p near edge.
import mpmath as mp, sys, time
mp.mp.dps=90
rows=[]
for line in open('p4_cseq_mpfr.txt'):
    t=line.split()
    if t: rows.append([mp.mpf(x) for x in t])
P0=len(rows)-1
c1=[rows[p][1] for p in range(P0+1)]
Dprod=mp.mpf(729)/16
def G1(w):
    z=Dprod*w; tot=mp.mpf(0)
    for p in range(P0,-1,-1): tot=tot*z+c1[p]
    return tot
# w grid near edge: k/6000, k=30..115 -> w=0.005..0.01917 (edge 0.0219)
NW=86
wvals=[mp.mpf(k)/6000 for k in range(30,30+NW)]
t0=time.time()
Gv=[G1(w) for w in wvals]
print('Gvals',time.time()-t0,'w range',mp.nstr(wvals[0],4),mp.nstr(wvals[-1],4),'G range',mp.nstr(Gv[0],6),mp.nstr(Gv[-1],6),flush=True)
import pickle
pickle.dump({'w':[str(x) for x in wvals],'G':[mp.nstr(x,80) for x in Gv]},open('p4_g1vals.pkl','wb'))
