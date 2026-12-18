#!/usr/bin/env python3
"""Exact degree-twelve reserve and exponent decrease on the published §422 seed."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
from lau_density_fixed_suffix_mass_transfer import log_interval

def certificate():
    path = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-adaptive-halfsteps-500-wide-617121175.json"
    s = json.loads(path.read_text())["seed"]
    ell, k = s["short_window"], int(s["k"])
    assert (ell, k) == (617121111, 159095110455)
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(752269779348315706935511, 2**80)
    c = F(s["actual_top_debit"])
    P = F(244148111, 10**7)
    log3lo, log3hi = log_interval(F(3), n=60)
    z = F(1098612288668, 10**12)
    assert log3lo > z > F(109861228, 10**8)
    assert log_interval(P/16)[0] + 4*log_interval(F(2))[0] > c*log3hi
    assert P < F(24414821, 10**6)
    x = delta*z
    r = F(3**67, 4900000000*2**74)
    v = 1/(r*sum(x**j/factorial(j) for j in range(13)))
    assert 1+v*P < F(27,2)
    m, oldh, h = k-5, 2651437225441, 2653327500773
    def reserve(i):
        return 1-v-F(m*i*i, 2**129)*(1+v*P**2)
    assert reserve(h) > F(9,2**48) >= reserve(h+1)
    assert 0 < h < 2**60
    slope = 2*m*(h-oldh)-32*2**64
    assert slope == 11171315092195187088 and slope*2**145 > 2*m*2**64
    return dict(width=ell, taylor_degree=12, pair_cap=str(P), old_h=oldh,
                h=h, reserve=">9/2^48", selected_atom_factor="<27/2",
                denominator_log2_decrease=">32M", integer_slope_slack=slope)

if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
