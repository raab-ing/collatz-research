"""Numba-JIT DD-precision scan for the IRRATIONAL certificate object.

Faithful port of dd_irr_scan.py: same compensated (double-double) arithmetic,
same irrational twist incr=exp(pos*ln2 - w*ln3), same power-of-2 rescaling.
~10-50x faster than the numpy version (no per-step allocation, fused loops).

Usage: python dd_irr_scan_numba.py input.txt out.csv [maxpos]
Validation: must reproduce dd_irr_scan.py / certified CSV to ~1e-15.
"""
import numpy as np, sys, time, math
from numba import njit

LN2=math.log(2.0); LN3=math.log(3.0); TWOPI=2.0*math.pi
SMAX=30

@njit(cache=True)
def two_sum(a,b):
    s=a+b; bb=s-a; err=(a-(s-bb))+(b-bb); return s,err

@njit(cache=True)
def scan_step(pos, mwv, W, warr, ch,cl,rh,rl,ih,il, nch,ncl,nrh,nrl,nih,nil):
    """One DP step pos->npos=pos+1. Returns nothing; fills nch..nil.
    Arrays ch..ih are current (size W), nch..nil next (size W, zeroed by caller
    only where needed -- we fully overwrite active region)."""
    # We must zero next arrays first for lanes that receive nothing.
    for i in range(W):
        nch[i]=0.0;ncl[i]=0.0;nrh[i]=0.0;nrl[i]=0.0;nih[i]=0.0;nil[i]=0.0
    for w in range(W):
        cv=ch[w]; lv=cl[w]
        if cv==0.0 and lv==0.0:
            continue
        # stay branch: w->w survives iff w>=mwv
        if w>=mwv:
            nch[w]+=cv; ncl[w]+=lv
            nrh[w]+=rh[w]; nrl[w]+=rl[w]
            nih[w]+=ih[w]; nil[w]+=il[w]
        # up branch: w->w+1 survives iff w+1>=mwv (and w+1<W)
        w1=w+1
        if w1<W and w1>=mwv:
            # twist: incr=exp(pos*ln2 - w*ln3); angle=-twopi*incr/27
            incr=math.exp(pos*LN2 - w*LN3)
            ang=-TWOPI*incr/27.0
            ca=math.cos(ang); sa=math.sin(ang)
            fr=rh[w]; fi=ih[w]
            nre=fr*ca-fi*sa; nim=fr*sa+fi*ca
            # count: two_sum into nch[w1]
            s,e=two_sum(nch[w1],cv)
            nch[w1]=s; ncl[w1]=ncl[w1]+e+lv
            s,e=two_sum(nrh[w1],nre)
            nrh[w1]=s; nrl[w1]=nrl[w1]+e+rl[w]
            s,e=two_sum(nih[w1],nim)
            nih[w1]=s; nil[w1]=nil[w1]+e+il[w]

@njit(cache=True)
def rescale_findmax(nch):
    mx=0.0
    for i in range(nch.shape[0]):
        if nch[i]>mx: mx=nch[i]
    return mx

@njit(cache=True)
def apply_rescale(ch,cl,rh,rl,ih,il,e):
    fac=2.0**(-e)
    for i in range(ch.shape[0]):
        ch[i]*=fac;cl[i]*=fac;rh[i]*=fac;rl[i]*=fac;ih[i]*=fac;il[i]*=fac

def main():
    inp=sys.argv[1]; outcsv=sys.argv[2]
    maxpos_override=int(sys.argv[3]) if len(sys.argv)>3 else None
    lines=open(inp).read().split('\n')
    maxLen,maxWeight=map(int,lines[0].split())
    minw=np.array(list(map(int,lines[1].split())),dtype=np.int64)
    nr=int(lines[2])
    records=[]
    for ln in lines[3:3+nr]:
        if ln.strip():
            a,b=ln.split(); records.append((int(a),int(b)))
    maxpos=maxpos_override or maxLen
    # build targets: npos -> list of (k,s,d)
    from collections import defaultdict
    tg=defaultdict(list)
    for k,d in records:
        for s in range(3,SMAX+1):
            L=k-1-s
            if 1<=L<=maxpos: tg[L].append((k,s,d))
    W=max(int(maxWeight),maxpos)+16
    warr=np.arange(W,dtype=np.int64)
    ch=np.zeros(W);cl=np.zeros(W);rh=np.zeros(W);rl=np.zeros(W);ih=np.zeros(W);il=np.zeros(W)
    ch[0]=1.0;rh[0]=1.0
    nch=np.zeros(W);ncl=np.zeros(W);nrh=np.zeros(W);nrl=np.zeros(W);nih=np.zeros(W);nil=np.zeros(W)
    out=open(outcsv,'w')
    out.write('length,gap_sum,prefix_length,prefix_weight,char_real,char_imag,char_abs,phase_over_pi,exact_weight_probability\n')
    t0=time.time(); nw=0
    # warmup compile on tiny W? arrays fixed W; compile happens on first call
    for pos in range(maxpos):
        npos=pos+1
        mwv=int(minw[npos]) if npos<len(minw) else 0
        scan_step(pos,mwv,W,warr,ch,cl,rh,rl,ih,il,nch,ncl,nrh,nrl,nih,nil)
        # rescale
        mx=rescale_findmax(nch)
        if mx>1.0:
            e=int(math.floor(math.log2(mx)))+1
            # swap into current via apply to next then copy? simpler: rescale next, then swap refs
            fac=2.0**(-e)
            for i in range(W):
                nch[i]*=fac;ncl[i]*=fac;nrh[i]*=fac;nrl[i]*=fac;nih[i]*=fac;nil[i]*=fac
        # swap current<->next
        ch,cl,rh,rl,ih,il,nch,ncl,nrh,nrl,nih,nil = nch,ncl,nrh,nrl,nih,nil,ch,cl,rh,rl,ih,il
        if npos in tg:
            tot=0.0
            for i in range(W): tot+=ch[i]+cl[i]
            for k,s,d in tg[npos]:
                w0=d-2
                if 0<=w0<W:
                    pb=ch[w0]/tot if tot else 0.0
                    if pb==0.0:
                        out.write(f'{k},{s},{npos},{w0},nan,nan,nan,nan,0\n')
                    else:
                        cr=(rh[w0]+rl[w0])/ch[w0]; ci=(ih[w0]+il[w0])/ch[w0]
                        caa=(cr*cr+ci*ci)**0.5
                        ph=math.atan2(ci,cr)/math.pi
                        out.write(f'{k},{s},{npos},{w0},{cr:.15g},{ci:.15g},{caa:.15g},{ph:.15g},{pb:.15g}\n')
                    nw+=1
        if npos%50000==0:
            print(f'  pos {npos}/{maxpos} ({time.time()-t0:.0f}s)',flush=True)
    out.close()
    print(f'DD-numba scan done {time.time()-t0:.0f}s — {nw} rows -> {outcsv}')

if __name__=='__main__':
    main()
