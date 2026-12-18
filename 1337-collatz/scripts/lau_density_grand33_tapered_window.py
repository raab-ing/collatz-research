#!/usr/bin/env python3
"""Replay the H24 square-mass tail with side-specific weighted geometric degree tails."""
from inspect import getsource
import json
import lau_density_grand33_phase_round as phase
import lau_density_grand33_small_guard as guard

TAIL = """    # §41 square-mass budget without a fixed fraction floor.
    eta = (c_cur / Iv.from_int(30)).lo_iv()
    assert d_prev.le_iv(eta)
    H = (c_cur + eta).hi_iv()
    Z_final_lo = (c_cur.sq() - H * alpha_tail_sum - beta_tail_sum).lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-32))
    c_final = Z_final_lo.sqrt().lo_iv()
    assert (H * alpha_J1_base + beta_J1_base).le_iv(Iv.from_int(2)*eta*c_final)

"""


from fractions import Fraction as F

def knot_choice(Iv, step, m, Q, DF, Ab, ratios, exps, H, debit, w, h):
    knots=[m]
    for rat in ratios:
        t=m*rat.numerator//rat.denominator
        if knots[-1]<t<Q:
            knots.append(t)
    knots.append(Q)
    def up(a): return F(a.hm)*F(2)**a.he
    def pair(rows):
        a=(H*Iv.from_frac(sum(u for u,v in rows))).sqrt().hi_iv()
        b=(H*Iv.from_frac(sum(v for u,v in rows))+debit).hi_iv()
        return (up(h*a.sq()+w*a+b),a,b)
    grid=[tuple(step(a,b,DF,Ab,F(21,20))) for a,b in zip(knots,knots[1:])]
    best=pair([(up(u.sq()),up(v)) for u,v in grid])
    if len(exps)==1: return best[1:]
    scope,data=continuous_data(step,knots,DF,Ab)
    lam=up(best[1])
    for i in range(8):
        rho=up(h)+up(w)/(2*lam)
        rows=[]
        for K,C,c0,C0,n in data:
            xs=(C0/(Iv.from_frac(rho)*C*K))-c0
            x=Iv.from_frac(min(2*up(n)**2,max(F(20),up(xs))))
            y=x+c0
            u2=K*(Iv.from_int(2)*(C-c0+C*scope["iv_ln"](y/C))+Iv.pow2(-40))
            v=Iv.from_int(8)*scope["iv_pow_int"](n,-16)+Iv.from_int(2)*C0/y
            rows.append((up(u2),up(v)))
        current=pair(rows)
        if current[0]<best[0]: best=current
        nxt=up(current[1])
        if abs(nxt-lam)*2**40<=lam: break
        lam=nxt
    return best[1:]

def continuous_data(step, knots, DF, Ab):
    scope=dict(step.__globals__)
    src=getsource(step)
    line='    X_iv = iv_pow_frac(n_iv, X_exp_frac)'
    start=src.index(line)
    stop=src.index('    E_trunc',start)
    src=src[:start]+'''    C_c = get_C_cond_iv(n_int)
    c0_iv = Iv.from_frac(c0_OFF)
    return (Lam*sum_pd).sq(), C_c, c0_iv, Iv.from_frac(C0_OFF), n_iv

'''+src[stop:]
    exec(src,scope)
    return scope, [scope[step.__name__](a,b,DF,Ab,F(1)) for a,b in zip(knots,knots[1:])]


FINITE_EDITS = [("z1_frac + kz_frac * r","z1_frac + kz_frac * r - Fraction(max(0,75-r),75)"),('        M_ret_up, M_rest_up = iv_pythagorean_chain(\n            d_r, Q_r, DF_b, A_b, KNOT_RATIOS_14, X_exp_frac\n        )\n        def_sum_up = iv_cumdeg_deficit_sum(d_r, u_r)\n        alphas.append((H_r_up.sqrt() * M_ret_up).hi_iv())\n        betas.append((H_r_up * M_rest_up + w_half_iv * def_sum_up).hi_iv())\n', '        def_sum_up = iv_cumdeg_deficit_sum(d_r,u_r)\n        exps = [Fraction(j,100) for j in (99,101,103,104,105,106,107,108,109,110,112)] if r<200 else (Fraction(21,20),)\n        alphas.append((d_r,Q_r,H_r_up,w_half_iv*def_sum_up,exps))\n'), ('    a0_iv, b0_iv = alphas[0], betas[0]\n    d0_init_iv = Iv.from_frac(d0_init_frac)\n', '    d0_init_iv = Iv.from_frac(d0_init_frac)\n    def choose(r,w,h):\n        d,Q,H,debit,exps=alphas[r]\n        return knot_choice(Iv,iv_layercake_step,d,Q,DF_b,A_b,KNOT_RATIOS_14,exps,H,debit,w,h)\n    a0_iv,b0_iv=choose(0,M0_eff_lo.sqrt(),M0_eff_lo/(Iv.from_int(4)*d0_init_iv.sq()))\n'), ('        ar, br = alphas[r], betas[r]\n', '        ar,br=choose(r,c_cur+d_prev,Iv.from_int(0))\n')]


def atom_tail(core,d,x,power):
    V=core.Iv
    assert d>=2**36 and 128<=x<=d//64
    dv=V.from_int(d)
    out=V.from_int(0)
    step=d//x
    for sign in (-1,1):
        for i in range(7):
            off=i*step
            xx=x+off
            ss=2*d+sign*xx
            q=ss-d
            assert q>=1
            sv,qv=V.from_int(ss),V.from_int(q)
            rate=dv*core.iv_ln(V.from_int(2*d)/sv)+qv*core.iv_ln(V.from_int(2*q)/sv)
            atom=(dv/(V.from_int(2)*core.PI_IV*sv*qv)).sqrt()*core.iv_exp(V.from_frac(F(1,12*ss))-rate)
            inv=V.from_frac(F(2*(d+xx+1),xx+2) if sign==1 else F(2*d-xx-1,xx-1))
            if i==6:
                w=inv if power==1 else inv.sq()+V.from_int(off)*inv
            else:
                r=V.from_int(1)-V.from_int(1)/inv
                rp=core.iv_pow_int(r,step)
                sv0=(V.from_int(1)-rp)*inv
                sv1=(V.from_int(1)-rp*(V.from_int(1)+V.from_int(step)/inv))*inv.sq()
                w=sv0 if power==1 else sv1+V.from_int(off)*sv0
            assert w.gt(V.from_int(0))
            out=out+atom*w
    return out.hi_iv()


def certificate():
    L = 4300000000
    fn = guard.r.base.c.certify_composed_theorem
    p = getsource(fn)
    tail = p[p.index("    c_half = "):p.index("    # 5. Downstream")]
    g = getsource(guard.certificate)
    for old,new in [
        ("4250000000000","3650000000000"),
        ("4773600000000","4099680000000"),
        ("1,55","1,115"),
        ("F(19,8), F(15)","F(17,8), F(15)"),
        ("9500000","24000000"),
    ]:
        assert g.count(old) == 1
        g = g.replace(old,new)
    g = g.replace('("2**52","2**60")','("2**52","2**62")').replace('("193","201")','("193","203")')
    g = g.replace('    # Add the comparison',
                  '    source = source.replace("V.from_frac(F(1,120000))", "V.from_frac(F(1,240000))")\n'
                  '    source = source.replace("F(7,1000)", "F(74,10000)")\n'
                  '    source = source.replace("F(14,100), F(1)", "F(1,4), F(1)")\n'
                  '    # Add the comparison', 1)
    g = g.replace("    # Add the comparison", '    assert source.count("M0_lo=F(576722,10**9)") == 1\n'
                  '    source = source.replace("M0_lo=F(576722,10**9)", "M0_lo=F(349141,500000000)")\n'
                  "    # Add the comparison", 1)
    old = "    # Add the comparison"
    assert g.count(old) == 1
    anchor = "        (WIDTH, SEGMENTED),"
    repl = "".join("        ("+repr(a)+","+repr(b)+"),\n"
                   for a,b in [(tail,TAIL),*FINITE_EDITS]) + anchor
    g = g.replace(old, f"    assert source.count({anchor!r}) == 1\n"
                       f"    source = source.replace({anchor!r}, {repl!r})\n\n" + old)
    old_atom = r'    def_tail = (Iv.from_frac(Fraction(5,4))*ddef.sqrt()/xdef*iv_exp(-xdef.sq()/(Iv.from_int(4)*ddef+Iv.from_int(2)*xdef))).hi_iv()'
    new_atom = "    def_tail = atom_tail(D_tail, x_tail+1, 1)"
    g = g.replace(old, f"    assert source.count({old_atom!r}) == 1\n"
                       f"    source = source.replace({old_atom!r}, {new_atom!r})\n" + old)
    src = getsource(phase.certificate)
    env = {**vars(phase),
           "getsource": lambda f: g if f is guard.certificate else getsource(f)}
    exec(compile(src,"<H24 square-tail composition>","exec"),env)
    core = guard.r.base.c
    core.knot_choice = knot_choice
    core.atom_tail = lambda d,x,power: atom_tail(core,d,x,power)
    old_tail = guard.r.base.sharper
    guard.r.base.sharper = lambda d,u: atom_tail(core,d,u+1,2)
    try:
        ans = env["certificate"](L)
    finally:
        guard.r.base.sharper = old_tail
        del core.knot_choice, core.atom_tail
    ans["seed"]["name"] = "Rounded 24-phase W1 integer-degree envelope with weak-L2 selector"
    k = int(ans["seed"]["k"])
    assert L+3 <= 4426500000 and k < 2*(3034687946042-1)
    assert 3**58 > 240000*2**74
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
