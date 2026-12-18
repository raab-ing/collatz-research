"""Named runner for exact rational-Dyck layer comparison."""

from cst_positive_fourier_weight_state import run_scan


def main():
    run_scan(
        [63, 64, 65, 66, 148, 149, 151, 231, 232, 233, 235],
        "data/cst-positive-fourier-weight-state-dyck-compare.json",
        processes=8,
    )


if __name__ == "__main__":
    main()
