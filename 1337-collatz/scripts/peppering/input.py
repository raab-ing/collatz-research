"""Recreate the exact inputs used by the December 2026 peppering runs."""
import argparse
from hashlib import sha256, shake_256
import json
from pathlib import Path
import sys

RESULTS = Path(__file__).resolve().parents[2] / "results" / "peppering"


def result(name):
    return json.loads((RESULTS / f"{name}.json").read_text())


def giant(name):
    recipe = result("giants")[name]["input"]
    exponent = recipe["exponent"]
    size = (exponent + 8) // 8
    assert size == recipe["bytes"]
    block = 1 << 20
    low_bits = recipe["low_bits"]
    mask = (1 << low_bits) - 1
    low = int(recipe["low_hex"], 16)
    tail_size = (low_bits + 7) // 8
    digest = sha256()
    for index, offset in enumerate(range(0, size, block)):
        seed = f'{recipe["generator"]}/{exponent}/{index}'.encode("ascii")
        data = bytearray(shake_256(seed).digest(min(block, size - offset)))
        if offset == 0:
            top = 1 << (exponent % 8)
            data[0] = top | (data[0] & (top - 1))
        if offset + len(data) == size:
            assert len(data) >= tail_size and low <= mask
            tail = int.from_bytes(data[-tail_size:], "big")
            data[-tail_size:] = ((tail & ~mask) | low).to_bytes(tail_size, "big")
        digest.update(data)
        sys.stdout.buffer.write(data)
    assert digest.hexdigest() == recipe["sha256"]


def irregular_high():
    recipe = result("irregular")
    exponent = recipe["exponent"]
    odds = recipe["prefix_odds"]
    halves = recipe["prefix_halvings"]
    seed = f'irregular-v1/{exponent}/{odds}/{halves}/{recipe["seed"]}'.encode("ascii")
    free = exponent - halves - 1
    high = int.from_bytes(shake_256(seed).digest((free + 7) // 8), "big")
    high = (high % (1 << free)) | (1 << free)
    sys.stdout.buffer.write(high.to_bytes((free + 8) // 8, "big"))


def unsigned_bytes(n):
    return n.to_bytes((n.bit_length() + 7) // 8, "big")


def interval(kind):
    recipe = result("interval")
    power_exponent = 8388608
    power = 3 ** power_exponent
    width = power.bit_length()
    seed = f"collatz-3-power-perturbations-v1/{power_exponent}/power".encode("ascii")
    word = int.from_bytes(shake_256(seed).digest((width + 7) // 8), "big")
    mask = (1 << 64) - 1
    anchor = (word & ((1 << width) - 1) & ~mask) | (1 << (width - 1)) | (power & mask)
    assert sha256(unsigned_bytes(anchor)).hexdigest() == recipe["anchor_sha256"]
    base = anchor - recipe["anchor_offset"]
    assert sha256(unsigned_bytes(base)).hexdigest() == recipe["base_sha256"]
    if kind == "interval-anchor":
        sys.stdout.buffer.write(unsigned_bytes(anchor))
    else:
        print(f'{base % (1 << recipe["group_stage"]):x}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", choices=("selected", "control", "irregular-high", "interval-anchor", "interval-low"))
    name = parser.parse_args().input
    if name in ("selected", "control"):
        giant(name)
    elif name == "irregular-high":
        irregular_high()
    else:
        interval(name)


if __name__ == "__main__":
    main()
