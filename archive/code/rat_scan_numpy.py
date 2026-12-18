"""Numpy reference implementation of the rationalized convergent scan —
replaces the corrupted C++ scanner beyond length ~30000.
Exact replication of the parameterized rational scanner semantics:
  increments 2^{-(P w - Q pos)/Q}, rotation angle -2pi*increment/27,
  positivity w >= minw[pos] exact integers from input file.
Usage: python rat_scan_numpy.py P Q input.txt out.csv [maxpos]
"""
import numpy as np, sys, time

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
print(f'rat-scan-numpy P={P} Q={Q}: maxLen {maxLen} rows {nr} — running to pos {maxpos}')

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
cnt=np.zeros(W); re=np.zeros(W); im=np.zeros(W)
cnt[0]=1.0; re[0]=1.0
t0=time.time()
out=open(outcsv,'w')
out.write('length,gap_sum,prefix_length,prefix_weight,char_real,char_imag,char_abs,phase_over_pi,exact_weight_probability\n')
nwritten=0
for pos in range(maxpos):
    npos=pos+1
    mwv=minw[npos] if npos<len(minw) else 0
    ncnt=np.zeros(W); nre=np.zeros(W); nim=np.zeros(W)
    active=cnt!=0.0
    ms=active&(warr>=mwv)
    ncnt[ms]+=cnt[ms]; nre[ms]+=re[ms]; nim[ms]+=im[ms]
    srcmask=active&(warr+1>=mwv)
    srcw=warr[srcmask]
    if len(srcw):
        # increment 2^{-(P w - Q pos)/Q} — depends on source weight w and pos
        h=P*srcw-Q*pos
        incr=np.exp(-h*ln2/Q)
        angle=-twopi*incr/27.0
        ca=np.cos(angle); sa=np.sin(angle)
        fr=re[srcw]; fi=im[srcw]; c=cnt[srcw]
        ncnt[srcw+1]+=c
        nre[srcw+1]+=fr*ca-fi*sa
        nim[srcw+1]+=fr*sa+fi*ca
    total=ncnt.sum()
    inv=1.0/total if total else 0.0
    cnt=ncnt*inv; re=nre*inv; im=nim*inv
    if npos in targets:
        for k,s,d in targets[npos]:
            w0=d-2
            prob=cnt[w0]
            if prob==0:
                out.write(f'{k},{s},{npos},{w0},nan,nan,nan,nan,0\n')
            else:
                cr=re[w0]/prob; ci=im[w0]/prob
                caa=np.hypot(cr,ci); ph=np.arctan2(ci,cr)/np.pi
                out.write(f'{k},{s},{npos},{w0},{cr:.15g},{ci:.15g},{caa:.15g},{ph:.15g},{prob:.15g}\n')
            nwritten+=1
    if npos%10000==0:
        print(f'  pos {npos}/{maxpos} ({time.time()-t0:.0f}s)',flush=True)
out.close()
print(f'done in {time.time()-t0:.0f}s — {nwritten} rows -> {outcsv}')
