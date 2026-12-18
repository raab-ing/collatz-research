#!/usr/bin/env python3
"""Directed endpoint of the §42 balanced-prefix bound below 2^36."""
from inspect import getsource
import json

import lau_density_grand33 as core

MINIMUM = 7 * 2**33


def certificate():
    src = getsource(core.verify_module_3_lowered_n0)
    old = "n_int = 1 << exp_n"
    assert src.count(old) == 1
    scope = dict(vars(core), MINIMUM=MINIMUM)
    exec(compile(src.replace(old, "n_int = MINIMUM if exp_n == 36 else 1 << exp_n"),
                 "<balanced-prefix endpoint>", "exec"), scope)
    proof = scope["verify_module_3_lowered_n0"]()
    rows = proof["rows"]
    key = next(iter(rows))
    row = dict(rows[key])
    assert row.pop("n_exp2") == 36
    assert row["C_cond_ub"] == "1.997775"
    stop = 2**36
    # Check the whole newly admitted range directly. No extrapolation below
    # the original endpoint using a derivative or a sampled grid.
    cut = src.index("        logn_dec_hi =")
    body = src[src.index("        n_iv = Iv.from_int(n_int)"):cut]
    code = (
        "def cover(n_iv, c_q, c_r, eps, target_C):\n"
        + "    c0_iv, C0_iv, one = Iv.from_frac(c0_OFF), Iv.from_frac(C0_OFF), Iv.from_int(1)\n"
        + "\n".join(line[4:] for line in body.splitlines()[1:])
        + "\n    return C_cond_iv\n"
    )
    exec(compile(code, "<dyadic interval cover>", "exec"), scope)
    V, F = core.Iv, core.Fraction
    blocks = 128
    step = (stop-MINIMUM)//blocks
    assert MINIMUM+blocks*step == stop
    upper = max(
        F(c.hm)*F(2)**c.he
        for i in range(blocks)
        for c in (scope["cover"](V(MINIMUM+i*step, 0, MINIMUM+(i+1)*step, 0),
                                 46, F(47, 20), F(3, 10000), F(2)),)
    )
    assert upper < 2
    return {"n_min": MINIMUM, "old_min": stop, "cover_blocks": blocks,
            "cover_C_cond_max_upper": core.fmt_iv_hi(V.from_frac(upper), 6),
            "upper_bound_all_n_ge_n_min": "2", "endpoint": row}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
