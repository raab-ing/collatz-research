#!/usr/bin/env python3
"""Replay the two-face obstruction for freely chosen projection cutoffs."""
from fractions import Fraction
from inspect import getsource
import json
import sys

import lau_density_grand33_extend510_shift_q36_t32late40_569993_1235051000 as ref


def edit(src):
    target="        for J in depths:\n"
    assert src.count(target)==1
    src=src.replace(target,"""        lo=d_plus_two
        # Optimize the projection cutoff J at the ordinary crossing
        # without changing the Fourier evaluation depths in bars.
        grid_J=sorted({R,*depths})
        breaks={lo,H+1}
        for D in grid_J:
            breaks.update(v*D+1 for v in range((lo-1)//D+1,(H-1)//D+1))
        edge=sorted(breaks)
        from collections import defaultdict
        change=defaultdict(int)
        J0,J1=R,max(depths)
        value=J0*unit
        for l,r in zip(edge,edge[1:]):
            old=nums[(l-1)//R-v0]
            vals=[old if D==R else bval(D,l) for D in grid_J]
            for j in range(len(vals)-2,-1,-1):
                vals[j]=max(vals[j],vals[j+1])
            value+=(r-l)*vals[0]
            for j,D in enumerate(grid_J[:-1]):
                debit=vals[j]-vals[j+1]
                xa=max(l,H+D-J0+1)
                value-=max(0,r-xa)*debit
                a,b=max(J0,H+D-r+1),min(J1,H+D-l+1)
                if a<b:
                    change[a]-=debit
                    change[b]+=debit
        J,slope,bestJ,best_raw=J0,unit,J0,value
        for end in sorted({*change,J1}):
            value+=(end-J)*slope
            if value>best_raw:
                best_raw,bestJ=value,end
            J=end
            slope+=change[end]
        for J in sorted({*depths,bestJ}):
""")

    # Track maxima of the unfloored directed score on both frontier faces.
    assert src.count("        for J in sorted({*depths,bestJ}):") == 1
    src=src.replace("        for J in sorted({*depths,bestJ}):",
'''        frontier = dict(best_cutoff_at_crossing=bestJ)
        frontier["crossing_unfloored_raw"] = best_raw
        for J in sorted({*depths,bestJ}):''')
    old_mark="            initial=val\n"
    assert src.count(old_mark)==1
    src=src.replace(old_mark,old_mark+"            cap_best=val\n")
    old_mark="                da=nums[(d+x)//R-v0]-unit\n"
    assert src.count(old_mark)==1
    src=src.replace(old_mark, "                cap_best=max(cap_best,val,val+(end-x)*slope)\n"+old_mark)
    old_mark="            if accepted is None:\n"
    assert src.count(old_mark)==1
    src=src.replace(old_mark,'''            if J==J1 and accepted is None:
                frontier["depth_cap_unfloored_threshold_excess"] = str(Fraction(cap_best,unit))
            if accepted is None:
''')
    old_mark='            raise AssertionError(("no candidate depth crossed the exact floored gate",kstar,j,cc,'
    assert src.count(old_mark)==1
    src=src.replace(old_mark,'''            frontier["crossing_unfloored_threshold_excess"] = str(Fraction(
                frontier.pop("crossing_unfloored_raw")-(kstar+d//2+71)*unit-32767*(unit//1024),unit))
            raise AssertionError(("no candidate depth crossed the exact floored gate",frontier,kstar,j,cc,''')
    anchor='            candidates.append(((J*unit+net)//unit,J,trace,net))'
    assert src.count(anchor)==1
    src=src.replace(anchor, "            if J==bestJ:\n                base_at_crossing=sum((r-l)*nums[(l-1)//R-v0] for l,r in zip(cuts,cuts[1:]))\n                assert J*unit+base_at_crossing+net==best_raw\n"+anchor)
    return src


def run(width):
    source=getsource(ref.certificate)
    old='    scope=dict(vars(base)'
    assert source.count(old)==1
    source=source.replace(old,'    src = edit(src)\n'+old)
    for old,new in (("16385*(unit//512)","32767*(unit//1024)"),
                    ("Fraction(16385,512)","Fraction(32767,1024)")):
        assert source.count(old)==1
        source=source.replace(old,new)
    scope=dict(vars(ref),edit=edit)
    exec(compile(source,"<§222 frontier replay>","exec"),scope)
    try:
        return scope["certificate"](width,initial=200)
    except AssertionError as exc:
        record=exc.args[0] if exc.args else None
        if not isinstance(record,tuple) or record[0]!="no candidate depth crossed the exact floored gate":
            raise
        _message,cert,kstar,j,g,margin=record
        return dict(width=width,charge=103,threshold="-1/1024",crossing_k=kstar,
                    reported_candidate=dict(J=j,G=g,charge71_lower_margin=margin),
                    frontier=cert,
                    all_cutoffs_excluded=all(Fraction(cert[key])<=0 for key in (
                        "crossing_unfloored_threshold_excess","depth_cap_unfloored_threshold_excess")))


if __name__=="__main__":
    print(json.dumps(run(int(sys.argv[1]) if len(sys.argv)>1 else 1235049000),indent=2))
