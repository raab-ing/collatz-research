"""Enumerate finite modular returns of the shortcut map, including their input words."""

import json

from replay_literature_examples import shortcut


def starts_by_displacement(period, precision):
    modulus = 2**precision
    classes = [{} for _ in range(modulus)]
    for start in range(2**period * modulus):
        x = start
        word = []
        for _ in range(period):
            word.append(str(x % 2))
            x = shortcut(x)
        displacement = (x - start) % modulus
        key = "".join(word)
        if key in classes[displacement]:
            raise ValueError(f"Two starts for {key}, {displacement=}, {precision=}")
        classes[displacement][key] = start
    return classes


def replay():
    counts = {}
    for period in range(1, 8):
        counts[period] = []
        for precision in range(1, 8):
            classes = starts_by_displacement(period, precision)
            if any(len(by_word) != 2**period for by_word in classes):
                raise ValueError(f"Missing parity word for {period=}, {precision=}")
            counts[period].append(len(classes[0]))

    simultaneous = {}
    for precision in range(1, 9):
        modulus = 2**precision
        starts = []
        for start in range(4 * modulus):
            first = shortcut(start)
            second = shortcut(first)
            if first % modulus == second % modulus == start % modulus:
                starts.append(start)
        simultaneous[precision] = starts

    # A positive start matching 1/5 for h full laps in the graph modulo 8
    # agrees with the rational point modulo 2^(3h+3).
    laps = []
    for h in range(1, 9):
        modulus = 2**(3*h + 3)
        start = pow(5, -1, modulus)
        x = start
        for step in range(3*h + 1):
            if x % 8 != (5, 4, 2)[step % 3]:
                raise ValueError(f"Lost the modular circuit at {h=}, {step=}")
            if step < 3*h:
                x = shortcut(x)
        laps.append({"laps": h, "modulus": modulus, "least_positive_start": start,
                     "endpoint_after_specified_laps": x})
    example = starts_by_displacement(3, 3)
    return {
        "source": "https://arxiv.org/abs/1209.3495",
        "precisions_in_each_row": list(range(1, 8)),
        "counts_by_period": counts,
        "returns_by_chronological_word_at_period_and_precision_3": example[0],
        "starts_for_word_100_by_displacement_0_to_7": [row["100"] for row in example],
        "simultaneous_returns_at_times_1_and_2_by_precision": simultaneous,
        "finite_laps_of_the_rational_period_3_orbit": laps,
    }


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
