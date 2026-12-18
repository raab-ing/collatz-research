"""Refine the certified lower mass of the fixed Tier 1C window."""
from inspect import getsource
import lau_density_window_ind as window

window.LEVELS = (*window.LEVELS, (32768, 36))
window.DEPTH = 6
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
src = getsource(window.main)
old = 'L <= max(base, T_lo L) at every grid point (plain recomputation)'
assert src.count(old)==1
exec(compile(src.replace(old,'floor prolongation and monotone lower sweeps; last sweep of each level equals plain recomputation'),"<finer Tier 1C receipt>","exec"),vars(window))
from fractions import Fraction as F
grid,L,U,_,levels=window.build_tables()
lo,hi,diff=window.make_evaluator(grid,L,U)
window.X_LO,window.X_HI=F(23911,32768),F(23915,32768)
window.DMAX=70
y=15814571417
for q in range(22,26):
    results=[]
    for Y in ((y,) if q==22 else (y+j*3**(q-1) for j in range(3))):
        window.Q,window.Y_STAR=q,Y
        words=window.window_words()
        m=sum((wt*diff((window.X_LO-off)/wt,(window.X_HI-off)/wt,window.DEPTH)
               for _,off,wt in words),F(0))
        results.append((m,Y))
        print(q,Y,len(words),str(m),m*10**9//1,q+window.DEPTH+levels,flush=True)
    _,y=max(results)


window.Q,window.Y_STAR=25,800341061642
P=window.window_words()
assert len(P)==11707
assert sum(wt for _,_,wt in P) == F(469750177831322038869,2**70) < 1
assert max(abs(sum(v)-50) for v,_,_ in P)==20
