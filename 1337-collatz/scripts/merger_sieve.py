"""Apply Angeltveit (arXiv:2602.10466, §2) to the depth-12 survivors.

Every reported merger identifies an orbit of a smaller positive start.
The source certificate separately records strict descent from the original start.
"""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def affine_prefix(residue, modulus, depth):
    """At each time return (v, s) with T^j(residue + q*modulus) = v + q*s."""
    value, stride = residue, modulus
    prefix = [(value, stride)]
    for _ in range(depth):
        if value % 2:
            value = 3 * value + 1
            stride *= 3
        value //= 2
        stride //= 2
        prefix.append((value, stride))
    return prefix


def merger_rules(residue, modulus, depth):
    prefix = affine_prefix(residue, modulus, depth)
    hits = set()
    for j, (value, stride) in enumerate(prefix):
        # Lemma 2.7. The odd predecessor (2m-1)/3 reaches m in one step.
        # For all q >= 0, check integrality, the gap at q=0 and its slope.
        if (
            j > 0
            and value % 3 == 2
            and stride % 3 == 0
            and 2 * value - 1 < 3 * residue
            and 2 * stride <= 3 * modulus
        ):
            hits.add("path_merger")

        # Hercher's Lemma 9 (Angeltveit 2.9). Find O^a EE with a >= 1.
        # The smaller candidate is (T^j(n)-1)/2.
        end = j
        while end < depth and prefix[end][0] % 2:
            end += 1
        if end == j or end + 2 > depth or prefix[end + 1][0] % 2:
            continue
        if value - 1 < 2 * residue and stride <= 2 * modulus:
            hits.add("odd_run_two_halvings")
            if j == 0:
                hits.add("first_block_two_halvings")
    return hits


def certificate():
    data = json.loads((ROOT / "results/descent-depth-12.json").read_text())
    depth = data["shortcut_steps"]
    modulus = data["modulus"]
    survivors = data["whole_surviving_classes"]
    classified = {r: merger_rules(r, modulus, depth) for r in survivors}
    remaining = [r for r, hits in classified.items() if not hits]
    # Lemma 2.6 at the original start. Each binary class has one lift per
    # residue modulo nine. The inverse formulas require n > 1.
    preimage_residues = [2, 4, 5, 8]
    remaining_mod9 = sorted(set(range(9)) - set(preimage_residues))
    counts = {
        rule: sum(rule in hits for hits in classified.values())
        for rule in ("first_block_two_halvings", "odd_run_two_halvings", "path_merger")
    }
    lifted_survivors = 9 * len(survivors)
    lifted_remaining = len(remaining_mod9) * len(remaining)
    return {
        "source": "results/descent-depth-12.json",
        "replay": "python3 scripts/merger_sieve.py",
        "max_shortcut_steps_from_original_start": depth,
        "binary_modulus": modulus,
        "whole_first_descent_survivors": len(survivors),
        "binary_classes_with_each_rule": counts,
        "binary_classes_with_both_odd_run_and_path_merger": sum(
            {"odd_run_two_halvings", "path_merger"} <= hits for hits in classified.values()
        ),
        "binary_classes_with_some_merger": len(survivors) - len(remaining),
        "binary_classes_remaining": len(remaining),
        "binary_residues_without_these_prefix_mergers": remaining,
        "start_residues_removed_by_preimage_mod9": preimage_residues,
        "remaining_start_residues_mod9": remaining_mod9,
        "combined_modulus": 9 * modulus,
        "combined_classes_among_first_descent_survivors": lifted_survivors,
        "combined_classes_with_some_merger": lifted_survivors - lifted_remaining,
        "combined_classes_remaining": lifted_remaining,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
