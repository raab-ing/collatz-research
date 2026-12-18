"""Weight-state conditional Fourier scan inside growing inverse cylinders."""

import json
import math
import multiprocessing as mpc
import time

import mpmath as mp

from cst_completion_measure import min_positive_weight


def forward_weight_counts(length):
    """Counts of positive prefixes at a length, grouped by weight."""
    dp = [0] * (length + 1)
    dp[0] = 1
    for pos in range(1, length + 1):
        nd = [0] * (length + 1)
        for w, val in enumerate(dp):
            if not val:
                continue
            if 3 ** w >= 2 ** pos:
                nd[w] += val
            if 3 ** (w + 1) >= 2 ** pos:
                nd[w + 1] += val
        dp = nd
    return dp


def conditional_suffix_weight_counts(length, prefix_length, prefix_weight):
    """Positive-suffix counts to final length, grouped by terminal weight."""
    dp = [0] * (length + 1)
    dp[prefix_weight] = 1
    for pos in range(prefix_length + 1, length + 1):
        nd = [0] * (length + 1)
        for w, val in enumerate(dp):
            if not val:
                continue
            if 3 ** w >= 2 ** pos:
                nd[w] += val
            if 3 ** (w + 1) >= 2 ** pos:
                nd[w + 1] += val
        dp = nd
    return dp


def conditional_completion_count(length, prefix_length, prefix_weight):
    return sum(conditional_suffix_weight_counts(length, prefix_length, prefix_weight))


def conditional_critical_count(length, prefix_length, prefix_weight):
    """Unpaired terminal-one completions controlling odd frequencies.

    At length length-1 the parent weight must be wcrit-1, where wcrit is the
    least weight with 3^wcrit >= 2^length.  Proper-prefix positivity is
    enforced through length-1; the final one then gives the sole unpaired
    terminal extension.
    """
    if length <= prefix_length:
        return 0
    wcrit = min_positive_weight(length)
    dp = [0] * (length + 1)
    dp[prefix_weight] = 1
    for pos in range(prefix_length + 1, length):
        nd = [0] * (length + 1)
        for w, val in enumerate(dp):
            if not val:
                continue
            if 3 ** w >= 2 ** pos:
                nd[w] += val
            if 3 ** (w + 1) >= 2 ** pos:
                nd[w + 1] += val
        dp = nd
    return dp[wcrit - 1]


def conditional_state_fourier_mp(length, prefix_length, prefix_weight, frequency, precision=120):
    """Conditional Fourier sum, up to a prefix-dependent overall phase.

    The magnitude is exact for every positive prefix in the weight state
    (prefix_length,prefix_weight), because both suffix positivity and future
    inverse-residue increments depend only on that state.
    """
    mp.mp.dps = precision
    mod = 1 << length
    inv3base = pow(3, -1, mod)
    inv3 = [1] * (length + 2)
    for i in range(1, length + 2):
        inv3[i] = (inv3[i - 1] * inv3base) % mod
    dp = [mp.mpc(0)] * (length + 1)
    dp[prefix_weight] = mp.mpc(1)
    for pos in range(prefix_length, length):
        nd = [mp.mpc(0)] * (length + 1)
        posnext = pos + 1
        for w, val in enumerate(dp):
            if val == 0:
                continue
            if 3 ** w >= 2 ** posnext:
                nd[w] += val
            nw = w + 1
            if 3 ** nw >= 2 ** posnext:
                term = (-(1 << pos) * inv3[nw]) % mod
                phase = 2 * mp.pi * mp.mpf((frequency * term) % mod) / mp.mpf(mod)
                nd[nw] += val * mp.exp(mp.j * phase)
        dp = nd
    return sum(dp)


def valuation2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def frequency_set(length, remaining, completion_count):
    mid_odd = (1 << max(1, remaining // 2)) + 1
    density_exp = max(1, int(math.log2(completion_count))) if completion_count > 1 else 1
    density_odd = (1 << density_exp) + 1
    return {
        "low1": 1,
        "low2": 2,
        "mid_odd": mid_odd,
        "mid_val1": 2 * mid_odd,
        "density_odd": density_odd,
        "density_val1": 2 * density_odd,
    }


def prepare_jobs(lengths):
    jobs = []
    states = []
    for L in lengths:
        r = L // 2
        prefix_counts = forward_weight_counts(r)
        for w, arrangements in enumerate(prefix_counts):
            if not arrangements:
                continue
            completion = conditional_completion_count(L, r, w)
            if not completion:
                continue
            critical = conditional_critical_count(L, r, w)
            state = {
                "length": L,
                "prefix_length": r,
                "prefix_weight": w,
                "lattice_excess": w - r / math.log2(3),
                "positive_prefix_arrangements": str(arrangements),
                "completion_count": str(completion),
                "critical_count": str(critical),
            }
            state_index = len(states)
            states.append(state)
            remaining = L - r
            for label, frequency in frequency_set(L, remaining, completion).items():
                jobs.append((state_index, label, frequency))
    return jobs, states


def one_job(job):
    state_index, label, frequency = job
    state = JOB_STATES[state_index]
    z = conditional_state_fourier_mp(
        state["length"], state["prefix_length"], state["prefix_weight"], frequency, precision=110
    )
    return {
        "state_index": state_index,
        "label": label,
        "frequency": frequency,
        "valuation2": valuation2(frequency),
        "coefficient_abs": mp.nstr(abs(z), 40),
    }


def init_worker(states):
    global JOB_STATES
    JOB_STATES = states


def run_scan(lengths, path, processes=12):
    start = time.time()
    jobs, states = prepare_jobs(lengths)
    with mpc.Pool(processes=12, initializer=init_worker, initargs=(states,)) as pool:
        coeffs = pool.map(one_job, jobs, chunksize=1)
    rows = []
    for c in coeffs:
        state = states[c["state_index"]]
        completion = int(state["completion_count"])
        critical = int(state["critical_count"])
        magnitude = float(c["coefficient_abs"])
        scale_base = critical if c["valuation2"] == 0 else completion
        scale = magnitude / math.sqrt(scale_base) if scale_base else None
        row = dict(state)
        row.update(c)
        row["magnitude_float"] = magnitude
        row["sqrt_scaled"] = scale
        row["completion_normalized"] = magnitude / completion
        rows.append(row)
    valid = [r["sqrt_scaled"] for r in rows if r["sqrt_scaled"] is not None]
    out = {
        "schema": "cst-positive-fourier-weight-state/v1",
        "lengths": lengths,
        "prefix_fraction_of_length": 0.5,
        "state_reduction": "conditional Fourier magnitude depends only on prefix length and weight, not the arrangement of prefix ones",
        "frequency_labels": ["low1", "low2", "mid_odd", "mid_val1", "density_odd", "density_val1"],
        "state_count": len(states),
        "rows": rows,
        "max_sqrt_scaled": max(valid),
        "seconds": time.time() - start,
    }
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    by_label = {}
    for row in rows:
        if row["sqrt_scaled"] is not None:
            by_label.setdefault(row["label"], []).append(row["sqrt_scaled"])
    print(json.dumps({
        "state_count": len(states),
        "max_sqrt_scaled": out["max_sqrt_scaled"],
        "max_by_label": {k: max(v) for k, v in by_label.items()},
        "mean_by_label": {k: sum(v) / len(v) for k, v in by_label.items()},
        "seconds": out["seconds"],
    }, indent=2), path)
    return out


def main():
    run_scan([80, 149, 186, 262, 300], "data/cst-positive-fourier-weight-state.json")


if __name__ == "__main__":
    main()
