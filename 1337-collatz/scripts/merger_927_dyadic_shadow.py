#!/usr/bin/env python3
"""Complete positive small-source census for the 927 dyadic shadow."""
import json


def step(n):
    return (3*n+1)//2 if n % 2 else n//2


def add_orbit(seen, start, cap):
    x, path = start, []
    for _ in range(cap):
        if x in seen:
            break
        path.append(x)
        x = step(x)
    if x not in seen:
        raise SystemExit(f"incomplete orbit at source {start}")
    seen.update(path)
    return path


def main():
    cap, source = 2000, 927
    others = {1, 2}
    for m in range(1, 929):
        if m != source:
            add_orbit(others, m, cap)
    reference = add_orbit({1, 2}, source, cap)
    sites = reference[:17]
    bridge_candidates = [3**e*7533-z-1 for e, Z in ((1, (1,)), (2, (2, 3)))
                         for z in Z]
    print(json.dumps({"cap": cap, "other_source_count": 927,
                      "max_other_orbit": max(others),
                      "reference_clocks_to_cycle": len(reference),
                      "max_reference_orbit": max(reference),
                      "reference_sites_0_to_16": sites,
                      "reference_sites_reached_by_other_sources":
                          [x for x in sites if x in others],
                      "reference_visits_to_7532": [a for a, x in enumerate(reference)
                                                  if x == 7532],
                      "one_or_two_even_bridges": bridge_candidates,
                      "bridges_reached_by_any_source_at_most_928":
                          [x for x in bridge_candidates
                           if x in others or x in reference],
                      "least_three_even_bridge": 3**3*7533-(2**3-1)-1,
                      "one_halving_restart_bridges": [22598, 67795],
                      "restart_bridges_reached_by_any_source_at_most_928":
                          [x for x in (22598, 67795) if x in others or x in reference],
                      "least_two_even_restart_bridge": 3**3*7533-(2**2-1)-1}, indent=2))


if __name__ == "__main__":
    main()
