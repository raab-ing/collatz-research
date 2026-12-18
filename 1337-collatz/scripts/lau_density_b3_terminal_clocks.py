#!/usr/bin/env python3
"""Exact B3 terminal-clock replay on the §44 uniform and §43 local schedules."""
from inspect import getsource
import json

import lau_density_b3_quadratic as local
import lau_density_b3_smaller_depth as uniform

WIDTH = "    C_width_Dj = ((C_Delta_tot + M_coeff_true) * Iv.from_frac(dj_over_Dj_hi).sqrt()).hi_iv()\n"
REPLACEMENT = (
    "    C_clock = (Iv.from_int(Delta_S) / (d_Jc_iv * log_dJc_iv).sqrt()"
    " + c_blk_p3 * geom_p3_Delta).hi_iv()\n"
    "    C_width_Dj = ((C_clock + M_coeff_true) * Iv.from_frac(dj_over_Dj_hi).sqrt()).hi_iv()\n"
)


def reclock(mod, old_offset, new_offset, cap):
    def edited(fn, changes):
        if fn is mod.c.certify_composed_theorem:
            changes = [*changes, (WIDTH, REPLACEMENT)]
        return mod.edited(fn, changes)

    src = getsource(mod.certificate)
    changes = [
        ('assert P["C_acc"] == 187 and P["C_ord"] == 483',
         'assert P["C_acc"] == 172 and P["C_ord"] == 443'),
        (f", {old_offset}, max_B_bits=108)", f", {new_offset}, max_B_bits={cap})"),
        (f'P["Jc"] == {281 + old_offset}', f'P["Jc"] == {281 + new_offset}'),
    ]
    for old, new in changes:
        assert src.count(old) == 1
        src = src.replace(old, new)
    scope = {**vars(mod), "edited": edited}
    exec(compile(src, "<terminal-clock splice>", "exec"), scope)
    data = scope["certificate"]()
    if "local_A" in data["count"]:
        assert int(data["count"]["local_A"]) > 2**cap
    return data


if __name__ == "__main__":
    print(json.dumps({"uniform": reclock(uniform, 900, 935, 108),
                      "local": reclock(local, 875, 935, 109)}, indent=2))
