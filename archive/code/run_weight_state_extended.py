"""Named-script runner for extended weight-state scans (Windows multiprocessing safe)."""

from cst_positive_fourier_weight_state import run_scan


def main():
    run_scan(
        [101, 123, 151, 173, 211, 241, 293, 299],
        "data/cst-positive-fourier-weight-state-extended.json",
        processes=8,
    )


if __name__ == "__main__":
    main()
