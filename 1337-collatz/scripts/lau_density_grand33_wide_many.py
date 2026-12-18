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


    def geometry(v,J):
        ap = (L-(J-1)-60)//2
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
        params=[geometry(v,J) for J in sorted({R,*improved_depths})]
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
    def prefix_saving(v, J, evaluator):
        ap,sav = geometry(v,J)
        s,eta,fixed_loss = costs(v,evaluator)
        loss = fixed_loss+(2*eta+1)*ap
        raw = Fraction(sav-loss,2*s*s)
        if J in improved_depths:
            raw = hull_loss(v,ap,sav,raw)
        return raw-Fraction(1,10**10)


    def floor_sum(n,m,a,b):
        result=0
        while True:
            q,a=divmod(a,m)
            result+=q*n*(n-1)//2
            q,b=divmod(b,m)
            result+=q*n
            y=a*n+b
            if y<m:
                return result
            n,b=divmod(y,m)
            m,a=a,m

    def restrict_gt(lo,hi,val,slope,threshold):
        if slope>0:
            lo=max(lo,(threshold-val)//slope+1)
        elif slope<0:
            hi=min(hi,(val-threshold-1)//(-slope))
        elif val<=threshold:
            hi=lo-1
        return lo,hi

    def first_gate(n,unit,raw,ds,a,da):
        lo,hi=restrict_gt(0,n-1,raw,ds,unit)
        best=lo if lo<=hi else n
        lo,hi=restrict_gt(0,best-1,raw,ds,0)
        lo,hi=restrict_gt(lo,hi,-raw,-ds,-unit-1)
        if lo<=hi:
            b,db=raw-a,ds-da
            def count(t):
                return floor_sum(t,unit,db,b+db*lo)-floor_sum(t,unit,-da,-a-da*lo)
            count_hi=count(hi-lo+1)
            assert 0<=count_hi<=hi-lo+1
            if count_hi:
                l,r=1,hi-lo+1
                while l<r:
                    mid=(l+r)//2
                    if count(mid):
                        r=mid
                    else:
                        l=mid+1
                return lo+l-1
        return best if best<n else None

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
                value = min(floor_cap,max(0, (prefix_saving(v,D,evaluator)*unit).__floor__()))
                best = value if best is None else min(best,value)
                series.append(best)
            bars[D] = (start,series)
        def bval(D,x):
            start,series=bars[D]
            return series[(x-1)//D-start]
        candidates=[]
        for J in depths:
            if J < R:
                continue
            lo=d_plus_two
            cuts={lo,H+1}
            for D in (R,*depths):
                cuts.update(z for z in (H-J+D+1,) if lo<z<=H)
                cuts.update(v*D+1 for v in range((lo-1)//D+1,(H-1)//D+1))
            net=0
            trace=[]
            cuts=sorted(cuts)
            for l,r in zip(cuts,cuts[1:]):
                old=nums[(l-1)//R-v0]
                assert (l-1)//R==(r-2)//R
                best,D=max((old if D==R else bval(D,l),D)
                           for D in (R,*depths) if D>=J-H+l)
                assert D>=J-H+r-1 and (l-1)//D==(r-2)//D
                net+=(r-l)*(best-old)
                if D!=R:
                    trace.append((l,r-1,D))
            candidates.append(((J*unit+net)//unit,J,trace,net))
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
                value=max(value,nums[(x-1)//R-v0] if D==R else bval(D,x))
                xs,vs=envs[j]
                if not vs or vs[-1]!=value:
                    xs.append(x)
                    vs.append(value)
        def lookup(xs,vs,x):
            i=bisect_right(xs,x)-1
            assert i>=0 and x<=H
            return vs[i]
        def band_sum(xs,vs,lo,hi):
            i=bisect_right(xs,lo)-1
            assert 0<=i and lo<=hi<=H
            ans=0
            while lo<=hi:
                end=min(hi+1,xs[i+1] if i+1<len(xs) else H+1)
                ans+=(end-lo)*vs[i]
                lo=end
                i+=1
            return ans
        def scan_for(plan):
            credit,J,trace,net=plan
            lower=max(J+1,kstar-2**38, y0-L+J-1)
            assert J<=min(lower,L+1) and lower+L-J+1>=y0
            assert lower>J-grid[0]+1
            groups=[]
            for j, D in enumerate(grid):
                a=max(1,J-D+1)
                b0=J-grid[j-1] if j else None
                if b0 is None or a<=b0:
                    groups.append((a,b0,*envs[j]))
            def pieces(k):
                return sum(band_sum(xs,vs,d+2 if b0 is None else d+k-b0+1,d+k-a+1)
                           for a,b0,xs,vs in groups)
            def base(k):
                top=d+k
                return sum((min(top,(v+1)*R)-max(d+2,v*R+1)+1)*nums[v-v0]
                           for v in range((d+1)//R,(top-1)//R+1))
            assert pieces(kstar)-base(kstar)==net
            fixed=(d//2+71-J)*unit+unit//512
            x=lower
            val=pieces(x)-x*unit-fixed
            initial=val
            events=defaultdict(int)
            slope=-unit
            for a,b0,xs,vs in groups:
                slope+=lookup(xs,vs,d+x-a+2)
                if b0 is not None:
                    slope-=lookup(xs,vs,d+x-b0+1)
                for i in range(1,len(xs)):
                    delta=vs[i]-vs[i-1]
                    inc=xs[i]-d+a-2
                    if lower<inc<kstar: events[inc]+=delta
                    if b0 is not None:
                        out=xs[i]-d+b0-1
                        if lower<out<kstar: events[out]-=delta
            accepted=None
            abase=base(x)-(x+d//2+71)*unit-unit//512
            ordinary={v*R-d for v in range((d+lower)//R+1,(d+kstar)//R+1)}
            for end in sorted({*events,*ordinary,kstar}):
                da=nums[(d+x)//R-v0]-unit
                delta=first_gate(end-x,unit,val,slope,abase,da)
                if delta is not None:
                    accepted=x+delta
                    val+=delta*slope
                    abase+=delta*da
                    break
                val+=(end-x)*slope
                abase+=(end-x)*da
                x=end
                slope+=events.get(x,0)
            if accepted is None:
                assert x==kstar
                if abase+((val-abase)//unit)*unit>0:
                    accepted=kstar
                else:
                    return None
            k=accepted
            actual=pieces(k)
            assert actual-k*unit-fixed==val
            base_value=base(k)
            assert abase==base_value-(k+d//2+71)*unit-unit//512
            credit=(J*unit+actual-base_value)//unit
            assert abase+credit*unit>0
            digest=hashlib.sha256(json.dumps(trace,separators=(",",":")).encode("ascii")).hexdigest()
            log=dict(projection=J,credit=credit,k_scan_start=lower,
                     start_margin=str(Fraction(initial,unit)),slope_breakpoints=len(events),
                     top_split_trace_sha256=digest,base_crossing_credit=(J*unit+net)//unit,
                     exact_unfloored_margin=str(Fraction(val,unit)))
            return k,credit,base_value,log

        hits=[x for plan in candidates if (x:=scan_for(plan)) is not None]
        if not hits:
            cc,j,_,net=max(candidates)
            ordinary=sum((min(H,(v+1)*R)-max(d+2,v*R+1)+1)*nums[v-v0]
                         for v in range((d+1)//R,(H-1)//R+1))
            raise AssertionError(("no candidate depth crossed the exact floored gate",kstar,j,cc,
                                  str(Fraction(ordinary,unit)-kstar-Fraction(d,2)-71+cc)))
        k,credit,base_value,log=min(hits,key=lambda t:(t[0],-t[1]))
        logs=[(x[3]["projection"],x[0],x[1]) for x in hits]
        witness.update(log,passing_depths=logs,checked_depth_count=len(candidates))
        return k,credit,base_value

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
    ans["seed"]["name"] = "Exact floor scan with explicit multisample-selector reserve"
    ans["seed"]["depth_grid"] = depths
    ans["seed"]["base_unit_crossing_k"] = ans["seed"].pop("max_margin_k")
    ans["seed"]["margin_at_chosen_k_lo"] = ans["seed"].pop("max_margin_lo")
    ans["seed"].update(witness)
    return ans


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv)>1 else 4228980000
    print(json.dumps(certificate(L), indent=2))
