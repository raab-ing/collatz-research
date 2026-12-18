"""Exact bounded reverse paths at the four phase-1 sites, for one shell."""
import json


def visit(root, start, budget):
    stack = [(root, 0, False)]
    best, clean, nodes = root, root, 0
    while stack:
        x, used, through = stack.pop()
        through |= x == start
        nodes += 1
        best = min(best, x)
        if not through:
            clean = min(clean, x)
        if used < budget:
            stack.append((2*x - 1, used + 1, through))
        if x % 3 == 0:
            stack.append((2*x // 3, used, through))
    return best < start, clean < start, nodes


def main():
    n = 15
    k = 9**n
    z0 = next(z for z in range(1, 16, 2) if k*z % 16 == 15)
    for j in range(81):
        z = z0 + 16*j
        s, w = 8**(n+1)*z - 4, k*z
        roots = [(9*w-3)//2, (27*w-9)//4, (27*w-5)//8, (81*w-15)//16]
        budgets = [n+4, n+4, n+5, n+5]
        results = [visit(x, s, b) for x, b in zip(roots, budgets)]
        exists = s % 3 == 0 or s % 9 == 5 or s % 81 in (11, 61)
        fresh = s % 9 == 0 or s % 81 in (41, 51, 61)
        if any((e, f) != (exists, fresh) for e, f, _ in results):
            raise ValueError((z, s, results))
        print(json.dumps([n, z, s % 81, results]))


if __name__ == "__main__":
    main()
