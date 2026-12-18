#!/usr/bin/env python3
"""Choose the smallest directed propagation charge at the shorter period with ten skews and four half-step Fourier depths."""
from inspect import getsource
import json
import linecache
import sys

import lau_density_fclosing_centered_fixed_suffix as legacy


def run(width, gmp_library=None):
    src = getsource(legacy)
    for old,new in (
        ("-unit//1024-S0", "-S0"),
        ("+G_corrected*unit>-unit//1024", "+G_corrected*unit>0"),
    ):
        assert src.count(old)==1
        src=src.replace(old,new)
    old_grid, new_grid = '(L-60)*p//200 for p in (134,138,142,146,150,154,156,157,158,159,160,161,162,163,164,166,170,174,178)', '(L-60)*p//6400 for p in (4288,4416,4544,4672,4800,4928,4992,5024,5056,5072,5088,5104,5112,5120,5128,5132,5136,5140,5141,5142,5143,5144,5145,5146,5147,5148,5150,5152,5154,5156,5160,5168,5184,5216,5248,5312,5440,5568,5696)'
    assert src.count(old_grid)==1
    src=src.replace(old_grid, new_grid)
    old = "replay_at(width,200950000000,225731154000,2**34)"
    assert src.count(old)==1
    src=src.replace(old, "replay_at(width,200929500000,225708125940,2**34)")
    assert src.count('    ratios=tuple(F(root(m**(13-i)*Q**i,13,Q),m) for i in range(1,13))') == 1
    src = src.replace('    ratios=tuple(F(root(m**(13-i)*Q**i,13,Q),m) for i in range(1,13))', '    from decimal import Decimal, localcontext\n    def directed_thinned_root(t):\n        a,b=t.numerator,t.denominator\n        with localcontext() as dc:\n            dc.prec=100\n            z=int(((Decimal(b-a)*Decimal(m).ln()+Decimal(a)*Decimal(Q).ln())/Decimal(b)).exp())\n        rad=m**(b-a)*Q**a\n        while z**b>rad:\n            z-=1\n        while (z+1)**b<=rad:\n            z+=1\n        assert z**b<=rad<(z+1)**b\n        return z\n    u=[F(i,13) for i in range(1,13)]\n    ratios=tuple(F(directed_thinned_root(x+F(-1,40)*x*(1-x)),m) for x in u)')
    if gmp_library:
        start = src.index("    from decimal import Decimal, localcontext")
        end = src.index("    u=[F(i,13)", start)
        src = src[:start] + """    def directed_thinned_root(t):
        return exact_root(m, Q, t.numerator, t.denominator)
""" + src[end:]
    src=src.replace("def nested_choice(Iv, step, m, Q, DF, Ab, ratios, exps, H, debit, w, h):","def skew_choice(Iv, step, m, Q, DF, Ab, ratios, exps, H, debit, w, h, skew):")
    src=src.replace("F(-1,40)*x*(1-x)","skew*x*(1-x)")
    src=src.replace("def run(width):", """def nested_choice(Iv, step, m, Q, DF, Ab, ratios, exps, H, debit, w, h):
    def objective(pair):
        alpha,beta=pair
        obj=h*alpha.sq()+w*alpha+beta
        return F(obj.hm)*F(2)**obj.he
    skews=(F(-1,40),) if len(exps)==1 else (F(-1,40), F(-1,32), F(-1,36), F(-1,44), F(-1,52), F(-1,28), F(-1,30), F(-1,38), F(-1,48), F(-1,60), F(0), F(-1,16), F(-1,20), F(-1,24), F(-1,26), F(-1,56), F(-1,64), F(-1,72), F(-1,80), F(-1,96))
    return min((skew_choice(Iv,step,m,Q,DF,Ab,ratios,exps,H,debit,w,h,skew) for skew in skews), key=objective)


def run(width):""")
    src=src.replace("knot.knot_choice=patched(nested_choice,", "globals()['skew_choice']=patched(skew_choice,")
    src=src.replace("        return replay_at(width,", "            knot.knot_choice=nested_choice\n        return replay_at(width,")
    name = "<positive centered suffix>"
    linecache.cache[name]=(len(src),None,src.splitlines(keepends=True),name)
    scope={"__name__":"positive_centered_suffix"}
    if gmp_library:
        from ctypes import CDLL, c_char_p, c_ulong, c_int, create_string_buffer
        fn = CDLL(gmp_library).exact_skew_root
        fn.argtypes = (c_char_p, c_char_p, c_ulong, c_ulong, c_char_p, c_ulong)
        fn.restype = c_int
        def exact_root(m, q, a, b):
            out = create_string_buffer(256)
            status = fn(str(m).encode(), str(q).encode(), a, b, out, len(out))
            if status != 0:
                raise ValueError("GMP knot did not satisfy the exact integer bracket")
            return int(out.value)
        scope["exact_root"] = exact_root
    try:
        exec(compile(src,name,"exec"),scope)
        return scope["run"](width)
    finally:
        del linecache.cache[name]


if __name__=="__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: SCRIPT WIDTH [ABSOLUTE_GMP_LIBRARY_PATH]")
    print(json.dumps(run(int(sys.argv[1]), *sys.argv[2:]), indent=2))
