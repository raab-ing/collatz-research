import numpy as np, math, sys
sys.path.insert(0,'scratch')
from wh_dp import dp_ladder, RHO

fp,fm,mw = dp_ladder(80)
print('fplus[1:30]:', np.array2string(fp[1:30], precision=4, suppress_small=False))
print('fminus[1:30]:', np.array2string(fm[1:30], precision=4))
print('sum fp',fp.sum(),'sum fm',fm.sum())
print('mw[:20]',mw[:20])
# expected fplus[1]=rho (up), fminus[1]=1-rho (stay)
print('expect fplus[1]=%.4f fminus[1]=%.4f'%(RHO,1-RHO))
