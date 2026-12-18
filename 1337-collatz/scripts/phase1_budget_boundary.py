"""Exact physical reverse-tree replay for the phase-1 budget boundary."""
import json


def minimum(root, budget):
    stack = [(root, 0)]
    smallest, count = root, 0
    while stack:
        x, f = stack.pop()
        count += 1
        smallest = min(smallest, x)
        if f < budget:
            stack.append((2 * x - 1, f + 1))
        if x % 3 == 0:
            stack.append((2 * x // 3, f))
    return [smallest, count]


def main():
    for n_periods in (9, 10, 11, 15, 16):
        k = 9**n_periods
        z0 = next(z for z in range(1, 16, 2) if k*z % 16 == 15)
        for j in range(9):
            z = z0 + 16*j
            w, s = k*z, 8**(n_periods + 1)*z - 4
            targets = [(9*w-3)//2, (27*w-9)//4, (27*w-5)//8, (81*w-15)//16]
            budgets = [n_periods+2, n_periods+2, n_periods+3, n_periods+3]
            lo = [minimum(x, b) for x, b in zip(targets, budgets)]
            if any((m < s) != (s % 3 == 0) for m, _ in lo):
                raise ValueError(("four sites", n_periods, z, lo))
            extra = None
            if n_periods >= 15:
                extra = [minimum(x, b+1) for x, b in zip(targets, budgets)]
                if any((m < s) != (s % 3 == 0 or s % 9 == 5) for m, _ in extra):
                    raise ValueError(("extra budget", n_periods, z, extra))
            print(json.dumps([n_periods, z, s, lo, extra]))


if __name__ == "__main__":
    main()
