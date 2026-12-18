"""Bitwise/cellular-automaton view of accelerated Collatz trajectories."""

from __future__ import annotations

import json
from pathlib import Path


def valuation2(x: int) -> int:
    if x <= 0:
        raise ValueError("valuation2 requires a positive integer")
    return (x & -x).bit_length() - 1


def collapse_signature(x: int) -> int:
    """For odd x, v2(3x+1); equivalently one plus the following zero-run length."""
    if x % 2 == 0:
        return 0
    return valuation2(3 * x + 1)


def alternating_suffix_length(x: int) -> int:
    """Largest r for which x=-3^(-1) mod 2^r.

    The least-significant binary suffix of -1/3 is alternating (...010101).
    For odd x this length is exactly v2(3x+1).
    """
    if x <= 0:
        raise ValueError("x must be positive")
    best = 0
    r = 1
    while r <= x.bit_length() + 2:
        modulus = 1 << r
        if x % modulus == (-pow(3, -1, modulus)) % modulus:
            best = r
        else:
            break
        r += 1
    return best



def trailing_ones(x: int) -> int:
    """Number of consecutive one bits at the least-significant end."""
    if x <= 0:
        raise ValueError("x must be positive")
    count = 0
    while x & 1:
        count += 1
        x >>= 1
    return count


def initial_odd_run_length(x: int) -> int:
    """Length of the initial consecutive odd-state run of the accelerated orbit."""
    count = 0
    while x % 2:
        count += 1
        x = accelerated(x)
    return count


def odd_run_iterate_formula(x: int, j: int) -> int:
    """Exact j-th iterate inside the initial trailing-one expansion run.

    Write x=2^r U-1 with U odd.  For 0<=j<=r,
        T^j(x)=2^(r-j) 3^j U - 1.
    """
    r = trailing_ones(x)
    if not 0 <= j <= r:
        raise ValueError("iterate index outside the initial odd run")
    U = (x + 1) >> r
    return (1 << (r - j)) * (3**j) * U - 1

def accelerated(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def binary_spacetime(x: int, steps: int) -> tuple[dict, ...]:
    """Rows of a binary spacetime diagram for the accelerated trajectory."""
    rows = []
    value = int(x)
    for t in range(steps + 1):
        nxt = accelerated(value)
        rows.append(
            {
                "t": t,
                "value": value,
                "binary": bin(value)[2:],
                "bitlength": value.bit_length(),
                "parity": value & 1,
                "collapse_signature": collapse_signature(value),
                "alternating_suffix": alternating_suffix_length(value),
                "delta_next": nxt - value,
            }
        )
        value = nxt
    return tuple(rows)


def render_cellular_dashboard(path: str | Path = "visualizations/cst-cellular-dashboard.html") -> Path:
    """Render a small static HTML bitwise spacetime dashboard."""
    seeds = [
        ("x=27", 27, 70),
        ("champion n=40, x=4591", 4591, 70),
        ("champion n=93, x=432923", 432923, 155),
        ("inverse ancestor of n=40", 12242, 20),
    ]
    payload = []
    for label, seed, steps in seeds:
        rows = binary_spacetime(seed, steps)
        payload.append(
            {
                "label": label,
                "seed": seed,
                "max_bitlength": max(row["bitlength"] for row in rows),
                "max_signature": max(row["collapse_signature"] for row in rows),
                "rows": rows,
            }
        )
    data = json.dumps(payload)
    html = f"""<!doctype html>
<html><head><meta charset='utf-8'><title>Collatz cellular spacetime</title>
<style>
body{{font-family:system-ui,sans-serif;margin:24px;background:#111;color:#eee}}
canvas{{image-rendering:pixelated;background:#181818;border:1px solid #444;margin:12px 0 28px 0}}
.panel{{max-width:1200px}} .note{{color:#bbb;line-height:1.45}}
</style></head><body><div class='panel'>
<h1>Collatz bitwise spacetime</h1>
<p class='note'>Rows are accelerated Collatz steps. Binary digits are right-aligned so columns are fixed powers of two. Black cells are 1-bits. Red row edges mark odd states; the orange bar is the collapse signature \(v_2(3x+1)\). For odd x this equals the length of the alternating binary suffix matching the 2-adic expansion of \(-1/3\), and it is one plus the number of following accelerated zero bits.</p>
<div id='root'></div>
<script>
const data={data};
for(const block of data){{
  const h=document.createElement('h2');h.textContent=block.label;document.getElementById('root').appendChild(h);
  const c=document.createElement('canvas');const rows=block.rows;const cell=5,pad=18;
  c.width=block.max_bitlength*cell+pad+30;c.height=rows.length*cell+8;document.getElementById('root').appendChild(c);
  const g=c.getContext('2d');g.fillStyle='#181818';g.fillRect(0,0,c.width,c.height);
  rows.forEach((r,y0)=>{{
    const y=y0*cell+4;
    if(r.parity){{g.fillStyle='rgba(190,40,40,.20)';g.fillRect(0,y,4,cell);}}
    else{{g.fillStyle='rgba(60,100,190,.13)';g.fillRect(0,y,4,cell);}}
    const sig=r.collapse_signature; if(sig){{g.fillStyle=`rgba(255,150,30,${{Math.min(1,.18+sig/5)}})`;g.fillRect(5,y,10,cell);}}
    [...r.binary].reverse().forEach((bit,j)=>{{
      if(bit==='1'){{g.fillStyle=r.parity?'#111':'#e8e8e8';g.fillRect(pad+(block.max_bitlength-1-j)*cell,y,cell-1,cell-1);}}
    }});
  }});
}}
</script></div></body></html>"""
    out = Path(path)
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


def odd_run_transition(x: int) -> dict:
    """Compress one maximal odd run and the following maximal zero run.

    If x=2^a U-1 with U odd, the odd run has length a and ends at
    3^a U-1.  If that even value has z=v2(3^a U-1), the next odd state is
    (3^a U-1)/2^z.  The returned transition equation is exact.
    """
    if x % 2 == 0:
        raise ValueError("odd-run compression requires an odd state")
    a = trailing_ones(x)
    U = (x + 1) >> a
    value = odd_run_iterate_formula(x, a)
    z = valuation2(value)
    next_odd = value >> z
    a_next = trailing_ones(next_odd)
    U_next = (next_odd + 1) >> a_next
    lhs = 3**a * U - (1 << (a_next + z)) * U_next
    rhs = 1 - (1 << z)
    return {
        "x": x,
        "a": a,
        "U": U,
        "odd_end": value,
        "z": z,
        "next_odd": next_odd,
        "a_next": a_next,
        "U_next": U_next,
        "transition_lhs": lhs,
        "transition_rhs": rhs,
        "transition_holds": lhs == rhs,
    }


def run_transition_inverse_residue(a: int, z: int, a_next: int) -> tuple[int, int]:
    """Exact inverse congruence class of U in an odd-run transition.

    If 2^(a'+z) U' - 3^a U = 2^z-1 and U' is odd, then

        U = 3^(-a)(2^(a'+z)-(2^z-1))   mod 2^(a'+z+1).

    Returns (least positive residue, modulus).
    """
    if min(a, z, a_next) < 1:
        raise ValueError("run lengths must be positive")
    m = a_next + z
    modulus = 1 << (m + 1)
    inverse = pow(pow(3, a, modulus), -1, modulus)
    target = (1 << m) - ((1 << z) - 1)
    residue = (inverse * target) % modulus or modulus
    return residue, modulus


def compose_run_transitions(chain) -> dict:
    """Compose exact affine run transitions.

    Each transition is U'=(3^a U + 2^z-1)/2^(a'+z).  The composition has
    the form U_r=(3^A U_0+C)/2^M; this function returns A,C,M and the
    predicted final odd parameter.
    """
    A = 0
    M = 0
    C = 0
    U0 = None
    for row in chain:
        if U0 is None:
            U0 = row["U"]
        a = row["a"]
        z = row["z"]
        m = row["a_next"] + z
        C = (3**a) * C + ((1 << z) - 1) * (1 << M)
        A += a
        M += m
    predicted = ((3**A) * U0 + C) // (1 << M) if chain else None
    return {"A": A, "C": C, "M": M, "U0": U0, "predicted_final_U": predicted}


def binary_runs(bits) -> tuple[tuple[int, int], ...]:
    """Maximal runs of a binary word as (bit,length) pairs."""
    bits = tuple(int(b) for b in bits)
    if not bits:
        return ()
    out = []
    start = 0
    for i in range(1, len(bits) + 1):
        if i == len(bits) or bits[i] != bits[start]:
            out.append((bits[start], i - start))
            start = i
    return tuple(out)


def run_correction_decomposition(bits) -> dict:
    """Exact end-to-end correction decomposition into odd/zero runs.

    For a word beginning with odd runs and ending in a zero run, write it as
    1^a0 0^z0 ... 1^ar 0^zr.  Interior composition gives integers C,M and
    the exact correction identity

        q = 3^d + 2^a0 (3^ar C - 2^M).
    """
    runs = binary_runs(bits)
    if not runs or runs[0][0] != 1 or runs[-1][0] != 0 or len(runs) % 2:
        raise ValueError("expected a word of the form 1^a0^z...1^a0^z")
    pairs = [(runs[i][1], runs[i + 1][1]) for i in range(0, len(runs), 2)]
    r = len(pairs) - 1
    A = 0
    M = 0
    C = 0
    for i in range(r):
        a, z = pairs[i]
        a_next = pairs[i + 1][0]
        C = (3**a) * C + ((1 << z) - 1) * (1 << M)
        A += a
        M += a_next + z
    terminal_a, terminal_z = pairs[r]
    initial_a = pairs[0][0]
    d = sum(bits)
    q = 3**d + (1 << initial_a) * ((3**terminal_a) * C - (1 << M))
    return {
        "pairs": tuple(pairs),
        "A": A,
        "M": M,
        "C": C,
        "terminal_a": terminal_a,
        "terminal_z": terminal_z,
        "initial_a": initial_a,
        "q": q,
        "signed_terminal_part": (3**terminal_a) * C - (1 << M),
    }
