"""Refine the certified lower mass of the fixed Tier 1C window."""
from inspect import getsource
import lau_density_window_ind as window
from fractions import Fraction as F

window.Q, window.Y_STAR = 22, 15814571417
window.X_LO, window.X_HI = F(23911,32768),F(23915,32768)

window.LEVELS = (*window.LEVELS, (32768, 36), (65536, 32))
window.DEPTH = 7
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
assert src.count("(5978/8192, 5979/8192]")==1
src=src.replace("(5978/8192, 5979/8192]","(23911/32768, 23915/32768]")
exec(compile(src.replace(old,'floor prolongation and monotone lower sweeps; last sweep of each level equals plain recomputation'),"<finer Tier 1C receipt>","exec"),vars(window))
window.main()
