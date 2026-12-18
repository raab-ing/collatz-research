# Reconstruct minimal polynomial P(w,y) of G_What(1,1;w) over Q.
# G(w) = sum_p c_p^{(1)} (Dprod*w)^p ;  evaluate at rational w, solve for P.
import mpmath as mp, sys, time
mp.mp.dps=80
rows=[]
for line in open('p4_cseq_mpfr.txt'):
    t=line.split()
    if t: rows.append([mp.mpf(x) for x in t])
P0=len(rows)-1
Dprod=mp.mpf(729)/16
# precompute c_p^{(1)} column
c1=[rows[p][1] for p in range(P0+1)]

def Gval(w):
    z=Dprod*w; tot=mp.mpf(0)
    for p in range(P0,-1,-1): tot=tot*z+c1[p]
    return tot

# w grid: k/6000 for k=1..~110  -> z=k*0.00759 <=0.83
NW=90
wvals=[mp.mpf(k)/6000 for k in range(1,NW+1)]
t0=time.time()
Gv=[Gval(w) for w in wvals]
print('Gvals done',time.time()-t0,flush=True)

def try_poly(dy,dw,use):
    # columns (a,b): a=0..dw (w-power), b=0..dy (y-power), skip (0,0)? keep all, null handles scale
    cols=[(a,b) for a in range(dw+1) for b in range(dy+1)]
    nunk=len(cols)
    M=mp.matrix(len(use),nunk)
    for i,wi in enumerate(use):
        w=wvals[wi]; g=Gv[wi]
        wp=[mp.mpf(1)]
        for a in range(1,dw+1): wp.append(wp[-1]*w)
        gp=[mp.mpf(1)]
        for b in range(1,dy+1): gp.append(gp[-1]*g)
        for j,(a,b) in enumerate(cols): M[i,j]=wp[a]*gp[b]
    # Gram + eigsy smallest eigenvector
    Gm=M.T*M
    try:
        E,V=mp.eigsy(Gm)
    except Exception as e:
        return None,'eigfail'
    v=[V[j,len(E)-1] for j in range(nunk)]  # smallest eigenvalue last? eigsy ascending
    # residual
    r=mp.sqrt(sum((sum(M[i,j]*v[j] for j in range(nunk)))**2 for i in range(len(use))))
    scale=max(abs(x) for x in v)
    return (v,cols,r/scale,E[-1]),None

if __name__=='__main__':
    dy=int(sys.argv[1]) if len(sys.argv)>1 else 6
    dw=int(sys.argv[2]) if len(sys.argv)>2 else 8
    use=list(range(NW))
    res,err=try_poly(dy,dw,use)
    print('dy,dw=',dy,dw,'err=',err)
    if res:
        v,cols,r,emin=res
        print('relres=',mp.nstr(r,4),'mineig=',mp.nstr(emin,4))
        # print coeffs normalized (largest=1)
        mx=max(range(len(v)),key=lambda j:abs(v[j]))
        vn=[x/v[mx] for x in v]
        for j,(a,b) in enumerate(cols):
            if abs(vn[j])>mp.mpf('1e-6'):
                print(f'  w^{a} y^{b}: {mp.nstr(vn[j],12)}')
