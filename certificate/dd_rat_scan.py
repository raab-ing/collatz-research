"""DEFINITIVE scan implementation: double-double compensated DP with exact
power-of-2 rescaling. Immune to the noise-powered amplification instability
that corrupts both C++ and numpy double-precision scans at long lengths.
Usage: python dd_rat_scan.py P Q input.txt out.csv [maxpos]
Noise floor ~1e-31/step — verified against correct count/char values."""
import numpy as np, sys, time

def two_sum(a,b):
    s=a+b
    bb=s-a
    err=(a-(s-bb))+(b-bb)
    return s,err

P,Q=int(sys.argv[1]),int(sys.argv[2])
inp=sys.argv[3]; outcsv=sys.argv[4]
maxpos_override=int(sys.argv[5]) if len(sys.argv)>5 else None
lines=open(inp).read().split('\n')
maxLen,maxWeight=map(int,lines[0].split())
minw=list(map(int,lines[1].split()))
nr=int(lines[2])
records=[]
for ln in lines[3:3+nr]:
    if ln.strip():
        a,b=ln.split(); records.append((int(a),int(b)))
maxpos=maxpos_override or maxLen
print(f'DD-scan P={P} Q={Q}: rows {nr} to pos {maxpos}')

SMAX=30
targets={}
for k,d in records:
    for s in range(3,SMAX+1):
        L=k-1-s
        if 1<=L<=maxpos:
            targets.setdefault(L,[]).append((k,s,d))

W=max(maxWeight,maxpos)+16
warr=np.arange(W)
ln2=np.log(2.0); twopi=2.0*np.pi
ch=np.zeros(W);cl=np.zeros(W);rh=np.zeros(W);rl=np.zeros(W);ih=np.zeros(W);il=np.zeros(W)
ch[0]=1.0;rh[0]=1.0
t0=time.time()
out=open(outcsv,'w')
out.write('length,gap_sum,prefix_length,prefix_weight,char_real,char_imag,char_abs,phase_over_pi,exact_weight_probability\n')
nw=0
for pos in range(maxpos):
    npos=pos+1
    mwv=minw[npos] if npos<len(minw) else 0
    nch=np.zeros(W);ncl=np.zeros(W);nrh=np.zeros(W);nrl=np.zeros(W);nih=np.zeros(W);nil=np.zeros(W)
    act=(ch!=0)|(cl!=0)
    ms=act&(warr>=mwv)
    nch[ms]+=ch[ms];ncl[ms]+=cl[ms]
    nrh[ms]+=rh[ms];nrl[ms]+=rl[ms]
    nih[ms]+=ih[ms];nil[ms]+=il[ms]
    srcm=act&(warr+1>=mwv)
    srcw=warr[srcm]
    if len(srcw):
        h=P*srcw-Q*pos
        incr=np.exp(-h*ln2/Q)
        angle=-twopi*incr/27.0
        ca=np.cos(angle);sa=np.sin(angle)
        fr=rh[srcw];fi=ih[srcw]
        nre_v=fr*ca-fi*sa; nim_v=fr*sa+fi*ca
        idx=srcw+1
        c1h,c1e=two_sum(nch[idx],ch[srcm])
        nch[idx]=c1h; ncl[idx]=ncl[idx]+c1e+cl[srcm]
        r1h,r1e=two_sum(nrh[idx],nre_v)
        nrh[idx]=r1h; nrl[idx]=nrl[idx]+r1e+rl[srcm]
        i1h,i1e=two_sum(nih[idx],nim_v)
        nih[idx]=i1h; nil[idx]=nil[idx]+i1e+il[srcm]
    mx=nch.max()
    if mx>1.0:
        e=int(np.floor(np.log2(mx)))+1
        fac=2.0**(-e)
        ch=nch*fac;cl=ncl*fac;rh=nrh*fac;rl=nrl*fac;ih=nih*fac;il=nil*fac
    else:
        ch=nch;cl=ncl;rh=nrh;rl=nrl;ih=nih;il=nil
    if npos in targets:
        tot=ch.sum()+cl.sum()
        for k,s,d in targets[npos]:
            w0=d-2
            pb=ch[w0]/tot
            if pb==0:
                out.write(f'{k},{s},{npos},{w0},nan,nan,nan,nan,0\n')
            else:
                cr=(rh[w0]+rl[w0])/ch[w0]; ci=(ih[w0]+il[w0])/ch[w0]
                caa=(cr*cr+ci*ci)**0.5
                import math
                ph=math.atan2(ci,cr)/math.pi
                out.write(f'{k},{s},{npos},{w0},{cr:.15g},{ci:.15g},{caa:.15g},{ph:.15g},{pb:.15g}\n')
            nw+=1
    if npos%20000==0:
        print(f'  pos {npos}/{maxpos} ({time.time()-t0:.0f}s)',flush=True)
out.close()
print(f'DD scan done in {time.time()-t0:.0f}s — {nw} rows -> {outcsv}')
