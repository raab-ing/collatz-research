"""The first switched negative-five output: exceptional tags and witnesses."""
import json

CENSUS_LAST = 179
TERMINALS = (0, -4, -6, -9)


def b(t):
    return 2+t-(t+1)//3


def step(num, den):
    if num & 1:
        return (num+den)//2, den, 0
    if den == 1:
        return 3*(num//2), 1, 1
    return num//2, den//3, 1


def census():
    power = [3**ell for ell in range(123)]
    hits, nodes = [], 0
    for a in TERMINALS:
        for ell in range(-60, 123):
            den, num = (power[-ell], a*power[-ell]-1) if ell < 0 else (1, a-power[ell])
            q = 0
            for d in range(CENSUS_LAST+2):
                nodes += 1
                if d and den == 1:
                    t = d-1
                    if t%3 == 1 and num == -28 and q == b(t)+1-ell:
                        hits.append([a, ell, t, q])
                    if t%3 == 2 and num == -1 and q == b(t)-1-ell:
                        hits.append([a, ell, t, q])
                if num >= 0 or (den == 1 and num in (-16, -6, -9, -4)):
                    break
                num, den, bit = step(num, den)
                q += bit
    expected = [[0,6,17,6],[0,7,17,5],[-4,6,17,6],[-4,7,17,5],
                [-6,2,2,0],[-9,5,17,7],[-9,8,17,4]]
    if hits != expected:
        raise ValueError(("unexpected switched tag", hits))
    return {"last_possible_new_site": CENSUS_LAST, "seeds": len(TERMINALS)*183,
            "nodes": nodes, "tags": hits}


def example(t, n, inverse_word):
    m2, m3 = 2**(t+2), 3**18
    z2 = (2**(t+1)-1)*pow(9**n,-1,m2) % m2
    z3 = -3*pow(8**(n+1),-1,m3) % m3
    z = z2 + m2*((z3-z2)*pow(m2,-1,m3) % m3)
    w = 9**n*z
    start = 8**(n+1)*z-4
    x = (9*w-3)//2
    for i in range(t+1):
        x, den, bit = step(x,1)
        if bit != ((i%3 != 1) ^ (i == t)) or den != 1:
            raise ValueError(("first parity break", i, bit))
    target = x
    for a in inverse_word:
        if a == "F":
            x = 2*x-1
        else:
            if x % 3:
                raise ValueError(("illegal G", x))
            x = 2*x//3
    if not 2 <= x < start or not target > start:
        raise ValueError("ordering")
    return {"t":t,"periods":n,"z":z,"n":start-1,"m":x-1,
            "target":target-1,"incoming_evens":inverse_word.count("F")}


def main():
    print(json.dumps({"census": census(), "witnesses": [
        example(2,20,"GFFF"+"G"+"FGG"*18),
        example(17,16,"GFFFFFGFFGFFGGFFGGF"+"G"*38)]}))


if __name__ == "__main__":
    main()
