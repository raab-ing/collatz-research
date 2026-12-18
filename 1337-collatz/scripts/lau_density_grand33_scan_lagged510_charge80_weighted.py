#!/usr/bin/env python3
"""Scan exact seed-depth breakpoints on the §93 all-short envelope."""
from inspect import getsource
from fractions import Fraction
import json
import sys

import lau_density_grand33_anchor_full as base


def certificate(L,shorten_all=False,widen_splits=False,shift=0):
    reserve = 4900000000
    mass = 120000000000
    assert 3**67 > reserve*2**74 and (89*mass)**2 < 2**87
    src = getsource(base.certificate)
    for old, new in (
        ('    sq = getsource(knot.certificate)', r'''    sq = getsource(knot.certificate).replace("F(1,240000)", "F(1,4900000000)").replace("240000*2**74","4900000000*2**74").replace("3**58 >","3**67 >").replace("F(17,8), F(15)","F(513,256), F(15)").replace("F(74,10000)","F(845,100000)").replace("F(1,4), F(1)", "F(31,100), F(1)")
    a = '    # Add the comparison'
    adapt_terminal = '    source = source.replace("43, 305, 1020", "43, 510, 920").replace("max_B_bits=110", "max_B_bits=143").replace("1,10000), reserve_A3", "1,1000000), reserve_A3").replace("== 1326", "== 1431").replace("> 2**110", "> 2**143")\n'
    tag = '    old = "    # Add the comparison"'
    sq = sq.replace(tag, "    g = g.replace(" + repr(a) + ", " + repr(adapt_terminal+a) + ", 1)\n"+tag)
'''),
        ('3620000000000','(28679*125*10**6)'),
        ('4066418400000','4026961785000'),
        ('32000000',str(mass)),
        ('"2**63"','"2**87"'),
        ('"193","204"','"193","228"'),
        ('*knot.FINITE_EDITS[1:]]','*knot.FINITE_EDITS[1:], *DYNAMIC, ("eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()", "eps_A3_lo = Iv.from_frac(Fraction(1,4899999999)).hi_iv()")]'),
    ):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    for old,new in (('gate+" - credit"','gate.replace(" + 71"," + 80")+" - credit"'),("+71","+80"),("-71+credit","-80+credit"),("kstar-142","kstar-160")):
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
        peak=None
        chosen=None
        pieces_checked=0
        for J in depths:
            if J<R: continue
            begin=max(J+2,kbase-2**40,short_m3+1-Lshort+J)
            if begin>kstar: continue
            groups=[]
            events={begin,kstar}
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
                return low_at(k+Lshort-J+1)-p,p+(J-k-d//2-80)*unit,p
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
                target=unit+(unit+39)//40
                if fs>0: lo=max(lo,(target-f0)//fs+1)
                elif fs<0: hi=min(hi,(f0-target-1)//(-fs))
                elif f0<=target: continue
                if lo<=hi:
                    row=(a+lo,J,p0+ps*lo,l0+ls*lo,f0+fs*lo)
                    chosen=row if chosen is None else min(chosen,row)
        assert chosen is not None, ("all-k raw peak",L,kbase,kstar,pieces_checked, None if peak is None else (str(Fraction(peak[0],unit)),*peak[1:]))
        k,J,p,low_excess,raw=chosen
        assert low_excess >= 2*max(short_nums)
        index_bands=[]
        for j,D in enumerate(grid):
            a=max(1,J-D+1)
            b=k-1 if j==0 else J-grid[j-1]
            if b<a: continue
            xs,at=envs[j]
            cuts=sorted({a,b+1,*[d+k+2-x for x in xs if a<d+k+2-x<=b]})
            for lo,hi in zip(cuts,cuts[1:]):
                x=d+k-lo+1
                val=at(x+1)-at(x)
                y=d+k-hi+2
                assert at(y+1)-at(y)==val
                index_bands.append((lo,hi,val))
        index_bands.sort()
        assert index_bands[0][0]==1 and index_bands[-1][1]==k
        assert sum((hi-lo)*val for lo,hi,val in index_bands)==p
        assert all(l[1]==r[0] and l[2]<=r[2] for l,r in zip(index_bands,index_bands[1:]))
        events=sorted({2,k-2,*[x for a,_,_ in index_bands for x in (a-1,a) if 2<x<k-2]})
        starts=[lo for lo,_,_ in index_bands]
        charges={}
        for lo,hi in zip(events,events[1:]):
            a=index_bands[bisect_right(starts,lo)-1][2]
            b=index_bands[bisect_right(starts,lo+1)-1][2]
            c=(a+b+unit-1)//unit
            charges[c]=charges.get(c,0)+hi-lo
        assert sum(charges.values())==k-4
        witness.update(pair_charge_histogram=dict(sorted(charges.items())),
                       max_low_shell_factor_units=str(max(short_nums)))

        assert Lshort>=max(J,*depths) and k+Lshort-J+1>short_m3
        top=d+k
        S=sum((min(top,(v+1)*R)-max(d+2,v*R+1)+1)*nums[v-v0]
                     for v in range((d+1)//R,(top-1)//R+1))
        G=(J*unit+p-S)//unit
        assert S-k*unit-(d//2+80)*unit+G*unit>unit//512
        Q=(k-1)*Lshort-k-160
        Rmulti=k-11+(19*Q)//12
        witness.update(projection=J,credit=G,short_window=Lshort,trimmed_factors=k-1,
                       untrimmed_factors=0,selector_multiplicity_exponent=str(Rmulti),
                       low_shell_surplus_units=str(low_excess),raw_gate=str(Fraction(raw,unit)),
                       scan_start_crossing=kbase,scan_end=kstar,checked_shell_legal_pieces=pieces_checked)
        return k,G,S
        candidates=[]"""
    src=src.replace("        candidates=[]",scan)
    src=src.replace("def prefix_envelope(d,kstar,y0","def prefix_envelope(d,kbase,kstar,y0")
    src=src.replace("prefix_envelope(d0,kstar,y0","prefix_envelope(d0,kbase,kstar,y0")
    src=src.replace("kstar = min(k-1,kstar+","kbase = kstar\\nkstar = min(k-1,kstar+")
    src=src.replace("kbase = kstar\\nkstar","kbase = kstar\\n    kstar")
    tail = """    Z_final_lo = (c_cur.sq() - c_cur*alpha_tail_sum - d_prev*alpha_J1_base - beta_tail_sum).lo_iv()
    assert Z_final_lo.gt(Iv.pow2(-45)), "lagged square-mass budget too small"
    c_final = Z_final_lo.sqrt().lo_iv()

"""
    assert src.count("prefix_tail=knot.TAIL")==1
    src=src.replace("prefix_tail=knot.TAIL", "prefix_tail="+repr(tail))
    scope=dict(vars(base),DYNAMIC=[('    for _ in range(R_prop_steps + 1):\n        deltas_prop.append((deltas_prop[-1] * g_prop_frac.numerator) // g_prop_frac.denominator)\n', ''), ('        d_r, d_next = deltas_prop[r], deltas_prop[r + 1]\n        Q_r = d_r + d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n', '        d_r = deltas_prop[r]\n'), ('        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n', '        bounds = (\n            (LOG2_43_LO*D_cur - Delta_S - 1001)/LOG2_3_HI - d_r,\n            (LOG2_43_LO*(D_cur+d_r) - Delta_S-u_r-2)/2,\n            LOG2_43_LO*d_r -(2*Delta_S+u_r)+d_r-2,\n        )\n        d_next = min(d_r*g_prop_frac//1,*(-((-q)//1)-1 for q in bounds))\n        assert d_next >= d_r\n        deltas_prop.append(d_next)\n        Q_r=d_r+d_next\n        assert Q_r * LOG2_3_HI + Delta_S - LOG2_43_LO * D_cur < -1001\n        assert 2 * d_next + (Delta_S + u_r) + 2 < LOG2_43_LO * (D_cur + d_r)\n')])
    src=src.replace("F(112332,100000)", "F(112333,100000)")
    src = src.replace("Fraction(3*max(0,75-r),150)", "Fraction(27*max(0,75-r),1200)")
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
        out=certificate(L,True,True,2**36)
    except AssertionError as exc:
        if not exc.args or not isinstance(exc.args[0],tuple) or exc.args[0][0]!="all-k raw peak":
            raise
        _, nominal, crossing, upper, pieces, raw_peak=exc.args[0]
        if raw_peak is None:
            raise
        raw,k,J=raw_peak
        assert Fraction(raw)<=0
        out=dict(nominal_width=nominal, actual_width=nominal-64,
                 selector_period=4026961785000, crossing=crossing,
                 lower_depth=crossing-2**40,upper_depth=upper,
                 checked_shell_legal_pieces=pieces,
                 certified_envelope_raw_peak=raw,k_at_peak=k,J_at_peak=J)
    if "seed" in out:
        info=out["seed"]
        counts=info["pair_charge_histogram"]
        m=int(info["k"])-4
        assert Fraction(info["raw_gate"])>Fraction(53,50)
        x=Fraction(3,50)*Fraction(263,240)
        assert 15*(x+x*x/2)>1
        H=sum(Fraction(n,1+3**j) for j,n in counts.items())
        W=sum(n*(1+3**j) for j,n in counts.items())
        budget=Fraction(63,1024)
        correction=Fraction(1025,2048)
        lattice=2**40
        def fit(weight):
            lo,hi=0,lattice
            while hi-lo>1:
                j=(lo+hi)//2
                if correction*weight*Fraction(j,lattice)**2<budget: lo=j
                else: hi=j
            assert correction*weight*Fraction(lo,lattice)**2<budget<=correction*weight*Fraction(lo+1,lattice)**2
            return Fraction(lo,lattice)
        lam=fit(H)
        U=fit(W)
        gross=lam*H
        assert sum(counts.values())==m and max(counts)<=18
        assert lam/(1+3**max(counts)) >= Fraction(1,2**60)
        assert gross>m*U+1 and gross>70000 and gross<Fraction(m,2)
        out["overlap"]={"inverse_weight_sum":str(H),"weight_sum":W,"weighted_multiplier":str(lam),
                        "uniform_fraction":str(U),"gross_total_overlap_over_M":str(gross),
                        "gross_uniform_overlap_over_M":str(m*U),"weighted_loss_bound":str(correction*H*lam**2),
                        "relative_loss_budget":str(budget),"retention_fraction":"1/1024"}
    print(json.dumps(out,indent=2))
