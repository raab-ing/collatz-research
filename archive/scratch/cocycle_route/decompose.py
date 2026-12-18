"""Drift / new-position decomposition of E[Y] between consecutive records.

For (L1,w01) -> (L2,w02) at fixed gap s (same record column k,d; L=k-1-s,w0=d-2):
  net    = M2 - M1
  drift  = sum_{p=1..L1} (prof2[p] - prof1[p])     (shared positions)
  newpos = sum_{p=L1+1..L2} prof2[p]             (new positions)
  net = drift + newpos  (exact, since M = sum_p prof[p])
"""
import json, time, sys
from fractions import Fraction
from exact_dp import minw_list, forward, backward, profile, upper_records_dmax

def compute(L,w0):
    """Return dict with C, M(Fraction), prof list of Fractions (index p=1..L)."""
    mw=minw_list(L)
    F,G=forward(L,w0,mw)
    C=F[L][w0]
    if C==0: return None
    S=w0+1
    M=Fraction(G[L][w0],(3**S)*C)
    B=backward(L,w0,mw)
    Pnum,den,_=profile(L,w0,mw,F,B)
    prof=[Fraction(Pnum[p],den) for p in range(L+1)]
    return {'L':L,'w0':w0,'C':C,'M':M,'prof':prof[1:],'den':den}

def decompose(r1,r2):
    L1,w01=r1['L'],r1['w0']; L2,w02=r2['L'],r2['w0']
    assert L2>=L1
    drift=Fraction(0); newpos=Fraction(0)
    p1=r1['prof']; p2=r2['prof']
    for i in range(L1):
        drift+=p2[i]-p1[i]
    for i in range(L1,L2):
        newpos+=p2[i]
    net=r2['M']-r1['M']
    check=drift+newpos-net
    return {'L1':L1,'L2':L2,'w01':w01,'w02':w02,
            'net':net,'drift':drift,'newpos':newpos,
            'check':check,'netf':float(net),'driftf':float(drift),'newposf':float(newpos)}

def records_for_s(s,dmax=2000):
    """(L,w0,k,d) for each record at gap s."""
    out=[]
    for k,d in upper_records_dmax(dmax):
        L=k-1-s; w0=d-2
        if L>=1 and 1<=w0<=L:
            out.append((L,w0,k,d))
    return out

if __name__=='__main__':
    s=int(sys.argv[1]) if len(sys.argv)>1 else 3
    dmax=int(sys.argv[2]) if len(sys.argv)>2 else 600
    rows=records_for_s(s,dmax)
    print('s=',s,'records:',[(k,d,L,w) for L,w,k,d in rows])
    cache={}
    results=[]
    for (L,w0,k,d) in rows:
        t=time.time()
        r=compute(L,w0)
        cache[(L,w0)]=r
        print(f'  computed L={L} w0={w0} (k={k},d={d}): M={float(r["M"]):.6f} C~10^{len(str(r["C"]))} ({time.time()-t:.1f}s)',flush=True)
    for i in range(len(rows)-1):
        r1=cache[(rows[i][0],rows[i][1])]; r2=cache[(rows[i+1][0],rows[i+1][1])]
        dec=decompose(r1,r2)
        results.append(dec)
        print(f'L {dec["L1"]}->{dec["L2"]}: net={dec["netf"]:+.6f} drift={dec["driftf"]:+.6f} newpos={dec["newposf"]:+.6f} check={dec["check"]} net/gross={abs(dec["netf"])/(abs(dec["driftf"])+abs(dec["newposf"])):.4f}')
    json.dump([{k:(str(v) if isinstance(v,Fraction) else v) for k,v in dec.items() if k in ('L1','L2','w01','w02','net','drift','newpos','netf','driftf','newposf')} for dec in results],open(f'decomp_s{s}.json','w'),indent=1)
