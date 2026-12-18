#!/usr/bin/env python3
"""Replay the H24 square-mass tail with closed-form finite offset cutoffs."""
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
    knots = [m]
    for rat in ratios:
        n = m * rat.numerator // rat.denominator
        if knots[-1] < n < Q:
            knots.append(n)
    knots.append(Q)
    def upper(a):
        return F(a.hm)*F(2)**a.he
    if len(exps)>1:
        scope,data=continuous_data(step,knots,DF,Ab)

    grid=[]
    for lo,hi in zip(knots,knots[1:]):
        row=[]
        for ex in exps:
            u,v=step(lo,hi,DF,Ab,ex)
            row.append((upper(u.sq()),upper(v)))
        grid.append(row)
    def evaluate(rows):
        A=sum(a for a,v in rows)
        V=sum(v for a,v in rows)
        alpha=(H*Iv.from_frac(A)).sqrt().hi_iv()
        beta=(H*Iv.from_frac(V)+debit).hi_iv()
        return upper(h*alpha.sq()+w*alpha+beta),alpha,beta,A
    candidates=[evaluate(col) for col in zip(*grid)]
    best=min(candidates,key=lambda x:x[0])
    for _ in range(4 if len(exps)>1 else 0):
        # sqrt(H*A) <= H*A/(2*lambda) + lambda/2.
        lam=upper(best[1])
        if lam==0:
            break
        ratio=upper(h)+upper(w)/(2*lam)
        proposal=[]
        for row,(K,C,c0,C0,n) in zip(grid,data):
            fit=list(row)
            if ratio>0:
                # Positive cutoff y=X+c0, clamped to its allowed interval.
                y=C0/(Iv.from_frac(ratio)*C*K)
                x=min(F(2)*upper(n)**2,max(F(20), upper(y)-upper(c0)))
                assert 20 <= x <= 2*upper(n)**2
                y=Iv.from_frac(x)+c0
                ef=C-c0+C*scope["iv_ln"](y/C)
                u2=K*(Iv.from_int(2)*ef+Iv.pow2(-40))
                v=Iv.from_int(2)*(Iv.from_int(4)*scope["iv_pow_int"](n,-16)+C0/y)
                assert u2.gt(Iv.from_int(0)) and v.gt(Iv.from_int(0))
                fit.append((upper(u2),upper(v)))
            proposal.append(min(fit,key=lambda av:ratio*av[0]+av[1]))
        nxt=evaluate(proposal)
        if nxt[0]>=best[0]:
            break
        best=nxt
    return best[1:3]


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


FINITE_EDITS = [('        M_ret_up, M_rest_up = iv_pythagorean_chain(\n            d_r, Q_r, DF_b, A_b, KNOT_RATIOS_14, X_exp_frac\n        )\n        def_sum_up = iv_cumdeg_deficit_sum(d_r, u_r)\n        alphas.append((H_r_up.sqrt() * M_ret_up).hi_iv())\n        betas.append((H_r_up * M_rest_up + w_half_iv * def_sum_up).hi_iv())\n', '        def_sum_up = iv_cumdeg_deficit_sum(d_r,u_r)\n        exps = [Fraction(j,100) for j in (99,101,103,104,105,106,107,108,109,110,112)] if r<95 else (Fraction(21,20),)\n        alphas.append((d_r,Q_r,H_r_up,w_half_iv*def_sum_up,exps))\n'), ('    a0_iv, b0_iv = alphas[0], betas[0]\n    d0_init_iv = Iv.from_frac(d0_init_frac)\n', '    d0_init_iv = Iv.from_frac(d0_init_frac)\n    def choose(r,w,h):\n        d,Q,H,debit,exps=alphas[r]\n        return knot_choice(Iv,iv_layercake_step,d,Q,DF_b,A_b,KNOT_RATIOS_14,exps,H,debit,w,h)\n    a0_iv,b0_iv=choose(0,M0_eff_lo.sqrt(),M0_eff_lo/(Iv.from_int(4)*d0_init_iv.sq()))\n'), ('        ar, br = alphas[r], betas[r]\n', '        ar,br=choose(r,c_cur+d_prev,Iv.from_int(0))\n')]


def certificate():
    L = 4560000000
    fn = guard.r.base.c.certify_composed_theorem
    p = getsource(fn)
    tail = p[p.index("    c_half = "):p.index("    # 5. Downstream")]
    g = getsource(guard.certificate)
    for old,new in [
        ("4250000000000","4045000000000"),
        ("4773600000000","4543344000000"),
        ("1,55","1,115"),
        ("F(19,8), F(15)","F(19,8), F(123,8)"),
        ("9500000","6500000"),
    ]:
        assert g.count(old) == 1
        g = g.replace(old,new)
    g = g.replace('("2**52","2**60")','("2**52","2**59")').replace('("193","201")','("193","200")')
    g = g.replace('    # Add the comparison',
                  '    source = source.replace("V.from_frac(F(1,120000))", "V.from_frac(F(1,240000))")\n'
                  '    source = source.replace("F(7,1000)", "F(74,10000)")\n'
                  '    # Add the comparison', 1)
    old = "    # Add the comparison"
    assert g.count(old) == 1
    anchor = "        (WIDTH, SEGMENTED),"
    repl = "".join("        ("+repr(a)+","+repr(b)+"),\n"
                   for a,b in [(tail,TAIL),*FINITE_EDITS]) + anchor
    g = g.replace(old, f"    assert source.count({anchor!r}) == 1\n"
                       f"    source = source.replace({anchor!r}, {repl!r})\n\n" + old)
    src = getsource(phase.certificate)
    env = {**vars(phase),
           "getsource": lambda f: g if f is guard.certificate else getsource(f)}
    exec(compile(src,"<H24 square-tail composition>","exec"),env)
    core = guard.r.base.c
    core.knot_choice = knot_choice
    ans = env["certificate"](L)
    del core.knot_choice
    ans["seed"]["name"] = "Rounded 24-phase W1 integer-degree envelope with weak-L2 selector"
    k = int(ans["seed"]["k"])
    assert L+3 <= 4579575000 and k < 2*(3208752306675-1)
    assert 3**58 > 240000*2**74
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
