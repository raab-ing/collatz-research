"""Independent numpy implementation of the memory-family scan DP — certificate integrity check.
Replicates cst_memory_family_scan.cpp semantics exactly but with a fully independent
arithmetic path (vectorized lane ops). Compares against the certified scan CSV row-by-row.
If the scanner's count/complex DP suffers amplification-driven corruption below k=24727,
this cross-check sees it."""
import numpy as np, time, sys, csv

inp = sys.argv[1] if len(sys.argv)>1 else "data/memory-family-input-cert.txt"
ref_csv = sys.argv[2] if len(sys.argv)>2 else "data/cst-memory-family-scan-cert.csv"
out_csv = "data/cst-scan-numpy-crosscheck.csv"

lines=open(inp).read().split('\n')
maxLen,maxWeight=map(int,lines[0].split())
minw=list(map(int,lines[1].split()))
nr=int(lines[2])
records=[]
for ln in lines[3:3+nr]:
    a,b=ln.split()
    records.append((int(a),int(b)))
print(f'input: maxLen {maxLen} maxWeight {maxWeight} rows {nr}')

SMAX=30
targets={}
for k,d in records:
    for s in range(3,SMAX+1):
        L=k-1-s
        if 1<=L<=maxLen:
            targets.setdefault(L,[]).append((k,s,d))

W=maxWeight+2
warr=np.arange(W)
ln2=np.log(2.0); ln3=np.log(3.0); twopi=2.0*np.pi
cnt=np.zeros(W); re=np.zeros(W); im=np.zeros(W)
cnt[0]=1.0; re[0]=1.0

t0=time.time()
rows_out=[]
for pos in range(maxLen):
    npos=pos+1
    mwv=minw[npos]
    ncnt=np.zeros(W); nre=np.zeros(W); nim=np.zeros(W)
    active=cnt!=0.0
    # stay branch
    ms=active&(warr>=mwv)
    ncnt[ms]+=cnt[ms]; nre[ms]+=re[ms]; nim[ms]+=im[ms]
    # increment branch: target nw=w+1 valid iff nw<=maxWeight and nw>=mwv
    srcw=warr[active&(warr+1<=maxWeight)&(warr+1>=mwv)]
    if len(srcw):
        posln2=pos*ln2
        incr=np.exp(posln2-srcw*ln3)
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
            cr=re[w0]/prob; ci=im[w0]/prob
            ca2=np.hypot(cr,ci)
            rows_out.append((k,s,npos,w0,cr,ci,ca2,prob))
    if npos%5000==0:
        print(f'  pos {npos} ({time.time()-t0:.0f}s)',flush=True)

print(f'DP complete in {time.time()-t0:.0f}s — {len(rows_out)} output rows')

# compare against reference scan
ref={}
with open(ref_csv) as f:
    for row in csv.DictReader(f):
        key=(int(row['length']),int(row['gap_sum']))
        ref[key]=row
maxd_cr=maxd_ci=maxd_prob=0.0; worst=None; ncomp=0; nmiss=0
big=[]
for k,s,npos,w0,cr,ci,ca2,prob in rows_out:
    key=(k,s)
    if key not in ref: nmiss+=1; continue
    r=ref[key]
    try:
        rcr=float(r['char_real']); rci=float(r['char_imag']); rp=float(r['exact_weight_probability'])
    except ValueError:
        continue
    ncomp+=1
    dcr=abs(cr-rcr); dci=abs(ci-rci); dp=abs(prob-rp)
    if dcr>maxd_cr or dci>maxd_ci:
        if max(dcr,dci)>max(maxd_cr,maxd_ci): worst=(k,s,npos,cr,rcr,ci,rci,prob,rp)
    maxd_cr=max(maxd_cr,dcr); maxd_ci=max(maxd_ci,dci); maxd_prob=max(maxd_prob,dp)
    if max(dcr,dci)>1e-9:
        big.append((k,s,npos,dcr,dci,dp))
import json as _json
ok = ncomp>800 and max(maxd_cr,maxd_ci)<1e-9
_json.dump({"rows_compared":int(ncomp),"max_dreal":float(maxd_cr),"max_dimag":float(maxd_ci),
            "max_dprob":float(maxd_prob),"integrity_ok":bool(ok)},
           open('data/certificate-crosscheck.json','w'),indent=1)
print(f'compared {ncomp} rows ({nmiss} missing in reference)')
print(f'max |dreal| {maxd_cr:.3e}   max |dimag| {maxd_ci:.3e}   max |dprob| {maxd_prob:.3e}')
if worst:
    k,s,npos,cr,rcr,ci,rci,prob,rp=worst
    print(f'worst row k={k} s={s} pos={npos}: numpy ({cr:.10e},{ci:.10e}) prob {prob:.6e}')
    print(f'                          scan ({rcr:.10e},{rci:.10e}) prob {rp:.6e}')
print(f'rows disagreeing beyond 1e-9: {len(big)}')
for k,s,npos,dcr,dci,dp in big[:15]:
    print(f'   k={k} s={s} pos={npos}: dreal {dcr:.2e} dimag {dci:.2e} dprob {dp:.2e}')

print("CROSSCHECK:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
