"""detpllt_probe3.py — verify C(m,s) with FIXED Beatty environment == record C.

Frozen environment: E*_v = min(ceil(alpha*(v-1)), L)  -- record-independent.
Compare sigma-chain count under E* vs under record E on all records.
Also extract tail length F_s = #{v<=m : ceil(alpha(v-1)) > L}.
"""
import math, json

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO
recs=json.load(open('det_records_kd.json'))

def ceil_div(a,b): return -((-a)//b)

def E_rec(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=ceil_div(k*(v-1),d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def E_fixed(L,m):
    E=[]
    for v in range(1,m+1):
        Dv=max(1,math.ceil(ALPHA*(v-1)-1e-9))
        E.append(min(Dv,L))
    return E

def sigma_count_from_E(E):
    m=len(E)
    f={0:1}
    for v in range(1,m):
        gv=E[v]-E[v-1]
        if gv<0: return -1
        maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1); c=suff[lo]
            if c: nf[sp]=c
        f=nf
        if not f: break
    return sum(f.values())

print("k d s | m L | F_tail | C_rec == C_fixed ?")
allok=True
for k,d in recs:
    for s in [3,4,5,6,7,8,10,12,15]:
        L=k-1-s; m=d-2
        if L<=0 or m<=1 or m>L: continue
        E1=E_rec(k,d,L,m); E2=E_fixed(L,m)
        F=sum(1 for v in range(m) if math.ceil(ALPHA*v-1e-9)>L)  # E*_{v+1}>L count approx
        # exact tail: positions where fixed-min differs from unclamped
        c1=sigma_count_from_E(E1); c2=sigma_count_from_E(E2)
        ok=(c1==c2)
        if not ok: allok=False
        if s in (3,5,7,10,15) or not ok:
            print(f"{k:7d} {d:7d} {s:2d} | {m:6d} {L:7d} | tailraw={F:2d} | C_rec={c1} C_fix={c2} {'OK' if ok else '*** MISMATCH ***'}")
print("ALL MATCH" if allok else "MISMATCHES FOUND")
