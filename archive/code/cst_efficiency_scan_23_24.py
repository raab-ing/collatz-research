"""Extended frontier scan for lengths 23 and 24."""

import json
from pathlib import Path

from cst_efficiency_scan import scan_length


def main():
    out = []
    for length in (23, 24):
        row = scan_length(length)
        out.append(row)
        print(length, row["count"], row["min_clearance"], row["max_cancellation"], row["seconds"], flush=True)
    Path("data/cst-defect-efficiency-frontier-23-24.json").write_text(json.dumps(out, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
