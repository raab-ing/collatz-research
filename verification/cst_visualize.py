"""Static SVG dashboards for cyclic odometers and lattice paths."""

from __future__ import annotations

import html
import math
from pathlib import Path

from cst import power3, sigma
from cst_necklace import bits_from_positions, necklace_realizers
from cst_small_seed_verify import accelerated_seed_word
from cst_terminal import terminal_branch_report
from cst_wrap import wrap_digits


def champion_bits(n: int, x: int) -> tuple[int, ...]:
    length = sigma(n)
    return bits_from_positions(accelerated_seed_word(x, length).positions, length)


def _scale(value: float, lo: float, hi: float, a: float, b: float) -> float:
    if hi == lo:
        return (a + b) / 2
    return a + (value - lo) * (b - a) / (hi - lo)


def _polyline(rows, xfun, yfun):
    return " ".join(f"{xfun(r):.2f},{yfun(r):.2f}" for r in rows)


def necklace_dashboard_data(bits: tuple[int, ...]) -> dict:
    bits = tuple(bits)
    rows = necklace_realizers(bits)
    digits = wrap_digits(bits)
    k = len(bits)
    d = sum(bits)
    D = (1 << k) - power3(d)
    weight = 0
    out = []
    for t, row in enumerate(rows):
        weight += bits[t]
        z = row.x - row.y
        out.append(
            {
                "t": t,
                "bit": bits[t],
                "digit": digits[t],
                "margin": z / D,
                "logcoeff": weight * math.log2(3.0) - t,
                "odd_weight": weight,
                "x": row.x,
                "y": row.y,
            }
        )
    nonzero = [r["t"] for r in out if r["digit"]]
    final_odd = max(i for i, bit in enumerate(bits) if bit)
    x0 = rows[0].x
    harmful_cuts = tuple(row.rotation for row in rows[1:] if row.x < x0)
    total_wrap = rows[0].y - rows[0].x
    prefix_wrap = 0
    freeze_cuts = []
    consumed_weight = 0
    for t, bit in enumerate(bits):
        consumed_weight += bit
        remaining_weight = d - consumed_weight
        prefix_wrap += digits[t] * (1 << t) * power3(remaining_weight)
        if t + 1 < k and total_wrap - prefix_wrap == 0:
            freeze_cuts.append(t + 1)
    inverse_freeze_cuts = tuple(freeze_cuts)
    return {
        "harmful_cuts": harmful_cuts,
        "inverse_freeze_cuts": inverse_freeze_cuts,
        "bits": bits,
        "rows": out,
        "length": k,
        "weight": d,
        "activation": min(nonzero) if nonzero else None,
        "last_nonzero": max(nonzero) if nonzero else None,
        "final_odd": final_odd,
        "terminal": terminal_branch_report(bits),
    }


def render_necklace_svg(title: str, data: dict, width: int = 1120) -> str:
    rows = data["rows"]
    k = data["length"]
    h1, h2, h3, strip_h = 190, 130, 170, 30
    height = h1 + h2 + h3 + strip_h + 70
    left, right = 55, width - 20
    colors = {-1: "#d62728", 0: "#777777", 1: "#1f77b4", 2: "#9467bd"}

    def xp(t):
        return _scale(t, 0, max(1, k - 1), left, right)

    parts = [
        f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">',
        '<style>text{font-family:monospace;font-size:11px}.label{font-size:12px;font-weight:bold}.grid{stroke:#ddd;stroke-width:1}.axis{stroke:#444;stroke-width:1}.zero{stroke:#999;stroke-dasharray:4 3}</style>',
        f'<text class="label" x="10" y="18">{html.escape(title)}</text>',
    ]
    # Margin panel.
    top, bottom = 28, 28 + h1
    vals = [r["margin"] for r in rows]
    lo, hi = min(vals + [0.0]), max(vals + [0.0])
    pad = (hi - lo) * 0.08 or 0.1
    lo, hi = lo - pad, hi + pad

    def ym(v):
        return _scale(v, lo, hi, bottom - 10, top + 10)

    parts += [
        f'<text class="label" x="10" y="{top+12}">normalized margin z_t/D; color = wrap digit</text>',
        f'<line class="zero" x1="{left}" x2="{right}" y1="{ym(0):.2f}" y2="{ym(0):.2f}"/>',
        f'<polyline fill="none" stroke="#333" stroke-width="1.5" points="{_polyline(rows, lambda r: xp(r["t"]), lambda r: ym(r["margin"]))}"/>',
    ]
    for r in rows:
        c = colors[r["digit"]]
        radius = 4 if r["digit"] else 2
        tip = html.escape(f"t={r['t']} bit={r['bit']} e={r['digit']} z/D={r['margin']:.6g}")
        parts.append(f'<circle cx="{xp(r["t"]):.2f}" cy="{ym(r["margin"]):.2f}" r="{radius}" fill="{c}"><title>{tip}</title></circle>')
    # Harmful and inverse-freezing cuts along the lower edge of the margin panel.
    for cut in data.get("harmful_cuts", ()): 
        parts.append(f'<path d="M {xp(cut):.2f},{bottom-2} l -4,7 l 8,0 z" fill="#d62728"><title>harmful cut {cut}</title></path>')
    for cut in data.get("inverse_freeze_cuts", ()): 
        parts.append(f'<rect x="{xp(cut)-2:.2f}" y="{bottom+4}" width="4" height="7" fill="#2ca02c"><title>inverse-freezing cut {cut}</title></rect>')
    # Activation/final odd markers.
    for key, color, label in [("activation", "#d62728", "activation"), ("final_odd", "#ff7f0e", "final odd")]:
        t = data[key]
        if t is not None:
            parts.append(f'<line x1="{xp(t):.2f}" x2="{xp(t):.2f}" y1="{top}" y2="{bottom+h2+h3+strip_h+12}" stroke="{color}" stroke-width="1" stroke-dasharray="5 4"><title>{label} t={t}</title></line>')
    # Coefficient panel.
    top2, bottom2 = bottom + 12, bottom + 12 + h2
    cvals = [r["logcoeff"] for r in rows]
    clo, chi = min(cvals + [0.0]), max(cvals + [0.0])

    def yc(v):
        return _scale(v, clo, chi, bottom2 - 8, top2 + 8)

    parts += [
        f'<text class="label" x="10" y="{top2+10}">log2 coefficient = w_t log2(3)-t</text>',
        f'<line class="zero" x1="{left}" x2="{right}" y1="{yc(0):.2f}" y2="{yc(0):.2f}"/>',
        f'<polyline fill="none" stroke="#2ca02c" stroke-width="1.7" points="{_polyline(rows, lambda r: xp(r["t"]), lambda r: yc(r["logcoeff"]))}"/>',
    ]
    # Lattice panel: t horizontal, odd weight vertical, with irrational slope guide.
    top3, bottom3 = bottom2 + 12, bottom2 + 12 + h3
    maxw = data["weight"]

    def yl(w):
        return _scale(w, 0, maxw, bottom3 - 8, top3 + 8)

    alpha = math.log(2.0) / math.log(3.0)
    lattice_pts = _polyline(rows, lambda r: xp(r["t"]), lambda r: yl(r["odd_weight"]))
    slope_pts = f"{xp(0):.2f},{yl(0):.2f} {xp(k-1):.2f},{yl(alpha*(k-1)):.2f}"
    parts += [
        f'<text class="label" x="10" y="{top3+10}">lattice path (t,w_t), blue guide = slope log2/log3</text>',
        f'<polyline fill="none" stroke="#111" stroke-width="1.5" points="{lattice_pts}"/>',
        f'<polyline fill="none" stroke="#1f77b4" stroke-width="1" stroke-dasharray="5 4" points="{slope_pts}"/>',
    ]
    for r in rows:
        if r["bit"]:
            parts.append(f'<circle cx="{xp(r["t"]):.2f}" cy="{yl(r["odd_weight"]):.2f}" r="2" fill="#111"/>')
    # Bits/digits strip.
    ystrip = bottom3 + 12
    parts.append(f'<text class="label" x="10" y="{ystrip+12}">bits and wrap digits</text>')
    cell = max(5, (right - left) / max(1, k))
    for r in rows:
        x0 = xp(r["t"]) - cell / 2
        fill = "#222" if r["bit"] else "#ddd"
        parts.append(f'<rect x="{x0:.2f}" y="{ystrip+3}" width="{cell:.2f}" height="10" fill="{fill}"/>')
        if r["digit"]:
            parts.append(f'<circle cx="{xp(r["t"]):.2f}" cy="{ystrip+20}" r="4" fill="{colors[r["digit"]]}"><title>t={r["t"]}, e={r["digit"]}</title></circle>')
    # Legend.
    lx = width - 310
    parts.append(f'<text x="{lx}" y="18">digits:</text>')
    for i, (digit, name) in enumerate([(-1, "-1"), (0, "0"), (1, "1"), (2, "2")]):
        parts.append(f'<circle cx="{lx+55+45*i}" cy="14" r="5" fill="{colors[digit]}"/><text x="{lx+63+45*i}" y="18">{name}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def render_phase_svg(title: str, data: dict, width: int = 760) -> str:
    """Render the fractional-carrier return map c_t -> c_{t+1}."""
    rows = data["rows"]
    k = data["length"]
    colors = {-1: "#d62728", 0: "#777777", 1: "#1f77b4", 2: "#9467bd"}
    height = 620
    left, right, top, bottom = 70, width - 35, 45, height - 55
    lo, hi = -0.08, 1.05

    def xp(v):
        return _scale(v, lo, hi, left, right)

    def yp(v):
        return _scale(v, lo, hi, bottom, top)

    parts = [
        f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">',
        '<style>text{font-family:monospace;font-size:11px}.label{font-size:13px;font-weight:bold}.branch{stroke-width:1;stroke-dasharray:4 4;opacity:.45}.axis{stroke:#444}</style>',
        f'<text class="label" x="15" y="22">{html.escape(title)} — fractional return map</text>',
        f'<line class="axis" x1="{left}" x2="{right}" y1="{yp(0):.1f}" y2="{yp(0):.1f}"/>',
        f'<line class="axis" x1="{xp(0):.1f}" x2="{xp(0):.1f}" y1="{top}" y2="{bottom}"/>',
        f'<rect x="{xp(0):.1f}" y="{yp(1):.1f}" width="{xp(1)-xp(0):.1f}" height="{yp(0)-yp(1):.1f}" fill="#e8f4ff" opacity="0.45"/>',
        f'<line x1="{xp(1/3):.1f}" x2="{xp(1/3):.1f}" y1="{top}" y2="{bottom}" stroke="#1f77b4" stroke-dasharray="5 4" opacity="0.55"><title>threshold 1/3</title></line>',
        f'<line x1="{xp(2/3):.1f}" x2="{xp(2/3):.1f}" y1="{top}" y2="{bottom}" stroke="#9467bd" stroke-dasharray="5 4" opacity="0.55"><title>threshold 2/3</title></line>',
        f'<text x="{right-150}" y="{bottom+30}">c_t = z_t/D</text>',
        f'<text x="12" y="{top+12}">c_next</text>',
    ]
    # Theoretical branches, labelled by bit/e.
    branches = [
        (0, -1, "#d62728"), (0, 0, "#777777"),
        (1, -1, "#d62728"), (1, 0, "#777777"), (1, 1, "#1f77b4"), (1, 2, "#9467bd"),
    ]
    for bit, digit, color in branches:
        def fun(x, bit=bit, digit=digit):
            return ((3 if bit else 1) * x - digit) / 2
        x0, x1 = lo, hi
        parts.append(f'<line class="branch" stroke="{color}" x1="{xp(x0):.1f}" y1="{yp(fun(x0)):.1f}" x2="{xp(x1):.1f}" y2="{yp(fun(x1)):.1f}"/>')
    # Transitions around the cycle.
    for t, row in enumerate(rows):
        nxt = rows[(t + 1) % k]
        xval, yval = row["margin"], nxt["margin"]
        color = colors[row["digit"]]
        tip = html.escape(
            f"t={t}->{(t+1)%k} bit={row['bit']} e={row['digit']} c={xval:.6g}->{yval:.6g}"
        )
        terminal_ring = ' stroke="black" stroke-width="2"' if t == data.get("final_odd") else ''
        if row["bit"]:
            parts.append(f'<circle cx="{xp(xval):.2f}" cy="{yp(yval):.2f}" r="4" fill="{color}"{terminal_ring}><title>{tip}</title></circle>')
        else:
            parts.append(f'<rect x="{xp(xval)-3:.2f}" y="{yp(yval)-3:.2f}" width="6" height="6" fill="{color}"{terminal_ring}><title>{tip}</title></rect>')
    parts.append(f'<text x="{left}" y="{height-12}">unit square shaded; circles odd bits, squares even bits; colors are wrap digits</text>')
    parts.append('</svg>')
    return chr(10).join(parts)


def build_dashboard(path: str | Path = "visualizations/cst-odometer-dashboard.html") -> Path:
    champions = [
        (40, 4591),
        (93, 432923),
        (146, 28290175),
        (199, 371871359),
        (252, 6250517663),
        (305, 33980539439),
    ]
    sections = []
    for n, x in champions:
        bits = champion_bits(n, x)
        data = necklace_dashboard_data(bits)
        term = data["terminal"]
        title = (
            f"layer n={n}, seed x={x}, k={data['length']}, d={data['weight']}, "
            f"activation={data['activation']}, branch={term['branch']}, E={term['trailing_zero_count']}"
        )
        sections.append(
            f"<section><h2>{html.escape(title)}</h2>"
            f"{render_necklace_svg(title, data)}"
            f"{render_phase_svg(title, data)}</section>"
        )
    page = """<!doctype html>
<html><head><meta charset='utf-8'><title>CST cyclic odometer dashboard</title>
<style>body{font-family:sans-serif;margin:24px;background:#fafafa}section{background:white;margin:24px 0;padding:18px;border:1px solid #ccc}svg{background:white;border:1px solid #bbb}</style>
</head><body>
<h1>CST cyclic odometer / lattice dashboard</h1>
<p>Upper panel: normalized cyclic margins z_t/D, colored by wrap digit. Middle: exact logarithmic coefficient. Lower: lattice path against the irrational slope. Hover points for details.</p>
""" + "\n".join(sections) + "\n</body></html>"
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build_dashboard())
