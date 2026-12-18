"""Compare a plain replay row or an irregular prefix bundle with the campaign."""
import argparse
from hashlib import file_digest
from pathlib import Path
import sys

from input import result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("selected", "control", "irregular", "release", "interval", "inverse", "prefix"))
    parser.add_argument("directory", nargs="?", type=Path, help="irregular prefix artifacts")
    args = parser.parse_args()
    if args.case == "prefix":
        if args.directory is None:
            parser.error("prefix check requires the artifact directory")
        ratio, first, recoveries, *_ = sys.stdin.read().split()
        rec = result("irregular")
        for file, key in (("start.bin", "start_sha256"), ("release.bin", "release_sha256"), ("word.bin", "word_sha256")):
            with (args.directory / file).open("rb") as stream:
                assert file_digest(stream, "sha256").hexdigest() == rec[key], file
        assert abs(float(ratio) - rec["release_over_start"]) < 1e-14
        assert int(first) == rec["remaining_to_first_descent"]
        assert int(recoveries) == rec["prefix_record_recoveries"]
        print("Irregular prefix matches")
        return

    status, odds, halves, tail, cap, last = sys.stdin.read().split()
    odds, halves, tail = int(odds), int(halves), int(tail)
    assert status == "reached_one" and last == "1" and tail == 4
    if args.case in ("selected", "control"):
        rec = result("giants")[args.case]
        assert (odds, halves, tail) == (rec["odds"], rec["halvings"], rec["final_halvings"])
    elif args.case in ("irregular", "release"):
        rec = result("irregular")["start" if args.case == "irregular" else "release"]
        assert (odds, halves, tail) == (rec["odds"], rec["halves"], rec["tail"])
    else:
        expected = result("interval")["known_ordinary_steps"] if args.case == "interval" else 18894023
        assert odds + halves == expected
    assert odds + halves <= int(cap)
    print(f"{args.case}: {odds + halves} ordinary steps")


if __name__ == "__main__":
    main()
