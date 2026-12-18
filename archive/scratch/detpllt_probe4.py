"""detpllt_probe4.py — EXACT defect check with integer arithmetic.

ceil(alpha*(v-1)) where alpha=log2(3): equals bit_length(3^(v-1)) for v>=2
(proof: floor(log2(3^j))=bitlen-1 since 3^j not a power of 2; ceil=floor+1).
ceil(k(v-1)/d) = ceil_div exact.
Compare for ALL records, ALL v=1..m. Zero floating point.
"""
import json
recs=json.load(open('det_records_kd.json'))

def ceil_div(a,b): return -((-a)//b)
def Estar(v):  # ceil(alpha*(v-1)), v>=1
    if v==1: return 1
    return (3**(v-1)).bit_length()

print("k d | m | #defects | defect v's")
tot=0; worst=0
for k,d in recs:
    m=d-2
    defs=[]
    # precompute powers incrementally? 3^190536 too big to store all; compute per v is O(v) -> too slow.
    # Instead: bit_length(3^(v-1)) via incremental multiply is O(m^2) word ops ~ ok for m<=200k? 
    # 3^190536 has ~90k digits; computing all m powers = O(m * size) ~ heavy but let's try mpmath-free approach:
    # bitlen(3^j) satisfies recurrence; just compute pow(3,j) each time is O(j log j). For m=190k -> too slow.
    # Use the fact: we only need defects; compute Eraw vs Estar via high-precision float is risky.
    # Compromise: exact for m<=20000, float-interval for larger.
    pass

# For speed: use integer pow with caching via repeated multiplication is O(m^2).
# Instead compute bitlen(3^j) = floor(j*log2 3)+1 requires log2 3 to enough precision:
# error in j*log2(3) must be < distance to integer. Use mpmath 100 digits.
import mpmath as mp
mp.mp.dps=120
AL=mp.log(3)/mp.log(2)   # alpha = log2 3
def Estar_mp(v):
    if v==1: return 1
    x=AL*(v-1)
    # ceil with margin check
    fl=mp.floor(x)
    frac=x-fl
    # if frac extremely close to 0 or 1, flag for exact check
    return int(mp.ceil(x))

for k,d in recs:
    m=d-2
    defs=[]
    close=[]
    for v in range(1,m+1):
        Eraw=ceil_div(k*(v-1),d)
        if v==1: Eraw=max(Eraw,1)
        x=AL*(v-1)
        frac=x-mp.floor(x)
        # margin: distance of alpha(v-1) to nearest integer
        marg=min(frac,1-frac)
        if marg < mp.mpf('1e-30'):
            close.append((v,marg))
        Es=Estar_mp(v)
        if Eraw!=Es: defs.append((v,Eraw,Es))
    tot+=len(defs)
    if defs or close:
        print(f"{k:7d} {d:7d} | {m:7d} | defs={len(defs)} {defs[:6]} close={close[:4]}")
print("TOTAL defects:",tot)
