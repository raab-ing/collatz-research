"""Left/right edge twisted expectations E_L[F^l_T], E_L[F^r_T] for T=L/3.
Extrapolate to estimate phi_L, phi_R and the finite-window defect ~ C_h/sqrt(L).
"""
import numpy as np, math, sys, json
sys.path.insert(0,'.')
from b_char_dp import char_dp

cases=[(988,624),(1976,1247),(3000,1893),(3952,2494),(5000,3155),(5751,3629)]
out={}
for n,wn in cases:
    T=n//3
    mask_l=[(t<T) for t in range(n)]          # left third [0,T)
    mask_r=[(t>=n-T) for t in range(n)]       # right third [n-T,n)
    mask_lr=[(t<T or t>=n-T) for t in range(n)]
    vl=char_dp(n,wn,mask_l); vr=char_dp(n,wn,mask_r); vlr=char_dp(n,wn,mask_lr)
    row={'n':n,'w0':wn,'T':T,
         'Fl':str(vl),'Fr':str(vr),'Flr':str(vlr),
         'Fl_abs':abs(vl),'Fr_abs':abs(vr),'Flr_abs':abs(vlr),
         'prod':str(vl*vr)}
    out[str(n)]=row
    print(json.dumps(row),flush=True)
json.dump(out,open('edge_lr_out.json','w'),indent=1)
