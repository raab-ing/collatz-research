#!/usr/bin/env python3
"""audit-b3h25: combine orbaud.c slot output into exact (q_H, D_H) for one class s.

  q_H = sum_{(c,o)} q(c) mu_{c,o} / 4 + (H^2+3H+4)/2^{H+2},   D_H = sum_{(c,o)} q(c) rg_{c,o},
  mu = S/(L P), rg = R/(L P), P = 2^KB, q(c) = (c-1)/2^c.
Checks that the slots cover every pair 1 <= o <= c <= H exactly once (Phi = 1 group: c = 2 when
o <= 2 and 17 <= c <= H), and the tail against the direct sum.
Usage: python3 -I combine.py raw_H25_s1.json [...]  -> tab_H25_s1.json (exact numerators/denominators)
"""
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path


def q(c):
    return Fr(c - 1, 1 << c)


def tail(H):
    t = Fr(H * H + 3 * H + 4, 1 << (H + 2))
    assert t == Fr(1, 4) * (4 - sum(c * q(c) for c in range(2, H + 1)))
    assert sum(c * q(c) for c in range(2, 400)) < 4   # sum_{c >= 2} c q(c) = 4
    return t


def combine(path):
    r = json.loads(Path(path).read_text())
    H, s, KB, L = r["H"], r["s"], r["KB"], r["L"]
    assert r["prog"] == "orbaud" and L == 1 << (H - 3) and r["PERT"] == 4 and KB == 40
    P = 1 << KB
    covered = []
    qm = Fr(0)
    D = Fr(0)
    for o, c, S, R in r["slots"]:
        S, R = int(S), int(R)
        assert 0 <= S <= L * P and R >= 0
        if c == 0:
            cls = [cc for cc in range(max(o, 2), H + 1) if cc == 2 or cc >= 17]
        else:
            assert 3 <= c <= 16 and c >= o
            cls = [c]
        assert cls
        W = sum(q(cc) for cc in cls)
        covered += [(cc, o) for cc in cls]
        qm += W * Fr(S, 4 * L * P)
        D += W * Fr(R, L * P)
    want = [(c, o) for c in range(2, H + 1) for o in range(1, c + 1)]
    assert sorted(covered) == sorted(want) and len(covered) == len(set(covered))
    return dict(H=H, s=s, q_main=qm, tail=tail(H), q=qm + tail(H), D=D)


def main():
    for p in sys.argv[1:]:
        t = combine(p)
        out = Path(p).with_name(Path(p).name.replace("raw_", "tab_"))
        out.write_text(json.dumps(dict(H=t["H"], s=t["s"], prog="orbaud+combine",
                                       q_num=str(t["q"].numerator), q_den=str(t["q"].denominator),
                                       D_num=str(t["D"].numerator), D_den=str(t["D"].denominator),
                                       q_approx=float(t["q"]), D_approx=float(t["D"]))) + "\n")
        print(f"H={t['H']} s={t['s']}: q <= {float(t['q']):.10f} (main {float(t['q_main']):.10f}), D <= {float(t['D']):.8f} -> {out.name}")


if __name__ == "__main__":
    main()
