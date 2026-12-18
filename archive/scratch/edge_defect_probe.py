"""Edge vs middle twisted expectations for the pinned bridge.
E[e^{-i theta Y_S}] for S = edges (two thirds) / middle third / all.
Compare edge expectation to L_s (meander product) -> C_h empirical.
"""
import numpy as np, math, sys, json
sys.path.insert(0,'.')
from b_char_dp import char_dp

cases=[(988,624),(1976,1247),(3000,1893),(3952,2494),(5000,3155)]
out={}
for n,wn in cases:
    T=n//3
    # masks: departure times t=0..n-1 ; edges = [0,T) U [n-T,n); mid=[T,n-T)
    mask_all=[True]*n
    mask_edge=[(t<T or t>=n-T) for t in range(n)]
    mask_mid =[(T<=t<n-T) for t in range(n)]
    v_all=char_dp(n,wn,mask_all)
    v_edge=char_dp(n,wn,mask_edge)
    v_mid =char_dp(n,wn,mask_mid)
    row={'n':n,'w0':wn,
         'all':str(v_all),'edge':str(v_edge),'mid':str(v_mid),
         'edge_abs':abs(v_edge),'mid_abs':abs(v_mid),
         'edge_minus_1':str(v_edge-1),'mid_minus_1':str(v_mid-1)}
    out[str(n)]=row
    print(json.dumps(row),flush=True)
json.dump(out,open('edge_defect_out.json','w'),indent=1)
