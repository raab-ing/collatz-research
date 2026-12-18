#!/usr/bin/env python3
"""Replay the centered-rank 200.95B fixed suffix with exact projected debit."""
from inspect import getsource
import json
import sys

import lau_density_grand33_scan_shift_q36_t31_569993_tail_charge as shared


source = getsource(shared.certificate)
for old, new in (
    ("(569_993_000_000)", "(554_000_000_000)"),
    ("640284536760", "622319280000"),
    ("400000000000000,110", "10000000000000000,120"),
    ('"2**110"','"2**120"'),
    ('"193","251"','"193","261"'),
    ("112333","112340"),
    ("267293","261490"),
    ('"F(27,100), F(1)"','"F(27022,100000), F(1)"'),
):
    assert old in source, old
    source=source.replace(old,new)

for old, new in (
    ('    src=src.replace(old_grid,"(67,69,71,73,75,77,79,81,83)")',
     '''    src=src.replace(old_grid,"(67,69,71,73,75,77,79,81,83)")
    old_formula = "(L-60)*p//100 for p in (67,69,71,73,75,77,79,81,83)"
    assert src.count(old_formula) == 1
    src=src.replace(old_formula, "(L-60)*p//200 for p in (134,138,142,146,150,154,156,157,158,159,160,161,162,163,164,166,170,174,178)")'''),
    ("        envs=[interval_data(xs,vs) for xs,vs in envs]",
     "        top_cap = envs[0][1][0]\n        assert 0 <= top_cap < 3*unit and all(0 <= v <= top_cap for _,vs in envs for v in vs)\n        envs=[interval_data(xs,vs) for xs,vs in envs]\n        _, point_at = envs[0]\n        last_top_debit = point_at(xlo+1)-point_at(xlo)\n        assert last_top_debit == top_cap"),
    ("18*unit+1)", "36*unit+1)"),
    ("                A0,As=J*unit+p0-S0,ps-Ss",
     "                A0,As=J*unit+p0-S0-last_top_debit,ps-Ss"),
    ("+tail_gate*unit-S0", "-unit//1024-S0"),
    ("assert S-k*unit-(d//2+103)*unit+G*unit>tail_gate*unit",
     "G_corrected=(J*unit+p-S-last_top_debit)//unit\n        assert S-k*unit-(d//2+103)*unit+G_corrected*unit>-unit//1024"),
    ("credit=G,short_window",
     "credit=G_corrected,cap9_credit=G-9,actual_top_debit=str(Fraction(last_top_debit,unit)),short_window"),
    ("G*unit,unit)-9", "G_corrected*unit,unit)"),
    ("return k,G,S", "return k,G_corrected,S"),
):
    assert source.count(old) == 1, old
    source = source.replace(old, new)

from fractions import Fraction

signed = []
for old,new in shared.BOOT:
    if "alpha_tail_sum =" in old:
        for u,v in [
            ("Iv.from_frac(Fraction(1,100)))\n    assert log_dJ1_iv",
             "Iv.from_frac(Fraction(1,128)))\n    assert log_dJ1_iv"),
            ("Iv.from_int(2)*w_half_iv*ff*iv_pow_frac(d_J1_iv,Fraction(-17,20))",
             "w_half_iv*d_J1_iv.sqrt()/log_dJ1_iv*iv_pow_frac(d_J1_iv,Fraction(-17,20))"),
            ("deg_b0/(one-r_beta_exact)", "deg_b0/(one-r_deg)"),
            ("    beta_tail_sum = ", "    r_deg = iv_pow_frac(g_lo,Fraction(-7,20)).hi_iv()\n    assert r_deg.lt(one)\n    beta_tail_sum = "),
        ]:
            assert new.count(u)==1,u
            new=new.replace(u,v)
    signed.append((old,new))
assert 9*108**2*100<6*171*107**2 and 255*402>1024*100
assert Fraction(289,96)<Fraction(402,100)*Fraction(85,100)
from lau_density_fclosing_tier_equal_knots import root
import lau_density_grand33 as core
from lau_density_balanced_prefix_sub36 import MINIMUM, certificate as cover
assert Fraction(cover()["cover_C_cond_max_upper"]) < 2
atom = "    atom = getsource(original)"
assert source.count(atom) == 1
source = source.replace(atom, atom + (
    '\n    assert atom.count("d>=2**36") == 1'
    '\n    atom = atom.replace("d>=2**36", "d>=7*2**33")'
))
scope = dict(vars(shared),BOOT=signed)
exec(compile(source, "<exact removed Fourier factor>", "exec"), scope)


def replay_at(width, D0, d, floor=7*2**33):
    if D0 == 554_000_000_000:
        ns = scope
    else:
        ns = dict(vars(shared), BOOT=signed)
        src = source.replace('554_000_000_000',f'{D0:_}').replace('622319280000',str(d)).replace('d>=7*2**33',f'd>={floor}')
        assert src != source
        exec(compile(src, '<parameterized exact suffix>', 'exec'), ns)
    try:
        return ns["certificate"](width, True, True, 2**36, 9)
    except AssertionError as exc:
        if not exc.args or not isinstance(exc.args[0], tuple) or exc.args[0][0] != "all-k raw peak":
            raise
        _, nominal, crossing, upper, pieces, raw_peak = exc.args[0]
        if raw_peak is None:
            raise
        raw, k, J = raw_peak
        return dict(nominal_width=nominal, actual_width=nominal-64,
                    selector_period=d, crossing=crossing,
                    lower_depth=crossing-2**40, upper_depth=upper,
                    checked_shell_legal_pieces=pieces,
                    certified_envelope_raw_peak=raw, k_at_peak=k, J_at_peak=J)

import json
import linecache
from fractions import Fraction as F
from inspect import getsource

from lau_density_fclosing_tier_equal_knots import root
import lau_density_grand33 as core
import lau_density_grand33_tapered_window as knot
from lau_density_balanced_prefix_floor34 import blended, upper


def patched(fn, pairs):
    src=getsource(fn)
    for old,new in pairs:
        assert src.count(old)==1, (fn.__name__,old)
        src=src.replace(old,new)
    label="<narrow-rank "+fn.__name__+">"
    linecache.cache[label]=(len(src),None,src.splitlines(keepends=True),label)
    scope={}
    exec(compile(src,label,"exec"),fn.__globals__,scope)
    return scope[fn.__name__]


def nested_choice(Iv, step, m, Q, DF, Ab, ratios, exps, H, debit, w, h):
    ratios=tuple(F(root(m**(13-i)*Q**i,13,Q),m) for i in range(1,13))
    knots=[m]
    for ratio in ratios:
        t=m*ratio.numerator//ratio.denominator
        if knots[-1]<t<Q:
            knots.append(t)
    knots.append(Q)
    scope,data=knot.continuous_data(step,knots,DF,Ab)
    def up(a):
        return F(a.hm)*F(2)**a.he
    rank_rest=sum(up(Iv.from_int(8)*scope["iv_pow_int"](n,-16)) for _,_,_,_,n in data)
    c0,C0=data[0][2:4]
    max_x=min(2*up(n)**2 for _,_,_,_,n in data)
    assert max_x>20
    coef=sum((K*C for K,C,_,_,_ in data),Iv.from_int(0))
    def attempt(x):
        assert F(20)<=x<=max_x
        y=Iv.from_frac(x)+c0
        a2=Iv.from_int(0)
        for K,C,_,_,_ in data:
            h2=Iv.from_int(2)*(C-c0+C*scope["iv_ln"](y/C))+Iv.pow2(-40)
            assert h2.gt(Iv.from_int(0))
            a2+=K*h2
        alpha=(H*a2).sqrt().hi_iv()
        beta=(H*(Iv.from_frac(rank_rest)/Iv.from_int(2)+C0/y)+debit).hi_iv()
        return up(h*alpha.sq()+w*alpha+beta),alpha,beta
    # Keep a checked finite candidate at the grid point before the convex update.
    best=attempt(min(max_x,max(F(20),up(scope["iv_pow_frac"](Iv.from_int(m),F(21,20))))))
    if len(exps)==1:
        return best[1:]
    value=up(best[1])
    for _ in range(8):
        rho=up(h)+up(w)/(2*value)
        proposed=(C0/(Iv.from_int(2)*Iv.from_frac(rho)*coef))-c0
        trial=attempt(min(max_x,max(F(20),up(proposed))))
        if trial[0]<best[0]:
            best=trial
        nxt=up(trial[1])
        if abs(nxt-value)*2**40 <= value:
            break
        value=nxt
    return best[1:]



def run(width):
    rank=F(1)
    assert rank in (8, 1, F(3,4))
    assert rank==1
    blended()
    c_cond, step, select, start = core.get_C_cond_iv, core.iv_layercake_step, knot.knot_choice, core.N0_MIN
    try:
        core.N0_MIN=2**34
        core.get_C_cond_iv=lambda n: upper(n, c_cond)
        if rank!=8:
            h = "Iv.from_int(1)" if rank==1 else "Iv.from_frac(Fraction(3,4))"
            rest = "iv_pow_int(n_iv, -2)" if rank==1 else "iv_pow_frac(n_iv, Fraction(-3,2))"
            opt = 'iv_pow_int"](n,-2)' if rank==1 else 'iv_pow_frac"](n,F(-3,2))'
            core.iv_layercake_step=patched(step, [("Iv.from_int(8) * N_up", h+" * N_up"),
                                                 ("iv_pow_int(n_iv, -16)",rest),
                ("    Lam = iv_pow_frac(Iv.from_int(DF_int) / sd_lo, A_frac)",
                 "    Lam = iv_pow_frac(Iv.from_int(DF_int) / sd_lo, A_frac)\n"
                 "    extra = iv_pow_frac(Iv.from_int(61620) / sd_lo, Fraction(789,500))\n"
                  "    if extra.hi_iv().le_iv(Lam.hi_iv()): Lam = extra\n"
                 "    alt = iv_pow_frac(Iv.from_int(32716) / sd_lo, Fraction(77,50))\n"
                  "    if alt.hi_iv().le_iv(Lam.hi_iv()): Lam = alt\n"
                 "    raw = iv_pow_frac(Iv.from_int(30202) / sd_lo, Fraction(153,100))\n"
                 "    if raw.hi_iv().le_iv(Lam.hi_iv()): Lam = raw\n"
                 "    for scale,aa in ((34066,Fraction(309,200)),(35498,Fraction(31,20)),(38622,Fraction(39,25)),(42146,Fraction(157,100)),(46040,Fraction(79,50)),(50460,Fraction(159,100)),(55488,Fraction(8,5))):\n"
                 "        higher=iv_pow_frac(Iv.from_int(scale)/sd_lo,aa)\n"
                 "        if higher.hi_iv().le_iv(Lam.hi_iv()): Lam=higher\n"
                 "    sigma = Iv.from_int(m_int+1) - N_up/Iv.from_int(2)\n"
                 "    rad = (h_up+Iv.from_int(23))/sigma\n"
                 "    assert rad.lt(Iv.from_frac(Fraction(1,10)))\n"
                 "    for scale, aa in ((DF_int,A_frac),(61620,Fraction(789,500)),(30202,Fraction(153,100)),(32716,Fraction(77,50)),(34066,Fraction(309,200)),(35498,Fraction(31,20)),(38622,Fraction(39,25)),(42146,Fraction(157,100)),(46040,Fraction(79,50)),(50460,Fraction(159,100)),(55488,Fraction(8,5))):\n"
                 "        cen = iv_pow_frac(Iv.from_int(scale)/sigma,aa)\n"
                 "        mul = Iv.from_int(1)+Iv.from_frac(aa*(2*aa+1))*rad.sq()*iv_pow_frac(Iv.from_int(1)-rad,-2*aa-2)\n"
                 "        cen = cen*mul.sqrt()\n"
                 "        if cen.hi_iv().le_iv(Lam.hi_iv()): Lam = cen")])
            knot.knot_choice=patched(nested_choice,[('iv_pow_int"](n,-16)',opt)])
        return replay_at(width,200950000000,225731154000,2**34)
    finally:
        core.get_C_cond_iv, core.iv_layercake_step, knot.knot_choice, core.N0_MIN = c_cond, step, select, start


if __name__=="__main__":
    import sys
    print(json.dumps(run(int(sys.argv[1])),indent=2))
