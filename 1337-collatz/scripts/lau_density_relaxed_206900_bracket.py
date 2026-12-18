#!/usr/bin/env python3
"""Replay the 206.9B/629261000 projection obstruction with relaxed reserve."""
from inspect import getsource
import json
import lau_density_wide_ridge_floor34 as ridge
import lau_density_f30342_signed_nested as signed

def certificate():
    assert 91*5000<7*65536
    assert 50077**5000>3**7*50000**5000
    assert 12000*50077*4900000000*2**74<11999*50000*3**67
    src=getsource(ridge.run)
    for a,b in [("32767*(unit//1024)","(32*65536-91)*(unit//65536)"),
                ("Fraction(32767,1024)","Fraction(32*65536-91,65536)")]:
        assert src.count(a)==1
        src=src.replace(a,b)
    def edit(src):
        s=ridge.edit(src)
        a="32767*(unit//1024)"
        assert s.count(a)==1
        return s.replace(a,"(32*65536-91)*(unit//65536)")
    scope=dict(vars(ridge),edit=edit)
    exec(compile(src,"<selector-reserve frontier>", "exec"),scope)
    original=ridge.run
    ridge.run=scope["run"]
    try:
        signed.run(629261000,206900000000)
    except AssertionError as err:
        rec=err.args[0]
        if not isinstance(rec,tuple) or rec[0]!="no candidate depth crossed the exact floored gate":
            raise
        msg,faces,k,J,G,raw=rec
        return dict(period=206900000000,width=629261000,threshold="-91/65536",result=msg,
                    crossing_k=k,report_J=J,report_G=G,reported_unfloored_margin=raw,**faces)
    finally:
        ridge.run=original
    raise AssertionError("relaxed gate passed")

if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
