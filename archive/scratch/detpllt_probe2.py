"""detpllt_probe2.py — precise defect count: ceil(k(v-1)/d) vs ceil(alpha(v-1)).
No L-clamp. Count interior mismatches over v=1..m for ALL records.
"""
import math, json

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO
recs=json.load(open('det_records_kd.json'))

def ceil_div(a,b): return -((-a)//b)

print("k d | delta=k-d*alpha | #interior defects in v=1..m | defect v's (first 10)")
tot_def=0
for k,d in recs:
    m=d-2
    delta=k-d*ALPHA
    defs=[]
    for v in range(1,m+1):
        Eraw=ceil_div(k*(v-1),d)
        if v==1: Eraw=max(Eraw,1)
        Estar=max(1,math.ceil(ALPHA*(v-1)-1e-9))
        if Eraw!=Estar: defs.append((v,Eraw,Estar))
    tot_def+=len(defs)
    flag=' <<<' if defs else ''
    print(f"{k:7d} {d:7d} | {delta:+.6f} | {len(defs):3d} | {[x[0] for x in defs[:10]]}{flag}")
print("TOTAL interior defects over all records:",tot_def)
