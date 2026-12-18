#!/usr/bin/env python3
"""Scan exact seed-depth breakpoints on the depth-36 tower-31 all-short envelope."""
from inspect import getsource
from fractions import Fraction
import json
import sys

import lau_density_grand33_anchor_full as base


BOOT = [('    alpha_tail_sum = (alpha_J1_base / (Iv.from_int(1) - r_alpha_exact)).hi_iv()\n    beta_tail_sum = (beta_J1_base / (Iv.from_int(1) - r_beta_exact)).hi_iv()', '    one = Iv.from_int(1)\n    rho = (one / g_lo.sqrt()).lo_iv()\n    xi = (Iv.from_int(2)*w_half_iv*(C_Delta_tot-C_D0)/C_H_p3).lo_iv()\n    assert xi.gt(Iv.from_int(0)) and xi.lt(one)\n    half_xi = xi/Iv.from_int(2)\n    alpha_tail_sum = (alpha_J1_base * (one/(one-r_alpha_exact) - half_xi/(one-r_alpha_exact*rho))).hi_iv()\n    ff = (d_J1_iv*log_dJ1_iv).sqrt()\n    kk = Iv.from_frac(Fraction(402,100)*Fraction(85,100))\n    assert (((kk*d_J1_iv*log_dJ1_iv).sqrt()+Iv.from_int(2))/d_J1_iv).lt(Iv.from_frac(Fraction(1,100)))\n    assert log_dJ1_iv.gt(Iv.from_int(8)) and ff.gt(Iv.from_int(2))\n    mix_b0 = (C_H_p3*ff*C_rest_p3/d_J1_iv).hi_iv()\n    deg_b0 = (Iv.from_int(2)*w_half_iv*ff*iv_pow_frac(d_J1_iv,Fraction(-17,20))).hi_iv()\n    r_mix = (iv_pow_frac(g_lo,Fraction(-1,2))*log_grow_fac.sqrt()).hi_iv()\n    beta_tail_sum = (mix_b0*(one/(one-r_mix) - xi/(one-r_mix*rho)) + deg_b0/(one-r_beta_exact)).hi_iv()\n    alpha_J1_base = (alpha_J1_base*(one-half_xi)).hi_iv()'), ('C_Delta_tot = (C_D0 + c_blk_p3 * geom_p3_Delta).hi_iv()', 'C_Delta_tot = (c_blk_p3 * geom_p3_Delta).hi_iv()')] + [
    ('    assert delta0_blk >= 15002 + q_sel and D0_int > delta0_blk',
     '    assert delta0_blk >= 442 and D0_int > delta0_blk'),
    (' + 1000 < -999',' + 28 < -36'),
    ('iv_exact_tilt_deficit(delta0_blk, Delta0_blk + 1)',
     'iv_exact_tilt_deficit(delta0_blk - q_sel, Delta0_blk + 1 - 28)'),
    ('Iv.from_int(3 ** q_sel) * def0_blk','def0_blk'),
    ('Iv.from_int(1) - def_tail - Iv.pow2(-999)',
     'Iv.from_int(1) - def_tail - Iv.pow2(-27)'),
    ('Iv.from_frac(w_frac / 2) + Iv.pow2(-999)',
     'Iv.from_frac(w_frac / 2) + Iv.pow2(-34)'),
]


def certificate(L,shorten_all=False,widen_splits=False,shift=0,tail_gate=14):
    assert tail_gate in (9,14)
    # These are the exact prefix cylinders supporting the §153 lower sum.
    import lau_density_window_ind as w
    from fractions import Fraction as F
    w.Q, w.Y_STAR, w.X_LO, w.X_HI, w.DMAX = 36, 11747609622379394, F(191305,262144), F(191306,262144), 100
    P = w.window_words()
    assert len(P) == 22325
    assert sum(wt for _, _, wt in P) == F(59848451430160172630688958977,2**98) < 1
    assert max(abs(sum(v)-2*36) for v, _, _ in P) == 28
    reserve = 4900000000
    mass, h = 400000000000000,110
    assert 3**67 > reserve*2**74 and (89*mass)**2 < 2**h
    src = getsource(base.certificate)
    # Restrict the projection grid; deleting admissible options only
    # decreases the pointwise certified envelope. A hit remains rigorous.
    old_grid = "range(43,86,2)"
    assert src.count(old_grid)==1
    src=src.replace(old_grid,"(67,69,71,73,75,77,79,81,83)")

    for old, new in (
        ('    sq = getsource(knot.certificate)', r'''    sq = getsource(knot.certificate).replace("F(349141,500000000)","F(38156,10**9)").replace("F(1,240000)", "F(1,4900000000)").replace("240000*2**74","4900000000*2**74").replace("3**58 >","3**67 >").replace("F(17,8), F(15)","F(513,256), F(15)").replace("F(74,10000)","F(200,100000)").replace("F(1,4), F(1)", "F(27,100), F(1)")
    a = '    # Add the comparison'
    boot_choice = '    assert source.count("delta0_blk=16544, Delta0_blk=1600") == 1\n    source = source.replace("delta0_blk=16544, Delta0_blk=1600","delta0_blk=1000, Delta0_blk=350")\n'
    boot_choice += '    assert source.count("q=13, y_star=481580") == 1\n    source = source.replace("q=13, y_star=481580", "q=36, y_star=11747609622379394")\n    assert source.count("S = seed(D0, d, 13,") == 1\n    source = source.replace("S = seed(D0, d, 13,", "S = seed(D0, d, 36,")\n'
    boot_choice += '    assert source.count("width=F(1,8192)") == 1\n    source = source.replace("width=F(1,8192)","width=F(1,262144)")\n'
    boot_choice += '    assert source.count(\'cfg["DF_b"], cfg["A_b"]\') == 1\n    source = source.replace(\'cfg["DF_b"], cfg["A_b"]\', "267293, cfg[\\"A_b\\"]")\n'
    adapt_terminal = '    source = source.replace("43, 305, 1020", "43, 510, 920").replace("max_B_bits=110", "max_B_bits=143").replace("1,10000), reserve_A3", "1,100000000), reserve_A3").replace("== 1326", "== 1431").replace("> 2**110", "> 2**143")\n'
    tag = '    old = "    # Add the comparison"'
    sq = sq.replace(tag, "    g = g.replace(" + repr(a) + ", " + repr(boot_choice+adapt_terminal+a) + ", 1)\n"+tag)
'''),
        ('3620000000000','(569_993_000_000)'),
        ('4066418400000','640284536760'),
        ('32000000',str(mass)),
        ('"2**63"','"2**110"'),
        ('"193","204"','"193","251"'),
        ('*knot.FINITE_EDITS[1:]]','*[(old,new.replace("r<200","r<410")) for old,new in knot.FINITE_EDITS[1:]], *DYNAMIC, *BOOT, ("eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()", "eps_A3_lo = Iv.from_frac(Fraction(1,4899999999)).hi_iv()")]'),
    ):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    for old,new in (('gate+" - credit"','gate.replace(" + 71"," + 103")+" - credit"'),("+71","+103"),("-71+credit","-103+credit"),("kstar-142","kstar-206")):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    if shorten_all:
        for old,new in (
            ("k+L-max(prefix_depths)+1","k+L-64-max(prefix_depths)+1"),
            ("last_trim=kstar-2","last_trim=kstar-1"),
            ("and last_trim<kstar-1","and last_trim==kstar-1"),
            ("hh=kstar+L-J","hh=kstar+Lshort-J"),
            ("trim=kstar-2","trim=kstar-1"),
            ("keep=1","keep=0"),
        ):
            assert src.count(old)==1,old
            src=src.replace(old,new)
    src = src.replace("F(112332,100000)", "F(112333,100000)")
    src = src.replace("Fraction(3*max(0,75-r),150)", "Fraction(3*max(0,104-r),104)-Fraction(max(0,min(104-r,r-40)),160)")
    if widen_splits:
        old="(49,51,53,55,57)"
        assert src.count(old)==1
        src=src.replace(old,"(47,49,51,53,55,57,59,61,63,65)")
    if shift:
        assert shift > 0
        point='    b = phase.seed.B1'
        assert src.count(point)==1
        old_limit="                crossed = True\n                break"
        new_limit="                crossed = True\n                if hhi >= min(d0+k-1,d0+kstar+"+str(shift)+"):\n                    break\n                continue"
        src=src.replace(point, point+"\n    assert b.count("+repr(old_limit)+")==1\n    b=b.replace("+repr(old_limit)+","+repr(new_limit)+")")
        old_cross = '"k = kstar"'
        assert src.count(old_cross)==1
        src=src.replace(old_cross, '"kstar = min(k-1,kstar+'+str(shift)+')\\n    k = kstar"')
    assert shorten_all and shift>0
    assert src.count("        candidates=[]")==1
    scan = """
        from itertools import accumulate
        grid=sorted((R,*depths))
        xlo=d+2
        cuts={xlo,H+1}
        for D in grid:
            cuts.update(v*D+1 for v in range((xlo-1)//D+1,(H-1)//D+1))
        envs=[([],[]) for _ in grid]
        for x in sorted(cuts-{H+1}):
            value=-1
            for j in range(len(grid)-1,-1,-1):
                D=grid[j]
                value=max(value,short_nums[(x-1)//R-short_start] if D==R else bval(D,x))
                xs,vs=envs[j]
                if not vs or vs[-1]!=value:
                    xs.append(x)
                    vs.append(value)
        def interval_data(xs,vs):
            pref=list(accumulate(((b-a)*q for a,b,q in zip(xs,xs[1:],vs)),initial=0))
            def at(z):
                i=bisect_right(xs,z)-1
                assert i>=0 and z<=H+1
                return pref[i]+(z-xs[i])*vs[i]
            return xs,at
        envs=[interval_data(xs,vs) for xs,vs in envs]
        lows=[short_m3+1]+[v*R+1 for v in range(short_start+1,(H-1)//R+1)]
        _,low_at=interval_data(lows,short_nums)
        ox=[xlo]+[v*R+1 for v in range((xlo-1)//R+1,(H-1)//R+1)]
        _,ordinary_at=interval_data(ox,[nums[(x-1)//R-v0] for x in ox])
        def restrict(lo,hi,b,a,c):
            if a>0: lo=max(lo,-((b-c)//a))
            elif a<0: hi=min(hi,(b-c)//(-a))
            elif b<c: hi=lo-1
            return lo,hi
        def floors(n,a,b,m):
            ans=0
            while True:
                q,a=divmod(a,m)
                r,b=divmod(b,m)
                ans+=q*n*(n-1)//2+r*n
                if a*n+b<m: return ans
                n,b=divmod(a*n+b,m)
                a,m=m,a
        assert 0 <= floor_cap <= 9*unit and max(short_nums)<=9*unit
        peak=None
        chosen=None
        pieces_checked=0
        for J in depths:
            if J<R: continue
            begin=max(J+2,kbase-2**40,short_m3+1-Lshort+J)
            if begin>kstar: continue
            groups=[]
            events={begin,kstar}
            events.update(z for x in ox if begin<(z:=x-d-1)<kstar)
            for j,D in enumerate(grid):
                a=max(1,J-D+1)
                b0=J-grid[j-1] if j else None
                if b0 is not None and a>b0: continue
                xs,at=envs[j]
                groups.append((a,b0,at))
                events.update(z for x in xs if begin<(z:=x-d+a-2)<kstar)
                if b0 is not None:
                    events.update(z for x in xs if begin<(z:=x-d+b0-1)<kstar)
            events.update(z for x in lows if begin<(z:=x-Lshort+J-1)<kstar)
            def product(k):
                return sum(at(d+k-a+2)-at(xlo if b0 is None else d+k-b0+1)
                           for a,b0,at in groups)
            def values(k):
                p=product(k)
                return low_at(k+Lshort-J+1)-p,p+(J-k-d//2-103)*unit,p
            pts=sorted(events)
            for a,b in zip(pts,pts[1:]+[kstar+1]):
                m=b-a
                l0,f0,p0=values(a)
                l1,f1,p1=values(a+1) if m>1 else (l0,f0,p0)
                ls,fs,ps=l1-l0,f1-f0,p1-p0
                assert (l0+(m-1)*ls,f0+(m-1)*fs,p0+(m-1)*ps)==values(b-1)
                lo,hi=0,m-1
                if ls>0: lo=max(lo,-(l0//ls))
                elif ls<0: hi=min(hi,l0//(-ls))
                elif l0<0: continue
                if lo>hi: continue
                pieces_checked+=1
                z=hi if fs>=0 else lo
                peak=max(peak or (f0+fs*z,a+z,J), (f0+fs*z,a+z,J))
                lo,hi=restrict(lo,hi,l0,ls,18*unit+1)
                S0=ordinary_at(d+a+1)
                Ss=ordinary_at(d+a+2)-S0 if m>1 else 0
                assert S0+(m-1)*Ss==ordinary_at(d+b)
                A0,As=J*unit+p0-S0,ps-Ss
                B0,Bs=(a+d//2+103)*unit+tail_gate*unit-S0,unit-Ss
                z0,zs=A0-B0,As-Bs
                sure,sure_hi=restrict(lo,hi,z0,zs,unit)
                first=sure if sure<=sure_hi else hi+1
                left,right=restrict(lo,min(hi,first-1),z0,zs,1)
                left,right=restrict(left,right,-z0,-zs,1-unit)
                if left<=right:
                    def count(n):
                        return (floors(n,As,A0+As*left,unit)
                                -floors(n,Bs,B0+Bs*left,unit))
                    if count(right-left+1)>0:
                        x,y=1,right-left+1
                        while x<y:
                            mid=(x+y)//2
                            if count(mid)>0: y=mid
                            else: x=mid+1
                        first=left+x-1
                if first<=hi:
                    assert (A0+As*first)//unit>(B0+Bs*first)//unit
                    row=(a+first,J,p0+ps*first,l0+ls*first,f0+fs*first)
                    chosen=row if chosen is None else min(chosen,row)
        assert chosen is not None, ("all-k raw peak",L,kbase,kstar,pieces_checked, None if peak is None else (str(Fraction(peak[0],unit)),*peak[1:]))
        k,J,p,low_excess,raw=chosen
        assert Lshort>=max(J,*depths) and k+Lshort-J+1>short_m3
        top=d+k
        S=sum((min(top,(v+1)*R)-max(d+2,v*R+1)+1)*nums[v-v0]
                     for v in range((d+1)//R,(top-1)//R+1))
        G=(J*unit+p-S)//unit
        assert S-k*unit-(d//2+103)*unit+G*unit>tail_gate*unit
        Q=(k-1)*Lshort-k-206
        Rmulti=k-11+(19*Q)//12
        witness.update(projection=J,credit=G,short_window=Lshort,trimmed_factors=k-1,
                       untrimmed_factors=0,selector_multiplicity_exponent=str(Rmulti),
                       low_shell_surplus_units=str(low_excess),raw_gate=str(Fraction(raw,unit)),tail_charged_gate_floor=str(Fraction(S-k*unit-(d//2+103)*unit+G*unit,unit)-9),
                       scan_start_crossing=kbase,scan_end=kstar,checked_shell_legal_pieces=pieces_checked)
        return k,G,S
        candidates=[]"""
    src=src.replace("        candidates=[]",scan)
    src=src.replace("def prefix_envelope(d,kstar,y0","def prefix_envelope(d,kbase,kstar,y0")
    src=src.replace("prefix_envelope(d0,kstar,y0","prefix_envelope(d0,kbase,kstar,y0")
    src=src.replace("kstar = min(k-1,kstar+","kbase = kstar\\nkstar = min(k-1,kstar+")
    src=src.replace("kbase = kstar\\nkstar","kbase = kstar\\n    kstar")
    tail = """    Z_final_lo = (c_cur.sq() - c_cur*alpha_tail_sum - d_prev*alpha_J1_base - beta_tail_sum).lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-52)), "lagged square-mass budget too small"
    c_final = Z_final_lo.sqrt().lo_iv()

"""
    assert src.count("prefix_tail=knot.TAIL")==1
    src=src.replace("prefix_tail=knot.TAIL", "prefix_tail="+repr(tail))
    scope=dict(vars(base),BOOT=BOOT,tail_gate=tail_gate,DYNAMIC=[('    for _ in range(R_prop_steps + 1):\n        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)\n', ''), ('        d_r, d_next = deltas_prop[r], deltas_prop[r + 1]\n        Q_r = d_r + d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n', '        d_r = deltas_prop[r]\n'), ('        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n', '        bounds = (\n            (LOG2_43_LO*D_cur - Delta_S - 1001)/LOG2_3_HI - d_r,\n            (LOG2_43_LO*(D_cur+d_r) - Delta_S-u_r-2)/2,\n            LOG2_43_LO*d_r -(2*Delta_S+u_r)+d_r-2,\n        )\n        d_next = min(d_r*g_prop_frac//1,*(-((-q)//1)-1 for q in bounds))\n        assert d_next >= d_r\n        deltas_prop.append(d_next)\n        Q_r=d_r+d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n')])
    src=src.replace("F(112332,100000)", "F(112333,100000)")
    src = src.replace("Fraction(3*max(0,75-r),150)", "Fraction(3*max(0,104-r),104)-Fraction(max(0,min(104-r,r-40)),160)")
    exec(compile(src,"<fixed-reserve wide spacing>","exec"),scope)
    original = base.knot.atom_tail
    atom = getsource(original)
    for o,n in (("step=d//x","m=129 if power==1 else 257\n    step=d//((16 if power==1 else 32)*x)"),("range(7)","range(m)"),("if i==6:","if i==m-1:")):
        assert atom.count(o)==1, o
        atom=atom.replace(o,n)
    tail_scope=dict(vars(base.knot))
    exec(compile(atom,"<thirty-three signed slabs>","exec"),tail_scope)
    base.knot.atom_tail=tail_scope["atom_tail"]
    try:
        ans = scope["certificate"](L)
    finally:
        base.knot.atom_tail=original
    k=int(ans["seed"]["k"])
    assert L+2 <= 4228980000 and k < 2*(2833481334060-1)
    if shorten_all:
        ans['seed']['name'] = 'No long anchor; conductor-wise maxima on every shorter window'
    return ans


if __name__ == "__main__":
    L = int(sys.argv[1])
    try:
        out=certificate(L,True,True,2**36,int(sys.argv[2]) if len(sys.argv)>2 else 14)
    except AssertionError as exc:
        if not exc.args or not isinstance(exc.args[0],tuple) or exc.args[0][0]!="all-k raw peak":
            raise
        _, nominal, crossing, upper, pieces, raw_peak=exc.args[0]
        if raw_peak is None:
            raise
        raw,k,J=raw_peak
        # Report the peak even if positive but below the certificate threshold.
        out=dict(nominal_width=nominal, actual_width=nominal-64,
                 selector_period=640284536760, crossing=crossing,
                 lower_depth=crossing-2**40,upper_depth=upper,
                 checked_shell_legal_pieces=pieces,
                 certified_envelope_raw_peak=raw,k_at_peak=k,J_at_peak=J)
    print(json.dumps(out,indent=2))
