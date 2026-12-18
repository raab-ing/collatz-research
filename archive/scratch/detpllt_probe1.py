"""detpllt_probe1.py — record-freezing of deadlines E_v.

Hypothesis: at records (k,d), E_v = min(ceil(k(v-1)/d),L) equals the FIXED
Beatty sequence E*_v = ceil(alpha*(v-1)) (alpha=log2 3) up to O(1) defect
positions, because k/d -> alpha with defect delta=k-d*alpha = O(1/d).
Check: count positions where E_v != E*_v (clamped tail excluded), and see
how defects depend on the record.
"""
import math, json

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO
recs=json.load(open('det_records_kd.json'))

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=(k*(v-1)+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def Estar_list(m,Lstar=None):
    # ideal Beatty deadlines ceil(alpha*(v-1)); cap at +inf (no clamp)
    return [max(1,math.ceil(ALPHA*(v-1)-1e-12)) for v in range(1,m+1)]

print("k d s | m | #E!=E* | defect positions (v, E, E*) | delta=k-d*alpha")
for k,d in recs[:15]:
    for s in [3,5,7]:
        L=k-1-s; m=d-2
        E=E_list(k,d,L,m); Es=Estar_list(m)
        diffs=[(v+1,E[v],Es[v]) for v in range(m) if E[v]!=Es[v]]
        delta=k-d*ALPHA
        # also compare E vs ceil(alpha(v-1)) computed exactly
        print(f"{k} {d} {s} | {m} | {len(diffs)} | {diffs[:8]} | delta={delta:.5f}")
