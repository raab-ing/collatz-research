#!/usr/bin/env python3
"""Replay full-product monotone conductor envelopes on the §71 coupling-free window period."""
from inspect import getsource
from functools import lru_cache
from fractions import Fraction
import json
import hashlib
from bisect import bisect_right
from collections import defaultdict
import sys
from types import SimpleNamespace

import lau_density_grand33_tapered_window as knot
import lau_density_grand33_greedy as greedy
import lau_density_grand33_phase_round as phase


def certificate(L):
    Lshort=L-64
    r = (L-60)*125//237
    R = r+1
    depths = tuple(1+(L-60)*p//100 for p in range(43,86,2))
    improved_depths = {1+(L-60)*p//100 for p in (49,51,53,55,57)}
    b = phase.seed.B1
    old = "    k, critical = first"
    assert b.count(old)==1
    b = b.replace("assert first is not None and max_slack > 0","k = kstar")
    b = b.replace(old, """
    y0 = m_reg3_max+1
    assert k+L-max(prefix_depths)+1 > m_reg3_max
    assert max(prefix_depths) <= min(k,L+1)
    k, credit, critical = prefix_envelope(d0,kstar,y0,R,v0,nums,prefix_depths,rounded_24)
    max_slack = Fraction(critical-k*unit-fixed,unit)+credit
    assert max_slack > Fraction(1,512), ("gate",k,credit,str(max_slack))
""")
    proxy = SimpleNamespace(**{**vars(phase.seed), "B1": b})

    src = getsource(greedy.certificate)
    old = '    sq = getsource(square.certificate)'
    assert src.count(old) == 1
    sq = getsource(knot.certificate)
    for a,b in (
         ("3650000000000","3620000000000"),
         ("4099680000000","4066418400000"),
         ("24000000","32000000"),
         ("2**62","2**63"),
         ('"193","203"','"193","204"'),
    ):
        assert sq.count(a)==1
        sq=sq.replace(a,b)
    spacing_anchor = '    old = "    # Add the comparison"'
    assert sq.count(spacing_anchor) == 1
    spacing_patch = ('    assert source.count("F(11225,10000)") == 1\n'
                     '    source = source.replace("F(11225,10000)", "F(112332,100000)").replace("F(1232,10000)", "F(12332,100000)")\n')
    sq = sq.replace(spacing_anchor, "    g = g.replace('    # Add the comparison', " + repr(spacing_patch + "    # Add the comparison") + ", 1)\n" + spacing_anchor)
    edit0, mask=knot.FINITE_EDITS[0]
    assert mask=="z1_frac + kz_frac * r - Fraction(max(0,75-r),75)"
    steep_edits=[(edit0,"z1_frac + kz_frac * r - Fraction(3*max(0,75-r),150)"),*knot.FINITE_EDITS[1:]]
    a = "    L = 4300000000"
    assert sq.count(a) == 1
    sq = sq.replace(a, "    L = 4702700000")  # §61 wrapper replaces this sentinel.
    src = src.replace(old, "    sq = reserve_code")
    a = '    old = \'    new_buckets = seed.B1.replace(old, new)\''
    assert src.count(a) == 1
    src = src.replace(a, '''    gate_old = "    def with_phase(fn, changes):"
    assert src.count(gate_old) == 1
    src = src.replace(gate_old, gate_patch)
'''+a)
    gate_patch = """    def with_phase(fn, changes):
        if fn is seed.base.c.certify_seed_tier3B_W2_VMVT:
            gate = "req_sum_beta = Fraction(k) + Fraction(d0,2) + 71"
            assert sum(n.count(gate) for _,n in changes) == 1
            changes = [(o,n.replace(gate,gate+" - credit")) for o,n in changes]
"""


    def geometry(v,J,width=L):
        ap = (width-(J-1)-60)//2
        j0 = (2*(v+1)*J+v)//(2*(2*ap+J))+1
        j1 = ((4*v+2)*J+v)//(4*(ap+J))
        assert 1 <= j0 <= j1 < v
        cnt = j1-j0+1
        sav = ((2*ap+J)*(cnt*(j0+j1)//2)-cnt*(v+1)*J
               -Fraction(cnt*v,2)+J*((v-j1-1)*(v-j1)//2))
        return ap,sav

    @lru_cache(maxsize=None)
    def all_choices(v):
        U = greedy.UNIT
        d,s = v*U,v
        params=[geometry(v,J) for J in sorted({R,*improved_depths})]+[geometry(v,J,Lshort) for J in sorted({R,*improved_depths})]
        keys=[(a,int(2*sav)) for a,sav in params]
        assert all(n==2*sav for (_,n),(_,sav) in zip(keys,params))
        offsets=[(n-2*(v*(v+1)+1)*a)*U for a,n in keys]
        best=[None]*len(keys)
        for T in range(1,3*v+1):
            low,cap=(v+1)//2,(3*v//4 if T==1 else v)
            assert 2<=low<=cap
            center=-(-(v*(v+1)*U+2*d)//(2*(v+1)*U))
            m=low
            num,den=greedy.gain(v,m,d)
            for j in (max(low,min(cap,center)),cap):
                x,y=greedy.gain(v,j,d)
                if x*den>num*y: m,num,den=j,x,y
            d+=num//m
            s+=min(v,m+1)
            assert d<=v*(v+1)//2*U and s<=6*v*v
            ss=s*s
            for j,((a,_),offset) in enumerate(zip(keys,offsets)):
                z=offset+4*a*d
                prev=best[j]
                if prev is None or z*prev[0]>prev[4]*ss:
                    best[j]=(ss,s,T,d,z)
        return {key:row[1:4] for key,row in zip(keys,best)}

    def hull_choice(v,a,sav):
        assert 2*sav==int(2*sav)
        return all_choices(v)[a,int(2*sav)]

    loss_src=getsource(greedy.better_loss)
    check="s, T, D = greedy(v, a, sav)"
    assert loss_src.count(check)==1
    loss_env={**vars(greedy),"hull_choice":hull_choice}
    exec(loss_src.replace(check,"s, T, D = hull_choice(v, a, sav)"),loss_env)
    hull_loss=loss_env["better_loss"]

    @lru_cache(maxsize=None)
    def costs(v,evaluator):
        s,_,eta,logD = evaluator(v)
        return s,eta,v*greedy.frac_log3_hi(9*s)+2*s*greedy.frac_log3_hi_frac(1+greedy.PI_HI*v)+2*logD

    @lru_cache(maxsize=None)
    def prefix_saving(v, J, evaluator, width=L):
        ap,sav = geometry(v,J,width)
        s,eta,fixed_loss = costs(v,evaluator)
        loss = fixed_loss+(2*eta+1)*ap
        raw = Fraction(sav-loss,2*s*s)
        if J in improved_depths or (J==R and width!=L):
            raw = hull_loss(v,ap,sav,raw)
        return raw-Fraction(1,10**10)


    def prefix_envelope(d,kstar,y0,R,v0,nums,depths,evaluator):
        unit = 2**80
        d_plus_two,H=d+2,d+kstar
        floor_cap = nums[0]
        assert y0 <= H-(max(depths)-R)+1
        bars = {}
        for D in depths:
            best = None
            start = (y0-1)//D
            series = []
            for v in range(start,(H-1)//D+1):
                value = min(floor_cap,max(0, (prefix_saving(v,D,evaluator,Lshort)*unit).__floor__()))
                best = value if best is None else min(best,value)
                series.append(best)
            bars[D] = (start,series)
        def bval(D,x):
            start,series=bars[D]
            return series[(x-1)//D-start]
        short_m3=min(200*Lshort,d//5)
        assert Lshort>=R and y0==min(200*L,d//5)+1
        last_trim=kstar-2
        assert H-last_trim+1>short_m3 and last_trim<kstar-1
        xlow=H-last_trim+1
        short_start=short_m3//R
        short_nums=[]
        for v in range(short_start,(H-1)//R+1):
            z=min(floor_cap,max(0,(prefix_saving(v,R,evaluator,Lshort)*unit).__floor__()))
            short_nums.append(min(z,short_nums[-1]) if short_nums else z)
        base_value=sum((min(H,(v+1)*R)-max(d+2,v*R+1)+1)*nums[v-v0]
                       for v in range((d+1)//R,(H-1)//R+1))
        candidates=[]
        for J in depths:
            if J < R:
                continue
            lo=d_plus_two
            xhigh=H-J
            assert lo<=xlow<=xhigh<H
            cuts={lo,xlow,xhigh+1,H+1}
            for D in (R,*depths):
                cuts.update(z for z in (H-J+D+1,) if lo<z<=H)
                cuts.update(v*D+1 for v in range((lo-1)//D+1,(H-1)//D+1))
            net=0
            trace=[]
            cuts=sorted(cuts)
            for l,r in zip(cuts,cuts[1:]):
                old=nums[(l-1)//R-v0]
                assert (l-1)//R==(r-2)//R
                if l<xlow:
                    assert r<=xlow
                    best,D=old,R
                else:
                    best,D=max((bval(D,l),D) for D in depths if D>=J-H+l)
                    if R>=J-H+l:
                        best,D=max((best,D),(short_nums[(l-1)//R-short_start],R))
                    assert D>=J-H+r-1 and (l-1)//D==(r-2)//D
                net+=(r-l)*(best-old)
                if D!=R:
                    trace.append((l,r-1,D))
            hh=kstar+L-J
            assert hh>=short_m3+1
            lo_sum=sum((min(hh,(v+1)*R)-max(short_m3+1,v*R+1)+1)*short_nums[v-short_start]
                       for v in range(short_start,(hh-1)//R+1))
            if lo_sum>=base_value+net:
                candidates.append(((J*unit+net)//unit,J,trace,net,lo_sum))
        assert candidates, "low-conductor shell did not cover its top product"
        credit,J,trace,net,lo_sum=max(candidates)
        assert Lshort>=J and Lshort>=max(depths)
        trim=kstar-2
        keep=1
        base_value=sum((min(H,(v+1)*R)-max(d+2,v*R+1)+1)*nums[v-v0]
                       for v in range((d+1)//R,(H-1)//R+1))
        assert base_value-kstar*unit-(d//2+71)*unit+credit*unit>unit//512, (
            "mixed window margin",kstar,J,credit,str(Fraction(base_value,unit)-kstar-Fraction(d,2)-71+credit))
        assert 3*keep<2*(kstar-1) and kstar<2**42
        want_L=int(L)
        Q=(kstar-1)*want_L-64*trim-kstar-142
        assert Q>0
        Rmulti=kstar-11+(19*Q)//12
        witness.update(projection=J,credit=credit,short_window=Lshort,trimmed_factors=trim,
                       untrimmed_factors=keep,selector_multiplicity_exponent=str(Rmulti),
                       low_shell_surplus_units=str(lo_sum-base_value-net),
                       split_trace_sha256=hashlib.sha256(json.dumps(trace,separators=(",",":")).encode()).hexdigest())
        return kstar,credit,base_value

    witness={}
    hook = '            patched.__globals__["rounded_24"] = scope["_eval_vmvt_single_d"]'
    assert getsource(phase.certificate).count(hook) == 1
    phase_code = getsource(phase.certificate).replace(hook,hook+'''
            from functools import lru_cache
            patched.__globals__["rounded_24"] = lru_cache(maxsize=None)(patched.__globals__["rounded_24"])
            patched.__globals__["prefix_depths"] = prefix_depths
            patched.__globals__["prefix_envelope"] = prefix_envelope
''')
    env = {**vars(greedy), "reserve_code": sq, "square": knot, "better_loss": hull_loss, "gate_patch": gate_patch,
           "getsource": lambda f: phase_code.replace(
               "    scope = {**original.__globals__,", "    seed = proxy_seed\n    scope = {**original.__globals__,"
           ) if f is phase.certificate else getsource(f)}
    # Pass the cloned bucket module down to the nested phase namespace.
    old = ', "better_loss": better_loss}'
    assert src.count(old) == 2
    src = src.replace(old, ', "better_loss": better_loss, "proxy_seed": proxy_seed, "prefix_depths": prefix_depths, "prefix_envelope": prefix_envelope}')
    old = '    env = {**vars(square),'
    assert src.count(old) == 1
    src = src.replace(old, old+' "TAIL": prefix_tail, "FINITE_EDITS": prefix_finite, "knot_choice": knot_choice,')
    env.update(proxy_seed=proxy,prefix_depths=depths,prefix_envelope=prefix_envelope,
               prefix_tail=knot.TAIL,prefix_finite=steep_edits,knot_choice=knot.knot_choice)
    exec(compile(src,"<prefix-conditioned H24 seed>","exec"),env)
    ans = env["certificate"](L)
    k = int(ans["seed"]["k"])
    assert L+2 <= 4511500000 and k < 2*(2006751019911-1)
    ans["seed"]["name"] = "One zero anchor and conductor-wise maxima on every shorter window"
    ans["seed"]["depth_grid"] = depths
    ans["seed"]["base_unit_crossing_k"] = ans["seed"].pop("max_margin_k")
    ans["seed"]["margin_at_chosen_k_lo"] = ans["seed"].pop("max_margin_lo")
    ans["seed"].update(witness)
    return ans


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv)>1 else 4228980000
    print(json.dumps(certificate(L), indent=2))

