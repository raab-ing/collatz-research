"""Replay the signed core for the C=83 contracting-cycle witness."""
import json

C = 83
WORD = "FFFGFGFGFGFGGFFGGFFGFGGGGFGFFGFFFFGGGGFFGFFGGGGGGGGGGFFGGFGGGGFGGGFGGGGGFFGGGGFGGGF"


def main():
    a, s = 2**C - 1, 0
    for j, step in enumerate(WORD, 1):
        if step == "F":
            a -= 2**(C - j)
        else:
            a, rem = divmod(a, 3)
            if rem:
                raise SystemExit("illegal odd branch at clock " + str(j))
            s += 1
    copies = 13
    w = pow(3**C, -1, 2**C)
    while w % 3 == 0:
        w += 2**C
    label = 1 + (3**C * w - 1) // 2**C
    x = label
    first = None
    for j, step in enumerate(WORD + "FGG" * copies, 1):
        if step == "F":
            x = 2 * x - 1
        else:
            x, rem = divmod(2 * x, 3)
            if rem:
                raise SystemExit("illegal physical odd branch at clock " + str(j))
        if first is None and x < label:
            first = j
    print(json.dumps(dict(C=C, core_odd_count=s, signed_core=a, copies=copies,
                          cofactor=str(w), label=str(label), endpoint=str(x), first=first),
                     indent=2))


if __name__ == "__main__":
    main()
