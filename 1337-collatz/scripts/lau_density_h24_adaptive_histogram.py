#!/usr/bin/env python3
"""Exact finite histogram replay with variable block spacing and signed slabs."""
import sys
from lau_density_grand33_quadratic import F, c, edited, WIDTH, SEGMENTED, ACCELERATED, json
from lau_density_grand33_tapered_window import knot_choice

EDITS = [('    for _ in range(R_prop_steps + 1):\n        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)\n', ''), ('        d_r, d_next = deltas_prop[r], deltas_prop[r + 1]\n        Q_r = d_r + d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n', '        d_r = deltas_prop[r]\n'), ('        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n', '        bounds = (\n            (LOG2_43_LO*D_cur - Delta_S - 1001)/LOG2_3_HI - d_r,\n            (LOG2_43_LO*(D_cur+d_r) - Delta_S-u_r-2)/2,\n            LOG2_43_LO*d_r -(2*Delta_S+u_r)+d_r-2,\n        )\n        d_next = min(d_r*g_prop_frac//1,*(-((-q)//1)-1 for q in bounds))\n        assert d_next >= d_r\n        deltas_prop.append(d_next)\n        Q_r=d_r+d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n')]+[
    ("eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()", "eps_A3_lo = Iv.from_frac(Fraction(1,999999999)).hi_iv()"),
    ("z1_frac + kz_frac * r", "z1_frac + kz_frac * r - Fraction(3*max(0,75-r),150)"),
    ("    def_tail = iv_exact_tilt_deficit(D_tail, x_tail + 1)\n",
     "    def_tail = exact_atoms(D_tail, x_tail+1, 1)\n"),
    ('    c_half = (c_cur / Iv.from_int(2)).lo_iv()\n    c_half_10 = (c_half / Iv.from_int(10)).lo_iv()\n    assert d_prev.le_iv(c_half_10)\n    delta_J1_ub = (Iv.from_frac(Fraction(3, 5)) * alpha_J1_base + beta_J1_base / c_half).hi_iv()\n    assert delta_J1_ub.le_iv(c_half_10)\n    assert (Iv.from_frac(Fraction(18, 25)) * alpha_J1_base).le_iv(c_half_10)\n    assert (Iv.from_int(2) * beta_J1_base).le_iv(c_half.sq())\n    total_tail_drop = (Iv.from_frac(Fraction(3, 5)) * alpha_tail_sum + beta_tail_sum / c_half).hi_iv()\n    c_final = (c_cur - total_tail_drop).lo_iv()\n    assert c_final.ge_iv(c_half)\n    Z_final_lo = c_final.sq().lo_iv()\n    assert Z_final_lo.gt(Iv.pow2(-24))\n\n','    eta = (c_cur / Iv.from_int(30)).lo_iv()\n    assert d_prev.le_iv(eta), "incoming decrement exceeds cap"\n    H = (c_cur + eta).hi_iv()\n    Z_final_lo = (c_cur.sq() - H * alpha_tail_sum - beta_tail_sum).lo_iv()\n    assert Z_final_lo.gt(Iv.pow2(-32)), "square-mass budget too small"\n    c_final = Z_final_lo.sqrt().lo_iv()\n    assert (H * alpha_J1_base + beta_J1_base).le_iv(Iv.from_int(2) * eta * c_final), "one-step tail budget exceeds cap"\n\n'),
    ('        M_ret_up, M_rest_up = iv_pythagorean_chain(\n            d_r, Q_r, DF_b, A_b, KNOT_RATIOS_14, X_exp_frac\n        )\n        def_sum_up = iv_cumdeg_deficit_sum(d_r, u_r)\n        alphas.append((H_r_up.sqrt() * M_ret_up).hi_iv())\n        betas.append((H_r_up * M_rest_up + w_half_iv * def_sum_up).hi_iv())\n','        def_sum_up = iv_cumdeg_deficit_sum(d_r,u_r)\n        exps = [Fraction(j,100) for j in (99,101,103,104,105,106,107,108,109,110,112)] if r<200 else (Fraction(21,20),)\n        alphas.append((d_r,Q_r,H_r_up,w_half_iv*def_sum_up,exps))\n'),
    ('    a0_iv, b0_iv = alphas[0], betas[0]\n    d0_init_iv = Iv.from_frac(d0_init_frac)\n','    d0_init_iv = Iv.from_frac(d0_init_frac)\n    def choose(r,w,h):\n        d,Q,H,debit,exps=alphas[r]\n        return knot_choice(Iv,iv_layercake_step,d,Q,DF_b,A_b,KNOT_RATIOS_14,exps,H,debit,w,h)\n    a0_iv,b0_iv=choose(0,M0_eff_lo.sqrt(),M0_eff_lo/(Iv.from_int(4)*d0_init_iv.sq()))\n'),
    ('        ar, br = alphas[r], betas[r]\n','        ar,br=choose(r,c_cur+d_prev,Iv.from_int(0))\n'),
    (WIDTH,SEGMENTED), (ACCELERATED,"    C_acc_up = C_acc_up0\n"),
    ("    assert eps_p12 < Fraction(1, 1 << 20)\n","    assert D_J1 <= 100*d_J1 and Jc >= 100\n"),
    ("    assert dj_over_Dj_hi < Fraction(10001, 1000000)\n",""),
]

def exact_atoms(d,x,power):
    V=c.Iv
    assert d>=2**36 and 128<=x<=d//64
    dv=V.from_int(d)
    out=V.from_int(0)
    m=33 if power==1 else 65
    step=d//((4 if power==1 else 8)*x)
    for sign in (-1,1):
        for i in range(m):
            off=i*step
            xx=x+off
            ss=2*d+sign*xx
            q=ss-d
            assert q>=1
            sv,qv=V.from_int(ss),V.from_int(q)
            rate=dv*c.iv_ln(V.from_int(2*d)/sv)+qv*c.iv_ln(V.from_int(2*q)/sv)
            atom=(dv/(V.from_int(2)*c.PI_IV*sv*qv)).sqrt()*c.iv_exp(V.from_frac(F(1,12*ss))-rate)
            inv=V.from_frac(F(2*(d+xx+1),xx+2) if sign==1 else F(2*d-xx-1,xx-1))
            if i==m-1:
                w=inv if power==1 else inv.sq()+V.from_int(off)*inv
            else:
                r=V.from_int(1)-V.from_int(1)/inv
                rp=c.iv_pow_int(r,step)
                sv0=(V.from_int(1)-rp)*inv
                sv1=(V.from_int(1)-rp*(V.from_int(1)+V.from_int(step)/inv))*inv.sq()
                w=sv0 if power==1 else sv1+V.from_int(off)*sv0
            assert w.gt(V.from_int(0))
            out=out+atom*w
    return out.hi_iv()
def sharper(d,u):
    return exact_atoms(d,u+1,2)

def certificate(D0=3602800000000, fixed=False):
    edits = EDITS[:]
    if fixed:
        old,new = edits[2]
        assert "min(d_r*g_prop_frac//1,*(-((-q)//1)-1 for q in bounds))" in new
        edits[2] = old,new.replace(
            "min(d_r*g_prop_frac//1,*(-((-q)//1)-1 for q in bounds))",
            "d_r*g_prop_frac//1")
    propagate = edited(c.certify_composed_theorem,edits)
    win = dict(q=13, y_star=481580, M0_lo=F(349141,500000000),
               width=F(1,8192), delta0_blk=16544, Delta0_blk=1600)
    profile = c.FOURIER_PROFILES["H24_A173_eff_with_B6B8_o"]
    saved = {k:getattr(c,k,None) for k in
             ("exact_atoms", "iv_cumdeg_deficit_sum", "knot_choice")}
    c.exact_atoms = exact_atoms
    c.iv_cumdeg_deficit_sum = sharper
    c.knot_choice = knot_choice
    try:
        r = propagate("H24 adaptive 65 weighted slabs", profile["DF_b"],
            profile["A_b"], profile["DF_o"], profile["A_o"], win, D0,
            F(12332,100000), F(112333,100000), F(67,32), F(15), F(1,4),
            F(1), F(74,10000), 43, 305, 1020,
            max_B_bits=110, reserve_A3_frac=F(1,1000000000), min_c_cur_frac=F(1,10000))
        V = c.Iv
        net = (r["Z_final_lo_iv"] - V.from_frac(F(7463,10**16))).lo_iv()
        assert r["B_bits"] <= 110 and r["C_acc"] == 170 and r["C_ord"] == 439
        assert F(r["fix_4_4_T_Jc_ub"]) <= F(7463,10**16)
        assert net.gt(V.from_frac(F(1,4100000000)))
        assert (89*4100000000)**2 < 2**77 and 3**66 > 1000000000*2**74
        return {"propagation":c._strip_iv_fields(r),
                "lower_terminal_mass":"1/4100000000","conditional_census_addend":218}
    except AssertionError as exc:
        if not fixed:
            raise
        frame = exc.__traceback__
        while frame.tb_next:
            frame = frame.tb_next
        x = frame.tb_frame.f_locals
        d_r, d_next, D, delta, width = (
            x[k] for k in ("d_r","d_next","D_cur","Delta_S","u_r"))
        g = frame.tb_frame.f_globals
        residual = ((d_r+d_next)*g["LOG2_3_HI"] + delta + 1001 -
                    g["LOG2_43_LO"]*D)
        if residual < 0:
            raise
        return {"block_index":x["r"],"D":D,"delta":delta,"d":d_r,
                "d_next":d_next,"u":width,"first_guard_residual":str(residual)}
    finally:
        for k,v in saved.items():
            if v is None:
                delattr(c,k)
            else:
                setattr(c,k,v)


if __name__ == "__main__":
    fixed = sys.argv[1:] == ["--fixed-obstruction"]
    D0 = int(sys.argv[1]) if len(sys.argv)>1 and not fixed else 3602800000000
    print(json.dumps(certificate(D0,fixed), indent=2))
