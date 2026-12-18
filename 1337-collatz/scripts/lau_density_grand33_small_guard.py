#!/usr/bin/env python3
"""Replay the smaller H24 finite-amplitude guard and the §56 seed."""
from inspect import getsource
import json
import lau_density_grand33_retuned_seed as r


def certificate():
    source = getsource(r.base.certificate)
    for old,new in [
        ("4300000000000","4250000000000"),
        ("4829760000000","4773600000000"),
        ("F(9,4), F(15)","F(19,8), F(15)"),
        ("max_B_bits=110","max_B_bits=110, min_c_cur_frac=F(1,10000), reserve_A3_frac=F(1,55)"),
        ("590000","9500000"),
        ("2**52","2**60"),
        ("193","201"),
    ]:
        assert old in source
        source = source.replace(old,new)

    # Add the comparison against §56 to the seed's own integer proof.
    src = getsource(r.certificate)
    old = '    scope={**vars(base),"edited":edited}'
    assert src.count(old) == 1
    src = src.replace(old, '''    src=src.replace('    disk = V.from_int(k)', '    assert k < 2*(2955525740068-1) and L+3 <= 4755000000\\n    disk = V.from_int(k)')
    scope={**vars(base),"edited":edited}''')
    scope={**vars(r), "getsource":lambda fn:source if fn is r.base.certificate else getsource(fn)}
    exec(compile(src,"<H24 smaller finite guard>", "exec"),scope)
    return scope["certificate"](4720000000)


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
