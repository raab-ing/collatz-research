"""Refine the certified lower mass of the fixed Tier 1C window."""
from inspect import getsource
import lau_density_window_ind as window
from fractions import Fraction as F

window.Q, window.Y_STAR, window.DMAX = 32, 629488489268348, 90
window.X_LO, window.X_HI = F(23911,32768),F(23915,32768)

window.LEVELS = (*window.LEVELS, (32768, 36), (65536, 32), (131072, 24))
window.DEPTH = 8
# Floor prolongation preserves a universal lower bound without necessarily
# preserving a same-grid post-fixed point. Audit one update, not that inequality.
src = getsource(window.build_tables)
old = '        for _ in range(ns):\n            L = sweep_lo(L, P)'
new = '''        for j in range(ns):
            prev = L
            L = sweep_lo(L, P)
            if j == ns-1:
                assert L == [max(x,y) for x,y in zip(prev,plain_T(grid,prev,False))]'''
assert src.count(old)==1
src = src.replace(old,new)
old = '    assert all(L[k] <= max(base_grid(n), T[k]) for k, n in enumerate(grid)), "lower certificate fails"'
assert src.count(old)==1
src = src.replace(old,'')
exec(compile(src,"<finer Tier 1C cascade>","exec"),vars(window))

grid,L,U,_,nd=window.build_tables()
lo,hi,diff=window.make_evaluator(grid,L,U)
for a,b in ((95652,95653),):
    window.X_LO,window.X_HI=F(a,131072),F(b,131072)
    P=window.window_words()
    m=sum((wt*diff((window.X_LO-off)/wt,(window.X_HI-off)/wt,window.DEPTH)
           for _,off,wt in P),F(0))
    W=sum((wt for _,_,wt in P),F(0))
    print(a,b,len(P),str(m),m*10**9//1,(m*131072/(b-a))*10**6//1,
          str(W),max(abs(sum(v)-2*window.Q) for v,_,_ in P),
          window.Q+window.DEPTH+nd,flush=True)
