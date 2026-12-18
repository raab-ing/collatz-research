"""O(1)-endpoint pinned bound with CORRECT coset clearance.

For the killed walk (start height x), endpoint j_n=J gives walk height
S_n = J - n*rho, i.e. clearance y = S_n = J - n*rho  (start x shifts boundary
only; endpoint height measured from boundary is S_n itself... careful:
walk started at height x means S_t = x + (j_t - t*rho); survival S_t>0;
endpoint "height y" = S_n = x + j_n - n*rho  =>  y = J - n*rho + x.)

We scan integer J near n*rho - x + y0 for y0 in a fine grid, compute actual
y = J - n*rho + x, and check  q_n(x,J) * n^1.5 / (V_desc(x)*V_asc(y)) ~ const.
"""
import math, numpy as np, os
from killed_pinned_dp import run_dp, V_desc, V_asc, RHO, SIG2

_SCR=os.path.dirname(os.path.abspath(__file__))

def main():
    n=2400
    for x in [0.0,1.0,2.0]:
        rows,surv,dist=run_dp(n,RHO,x)
        base=n*RHO
        print('=== x=%.1f  n=%d  surv=%.5f ==='%(x,n,surv.get(n,float(dist.sum()))))
        # scan J giving y in [0.05, 9]
        print('   y_actual   J      q_n        q_n*n^1.5/(Vd(x)*V_asc(y))')
        prev=None
        for J in range(int(base-x)+1, int(base-x)+12):
            y=J-base+x
            if y<0.02 or y>9.5: continue
            q=dist[J]
            if q<=0: continue
            val=q*(n**1.5)/(V_desc(x)*V_asc(y))
            print('   %8.3f %5d  %.4e   %.4f'%(y,J,q,val))

if __name__=='__main__':
    main()
