"""detpllt_probe7.py — (a) tail length F_s = #{v<=m: ceil(alpha(v-1))>L} per s;
(b) single +-1 defect sensitivity of C (sigma DP, small records)."""
import math, json
RHO=math.log(2)/math.log(3); ALPHA=math.log(3)/math.log(2)
recs=json.load(open('det_records_kd.json'))

def Estar(v):
    if v==1: return 1
    # bitlen(3^(v-1)) exact for v-1 not huge; use mpmath-free: alpha*(v-1) float ok for probe
    return math.ceil(ALPHA*(v-1)-1e-9)

# use a mid record (k=5755,d=3631) and (k=8917,d=5626)
for k,d in [(5755,3631),(8917,5626),(24727,15601)]:
    print(f"--- record ({k},{d})")
    for s in range(3,16):
        L=k-1-s; m=d-2
        F=sum(1 for v in range(2,m+1) if Estar(v)>L)  # unclamped Beatty exceeds L
        # also exact: positions v where E*_v>L i.e. ceil(alpha(v-1))>L
        print(f"  s={s:2d} L={L} F_tail={F}", end="")
        if s%4==0: print()
    print()
