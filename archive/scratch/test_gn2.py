import sys, math
sys.path.insert(0,'scratch')
from fk_dp import dp_tilted, RHO
# larger L at record lengths, c=1 (S_L ~ 1)
recs = [12079,13133,14187,15241,16295,17349,18403,19457,20511,21565,22619,23673,24727]
out=[]
for L in recs:
    base=int(math.floor(L*RHO)); w0=base+1
    logC,zre,zim,ls=dp_tilted(L,w0)
    g=complex(zre,zim); S=w0-L*RHO
    out.append((L,S,g))
    print(f'L={L} S={S:+.4f} g=({zre:+.6f}{zim:+.6f}i)')
import json
json.dump([[L,S,[g.real,g.imag]] for L,S,g in out],open('scratch/gn_large.json','w'))
