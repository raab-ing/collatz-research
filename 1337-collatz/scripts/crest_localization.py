"""Enumerate the signed inverse exclusion radius for bounded even count."""
import argparse
import json


def layers(e_max):
    layer = {0: (0, "")}
    rows = []
    for e in range(1, e_max + 1):
        nxt = {}
        for z, (odd, word) in layer.items():
            y, count, route = 2 * z + 1, odd, word + "E"
            while True:
                winner = nxt.get(y)
                if winner is None or (count, route) > winner:
                    nxt[y] = count, route
                if y % 3:
                    break
                y, count, route = 2 * y // 3, count + 1, route + "O"
        layer = nxt
        z, (odd, word) = max(layer.items(), key=lambda item: (item[1][0], -item[0]))
        rows.append({"even": e, "states": len(layer), "max_odd": odd,
                     "endpoint": z, "reverse_word": word})
    return rows


def trajectory(n, steps):
    out = [n]
    for _ in range(steps):
        n = (3*n+1)//2 if n % 2 else n//2
        out.append(n)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--even", type=int, default=24)
    args = parser.parse_args()
    print(json.dumps({"signed_layers": layers(args.even), "merger_witnesses": [
        {"first": trajectory(n, 1), "smaller": trajectory(w, 10)}
        for n, w in [(4647, 3263), (2779, 1951)]
    ]}, indent=2))


if __name__ == "__main__":
    main()
