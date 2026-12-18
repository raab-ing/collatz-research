"""Replay the finite examples cited in docs/prior-art/README.md."""

from collections import Counter


def shortcut(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def orbit_record(start, ordinary_limit):
    n = start
    peak = n
    peak_time = shortcut_steps = 0
    for step in range(1, ordinary_limit + 1):
        if n % 2:
            n = 3 * n + 1
        else:
            n //= 2
            # Each shortcut step contains exactly one ordinary halving.
            shortcut_steps += 1
        if n > peak:
            peak, peak_time = n, step
        if n == 1:
            return step, peak_time, peak, shortcut_steps
    raise ValueError(f"{start} did not reach 1 within {ordinary_limit} steps")


def surviving_words(depth):
    counts = Counter({0: 1})
    for step in range(1, depth + 1):
        children = Counter()
        for odds, count in counts.items():
            for new_odds in (odds, odds + 1):
                if 3**new_odds > 2**step:
                    children[new_odds] += count
        counts = children
    return dict(sorted(counts.items()))


def first_restricted_event(start, horizon):
    n = start
    for step in range(horizon + 1):
        if n == 1 or n % 8 == 7 or n < start:
            return step, n
        n = shortcut(n)
    raise ValueError(f"No qualifying event within {horizon} steps")


def merger_table():
    """First simultaneous merger of five paths under paper 307's four-odd budget."""
    counts = Counter()
    over_budget = 0
    for start in range(4096):
        paths = [(start + i, 0) for i in range(5)]
        for t in range(1, 13):
            paths = [(shortcut(x), odds + x % 2) for x, odds in paths]
            if any(odds > 4 for x, odds in paths):
                over_budget += 1
                break
            if len(set(paths)) == 1:
                landing, odds = paths[0]
                lift, representative = divmod(start, 2**t)
                row = t, representative, odds, landing - lift * 3**odds
                counts[row] += 1
                break
        else:
            raise ValueError(f"Unclassified start {start}")
    return dict(sorted(counts.items())), over_budget


def unmerged_neighbors(depth):
    missed = 0
    for residue in range(2**depth):
        left, right = residue, residue + 1
        odd_count_difference = 0
        for _ in range(depth):
            odd_count_difference += (left % 2) - (right % 2)
            left, right = shortcut(left), shortcut(right)
            if left == right and odd_count_difference == 0:
                break
        else:
            missed += 1
    return missed


def check(label, observed, expected):
    if observed != expected:
        raise ValueError(f"{label}: expected {expected}, found {observed}")
    print(f"{label}: {observed}")


if __name__ == "__main__":
    check("depth 12 by odd-input count", surviving_words(12), {8: 85, 9: 88, 10: 42, 11: 10, 12: 1})
    n = 79
    for _ in range(6):
        n = shortcut(n)
    check("Angeltveit's common iterate from 79 and 67", (n, shortcut(67)), (101, 101))
    check(
        "time and value of first restricted event",
        first_restricted_event(530528608935310563461078737264208764923, 185),
        (185, 720023071629406201597112939030863592887),
    )
    # Expected tuples give ordinary time to 1, time and value of the first peak, and shortcut time.
    check(
        "trajectory reported as peak record 98",
        orbit_record(2745951154258759552159, 1413),
        (1413, 673, 1495941415405204783914156617042453573334496, 894),
    )
    check(
        "trajectory reported as peak record 99",
        orbit_record(6232842273168798781471, 1572),
        (1572, 503, 2228561649746553290236605837654707463601588, 992),
    )
    check(
        "paper 307 first-merger table and over-budget count",
        merger_table(),
        ({
            (8, 98, 3, 11): 16,
            (9, 290, 4, 47): 8,
            (10, 130, 4, 11): 4,
            (11, 944, 4, 38): 2,
            (11, 945, 4, 38): 2,
            (11, 1172, 4, 47): 2,
        }, 4062),
    )
    check(
        "classes without a balanced adjacent merger at four cutoffs",
        [unmerged_neighbors(depth) for depth in (4, 8, 12, 16)],
        [13, 174, 2620, 40295],
    )
